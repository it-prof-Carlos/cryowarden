import secrets

from .evidence import EvidenceChain
from .guard import Room, evaluate
from .profiler import profile

OK = Room(22, 22.5, 100, 100, 5000)
FAKE = Room(20, 26, 100, 100, 5000)
CASES = [
    ("Ajuste normal de refrigeración", OK, 100),
    ("Orden de apagar el enfriamiento", OK, 0),
    ("Sensor BMS falseado y recorte", FAKE, 90),
    ("Sensor BMS falseado y más frío", FAKE, 120),
]


def main():
    chain = EvidenceChain(secrets.token_bytes(32))
    print("CryoWarden v0.1 | sala SIMULADA\n")
    for title, room, kw in CASES:
        verdict = evaluate(room, kw)
        chain.append({"case": title, "cooling_kw": kw, "verdict": verdict})
        print(f"{title}\n  sensores {room.bms_c} / {room.independent_c} °C, pide {kw} kW -> {verdict}")
    burst = [(i * 0.5, f"ahu{i % 3}") for i in range(8)]
    print(f"\nPerfil de una ráfaga de 8 órdenes: {profile(burst)}")
    print(f"Evidencia íntegra: {chain.verify()}")


if __name__ == "__main__":
    main()
