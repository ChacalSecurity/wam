# Cómo contribuir a WAM

Se aceptan propuestas de técnicas nuevas, correcciones y fuentes de evidencia.

## Proponer una técnica

1. Abre un *issue* con la plantilla **Nueva técnica**, o
2. Envía un *pull request* que añada una fila a `data/tecnicas.csv` y ejecuta `python3 scripts/build.py --repo TU_USUARIO/wam` para regenerar los artefactos.

Cada técnica debe incluir:

- **ID**: `W-T` + número de táctica (2 dígitos) + número correlativo (2 dígitos). Ejemplo: `W-T0606`.
- **Táctica y capa**: exactamente como aparecen en `data/tacticas.csv` y `data/capas.csv`.
- **Madurez**: `Demostrado (análogo)`, `Plausible` o `Especulativo`.
- **Reversibilidad** y **tiempo hasta el impacto**: valores de la tabla del README.
- **Análogo**: técnica de ATT&CK Enterprise, ATT&CK for ICS o ATLAS por nombre, o `—` si no hay.
- **Descripción, detección y mitigación**: una o dos frases cada una.
- **Evidencia**: al menos una fuente que sostenga la madurez propuesta.

## Lo que no se acepta

- Parámetros operativos, umbrales, dosis o procedimientos concretos para dañar o manipular material biológico.
- Información sobre sistemas o instalaciones concretas identificables.
- Vulnerabilidades no divulgadas: comunícalas primero al fabricante.

El nivel de detalle de referencia es el de MITRE ATT&CK: qué hace el adversario y cómo se detecta.
