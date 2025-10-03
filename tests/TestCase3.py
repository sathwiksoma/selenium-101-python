import os
import threading
import requests
from Test_Helpers import fetch_test_id
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

LT_USERNAME = os.environ.get("LT_USERNAME")
LT_ACCESS_KEY = os.environ.get("LT_ACCESS_KEY")

def run_test(browser_version, platform_name):
    options = webdriver.ChromeOptions()
    options.browser_version = browser_version
    options.platform_name = platform_name

    lt_options = {
        "username": LT_USERNAME,
        "accessKey": LT_ACCESS_KEY,
        "project": "Selenium101",
        "build": "Selenium101",
        "name": f"Input Form Submit - {browser_version} on {platform_name}",
        "selenium_version": "4.0.0",
        "w3c": True,
        "video": True,
        "network": True,
        "console": "info",
        "visual": True, 
        "debug": True
    }
    options.set_capability('LT:Options', lt_options)

    remote_url = f"https://{LT_USERNAME}:{LT_ACCESS_KEY}@hub.lambdatest.com/wd/hub"
    driver = webdriver.Remote(command_executor=remote_url, options=options)

    print(f"\n[START] Running test on {browser_version} / {platform_name}")
    session_id = driver.session_id
    try:
        wait = WebDriverWait(driver, 15)
        print("Navigating to Selenium Playground...")
        driver.get("https://www.lambdatest.com/selenium-playground/")
        driver.maximize_window()

        wait.until(EC.presence_of_element_located((By.XPATH, "//a[@href='https://www.lambdatest.com/selenium-playground/input-form-demo']")))
        input_form_link = driver.find_element(By.XPATH, "//a[@href='https://www.lambdatest.com/selenium-playground/input-form-demo']")
        input_form_link.click()

        submit_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.text-right.mt-20 > button[type='submit']")))

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='text-right mt-20']/button")))
        submit_btn.click()
        driver.implicitly_wait(1)

        name_input = driver.find_element(By.NAME, "name")
        expected_validation = name_input.get_attribute("validationMessage")
        actual_validation = "Please fill out this field."
        if expected_validation == actual_validation:
            print("Validation is properly appear.")
        else:
            print("Validation is not properly appear.")
        assert expected_validation == actual_validation, f"Expected '{actual_validation}', got '{expected_validation}'"

        name_input.send_keys("TestName")
        email = driver.find_element(By.XPATH, "//div[@class='form-group w-4/12 smtablet:w-full text-section pr-20 smtablet:pr-0']/input[@type='email']")
        email.send_keys("Test123@gmail.com")
        password = driver.find_element(By.XPATH, "//div[@class='form-group w-4/12 smtablet:w-full']/input[@type='password']")
        password.send_keys("Test@1234")
        company = driver.find_element(By.XPATH, "//*[@id='company']")
        company.send_keys("TestCompany")
        website = driver.find_element(By.XPATH, "//div[@class='form-group w-6/12 smtablet:w-full']/input[@id='websitename']")
        website.send_keys("Testdomain.com")
        country = driver.find_element(By.XPATH, "//div[@class='form-group w-6/12 smtablet:w-full pr-20 smtablet:pr-0']/select[@name='country']")
        Select(country).select_by_visible_text("United States")
        city = driver.find_element(By.XPATH, "//div[@class='form-group w-6/12 smtablet:w-full']/input[@id='inputCity']")
        city.send_keys("TestCity")
        address1 = driver.find_element(By.XPATH, "//div[@class='form-group w-6/12 smtablet:w-full pr-20 smtablet:pr-0']/input[@id='inputAddress1']")
        address1.send_keys("TestAddress1")
        address2 = driver.find_element(By.XPATH, "//div[@class='form-group w-6/12 smtablet:w-full']/input[@id='inputAddress2']")
        address2.send_keys("TestAddress2")
        state = driver.find_element(By.XPATH, "//div[@class='form-group w-6/12 smtablet:w-full pr-20 smtablet:pr-0']/input[@id='inputState']")
        state.send_keys("TestState")
        zipcode = driver.find_element(By.XPATH, "//div[@class='form-group w-6/12 smtablet:w-full']/input[@id='inputZip']")
        zipcode.send_keys("360002")

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='text-right mt-20']/button")))
        submit_btn.click()

        success_message = driver.find_element(By.XPATH, "//div[@class='loginform mt-20 p-20']/p[@class='success-msg hidden']")
        
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", success_message)
        driver.implicitly_wait(2)
        
        actual_message = success_message.text
        expected_message = "Thanks for contacting us, we will get back to you shortly."
        if actual_message == expected_message:
            print("Success message is properly appear.")
        else:
            print("Success message is not properly appear.")
        assert actual_message == expected_message, f"Expected '{expected_message}', got '{actual_message}'"
    except Exception as e:
        print(f"[FAIL] Test failed for {browser_version} / {platform_name}. Session ID: {session_id}")
        print(f"Error: {e}")
    finally:
        driver.quit()
        test_id = fetch_test_id(session_id)
        print(f"Test ID: {test_id}")
        print(f"[END] Test finished for {browser_version} / {platform_name}. Session ID: {session_id}\n")

threads = []
combinations = [
    ("latest", "Windows 10"),
    ("latest-1", "macOS Sonoma")
]

print("\n=== Starting Parallel Selenium101 Test Scenario 3 on LambdaTest ===")
for browser_version, platform_name in combinations:
    print(f"Scheduling test for {browser_version} / {platform_name}...")
    t = threading.Thread(target=run_test, args=(browser_version, platform_name))
    t.start()
    threads.append(t)

for t in threads:
    t.join()
print("\n=== All tests completed. ===\n")
