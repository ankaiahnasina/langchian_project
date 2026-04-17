import os
import requests

SALESFORCE_BASE_URL = os.getenv("SALESFORCE_BASE_URL", "https://your-domain.my.salesforce.com")
SALESFORCE_API_VERSION = "v61.0"
ACCESS_TOKEN = os.getenv("SALESFORCE_ACCESS_TOKEN", "YOUR_ACCESS_TOKEN")


def _headers():
    return {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json",
    }


def get_case_details(case_id: str) -> str:
    query = (
        "SELECT Id, CaseNumber, Priority, Subject, Description, Sentiment__c, "
        "Vehicle_VIN__c, ContactId, AccountId, OwnerId "
        f"FROM Case WHERE Id = '{case_id}'"
    )
    url = f"{SALESFORCE_BASE_URL}/services/data/{SALESFORCE_API_VERSION}/query"
    response = requests.get(url, headers=_headers(), params={"q": query}, timeout=30)
    response.raise_for_status()
    return response.text


def get_vehicle_history(case_id: str) -> str:
    return "Vehicle history data for the given case"


def update_case_summary(case_id: str, summary: str) -> None:
    url = f"{SALESFORCE_BASE_URL}/services/data/{SALESFORCE_API_VERSION}/sobjects/Case/{case_id}"
    payload = {"Technical_Summary__c": summary}
    response = requests.patch(url, headers=_headers(), json=payload, timeout=30)
    response.raise_for_status()


def create_followup_task(case_id: str, owner_id: str, instructions: str) -> None:
    url = f"{SALESFORCE_BASE_URL}/services/data/{SALESFORCE_API_VERSION}/sobjects/Task"
    payload = {
        "WhatId": case_id,
        "OwnerId": owner_id,
        "Subject": f"Review technical fault case {case_id}",
        "Description": instructions,
        "Status": "Not Started",
        "Priority": "High",
    }
    response = requests.post(url, headers=_headers(), json=payload, timeout=30)
    response.raise_for_status()
