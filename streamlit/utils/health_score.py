def calculate_health_score(
    revenue: float,
    bookings: int,
    rating: float,
    avg_guests: float,
):
    """
    Returns:
        score (0-100)
        status
    """

    revenue_score = min(revenue / 50000, 1) * 30
    booking_score = min(bookings / 100, 1) * 20
    rating_score = (rating / 5) * 40
    guest_score = min(avg_guests / 4, 1) * 10

    score = round(
        revenue_score +
        booking_score +
        rating_score +
        guest_score
    )

    if score >= 90:
        status = "🟢 Excellent"
    elif score >= 75:
        status = "🔵 Good"
    elif score >= 60:
        status = "🟡 Fair"
    else:
        status = "🔴 Needs Attention"

    return score, status