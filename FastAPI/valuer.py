def value_estimator(surface: float, n_rooms: int) -> float:
    estimated_price = (surface * 3000) + (n_rooms * 15000)
    return estimated_price