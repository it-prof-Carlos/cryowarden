# Arquitectura

```mermaid
flowchart LR
  O[Orden: persona, script o agente] --> G[guard]
  T[twin: modelo térmico] --> G
  S[Sensor BMS] --> C[crosscheck]
  I[Sensor independiente] --> C
  C --> G
  G -->|ACEPTAR| B[BMS simulado]
  G -->|APROBAR / RECHAZAR| H[Operador]
  O --> P[profiler]
  G --> V[(evidence)]
  P --> V
```

## Módulos
- `twin.py`: temperatura futura según carga y refrigeración.
- `crosscheck.py`: diferencia entre sensor del BMS y fuente independiente.
- `guard.py`: veredicto sobre cada orden.
- `profiler.py`: ritmo y alcance del origen. No prueba que sea una IA: un script común da la misma señal.
- `evidence.py`: registro firmado.

## Orden de construcción
1. evidence  2. twin  3. crosscheck  4. guard  5. profiler
6. Demo `cli.py` con escenarios simulados; después, panel web.

## Fuera de la versión 0.1
Modbus y BACnet reales. El modelo térmico es de una sola zona y simplificado: no sirve para dimensionar ni proteger una sala real.
