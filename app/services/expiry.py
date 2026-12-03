
from datetime import date


def calculate_expiry_status(expiry_date: date):
    today = date.today()

    days_remaining = (expiry_date - today).days

    if days_remaining < 0:
        status = "Expired"

    elif days_remaining == 0:
        status = "Expires Today"

    elif days_remaining <= 30:
        status = "Expiring Soon"

    else:
        status = "Valid"

    return {
        "days_remaining": days_remaining,
        "status": status
    }
