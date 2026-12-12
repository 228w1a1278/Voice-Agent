from datetime import datetime, timedelta

from livekit.agents import function_tool, RunContext

from src.services.calendar_service import (
    get_today_events,
    create_event,
    search_event,
    update_event,
    delete_event,
)


@function_tool()
async def get_calendar_events(
    context: RunContext,
) -> str:
    """
    Get today's calendar events.
    """

    events = get_today_events()

    if not events:
        return "You don't have any events today."

    response = "Today's events are:\n"

    for event in events:
        title = event.get("summary", "Untitled Event")

        start = event["start"].get(
            "dateTime",
            event["start"].get("date"),
        )

        response += f"- {title} at {start}\n"

    return response


@function_tool()
async def create_calendar_event(
    context: RunContext,
    title: str,
) -> str:
    """
    Create a one-hour calendar event starting now.

    Args:
        title: Event title.
    """

    start = datetime.now() + timedelta(minutes=1)
    end = start + timedelta(hours=1)

    create_event(
        title,
        start.isoformat(),
        end.isoformat(),
    )

    return f"I created the event '{title}'."


@function_tool()
async def update_calendar_title(
    context: RunContext,
    old_title: str,
    new_title: str,
) -> str:
    """
    Rename a calendar event.

    Args:
        old_title: Existing event title.
        new_title: New event title.
    """

    events = search_event(old_title)

    if not events:
        return "I couldn't find that event."

    update_event(
        events[0]["id"],
        new_title,
    )

    return "Your calendar event has been updated."


@function_tool()
async def delete_calendar_title(
    context: RunContext,
    title: str,
) -> str:
    """
    Delete a calendar event.

    Args:
        title: Event title.
    """

    events = search_event(title)

    if not events:
        return "I couldn't find that event."

    delete_event(events[0]["id"])

    return "Your calendar event has been deleted."