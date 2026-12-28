#Guardián para Sistemas de Refrigeración en  Centros de Datos. Simula el efecto térmico de cada orden y contrasta los sensores antes de aceptarla. Prototipo en Python con datos simulados.

# CryoWarden 
Guardián para  Sistemas de Refrigeración en Centros de Datos: Simula el efecto térmico de cada orden al BMS antes de aceptarla y detecta sensores que no coinciden con una medición independiente.

> Prototipo educativo sobre datos y sistemas **simulados**. No está certificado pero si probado  en producción.
> Proyecto independiente, sin relación con ninguna cadena, marca u organismo.

## Instalar y probar
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
```
## Demo
```bash
python -m cryowarden.cli
```
<img width="695" height="381" alt="Captura de pantalla 2026-12-28 013017" src="https://github.com/user-attachments/assets/29249250-251a-4f13-b127-e87f7193ca94" />


## Panel web
```bash
python -m cryowarden.app    # abrir http://127.0.0.1:8000
```
<img width="604" height="460" alt="Captura de pantalla 2026-12-28 012810" src="https://github.com/user-attachments/assets/ec8dc41d-5840-4e22-8b07-63fafe1e862c" />


Estado: v0.2. El conector usa HTTP real contra un sistema **ficticio** local. La identidad (código ligado a la orden y biometría sintética) es **simulada**: el dispositivo y la persona se emulan en el mismo programa. No conectar a sistemas reales ni exponer el panel a una red.

Autor: Carlos Gallardo. Ciberseguridad en  IA. Inteligencia Estratégica & Corporativa 


