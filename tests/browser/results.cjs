"use strict";

const assert = require("node:assert/strict");
const { chromium, webkit } = require(process.env.DRAWERCHECK_PLAYWRIGHT_MODULE);
const [base, engine] = process.argv.slice(2);

(async () => {
  const webkitPath = process.env.DRAWERCHECK_WEBKIT_EXECUTABLE;
  const browser = await (engine === "chrome"
    ? chromium.launch({ channel: "chrome" })
    : webkit.launch(webkitPath ? { executablePath: webkitPath } : {}));
  try {
    const page = await browser.newPage();
    await page.goto(base);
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
      const fits = await page.locator("#view-results").evaluate(el => el.scrollWidth <= el.clientWidth);
      assert.ok(fits, "Results fits 320 px at " + size);
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
