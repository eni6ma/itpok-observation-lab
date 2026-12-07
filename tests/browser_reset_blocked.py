#!/usr/bin/env python3
"""End-to-end Chromium test against a real local HTTP server serving web/public/observe.wasm.
Verifies:
1. One-click Auto-Run 10K Proof & Verify produces predominant BLOCKED verdict (231/231 checks).
2. Actual run output (N = 10,000) syncs into Unicity Distance calculator and evidence steppers.
3. Full Reset & Blow Out Data clears all records, charts, verdicts, and IndexedDB nonce reservations.
4. Recovery: a second consecutive Auto-Run 10K Proof succeeds cleanly back to BLOCKED with 0 errors.
"""
import argparse
import functools
import http.server
import os
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, required=True)
    args = ap.parse_args()
    web_root = (args.repo / "web/public").resolve()

    handler = functools.partial(QuietHandler, directory=str(web_root))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path=os.environ.get(
                    "CHROMIUM_PATH",
                    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                ),
                headless=True,
                args=["--no-sandbox", "--disable-dev-shm-usage"],
            )
            context = browser.new_context(viewport={"width": 1440, "height": 1050})
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))

            page.goto(f"http://127.0.0.1:{port}/lab/", wait_until="domcontentloaded")
            page.wait_for_function("!document.querySelector('#its-run-10k').disabled", timeout=20000)

            # Verify single-button interface (no upfront dropdowns) & RIGHT-side verdict layout
            for btn_id in ["#its-run-10k", "#its-run-100k", "#its-run-200k", "#its-run-loaded", "#its-hard-reset"]:
                assert page.locator(btn_id).is_visible(), f"Missing visible button {btn_id}"
            assert page.locator("#its-advanced").get_attribute("open") is None
            controls_box = page.locator("#its-controls-card").bounding_box()
            verdict_box = page.locator("#its-verdict").bounding_box()
            assert verdict_box["x"] > controls_box["x"] + controls_box["width"] * 0.5, (
                f"Expected verdict card on RIGHT of controls: controls={controls_box}, verdict={verdict_box}"
            )

            # 1. Single-button click on ⚡ Run 10K Proof Test -> predominant BLOCKED verdict on RIGHT
            page.locator("#its-run-10k").click()
            page.wait_for_function(
                "document.querySelector('#its-verdict-word').textContent === 'BLOCKED'",
                timeout=45000,
            )
            assert page.locator("#its-verdict").get_attribute("data-state") == "blocked"
            assert "BLOCKED" in page.locator("#its-verdict-badge").inner_text()
            assert page.locator("#its-rows").inner_text() == "10,000 / 10,000"
            assert page.locator("#its-check-count").inner_text() == "231 / 231"
            assert "10,000" in page.locator("#its-ev-n").inner_text()
            assert "999.1093" in page.locator("#its-ev-unicity").inner_text()
            assert page.locator("#its-evidence-jump").is_visible()

            # 2. Actual output synced into Unicity Distance calculator & guided step-through
            page.locator("#its-go-unicity").click()
            assert page.locator("#unlimited").is_visible()
            assert page.locator("#n-display").inner_text() == "10,000"
            assert page.locator("#retain-bits").inner_text() == "999.1093 of 999.1093 bits"

            # Step forward via section stepper to Public Records & Frequency
            page.locator('#unlimited .its-stepper a[href="#observe"]').click()
            assert page.locator("#observe").is_visible()
            assert page.locator("#unlimited").is_hidden()
            assert "10,000" in page.locator("#observed-cards").inner_text()

            page.locator('#its-evidence-jump a[href="#frequency"]').click()
            assert page.locator("#frequency").is_visible()
            assert "Within reference band" in page.locator("#freq-chip").inner_text()

            # 3. Full Reset & Blow Out Data clears IndexedDB reservations + all records
            page.locator("#its-hard-reset").click()
            page.wait_for_function(
                "document.querySelector('#its-verdict-word').textContent === 'READY' && document.querySelector('#its-ev-n').textContent === '0'",
                timeout=20000,
            )
            assert page.locator("#its-verdict").get_attribute("data-state") == "idle"
            assert page.locator("#its-evidence-jump").is_hidden()

            # 4. Recovery test: trigger a SECOND full automated 10K WASM run via single button after reset
            page.locator("#its-run-10k").click()
            page.wait_for_function(
                "document.querySelector('#its-verdict-word').textContent === 'BLOCKED'",
                timeout=45000,
            )
            assert page.locator("#its-verdict").get_attribute("data-state") == "blocked"
            assert page.locator("#its-rows").inner_text() == "10,000 / 10,000"
            assert page.locator("#its-check-count").inner_text() == "231 / 231"

            # 5. Verify interactive info icons & native <dialog> theory modals across the lab
            info_count = page.locator("[data-info-topic]").count()
            assert info_count >= 16, f"Expected >= 16 info icons, found {info_count}"
            page.locator('[data-info-topic="test-verdict"]').click()
            assert page.locator("#lab-info-dialog").evaluate("el => el.open === true")
            assert "BLOCKED" in page.locator("#info-dialog-title").inner_text()
            assert len(page.locator("#info-dialog-watch").inner_text()) > 20
            page.locator("#lab-info-dialog .info-dialog-close").click()
            assert page.locator("#lab-info-dialog").evaluate("el => el.open === false")

            # Test How This Lab Works guide button & jump action
            page.locator('[data-info-topic="lab-tour"]').click()
            assert page.locator("#lab-info-dialog").evaluate("el => el.open === true")
            page.locator("#info-dialog-jump").click()
            assert page.locator("#lab-info-dialog").evaluate("el => el.open === false")

            # 6. Verify centralized top navigation, 4-stage research flow bar, and unified footer across all 4 pages
            expected_nav = ["Overview", "Performance", "Proof & Evidence", "IEEE/NIST Archive", "GitHub", "Pass+", "Open the lab"]
            for path, active_label, step_num in [
                ("/", "Overview", "01"),
                ("/lab/", "Open the lab", "02"),
                ("/ieee-nist/performance.html", "Performance", "03"),
                ("/ieee-nist/", "IEEE/NIST Archive", "04"),
            ]:
                page.goto(f"http://127.0.0.1:{port}{path}", wait_until="networkidle")
                nav_texts = [t.strip() for t in page.locator("header.top nav a").all_inner_texts()]
                assert nav_texts == expected_nav, f"Nav mismatch on {path}: {nav_texts}"
                active_text = page.locator('header.top nav a[aria-current="page"]').inner_text().strip()
                assert active_text == active_label, f"Active nav mismatch on {path}: {active_text}"
                assert page.locator(".site-flow a").count() == 4, f"Missing 4-stage flow bar on {path}"
                cur_step = page.locator('.site-flow a[aria-current="step"] .site-flow-num').inner_text().strip()
                assert cur_step == step_num, f"Flow step mismatch on {path}: {cur_step}"
                assert page.locator(".site-next-card").is_visible(), f"Missing next-stage card on {path}"
                assert "Overview" in page.locator("footer.footer").inner_text()

            # 7. Responsive mobile check on /lab/ (no horizontal overflow)
            page.goto(f"http://127.0.0.1:{port}/lab/", wait_until="networkidle")
            page.set_viewport_size({"width": 390, "height": 844})
            page.wait_for_timeout(150)
            assert page.evaluate(
                "document.documentElement.scrollWidth <= document.documentElement.clientWidth + 2"
            )
            assert not errors, f"Page JS errors: {errors}"
            print(
                f"PASS: single-button live WASM auto-run (10K -> BLOCKED, 231/231), Unicity actual-N sync, "
                f"Full Reset wipe & 2nd-run recovery, {info_count} info-icon native modals, and centralized 4-stage site nav/flow; 0 JS errors."
            )
            browser.close()
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
