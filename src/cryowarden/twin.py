def predict(temp_c: float, it_kw: float, cooling_kw: float,
            capacity_kj_c: float, seconds: float) -> float:
    """temp_c + seconds * (it_kw - cooling_kw) / capacity_kj_c.
    ValueError si capacity_kj_c <= 0 o algún kw o seconds es negativo."""
    if capacity_kj_c <= 0 or min(it_kw, cooling_kw, seconds) < 0:
        raise ValueError("Parámetros fuera de rango")
    return temp_c + seconds * (it_kw - cooling_kw) / capacity_kj_c
