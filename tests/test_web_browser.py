"""Opt-in real-browser regression checks; the Python core needs no Node tools."""

import importlib
import os
import shutil
import subprocess
from pathlib import Path
from threading import Event, Lock, Thread

import pytest

from drawercheck.demo import generate_demo

pytest.importorskip("flask")
from flask import jsonify, request
from werkzeug.serving import make_server

web = importlib.import_module("drawercheck.web")
ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("browser", ["chrome", "webkit"])
def test_file_replacement_ignores_the_old_response(
    browser: str, tmp_path: Path
) -> None:
    """Replace pending uploads through both controls, then deliver the old answer."""
    if not os.environ.get("DRAWERCHECK_PLAYWRIGHT_MODULE"):
        pytest.skip("Set DRAWERCHECK_PLAYWRIGHT_MODULE to opt in to browser checks")
    node = shutil.which("node")
    assert node, "The optional browser checks need Node.js"
    inputs = tmp_path / "inputs"
    generate_demo(inputs, days=3)
    app = web.create_app()
    gates: dict[str, dict] = {}
    lock = Lock()

    @app.after_request
    def hold_upload_response(response):
        token = request.headers.get("X-Test-Upload-Gate")
        if request.path == "/api/check" and token:
            gate = {
                "release": Event(),
                "finished": Event(),
                "status": response.status_code,
            }
            with lock:
                gates[token] = gate
            gate["release"].wait(15)
            gate["finished"].set()
        return response

    @app.route("/__test__/gate/<token>", methods=["GET", "DELETE"])
    def upload_gate(token):
        with lock:
            gate = gates.get(token)
        if gate is None:
            return jsonify(waiting=False)
        if request.method == "DELETE":
            gate["release"].set()
        return jsonify(
            waiting=True, status=gate["status"], finished=gate["finished"].is_set()
        )

    # Port zero lets the OS choose a free local port. Gate routes exist only here.
    server = make_server("127.0.0.1", 0, app, threaded=True)
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        result = subprocess.run(
            [
                node,
                str(ROOT / "tests/browser/upload_replacement.cjs"),
                f"http://127.0.0.1:{server.server_port}",
                browser,
                str(inputs),
            ],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        print(result.stdout, end="")
    finally:
        with lock:
            for gate in gates.values():
                gate["release"].set()
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
        assert not thread.is_alive(), "The browser test server did not stop"


def _run_page_script(script: str, browser: str) -> None:
    if not os.environ.get("DRAWERCHECK_PLAYWRIGHT_MODULE"):
        pytest.skip("Set DRAWERCHECK_PLAYWRIGHT_MODULE to opt in to browser checks")
    node = shutil.which("node")
    assert node, "The optional browser checks need Node.js"
    server = make_server("127.0.0.1", 0, web.create_app(), threaded=True)
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        result = subprocess.run(
            [
                node,
                str(ROOT / "tests/browser" / script),
                f"http://127.0.0.1:{server.server_port}",
                browser,
            ],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        print(result.stdout, end="")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


@pytest.mark.parametrize("browser", ["chrome", "webkit"])
def test_results_summary_filters_and_lead_navigation(browser: str) -> None:
    """Full-run totals remain stable while readers inspect and filter grouped leads."""
    _run_page_script("results.cjs", browser)


@pytest.mark.parametrize("browser", ["chrome", "webkit"])
def test_close_a_drawer_messages_follow_the_choices(browser: str) -> None:
    """Hidden fields lose their messages; choice messages are tied to their controls."""
    _run_page_script("close_drawer.cjs", browser)


@pytest.mark.parametrize("browser", ["chrome", "webkit"])
def test_review_a_drawer_signs_off_and_ignores_late_replies(browser: str) -> None:
    """Review shows the whole check, a sign-off clears only R05, and stale replies lose."""
    _run_page_script("review_drawer.cjs", browser)


@pytest.mark.parametrize("browser", ["chrome", "webkit"])
def test_a_recount_is_compared_and_never_replaces_the_first_count(browser: str) -> None:
    """Both counts are labelled; edits mark the result stale; Close clears a recount."""
    _run_page_script("recount_drawer.cjs", browser)


@pytest.mark.parametrize("browser", ["chrome", "webkit"])
def test_closing_sheet_downloads_the_checked_snapshot_and_opens_offline(
    browser: str,
) -> None:
    """Downloads keep checked counts and notes, hide after edits, and need no network."""
    _run_page_script("closing_sheet.cjs", browser)


@pytest.mark.parametrize("browser", ["chrome", "webkit"])
def test_one_drawer_end_to_end_keyboard_refresh_cancel_and_failures(
    browser: str,
) -> None:
    """Keyboard use, refresh, Cancel, failures with retry, safe text, and the drop limit."""
    _run_page_script("drawer_end_to_end.cjs", browser)


@pytest.mark.parametrize("browser", ["chrome", "webkit"])
def test_count_sheets_and_closing_sheet_follow_enlarged_text(browser: str) -> None:
    """At 200% text in 320 px, count boxes stay on screen and the sheet text doubles."""
    _run_page_script("large_text.cjs", browser)
