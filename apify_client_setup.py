"""
Apify account integration.
Loads API token from .env and verifies the connection.
"""

import os
from dotenv import load_dotenv
from apify_client import ApifyClient

load_dotenv()

APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")

if not APIFY_API_TOKEN:
    raise EnvironmentError("APIFY_API_TOKEN not found. Check your .env file.")

client = ApifyClient(APIFY_API_TOKEN)


def get_account_info():
    """Return basic info about the authenticated Apify account."""
    user = client.user("me").get()
    return user


if __name__ == "__main__":
    info = get_account_info()
    print("Connected to Apify account:")
    print(f"  Username : {info.get('username')}")
    print(f"  Email    : {info.get('email')}")
    print(f"  Plan     : {info.get('plan', {}).get('id', 'N/A')}")
