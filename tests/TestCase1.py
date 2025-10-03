import os
import threading
import requests
from Test_Helpers import fetch_test_id
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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
        "name": f"Simple Form Demo - {browser_version} on {platform_name}",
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
    print(f"Session ID: {session_id}")
    test_id = None
    try:
        wait = WebDriverWait(driver, 15)
        print("Navigating to Selenium Playground...")
        driver.get("https://www.lambdatest.com/selenium-playground")
        print("Clicking 'Simple Form Demo' link...")
        wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Simple Form Demo"))).click()
        wait.until(EC.url_contains("simple-form-demo"))
        print(f"Current URL: {driver.current_url}")
        assert "simple-form-demo" in driver.current_url, "URL does not contain 'simple-form-demo'"

        message = "Welcome to LambdaTest"
        print(f"Entering message: {message}")
        selectors = [
            "#user-message",
            "input[id*='message']",
            "input[type='text']",
            "input[name='message']",
            "input.form-control"
        ]
        input_box = None
        for sel in selectors:
            try:
                el = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, sel)))
            except Exception:
                continue
            try:
                if el.is_displayed() and el.is_enabled():
                    input_box = el
                    print(f"Found input box using selector: {sel}")
                    break
            except Exception:
                input_box = el
                print(f"Found input box using selector: {sel} (fallback)")
                break

        if input_box is None:
            print("[ERROR] Could not find input box for entering message.")
            raise RuntimeError("Could not find input box for entering message.")

        try:
            input_box.click()
            input_box.clear()
            input_box.send_keys(message)
        except Exception:
            print("Input box interaction failed, using JS fallback.")
            driver.execute_script(
                "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'));",
                input_box,
                message,
            )

        print("Clicking 'Get Checked Value' button...")
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(.,'Get checked value') or contains(.,'Get Checked Value') or contains(.,'Get Message')]")
            )
        ).click()

        print("Validating displayed message...")
        displayed = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "span#message, p#message, div#message"))).text
        print(f"Displayed message: {displayed}")
        assert message in displayed, f"Expected message '{message}' not found in displayed text!"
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

print("\n=== Starting Parallel Selenium101 Tests on LambdaTest ===")
for browser_version, platform_name in combinations:
    print(f"Scheduling test for {browser_version} / {platform_name}...")
    t = threading.Thread(target=run_test, args=(browser_version, platform_name))
    t.start()
    threads.append(t)

for t in threads:
    t.join()
print("\n=== All tests completed. Check LambdaTest dashboard for session details, logs, and videos. ===\n")
