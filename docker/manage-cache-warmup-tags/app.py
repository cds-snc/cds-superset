#!/usr/bin/env python3

"""
Script to manage cache-warmup tags on Superset dashboards
- Published dashboards get the cache-warmup tag added
"""

import requests
from typing import Dict, List, Optional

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


def get_csrf_token(
    session: requests.Session, superset_url: str, access_token: str
) -> str:
    """
    Retrieve CSRF token from Superset.

    Args:
        session: Requests session object
        superset_url: Base URL of Superset instance
        access_token: Access token from authentication

    Returns:
        CSRF token string

    Raises:
        RuntimeError: If CSRF token retrieval fails
    """
    print("Fetching CSRF token...")

    try:
        csrf_response = session.get(
            f"{superset_url}/api/v1/security/csrf_token/",
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=10,
        )
        csrf_response.raise_for_status()
        csrf_token = csrf_response.json().get("result")

        if not csrf_token:
            print("Error: Failed to retrieve CSRF token")
            raise RuntimeError("Failed to retrieve CSRF token")

        print("CSRF token retrieved")
        return csrf_token

    except requests.RequestException:
        print("Error: Failed to retrieve CSRF token")
        raise RuntimeError("Failed to retrieve CSRF token") from None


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


def get_dashboard_details(
    session: requests.Session, superset_url: str, access_token: str, dashboard_id: int
) -> Optional[Dict]:
    """
    Get detailed information for a specific dashboard.

    Args:
        session: Requests session object
        superset_url: Base URL of Superset instance
        access_token: Access token from authentication
        dashboard_id: ID of the dashboard

    Returns:
        Dashboard detail dictionary or None if retrieval fails
    """
    try:
        dashboard_detail_response = session.get(
            f"{superset_url}/api/v1/dashboard/{dashboard_id}",
            headers={
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            },
            timeout=10,
        )
        dashboard_detail_response.raise_for_status()
        return dashboard_detail_response.json().get("result", {})

    except requests.RequestException:
        print(f"⚠ Warning: Failed to retrieve dashboard details for ID {dashboard_id}")
        return None


def has_cache_warmup_tag(tags: List[Dict], tag_name: str) -> bool:
    """
    Check if cache-warmup tag exists in the list of tags.

    Args:
        tags: List of tag dictionaries
        tag_name: Name of the tag to check for

    Returns:
        True if tag exists, False otherwise
    """
    return any(tag.get("name") == tag_name for tag in tags)


def add_tag(
    session: requests.Session,
    superset_url: str,
    access_token: str,
    csrf_token: str,
    dashboard_id: int,
    tag_name: str,
    dashboard_object_type: str,
) -> bool:
    """
    Add cache-warmup tag to a dashboard.

    Args:
        session: Requests session object
        superset_url: Base URL of Superset instance
        access_token: Access token from authentication
        csrf_token: CSRF token
        dashboard_id: ID of the dashboard
        tag_name: Name of the tag to add
        dashboard_object_type: Type of dashboard object

    Returns:
        True if successful, False otherwise
    """
    print("Action: Adding cache-warmup tag...")

    try:
        add_response = session.post(
            f"{superset_url}/api/v1/tag/{dashboard_object_type}/{dashboard_id}",
            headers={
                "Authorization": f"Bearer {access_token}",
                "X-CSRFToken": csrf_token,
                "Content-Type": "application/json",
                "Referer": superset_url,
            },
            json={"properties": {"tags": [tag_name]}},
            timeout=10,
        )

        add_response.raise_for_status()

        if add_response.status_code == 201:
            print("✓ Tag added successfully")
            return True
        else:
            print("⚠ Warning: Failed to add tag")
            return False

    except requests.RequestException:
        print("⚠ Warning: Failed to add tag")
        return False


def process_dashboard(
    session: requests.Session,
    superset_url: str,
    access_token: str,
    csrf_token: str,
    dashboard: Dict,
    tag_name: str,
    dashboard_object_type: str,
) -> bool:
    """
    Add the cache-warmup tag to a published dashboard if needed.

    Args:
        session: Requests session object
        superset_url: Base URL of Superset instance
        access_token: Access token from authentication
        csrf_token: CSRF token
        dashboard: Dashboard dictionary
        tag_name: Name of the tag to manage
        dashboard_object_type: Type of dashboard object
    """
    dashboard_id = dashboard.get("id")
    is_published = dashboard.get("published", False)

    # Get dashboard details to check current tags
    dashboard_detail = get_dashboard_details(
        session, superset_url, access_token, dashboard_id
    )

    if dashboard_detail is None:
        return False

    current_tags = dashboard_detail.get("tags", [])
    has_tag = has_cache_warmup_tag(current_tags, tag_name)

    print()
    print(f"Dashboard ID: {dashboard_id}")
    print(f"Published: {is_published}")
    print(f"Has cache-warmup tag: {has_tag}")

    if is_published:
        if not has_tag:
            return add_tag(
                session,
                superset_url,
                access_token,
                csrf_token,
                dashboard_id,
                tag_name,
                dashboard_object_type,
            )
        else:
            print("Action: None (tag already present)")

    return True


def handler(event, context):
    """
    Main function to orchestrate cache-warmup tag management.
    """
    superset_url, username, password = load_configuration()

    tag_name = "cache-warmup"
    dashboard_object_type = "3"

    with requests.Session() as session:
        access_token = authenticate(session, superset_url, username, password)
        csrf_token = get_csrf_token(session, superset_url, access_token)
        dashboards = get_all_dashboards(session, superset_url, access_token)

        print("Processing dashboards...")
        failed = []
        for dashboard in dashboards:
            if not process_dashboard(
                session,
                superset_url,
                access_token,
                csrf_token,
                dashboard,
                tag_name,
                dashboard_object_type,
            ):
                failed.append(dashboard["id"])

    if failed:
        raise RuntimeError(f"Failed to manage tags for dashboard IDs: {failed}")

    print()
    print("Dashboard cache-warmup tag management completed")
