from dataclasses import dataclass

from .crosscheck import mismatch
from .twin import predict


@dataclass(frozen=True)
class Room:
    bms_c: float
    independent_c: float
    it_kw: float
    cooling_kw: float
    capacity_kj_c: float


def evaluate(room: Room, new_cooling_kw: float, max_c: float = 27.0,
             horizon_s: float = 600) -> str:
    """En orden:
    1. new_cooling_kw negativo o NaN -> "RECHAZAR"
    2. predicción (desde la MAYOR de las dos temperaturas) > max_c y la orden
       reduce refrigeración -> "RECHAZAR"
    3. sensores discrepantes -> "APROBAR" (decide una persona)
    4. resto -> "ACEPTAR"
    Aumentar la refrigeración nunca se rechaza por temperatura."""
    if not new_cooling_kw >= 0:
        return "RECHAZAR"
    start = max(room.bms_c, room.independent_c)
    future = predict(start, room.it_kw, new_cooling_kw, room.capacity_kj_c, horizon_s)
    if future > max_c and new_cooling_kw < room.cooling_kw:
        return "RECHAZAR"
    if mismatch(room.bms_c, room.independent_c):
        return "APROBAR"
    return "ACEPTAR"
