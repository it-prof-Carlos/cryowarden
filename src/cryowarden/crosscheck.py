def mismatch(bms_c: float, independent_c: float, tolerance_c: float = 2.0) -> bool:
    """True si la diferencia absoluta supera la tolerancia o algún valor es NaN."""
    diff = abs(bms_c - independent_c)
    return diff != diff or diff > tolerance_c
