import os

import requests
from dotenv import load_dotenv

URL="https://api.tfl.gov.uk/Line/Mode/tube/Status"
load_dotenv()
API_KEY=os.environ["TFL_APP_KEY"]


def fetch_status():
    """
    Fetches the status of all tube lines from the TFL API.

    Returns:
        list: A list of dictionaries containing the status information for each tube line.
    """
    params = {
        "app_key": "API_KEY"
    }

    response = requests.get(URL, params=params, timeout=10)

    response.raise_for_status()
    return response.json()
        

if __name__ == "__main__":
    lines = fetch_status()
    print(len(lines))
    print(lines[0]["name"])