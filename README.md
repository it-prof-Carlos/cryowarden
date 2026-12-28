# CryoWarden 
Guardián para  Sistemas de Refrigeración en Centros de Datos: Simula el efecto térmico de cada orden al BMS antes de aceptarla y detecta sensores que no coinciden con una medición independiente.

Prototipo educativo sobre datos y sistemas **simulados**. No está certificado ni validado en entornos productivos reales.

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
<img width="177" height="255" alt="image" src="https://github.com/user-attachments/assets/72ba16f4-4cc5-4b51-ac33-583974fafa20" />



## Panel web
```bash
python -m cryowarden.app    # abrir http://127.0.0.1:8000
```
<img width="560" height="423" alt="image" src="https://github.com/user-attachments/assets/eb155882-3ca8-431e-a698-41b0fe0a0a76" />


Estado: v0.2. El conector usa HTTP real contra un sistema **ficticio** local. La identidad (código ligado a la orden y biometría sintética) es **simulada**: el dispositivo y la persona se emulan en el mismo programa. No conectar a sistemas reales ni exponer el panel a una red.

Autor: Carlos Gallardo. Ciberseguridad en  IA. Inteligencia Estratégica & Corporativa 


