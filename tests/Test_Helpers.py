import requests
import os

LT_USERNAME = os.environ.get("LT_USERNAME")
LT_ACCESS_KEY = os.environ.get("LT_ACCESS_KEY")

def fetch_test_id(session_id):
    try:
        api_url = f"https://api.lambdatest.com/automation/api/v1/sessions/{session_id}"
        response = requests.get(api_url, auth=(LT_USERNAME, LT_ACCESS_KEY))
        if response.status_code == 200:
            data = response.json().get("data", {})
            return data.get("test_id")
        else:
            print(f"[WARN] Could not fetch test_id for session {session_id}. Status: {response.status_code}")
            return None
    except Exception as api_err:
        print(f"[ERROR] Failed to fetch test_id: {api_err}")
        return None
