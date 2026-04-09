"""
Healthcare Portal Scraper - Fixed extraction
"""

import csv
import json
import re
from datetime import datetime
from playwright.sync_api import sync_playwright
from tenacity import retry, stop_after_attempt, wait_exponential

class HealthcareScraper:
    def __init__(self, headless=True):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.page = None
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
    def login(self):
        print("🔐 Logging in...")
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        self.page = self.browser.new_page()
        
        self.page.goto("https://opensource-demo.orangehrmlive.com/")
        self.page.fill('input[name="username"]', "Admin")
        self.page.fill('input[name="password"]', "admin123")
        self.page.click('button[type="submit"]')
        self.page.wait_for_selector(".oxd-main-menu", timeout=15000)
        print("   ✓ Login successful")
        return True
    
    def navigate_to_employees(self):
        print("📋 Navigating to employee list...")
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList")
        self.page.wait_for_selector(".oxd-table-body", timeout=15000)
        print("   ✓ On employee list")
        return True
    
    def extract_data(self, max_records=20):
        print("📊 Extracting data...")
        
        # Get all rows
        rows = self.page.locator(".oxd-table-card").all()
        print(f"   Found {len(rows)} rows")
        
        employees = []
        
        for row in rows[:max_records]:
            try:
                # Get the text content of the entire row
                row_text = row.text_content().strip()
                
                # Split by whitespace and filter empty strings
                parts = [p for p in row_text.split() if p]
                
                if len(parts) >= 2:
                    # First part is usually employee ID
                    employee_id = parts[0]
                    
                    # Name could be one or two parts
                    # Look for pattern: ID + Name (maybe first+last)
                    name = ""
                    for i in range(1, min(3, len(parts))):
                        name += parts[i] + " "
                    name = name.strip()
                    
                    # Job title might be later
                    job_title = parts[3] if len(parts) > 3 else ""
                    
                    if employee_id and name:
                        employees.append({
                            "employee_id": employee_id,
                            "full_name": name,
                            "job_title": job_title,
                            "extracted_at": datetime.now().isoformat()
                        })
                        print(f"   ✓ {employee_id} | {name}")
                        
            except Exception as e:
                print(f"   ✗ Row error: {e}")
                continue
        
        print(f"   ✓ Extracted {len(employees)} records")
        return employees
    
    def save_to_csv(self, data, filename="reports/employees.csv"):
        if not data:
            print("⚠️ No data to save")
            return
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["employee_id", "full_name", "job_title", "extracted_at"])
            writer.writeheader()
            writer.writerows(data)
        print(f"📁 Saved to: {filename}")
    
    def save_to_json(self, data, filename="reports/employees.json"):
        if not data:
            return
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        print(f"📁 Saved to: {filename}")
    
    def close(self):
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
    
    def run(self):
        print("\n" + "="*50)
        print("HEALTHCARE SCRAPER")
        print("="*50)
        try:
            self.login()
            self.navigate_to_employees()
            data = self.extract_data()
            self.save_to_csv(data)
            self.save_to_json(data)
            print(f"\n✓ Extracted {len(data)} records")
            return data
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
        finally:
            self.close()

if __name__ == "__main__":
    scraper = HealthcareScraper(headless=True)
    scraper.run()
