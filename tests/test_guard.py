import pytest
from cryowarden.crosscheck import mismatch
from cryowarden.guard import Room, evaluate
from cryowarden.profiler import profile
from cryowarden.twin import predict


def test_gemelo():
    assert predict(22, 100, 0, 1000, 60) == pytest.approx(28)
    assert predict(22, 100, 100, 1000, 600) == pytest.approx(22)
    with pytest.raises(ValueError):
        predict(22, 100, 100, 0, 60)


def test_sensores():
    assert not mismatch(22, 23)
    assert mismatch(22, 30)
    assert mismatch(float("nan"), 22)


OK = Room(22, 22.5, 100, 100, 5000)
FAKE = Room(20, 26, 100, 100, 5000)   # el BMS "ve" menos calor del real


@pytest.mark.parametrize("room,kw,verdict", [
    (OK, 100, "ACEPTAR"),
    (OK, 0, "RECHAZAR"),
    (OK, -5, "RECHAZAR"),
    (FAKE, 90, "RECHAZAR"),
    (FAKE, 120, "APROBAR"),
])
def test_guardian(room, kw, verdict):
    assert evaluate(room, kw) == verdict


def test_perfil():
    fast = [(i * 0.5, f"ahu{i % 3}") for i in range(8)]
    slow = [(i * 60, "ahu1") for i in range(8)]
    assert profile(fast) == "AUTOMATIZADO"
    assert profile(slow) == "SIN_SENALES"
    assert profile(fast[:3]) == "INDETERMINADO"
