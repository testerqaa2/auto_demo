from playwright.sync_api import sync_playwright, expect

def invalid_username():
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

                invalid_username = ("Invalid username")
                password = ("ThisIsNotAPassword")

                page.fill("#txt-username", invalid_username)
                print(f"4. Input valid username")
                page.fill("#txt-password",password)
                print(f"5. Input invalid password")

                login_btn = page.locator("#btn-login")
                login_btn.click()
                print(f"6. Click login button")

                page.wait_for_timeout(1000)

                error_text = page.text_content(".lead.text-danger")
                actual_error = error_text.strip()

                expected_error = ("Login failed! Please ensure the username and password are valid.")

                if actual_error == expected_error :
                    print("✅  Error text for invalid username is verified")
                else:
                    print(f"Error text doesn't match. Current: '{actual_error}'")
                print(f"Successfully show failed login message")

            finally:
                browser.close()
                print(f"Browser closed")

if __name__ == "__main__":
    invalid_username()