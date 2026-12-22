"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { chromium, webkit } = require(process.env.DRAWERCHECK_PLAYWRIGHT_MODULE);
const [base, engine] = process.argv.slice(2);

// Leave the bank row in place when one register is absent. This produces
// an R09 missing register and an R08 unmatched deposit on the same date.
async function checkMixedDay(page) {
  const demo = path.join(__dirname, "../../data/demo");
  const files = fs.readdirSync(demo).filter(name => name.endsWith(".csv")).map(name => {
    const csv = fs.readFileSync(path.join(demo, name), "utf8");
    const rows = csv.split(/\r?\n/).filter(line => !line.startsWith("2026-09-01-R2,"));
    return { name, mimeType: "text/csv", buffer: Buffer.from(rows.join("\n")) };
  });
  await page.goto(base + "/#/prepare");
  await page.locator("#file-input").setInputFiles(files);
  await page.click("#check-files");
  await page.waitForSelector("#view-results");
  const day = page.locator('[data-day="2026-09-01"]');
  const title = day.locator(":scope > .lead-meta");
  assert.match(await title.innerText(), /Missing or inconsistent records/);
  assert.match(await title.innerText(), /Bank deposit to check/);
  await page.check("#filter-level [value=note]");
  assert.equal(await title.innerText(), "Bank deposit to check");
  assert.match(await day.innerText(), /Needs review/);
  assert.match(await day.innerText(), /1 of 2 leads/);
  await day.locator("summary").click();
  assert.deepEqual(await day.locator(".group-lead .status").allTextContents(), ["Note"]);
  assert.deepEqual(await day.locator(".lead-drawers a").allTextContents(), ["2026-09-01-R1"]);
}

(async () => {
  const webkitPath = process.env.DRAWERCHECK_WEBKIT_EXECUTABLE;
  const browser = await (engine === "chrome"
    ? chromium.launch({ channel: "chrome" })
    : webkit.launch(webkitPath ? { executablePath: webkitPath } : {}));
  try {
    const page = await browser.newPage();
    await page.goto(base);
    await page.getByRole("link", { name: "Explore analytics" }).click();
    await page.waitForURL(base + "/analytics");
    assert.match(await page.innerText("#deposit"), /-\$100\.00/);
    await page.locator("#weekdays summary").first().press("Enter");
    await page.locator("#weekdays pre").first().waitFor({ state: "visible" });
    await page.evaluate(() => document.fonts.ready);
    for (const width of [320, 1280]) {
      await page.setViewportSize({ width, height: 850 });
      for (const size of ["100%", "200%"]) {
        await page.evaluate(value => { document.documentElement.style.fontSize = value; }, size);
        const fits = await page.locator(".analysis").evaluate(el => el.scrollWidth <= el.clientWidth);
        assert.ok(fits, "Analytics fits " + width + " px at " + size);
      }
    }
    await page.getByRole("link", { name: "Start", exact: true }).click();
    await page.click("#try-example");
    await page.waitForSelector("#view-results");
    const fullRun = await page.innerText(".run-summary");
    assert.match(fullRun, /9 of 60 drawers/);
    assert.deepEqual(await page.locator("#status-counts td").allTextContents(), ["52", "6", "1", "1", "0"]);
    assert.equal(await page.locator(".lead-details").count(), 11);
    assert.equal(await page.locator(".lead-details[open]").count(), 0);

    const record = page.locator('[data-drawer="2026-09-27-R2"]');
    assert.match(await record.innerText(), /Balanced/);
    assert.match(await record.innerText(), /Needs review/);
    await record.locator("summary").press("Enter");
    assert.match(await record.innerText(), /R09_DATA_INTEGRITY/);

    await page.check("#filter-level [value=review]");
    const address = page.url();
    const jump = page.locator(".lead-jump");
    await jump.first().press("Enter");
    assert.equal(await page.evaluate(() => document.activeElement.textContent), "Whole-day leads");
    const day = page.locator('[data-day="2026-09-21"]');
    await day.locator("summary").press("Space");
    assert.match(await day.innerText(), /R08_DEPOSIT/);
    assert.equal(await day.locator("a").count(), 2);
    await jump.last().press("Enter");
    assert.equal(await page.evaluate(() => document.activeElement.textContent), "Matching drawers");
    assert.equal(page.url(), address);

    await page.check("#filter-level [value=note]");
    assert.equal(await jump.count(), 0);
    const drawer = page.locator('[data-drawer="2026-09-03-R1"]');
    assert.match(await drawer.innerText(), /Needs review/);
    assert.match(await drawer.innerText(), /1 of 2 leads/);
    await drawer.locator("summary").click();
    assert.deepEqual(await drawer.locator(".group-lead .status").allTextContents(), ["Note"]);
    await drawer.locator(".drawer-title").click();
    await page.click('#view-drawer [data-role="back-to-results"]');
    await page.waitForSelector("#view-results");
    assert.equal(await page.isChecked("#filter-level [value=note]"), true);

    await page.selectOption("#filter-date", "2026-09-21");
    assert.equal(await page.isVisible("#no-matches"), true);
    await page.check("#filter-level [value=all]");
    assert.equal(await jump.count(), 0);
    assert.equal(await day.isVisible(), true);
    assert.equal(await page.innerText(".run-summary"), fullRun);

    await page.selectOption("#filter-date", "");
    await page.setViewportSize({ width: 320, height: 850 });
    await drawer.locator("summary").click();
    for (const size of ["100%", "200%"]) {
      await page.evaluate(value => { document.documentElement.style.fontSize = value; }, size);
      const overflow = await page.locator("#view-results").evaluate(root => {
        if (root.scrollWidth <= root.clientWidth) return "";
        const edge = root.getBoundingClientRect().right;
        const outside = [...root.querySelectorAll("*")]
          .filter(el => el.getBoundingClientRect().right > edge || el.scrollWidth > el.clientWidth + 1)
          .filter(el => el.clientWidth && !el.closest(".visually-hidden"))
          .map(el => (el.id || el.className || el.tagName) + ":" + el.scrollWidth + "/" + el.clientWidth);
        return [...new Set(outside)].slice(0, 20).join(", ") || root.scrollWidth + "/" + root.clientWidth;
      });
      assert.ok(!overflow, engine + " Results at 320 px and " + size + " overflow: " + overflow);
    }
    await checkMixedDay(await browser.newPage());
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
