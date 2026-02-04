from playwright.sync_api import sync_playwright, expect
import time

def verify(page):
    page.goto("http://localhost:8000")

    # 1. Verify CTA Button Color
    cta_button = page.locator(".cta-button")
    expect(cta_button).to_be_visible()

    # Check background color
    # Note: computed style returns rgb()
    bg_color = cta_button.evaluate("element => getComputedStyle(element).backgroundColor")
    print(f"CTA Button Background: {bg_color}")
    if bg_color != "rgb(0, 86, 179)": # #0056b3
        print("ERROR: CTA Button background is not #0056b3")

    # 2. Verify Trend Overlay Color
    overlay = page.locator(".trend-overlay")
    expect(overlay).to_be_visible()
    overlay_bg = overlay.evaluate("element => getComputedStyle(element).backgroundColor")
    print(f"Overlay Background: {overlay_bg}")
    # rgba(0, 0, 0, 0.7)
    if overlay_bg != "rgba(0, 0, 0, 0.7)":
        print("ERROR: Overlay background is not rgba(0, 0, 0, 0.7)")

    # 3. Screenshot
    page.screenshot(path="/home/jules/verification/verification.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        verify(page)
        browser.close()
