# WAM · Wetware Adversarial Matrix

**Matriz de tácticas y técnicas adversarias contra sistemas de computación biológica**: cultivos neuronales, organoides cerebrales y plataformas de *Wetware-as-a-Service*.

Versión **0.1** · 12 tácticas · 52 técnicas · 6 capas · compatible con [MITRE ATT&CK® Navigator](https://mitre-attack.github.io/attack-navigator/)

![WAM en ATT&CK Navigator, capa de reversibilidad](docs/img/navigator-reversibilidad.png)

## Abrir la matriz en Navigator

Abre este enlace (no hace falta instalar nada):

**[Abrir WAM en ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#bundleURL=https://raw.githubusercontent.com/TU_USUARIO/wam/main/stix/wam.json&version=1&domain=wam)**

Para cargar una de las capas ya preparadas: descarga el `.json` de [`layers/`](layers/), abre Navigator y pulsa **Open Existing Layer → Upload from local**. La capa trae dentro la dirección del bundle, así que Navigator carga la matriz sola.

| Capa | Qué muestra |
|---|---|
| [`wam-reversibilidad.json`](layers/wam-reversibilidad.json) | Mapa de calor: irreversible, parcial, reversible |
| [`wam-madurez.json`](layers/wam-madurez.json) | Demostrado en entornos análogos, plausible, especulativo |
| [`wam-tiempo-impacto.json`](layers/wam-tiempo-impacto.json) | Horas, días o semanas hasta el daño |
| [`wam-capas.json`](layers/wam-capas.json) | Color por capa (soporte vital, E/S, decodificación…) |

En el filtro **platforms** de Navigator, las "plataformas" son las capas L0–L5: sirve para ver solo, por ejemplo, las técnicas de soporte vital.

## Diseño

Las **columnas son tácticas** y la **capa es un atributo** de cada técnica, como en ATT&CK. Diez tácticas se heredan o adaptan de ATT&CK Enterprise y ATT&CK for ICS; dos son nuevas:

- **Condicionamiento (W-TA05)**: moldear el comportamiento aprendido del sustrato. Es persistencia sin artefacto digital: sobrevive aunque se reinstale todo el software.
- **Manipulación del proceso biológico (W-TA09)**: alterar las condiciones de viabilidad o la actividad del cultivo.

Cada técnica lleva cinco atributos:

| Atributo | Valores |
|---|---|
| Capa | L0 Humano/físico · L1 Soporte vital · L2 Interfaz E/S · L3 Decodificación · L4 Nube/API · L5 Sustrato y cadena biológica |
| Madurez | Demostrado (análogo) · Plausible · Especulativo |
| Reversibilidad | Reversible · Parcial · Irreversible · No aplica |
| Tiempo hasta el impacto | Minutos · Horas · Días · Semanas · No aplica |
| Análogo | Técnica equivalente en ATT&CK Enterprise, ATT&CK for ICS o MITRE ATLAS |

**Sobre la madurez.** A la fecha de esta versión no hay incidentes documentados contra sistemas wetware. "Demostrado (análogo)" significa que la técnica está probada en IT, OT o laboratorio, no en un sistema vivo.

**Alcance.** La matriz es conceptual: describe qué hace el adversario, cómo se detecta y cómo se mitiga. No incluye parámetros operativos ni procedimientos para dañar material biológico, y no se aceptarán contribuciones que los incluyan.

## Contenido del repositorio

```
data/       Fuente de verdad: tecnicas.csv, tacticas.csv, capas.csv
stix/       wam.json — bundle STIX 2.1 (generado)
layers/     Capas de ATT&CK Navigator (generadas)
docs/       matriz.md y una ficha por técnica en docs/tecnicas/ (generados)
scripts/    build.py — regenera todo a partir de data/
```

Para regenerar tras editar los CSV (Python 3.8+, sin dependencias):

```bash
python3 scripts/build.py --repo TU_USUARIO/wam
```

Los identificadores STIX son deterministas: regenerar no los cambia.

El bundle usa los tipos de objeto de ATT&CK (`x-mitre-matrix`, `x-mitre-tactic`, `attack-pattern`, `course-of-action`), así que también se puede importar en herramientas que entienden ATT&CK en STIX, como OpenCTI. Los atributos propios van en `x_wam_madurez`, `x_wam_reversibilidad`, `x_wam_tiempo_impacto` y `x_wam_analogo`.

## Contribuir

Consulta [CONTRIBUTING.md](CONTRIBUTING.md). Toda técnica nueva necesita al menos una fuente que sostenga su madurez.

## Licencia y avisos

Contenido de la matriz: ChacalSecurity 4.0. Script: MIT.

WAM es un proyecto independiente y no está afiliado ni respaldado por The MITRE Corporation. MITRE ATT&CK® y ATT&CK® son marcas registradas de The MITRE Corporation.
