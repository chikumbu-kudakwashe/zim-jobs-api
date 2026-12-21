from datetime import datetime, timezone


def utcnow() -> datetime:
    """Naive UTC now, matching the DateTime (no tz) columns."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def to_naive_utc(value: datetime | None) -> datetime | None:
    if value is not None and value.tzinfo is not None:
        return value.astimezone(timezone.utc).replace(tzinfo=None)
    return value
