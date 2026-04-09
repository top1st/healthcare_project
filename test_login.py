from playwright.sync_api import sync_playwright

print("Testing OrangeHRM login...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    print("1. Navigating to login page...")
    page.goto("https://opensource-demo.orangehrmlive.com/")
    
    print("2. Filling username...")
    page.fill('input[name="username"]', "Admin")
    
    print("3. Filling password...")
    page.fill('input[name="password"]', "admin123")
    
    print("4. Clicking login...")
    page.click('button[type="submit"]')
    
    print("5. Waiting for dashboard...")
    page.wait_for_timeout(3000)
    
    print(f"6. Current URL: {page.url}")
    
    if "dashboard" in page.url:
        print("✓ Login successful!")
    else:
        print("✗ Login failed")
    
    browser.close()
