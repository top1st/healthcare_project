from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    # Login
    page.goto("https://opensource-demo.orangehrmlive.com/")
    page.fill('input[name="username"]', "Admin")
    page.fill('input[name="password"]', "admin123")
    page.click('button[type="submit"]')
    page.wait_for_timeout(2000)
    
    # Go to employee list
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList")
    page.wait_for_timeout(3000)
    
    # Get page content
    content = page.content()
    
    # Save for inspection
    with open("page_debug.html", "w") as f:
        f.write(content)
    print("✓ Saved page_debug.html")
    
    # Try different selectors
    print("\nTrying selectors:")
    
    # Check table rows
    rows = page.locator("div.oxd-table-card").all()
    print(f"div.oxd-table-card: {len(rows)} rows")
    
    # Check role based
    rows2 = page.locator("[role='row']").all()
    print(f"[role='row']: {len(rows2)} rows")
    
    # Check tbody rows
    rows3 = page.locator("tbody tr").all()
    print(f"tbody tr: {len(rows3)} rows")
    
    # Get first row text if exists
    if len(rows) > 0:
        text = rows[0].text_content()
        print(f"\nFirst row text: {text[:200]}")
    
    browser.close()
