from statistics import median


def profile(events: list[tuple[float, str]]) -> str:
    """events = [(segundos, objetivo)]. Menos de 5 -> "INDETERMINADO".
    Si la mediana de intervalos < 2 s y hay 3 o más objetivos -> "AUTOMATIZADO".
    Resto -> "SIN_SENALES". Ordenar por tiempo antes de calcular."""
    if len(events) < 5:
        return "INDETERMINADO"
    ordered = sorted(events)
    gaps = [b[0] - a[0] for a, b in zip(ordered, ordered[1:])]
    if median(gaps) < 2 and len({t for _, t in ordered}) >= 3:
        return "AUTOMATIZADO"
    return "SIN_SENALES"
