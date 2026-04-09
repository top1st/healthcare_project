from playwright.sync_api import sync_playwright

print("Testing headless browser...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://example.com")
    print(f"✓ Page title: {page.title()}")
    browser.close()
    print("✓ Headless browser works!")

print("\n✅ Playwright is ready on Ubuntu Server!")
