import json
from datetime import date, datetime, timedelta
from pathlib import Path

from confluent_kafka import Consumer, KafkaError

NOTIFICATIONS_DIR = Path(__file__).resolve().parent / "notifications"

consumer_config = {
    "bootstrap.servers": "kafka:9092",
    "group.id": "notification-consumer",
    "auto.offset.reset": "earliest",
    "enable.auto.commit": True,
    "auto.commit.interval.ms": 5000,
}

conferences = {}
watchlists = []


def parse_deadline(deadline_str: str) -> date | None:
    deadline_str = deadline_str.strip()
    if not deadline_str:
        return None

    formats = (
        "%b %d, %Y",
        "%B %d, %Y",
        "%d %b %Y",
        "%d %B %Y",
        "%Y-%m-%d",
        "%d.%m.%Y",
        "%m/%d/%Y",
    )
    for fmt in formats:
        try:
            return datetime.strptime(deadline_str, fmt).date()
        except ValueError:
            continue
    return None


def is_deadline_due(deadline: date, today: date | None = None) -> bool:
    today = today or date.today()
    return deadline <= today + timedelta(days=1)


def write_notification(user_id: int, conference_id: int) -> Path:
    NOTIFICATIONS_DIR.mkdir(parents=True, exist_ok=True)
    filepath = NOTIFICATIONS_DIR / f"user_{user_id}_conference_{conference_id}.txt"
    filepath.write_text(
        f"user_id: {user_id}\n"
        f"conference_id: {conference_id}\n"
        f"The deadline is due\n",
        encoding="utf-8",
    )
    print(f"Notification written: {filepath}")
    return filepath


def check_watchlist_entry(entry: dict) -> None:
    conference_id = entry["conference_id"]
    user_id = entry["user_id"]

    deadline_str = conferences.get(conference_id)
    if deadline_str is None:
        return

    deadline_date = parse_deadline(deadline_str)
    if deadline_date is None:
        print(f"Could not parse deadline for conference {conference_id}: {deadline_str!r}")
        return

    if is_deadline_due(deadline_date):
        write_notification(user_id, conference_id)


def check_watchlists_for_conference(conference_id: int) -> None:
    for entry in watchlists:
        if entry["conference_id"] == conference_id:
            check_watchlist_entry(entry)


def handle_conference_created(payload: dict) -> None:
    conference_id = payload["conference_id"]
    conferences[conference_id] = payload["deadline"]
    check_watchlists_for_conference(conference_id)


def handle_watchlist_created(payload: dict) -> None:
    watchlists.append(payload)
    check_watchlist_entry(payload)


def process_message(msg) -> None:
    if msg.key() is None:
        return

    event_type = msg.key().decode()
    payload = json.loads(msg.value().decode("utf-8"))

    if event_type == "conference.created":
        handle_conference_created(payload)
    elif event_type == "watchlist.created":
        handle_watchlist_created(payload)


def run_consumer() -> None:
    consumer = Consumer(consumer_config)
    consumer.subscribe(["watchlists", "conferences"])
    try:
        while True:
            msg = consumer.poll(timeout=0.5)
            if msg is None:
                continue
            if msg.error():
                if msg.error().code() == KafkaError._PARTITION_EOF:
                    print(msg.error())
                continue
            process_message(msg)
    finally:
        consumer.close()


if __name__ == "__main__":
    run_consumer()
