import secrets
import threading

from .connectors import start_fictitious
from .evidence import EvidenceChain
from .identity import Verifier
from .webpanel import make_server
from .guard import Room, evaluate
from .profiler import profile
from .twin import predict


class App:
    title = "CryoWarden"
    scope = "Centro de Datos · nivel global · sensores, biometría, efectos térmicos y conector BMS Polar-Sim (ficticio) simulados"
    color = "#78beff"
    # (nombre, enfriamiento pedido en kW, desvío del sensor independiente en °C)
    cases = [("Ajuste normal", 100, 0.5), ("Apagar enfriamiento", 0, 0.5), ("Sensor falseado y recorte", 90, 6),
             ("Sensor falseado y más frío", 120, 6)]

    def __init__(self):
        self.chain = EvidenceChain(secrets.token_bytes(32))
        self.verifier = Verifier()
        self.verifier.enroll("Operadora Demo")
        self.system, self.connector, self.received = start_fictitious("BMS Polar-Sim (ficticio)")
        self.info, self.curve, self.lock = "Elegí un caso.", None, threading.Lock()
        self.events = []

    def run(self, i, who):
        with self.lock:
            title, kw, drift = self.cases[i]
            room = Room(20 if drift > 2 else 22, 20 + drift if drift > 2 else 22 + drift, 100, 100, 5000)
            verdict = evaluate(room, kw)
            identity, ran = "no requerida", verdict == "ACEPTAR"
            if verdict == "APROBAR":
                approver, identity = self._identity(who, f"{i}:{kw}")
                ran = approver is not None
            reply = self.connector.send({"cooling_kw": kw})["system"] if ran else "no llamado"
            start = max(room.bms_c, room.independent_c)
            self.curve = [round(predict(start, room.it_kw, kw, room.capacity_kj_c, s), 2) for s in range(0, 601, 60)]
            self.events.append((len(self.events) * 0.5, f"ahu{i}"))
            self.info = (f"Sensor BMS {room.bms_c} °C · independiente {room.independent_c} °C · "
                         f"a 10 min con {kw} kW: {self.curve[-1]} °C (proyección) · "
                         f"perfil de órdenes (tiempos simulados): {profile(self.events)}")
            self.chain.append({"case": title, "verdict": verdict, "identity": identity,
                               "executed": ran, "connector": reply})

    def _identity(self, who: str, order: str):
        """Devuelve (nombre verificado o None, texto para el registro)."""
        if who == "ninguna":
            return None, "sin aprobador"
        nonce = self.verifier.challenge(order)
        code, sample = self.verifier.device("Operadora Demo", order, nonce, who == "impostor")
        if self.verifier.verify("Operadora Demo", order, nonce, code, sample):
            return "Operadora Demo", "verificada"
        return None, "rechazada"

    def state(self):
        return {"cases": [c[0] for c in self.cases], "log": [r["data"] for r in self.chain.records],
                "intact": self.chain.verify(), "info": self.info, "curve": self.curve}


def main():
    server = make_server(App())
    print("Panel en http://127.0.0.1:8000  (Ctrl+C para salir)")
    server.serve_forever()


if __name__ == "__main__":
    main()
