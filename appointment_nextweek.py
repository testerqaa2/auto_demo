from playwright.sync_api import sync_playwright, expect

def appointment_nextweek():
    """Test Make Appointment on both Chrome and Firefox"""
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

                username = ("John Doe")
                password = ("ThisIsNotAPassword")

                page.fill("#txt-username", username)
                print(f"4. Input valid username")
                page.fill("#txt-password",password)
                print(f"5. Input valid password")

                login_btn = page.locator("#btn-login")
                login_btn.click()
                print(f"6. Click login button")
                page.wait_for_timeout(1000)
                print(f"✅  User successfully logged into account")

                actual_page = page.locator("div.col-sm-12.text-center h2").inner_text().strip()
                expected_page = ("Make Appointment")

                print(f"7. Verify actual page after login")
                assert actual_page == expected_page, \
                    f"Actual page isn't as expected. Current: '{actual_page}', Expected: '{expected_page}'"
                print(f"💡 Actual page is : '{actual_page}'")

                toogle_btn.click()
                history_option = page.locator("a[href*='history.php']")
                history_option.click()
                page.wait_for_timeout(1000)

                previous_history = page.text_content("section#history p").strip()
                empty_data = ("No appointment.")

                print(f"8. Verify empty data in History Page")
                assert previous_history == empty_data, \
                    f"Current data isn't as expected. Current: '{previous_history}', Expected: '{empty_data}' Page"
                print(f"💡 Current data is : '{previous_history}' page")
                page.wait_for_timeout(1000)

                toogle_btn.click()
                page.click("text=Home")

                seoul_healthcare_name = ("Seoul CURA Healthcare Center")
                selected_value = page.select_option('select[name="facility"]', value = seoul_healthcare_name)
                print(f"9. User choose one facility, ex: '{seoul_healthcare_name}'")

                print(f"10. Verify Facility Name")
                selected_value = page.input_value('select[name="facility"]')
                assert selected_value == seoul_healthcare_name, \
                    f"Facility selected is wrong. Current: '{selected_value}', Expected: '{seoul_healthcare_name}'"
                print(f"✅  Facility selected is'{selected_value}'")

                hospital_readmission_checkbox = page.locator("#chk_hospotal_readmission")
                hospital_readmission_checkbox.click()
                print(f"11. Check the hospital readmission checkbox")

                program_name = ("Medicaid")
                healthcare_program = page.locator("#radio_program_medicaid")
                healthcare_program.click()
                print(f"12. Choose Healthcare Program, ex: '{program_name}'")
                           
                page.click('#txt_visit_date')
                page.wait_for_selector('#txt_visit_date', timeout=5000)

                date_number = 15
                page.click(f"td.day:has-text('{date_number}')")
                page.wait_for_timeout(1000)

                print(f"13. Input Visit date") 
                visit_day = ("15/11/2025")
                page.fill('#txt_visit_date', visit_day)
                page.wait_for_timeout(1000)

                date_value = page.input_value('#txt_visit_date')
                date_value == visit_day, \
                f"Visit date doesn't match. Current: '{date_value}', Expected: '{visit_day}'"
                print(f"✅  Visit date is '{date_value}'")

                comment_text = ("for next week")
                page.fill('#txt_comment', comment_text)
                print(f"14. Input Comment text") 

                comment_value = page.input_value('#txt_comment')
                comment_value == comment_text, \
                f"Comment text doesn't match. Current: '{comment_value}', Expected: '{comment_text}'"
                print(f"✅  Comment text is '{comment_value}'")

                submit_btn = page.locator("#btn-book-appointment")
                submit_btn.click()
                print(f"15. Submit appointment") 
                page.wait_for_timeout(1000)

                toogle_btn.click()
                history_option = page.locator("a[href*='history.php']")
                history_option.click()
                print(f"16. Choose and Open History page")

                current_page = page.locator("#history h2").inner_text().strip()
                history_title = ("History")

                print(f"17. Verify current page is History Page")
                assert current_page == history_title, \
                    f"Current page isn't as expected. Current: '{current_page}', Expected: '{history_title}' Page"
                print(f"💡 Current page is : '{current_page}' page")

                date_text = page.text_content("div.panel-heading")

                print(f"18. Verify visit date displayed in History Page")
                assert date_text.strip() == visit_day, \
                    f"Current visit date isn't as expected. Current: '{date_text.strip()}', Expected: '{visit_day}'"
                print(f"✅  Visit Date : '{date_text.strip()}' has displayed in Appointment History Page")

                current_facility_name = page.locator('#facility').text_content()

                print(f"19. Verify Facility Name")
                assert current_facility_name == seoul_healthcare_name, \
                    f"Facility Name is wrong. Current: '{current_facility_name}', Expected: '{seoul_healthcare_name}'"
                print(f"✅  Facility Name is '{current_facility_name}'")

                current_status = page.locator('#hospital_readmission').text_content()
                expected_readmission_status = ("Yes")

                print(f"20. Verify Hospital Readmission Status")
                assert current_status == expected_readmission_status, \
                    f"Readmission status is wrong. Current: '{current_status}', Expected: '{expected_readmission_status}'"
                print(f"✅  Readmission status is '{current_status}'")

                current_program_name = page.locator('#program').text_content()

                print(f"21. Verify Program Name")
                assert current_program_name == program_name, \
                    f"Facility Name is wrong. Current: '{current_program_name}', Expected: '{program_name}'"
                print(f"✅  Facility Name is '{current_program_name}'")

                current_comment = page.locator('#comment').text_content()

                print(f"22. Verify Comment Value")
                assert current_comment == comment_text, \
                    f"Comment is wrong. Current: '{current_comment}', Expected: '{comment_text}'"
                print(f"✅  Current comment is '{current_comment}'")
                page.wait_for_timeout(1000)

                print(f"23. Logout")
                toogle_btn.click()
                page.click("text=Logout")

            finally:
                browser.close()
                print(f"24. Browser closed")

if __name__ == "__main__":
    appointment_nextweek()