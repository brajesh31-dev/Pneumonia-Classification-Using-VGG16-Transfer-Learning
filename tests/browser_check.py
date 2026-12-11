"""Verify the static research showcase with Chromium; no real medical data."""
import argparse
from playwright.sync_api import sync_playwright, expect


def check(browser, url, width, height):
    page = browser.new_page(viewport={"width": width, "height": height})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    try:
        response = page.goto(url, wait_until="domcontentloaded", timeout=60000)
        assert response and response.ok, "Showcase did not return a successful HTTP response"
        expect(page.locator("#chart-status")).to_have_text("Showing accuracy for 30 recorded epochs.")
        expect(page.locator("#chart polyline")).to_have_count(2)
        expect(page.locator("#accuracy")).to_have_attribute("aria-pressed", "true")
        page.locator("#loss").click()
        expect(page.locator("#loss")).to_have_attribute("aria-pressed", "true")
        expect(page.locator("#chart-status")).to_have_text("Showing loss for 30 recorded epochs.")
        expect(page.locator("#chart")).to_have_attribute("aria-label", "Recorded training and validation loss by epoch")
        page.locator("summary").click()
        expect(page.locator("#history-table tr")).to_have_count(30)
        expect(page.locator("#history-table tr").first).to_be_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), "Page-level horizontal overflow"
        expect(page.get_by_text("Research only.", exact=True)).to_be_visible()
        assert not errors, errors
        print(f"Chromium {width}x{height}: PASS")
    finally:
        page.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    args = parser.parse_args()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            for width, height in [(1440, 900), (390, 844)]:
                check(browser, args.url, width, height)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
