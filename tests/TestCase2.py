import os
import threading
import requests
from Test_Helpers import fetch_test_id
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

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
        "name": f"Drag & Drop Sliders - {browser_version} on {platform_name}",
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
    test_id = None
    try:
        wait = WebDriverWait(driver, 15)
        print("Navigating to Selenium Playground...")
        driver.get("https://www.lambdatest.com/selenium-playground")
        wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Drag & Drop Sliders"))).click()
        wait.until(EC.url_contains("drag-drop-range-sliders"))
        print(f"Current URL: {driver.current_url}")
        assert "drag-drop-range-sliders" in driver.current_url, "URL does not contain 'drag-drop-range-sliders'"

        slider = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#slider3 input[type='range']")))

        range_value = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@value='15']/following-sibling::output")))
        print(f"Current slider value: {range_value.text}")
        target_value = 95
        
        actions = ActionChains(driver)
        fixed_offset = 215
        actions.drag_and_drop_by_offset(slider, fixed_offset, 0).perform()

        try:
            WebDriverWait(driver, 10).until(lambda d: range_value.text.strip() == str(target_value))
        except Exception:
            pass
        print(f"Slider moved to: {range_value.text}")
        if range_value.text.strip() == str(target_value):
            print("Range is matched")
        else:
            print("Range is not matched!")
        assert range_value.text.strip() == str(target_value), f"Slider value is not {target_value}!"
        print(f"[PASS] Test passed for {browser_version} / {platform_name}. Session ID: {session_id}")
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

print("\n=== Starting Parallel Selenium101 Test Scenario 2 on LambdaTest ===")
for browser_version, platform_name in combinations:
    print(f"Scheduling test for {browser_version} / {platform_name}...")
    t = threading.Thread(target=run_test, args=(browser_version, platform_name))
    t.start()
    threads.append(t)

for t in threads:
    t.join()
print("\n=== All tests completed. ===\n")
