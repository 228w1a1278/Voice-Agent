from datetime import datetime, timedelta

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar"]


def get_calendar_service():
    creds = Credentials.from_authorized_user_file(
        "credentials/token.json",
        SCOPES,
    )

    if creds.expired and creds.refresh_token:
        creds.refresh(Request())

    service = build(
        "calendar",
        "v3",
        credentials=creds,
    )

    return service


# ---------------- READ ---------------- #

def get_today_events():

    service = get_calendar_service()

    now = datetime.utcnow().isoformat() + "Z"

    end = (
        datetime.utcnow() + timedelta(days=1)
    ).isoformat() + "Z"

    events = (
        service.events()
        .list(
            calendarId="primary",
            timeMin=now,
            timeMax=end,
            singleEvents=True,
            orderBy="startTime",
        )
        .execute()
    )

    return events.get("items", [])


# ---------------- CREATE ---------------- #

def create_event(title, start_time, end_time):

    service = get_calendar_service()

    event = {
        "summary": title,
        "start": {
            "dateTime": start_time,
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": end_time,
            "timeZone": "Asia/Kolkata",
        },
    }

    created = (
        service.events()
        .insert(
            calendarId="primary",
            body=event,
        )
        .execute()
    )

    return created


# ---------------- SEARCH ---------------- #

def search_event(title):

    service = get_calendar_service()

    events = (
        service.events()
        .list(
            calendarId="primary",
            q=title,
            singleEvents=True,
        )
        .execute()
    )

    return events.get("items", [])


# ---------------- UPDATE ---------------- #

def update_event(event_id, new_title):

    service = get_calendar_service()

    event = (
        service.events()
        .get(
            calendarId="primary",
            eventId=event_id,
        )
        .execute()
    )

    event["summary"] = new_title

    updated = (
        service.events()
        .update(
            calendarId="primary",
            eventId=event_id,
            body=event,
        )
        .execute()
    )

    return updated


# ---------------- DELETE ---------------- #

def delete_event(event_id):

    service = get_calendar_service()

    (
        service.events()
        .delete(
            calendarId="primary",
            eventId=event_id,
        )
        .execute()
    )

    return True