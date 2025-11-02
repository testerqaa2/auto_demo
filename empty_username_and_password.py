from playwright.sync_api import sync_playwright, expect

def empty_username_and_password():
    """Test Invalid Password on both Chrome and Firefox"""
    browsers = ['chromium', 'firefox']
    
    for browser_type in browsers:
        with sync_playwright() as p:
            if browser_type == 'chromium':
                browser = p.chromium.launch(headless=False)
                browser_name = "Chrome"
            else:
                browser = p.firefox.launch(headless=False)
                browser_name = "Firefox"
                
            context = browser.new_context()
            page = context.new_page()
            
            try:
                print(f"\n=== Testing on {browser_name} ===")
                
                page.goto("https://katalon-demo-cura.herokuapp.com/")
                print(f"1. Open Web")

                toogle_btn = page.locator("#menu-toggle")
                toogle_btn.click()
                page.wait_for_timeout(500)
                print(f"2. Open Menu toggle")

                login_option = page.locator("a[href*='profile.php']").first
                login_option.click()
                print(f"3. Choose and Open Login page")
                page.wait_for_timeout(1000)

                blank_username = ("")
                blank_password = ("")

                page.fill("#txt-username", blank_username)
                print(f"4. Leave blank the username")
                page.fill("#txt-password",blank_password)
                print(f"5. Leave blank the password")

                login_btn = page.locator("#btn-login")
                login_btn.click()
                print(f"6. Click login button")

                page.wait_for_timeout(1000)

                error_text = page.text_content(".lead.text-danger")
                actual_error = error_text.strip()

                expected_error = ("Login failed! Please ensure the username and password are valid.")

                if actual_error == expected_error :
                    print("✅  Error text for blank username and password are verified")
                else:
                    print(f"Error text doesn't match. Current: '{actual_error}'")
                print(f"Successfully show failed login message")

            finally:
                browser.close()
                print(f"Browser closed")

if __name__ == "__main__":
    empty_username_and_password()