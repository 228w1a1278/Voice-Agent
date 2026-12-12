from datetime import datetime, timedelta

from src.services.calendar_service import (
    get_today_events,
    create_event,
    search_event,
    update_event,
    delete_event,
)

print("READ")
events = get_today_events()

for e in events:
    print(e["summary"])

print("\nCREATE")

start = datetime.now() + timedelta(minutes=5)
end = start + timedelta(hours=1)

event = create_event(
    "Voice Assistant Demo",
    start.isoformat(),
    end.isoformat(),
)

print(event["summary"])

print("\nSEARCH")

events = search_event("Voice Assistant Demo")

for e in events:
    print(e["summary"])

print("\nUPDATE")

updated = update_event(
    events[0]["id"],
    "Updated Voice Assistant Demo",
)

print(updated["summary"])

print("\nDELETE")

delete_event(updated["id"])

print("Deleted Successfully")