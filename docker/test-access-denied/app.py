#!/usr/bin/env python3

"""
Script to test access denied for Superset dashboards
- Authenticates with Superset credentials to retrieve dashboard list
- Curls all dashboard URLs without credentials and verifies access is denied
"""

import requests
from typing import Dict, List

from configuration import load_configuration


def authenticate(
    session: requests.Session, superset_url: str, username: str, password: str
) -> str:
    """
    Authenticate with Superset and get access token.

    Args:
        session: Requests session object
        superset_url: Base URL of Superset instance
        username: Database username
        password: Database password

    Returns:
        Access token string

    Raises:
        RuntimeError: If authentication fails
    """
    print("Authenticating with Superset...")

    try:
        login_response = session.post(
            f"{superset_url}/api/v1/security/login",
            headers={"Content-Type": "application/json"},
            json={
                "username": username,
                "password": password,
                "provider": "db",
                "refresh": True,
            },
            timeout=10,
        )

        login_response.raise_for_status()
        access_token = login_response.json().get("access_token")

        if not access_token:
            print("Error: Failed to authenticate. Check credentials.")
            raise RuntimeError("Failed to authenticate")

        print("Authentication successful")
        return access_token

    except requests.RequestException:
        print("Error: Failed to authenticate")
        raise RuntimeError("Failed to authenticate") from None


def get_all_dashboards(
    session: requests.Session, superset_url: str, access_token: str
) -> List[Dict]:
    """
    Retrieve all dashboards from Superset.

    Args:
        session: Requests session object
        superset_url: Base URL of Superset instance
        access_token: Access token from authentication

    Returns:
        List of dashboard dictionaries

    Raises:
        RuntimeError: If dashboard retrieval fails
    """
    print("Fetching dashboards...")

    try:
        dashboards_response = session.get(
            f"{superset_url}/api/v1/dashboard/",
            headers={
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            },
            timeout=10,
        )
        dashboards_response.raise_for_status()
        dashboards_data = dashboards_response.json()

        dashboard_count = dashboards_data.get("count", 0)
        print(f"Found {dashboard_count} dashboards")

        return dashboards_data.get("result", [])

    except requests.RequestException:
        print("Error: Failed to retrieve dashboards")
        raise RuntimeError("Failed to retrieve dashboards") from None


def test_dashboard_access(
    superset_url: str, dashboard_id: int, dashboard_slug: str
) -> bool:
    """
    Test that a dashboard URL returns 403 or similar access denied response without credentials.

    Args:
        superset_url: Base URL of Superset instance
        dashboard_id: ID of the dashboard
        dashboard_slug: Slug of the dashboard

    Returns:
        True if access is denied (expected), False if access is allowed (unexpected)
    """
    dashboard_url = f"{superset_url}/d/{dashboard_slug}/{dashboard_id}/"

    try:
        # Test without credentials
        response = requests.get(
            dashboard_url,
            timeout=10,
            allow_redirects=False,
        )
        http_code = str(response.status_code)

        # Expected: any non-2xx status code (access denied)
        if not http_code.startswith("2"):
            print(f"✓ Dashboard {dashboard_id} correctly returns {http_code}")
            return True
        else:
            print(
                f"✗ Dashboard {dashboard_id} returned {http_code} (expected non-2xx status code)"
            )
            return False

    except requests.Timeout:
        print(f"✗ Dashboard {dashboard_id} request timed out")
        return False
    except requests.RequestException:
        print(f"✗ Dashboard {dashboard_id} request failed")
        return False


def handler(event, context):
    """
    Main function to orchestrate access denied testing.
    """
    superset_url, username, password = load_configuration()

    with requests.Session() as session:
        access_token = authenticate(session, superset_url, username, password)
        dashboards = get_all_dashboards(session, superset_url, access_token)

    if not dashboards:
        print("No dashboards found")
        return

    print()
    print(f"Testing access denied on {len(dashboards)} dashboards...")
    print()

    failed = []

    # Test each dashboard
    for dashboard in dashboards:
        dashboard_id = dashboard.get("id")
        dashboard_slug = dashboard.get("slug", "dashboard")

        if not test_dashboard_access(superset_url, dashboard_id, dashboard_slug):
            failed.append(dashboard_id)

    print()
    print(
        f"Access denied test results: {len(dashboards) - len(failed)} passed, {len(failed)} failed"
    )

    if failed:
        print(f"Failed dashboard IDs: {failed}")
        print("Error: Some dashboards were accessible without credentials")
        raise RuntimeError(
            "Some dashboards were accessible without credentials or could not be checked"
        )
    else:
        print("Success: All dashboards correctly deny access without credentials")
