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
        "app_key": API_KEY
    }

    response = requests.get(URL, params=params, timeout=10)

    response.raise_for_status()
    return response.json()

def extract_statuses(lines):
    statuses = []
    for line in lines:
        for status in line.get("lineStatuses", []):
            statuses.append({
                "line_id": line["id"],
                "line_name": line["name"],
                "severity": status["statusSeverity"],
                "description": status["statusSeverityDescription"],
                "category": status.get("disruption", {}).get("category"),
                "reason": status.get("reason")
            })
    return statuses

if __name__ == "__main__":
    for row in extract_statuses(fetch_status()):
        print(row)