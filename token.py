import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

APP_KEY = os.getenv("APP_KEY")
APP_SECRET = os.getenv("APP_SECRET")


def get_access_token():
    url = "https://openapi.koreainvestment.com:9443/oauth2/tokenP"
    payload = {
        "grant_type": "client_credentials",
        "appkey": APP_KEY,
        "appsecret": APP_SECRET
    }
    res = requests.post(url, headers={"Content-Type": "application/json"}, data=json.dumps(payload))
    token = res.json().get("access_token", "")
    print(f"access token: {token[:20]}...")
    return token


def get_approval_key():
    url = "https://openapi.koreainvestment.com:9443/oauth2/Approval"
    payload = {
        "grant_type": "client_credentials",
        "appkey": APP_KEY,
        "secretkey": APP_SECRET
    }
    res = requests.post(url, headers={"Content-Type": "application/json"}, data=json.dumps(payload))
    approval_key = res.json().get("approval_key", "")
    print(f"approval key: {approval_key[:20]}...")
    return approval_key


if __name__ == "__main__":
    get_access_token()
    get_approval_key()
