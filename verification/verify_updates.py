from playwright.sync_api import sync_playwright
import sys

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("http://localhost:8000")

        # Verify .skip-link background color
        skip_link_bg = page.locator(".skip-link").evaluate("el => getComputedStyle(el).backgroundColor")
        print(f".skip-link background: {skip_link_bg}")
        if skip_link_bg != "rgb(0, 86, 179)":
            print("FAILED: .skip-link background mismatch")
            sys.exit(1)

        # Verify .cta-button background color
        cta_bg = page.locator(".cta-button").first.evaluate("el => getComputedStyle(el).backgroundColor")
        print(f".cta-button background: {cta_bg}")
        if cta_bg != "rgb(0, 86, 179)":
            print("FAILED: .cta-button background mismatch")
            sys.exit(1)

        # Verify .trend-overlay background color
        trend_bg = page.locator(".trend-overlay").evaluate("el => getComputedStyle(el).backgroundColor")
        print(f".trend-overlay background: {trend_bg}")
        if trend_bg != "rgba(0, 0, 0, 0.7)":
            print("FAILED: .trend-overlay background mismatch")
            sys.exit(1)

        print("All verifications passed!")

        # Take screenshot
        page.screenshot(path="verification/verification.png")
        print("Screenshot saved to verification/verification.png")

        browser.close()

if __name__ == "__main__":
    verify()
