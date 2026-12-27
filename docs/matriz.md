# Matriz WAM v0.1

Vista en Markdown de la matriz. La versión interactiva se abre en ATT&CK Navigator (ver el README).

## Reconocimiento

**W-TA01** · Conocer la plataforma, el protocolo y el sustrato. _Origen: ATT&CK Enterprise._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0101](tecnicas/W-T0101.md) | Análisis de métodos publicados | L0 Humano/físico | Demostrado (análogo) | No aplica |
| [W-T0102](tecnicas/W-T0102.md) | Enumeración de API y SDK públicos | L4 Nube/API | Demostrado (análogo) | No aplica |
| [W-T0103](tecnicas/W-T0103.md) | Descubrimiento de equipos de laboratorio expuestos | L1 Soporte vital | Demostrado (análogo) | No aplica |
| [W-T0104](tecnicas/W-T0104.md) | Perfilado del personal del laboratorio | L0 Humano/físico | Demostrado (análogo) | No aplica |

## Acceso inicial

**W-TA02** · Entrar por IT, OT, proveedor o material biológico. _Origen: ATT&CK Enterprise / ICS._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0201](tecnicas/W-T0201.md) | Cuentas válidas de investigador | L4 Nube/API | Demostrado (análogo) | No aplica |
| [W-T0202](tecnicas/W-T0202.md) | Phishing dirigido a personal científico | L0 Humano/físico | Demostrado (análogo) | No aplica |
| [W-T0203](tecnicas/W-T0203.md) | Compromiso del software de adquisición del fabricante | L5 Sustrato y cadena biológica | Plausible | No aplica |
| [W-T0204](tecnicas/W-T0204.md) | Interfaz de gestión del soporte vital expuesta | L1 Soporte vital | Plausible | No aplica |
| [W-T0205](tecnicas/W-T0205.md) | Abuso del acceso remoto del proveedor | L1 Soporte vital | Plausible | No aplica |
| [W-T0206](tecnicas/W-T0206.md) | Material biológico de origen no verificado | L5 Sustrato y cadena biológica | Plausible | Irreversible |

## Ejecución

**W-TA03** · Hacer que el sistema ejecute estímulos o código. _Origen: ATT&CK Enterprise / ICS._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0301](tecnicas/W-T0301.md) | Estimulación a través de la API legítima | L4 Nube/API | Plausible | No aplica |
| [W-T0302](tecnicas/W-T0302.md) | Código malicioso en notebook o pipeline del experimento | L4 Nube/API | Demostrado (análogo) | No aplica |
| [W-T0303](tecnicas/W-T0303.md) | Comandos no autorizados al controlador de soporte vital | L1 Soporte vital | Plausible | No aplica |

## Persistencia

**W-TA04** · Mantener la influencia en el tiempo. _Origen: ATT&CK Enterprise / ICS._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0401](tecnicas/W-T0401.md) | Estimulación programada recurrente | L4 Nube/API | Plausible | No aplica |
| [W-T0402](tecnicas/W-T0402.md) | Modificación persistente del decodificador | L3 Decodificación | Plausible | Reversible |
| [W-T0403](tecnicas/W-T0403.md) | Modificación del firmware del controlador de E/S | L2 Interfaz E/S | Plausible | No aplica |
| [W-T0404](tecnicas/W-T0404.md) | Cuenta o token de servicio residual | L4 Nube/API | Demostrado (análogo) | No aplica |

## Condicionamiento

**W-TA05** · Moldear el comportamiento aprendido del sustrato; persistencia sin artefacto digital. _Origen: Nueva (wetware)._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0501](tecnicas/W-T0501.md) | Sesgo plástico inducido | L5 Sustrato y cadena biológica | Especulativo | Parcial |
| [W-T0502](tecnicas/W-T0502.md) | Erosión del aprendizaje previo | L5 Sustrato y cadena biológica | Plausible | Parcial |
| [W-T0503](tecnicas/W-T0503.md) | Envenenamiento del bucle de retroalimentación | L3 Decodificación | Plausible | Parcial |
| [W-T0504](tecnicas/W-T0504.md) | Desensibilización selectiva | L5 Sustrato y cadena biológica | Especulativo | Parcial |

## Evasión

**W-TA06** · Ocultarse, sobre todo dentro de la variabilidad biológica. _Origen: ATT&CK Enterprise / ICS._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0601](tecnicas/W-T0601.md) | Degradación lenta enmascarada como deriva biológica | L1 Soporte vital | Plausible | Irreversible |
| [W-T0602](tecnicas/W-T0602.md) | Falsificación o repetición de telemetría | L1 Soporte vital | Demostrado (análogo) | No aplica |
| [W-T0603](tecnicas/W-T0603.md) | Operación por debajo de los umbrales de alarma | L1 Soporte vital | Plausible | No aplica |
| [W-T0604](tecnicas/W-T0604.md) | Ocultación en la variabilidad entre lotes | L5 Sustrato y cadena biológica | Plausible | No aplica |
| [W-T0605](tecnicas/W-T0605.md) | Borrado o alteración de registros | L4 Nube/API | Demostrado (análogo) | No aplica |

## Movimiento lateral

**W-TA07** · Saltar de IT a OT y de ahí a la E/S. _Origen: ATT&CK Enterprise / ICS._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0701](tecnicas/W-T0701.md) | Salto de la red corporativa a la del laboratorio | L1 Soporte vital | Demostrado (análogo) | No aplica |
| [W-T0702](tecnicas/W-T0702.md) | Pivotaje del equipo de adquisición al controlador de E/S | L2 Interfaz E/S | Plausible | No aplica |
| [W-T0703](tecnicas/W-T0703.md) | Escape del aislamiento multiinquilino | L4 Nube/API | Plausible | No aplica |

## Inhibición de seguridad

**W-TA08** · Anular alarmas, interlocks y límites. _Origen: ATT&CK for ICS (Inhibit Response Function)._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0801](tecnicas/W-T0801.md) | Modificación de umbrales de alarma | L1 Soporte vital | Demostrado (análogo) | No aplica |
| [W-T0802](tecnicas/W-T0802.md) | Anulación de interlocks implementados por software | L1 Soporte vital | Plausible | No aplica |
| [W-T0803](tecnicas/W-T0803.md) | Supresión de notificaciones | L1 Soporte vital | Demostrado (análogo) | No aplica |
| [W-T0804](tecnicas/W-T0804.md) | Desactivación de límites de estimulación | L2 Interfaz E/S | Plausible | No aplica |

## Manipulación del proceso biológico

**W-TA09** · Alterar las condiciones de viabilidad o la actividad del cultivo. _Origen: Nueva (wetware), inspirada en Impair Process Control (ICS)._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T0901](tecnicas/W-T0901.md) | Desviación de parámetros ambientales | L1 Soporte vital | Plausible | Irreversible |
| [W-T0902](tecnicas/W-T0902.md) | Alteración de la perfusión o del aporte de nutrientes | L1 Soporte vital | Plausible | Irreversible |
| [W-T0903](tecnicas/W-T0903.md) | Sobreestimulación del cultivo | L2 Interfaz E/S | Plausible | Irreversible |
| [W-T0904](tecnicas/W-T0904.md) | Desincronización de ciclos de mantenimiento | L1 Soporte vital | Plausible | Irreversible |
| [W-T0905](tecnicas/W-T0905.md) | Alteración de las condiciones de esterilidad | L1 Soporte vital | Plausible | Irreversible |

## Recolección

**W-TA10** · Reunir grabaciones, metadatos y modelos. _Origen: ATT&CK Enterprise / ICS._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T1001](tecnicas/W-T1001.md) | Recolección de grabaciones electrofisiológicas | L2 Interfaz E/S | Plausible | No aplica |
| [W-T1002](tecnicas/W-T1002.md) | Recolección de metadatos del donante y de la línea | L5 Sustrato y cadena biológica | Plausible | No aplica |
| [W-T1003](tecnicas/W-T1003.md) | Recolección del decodificador | L3 Decodificación | Plausible | No aplica |
| [W-T1004](tecnicas/W-T1004.md) | Recolección de protocolos de entrenamiento | L4 Nube/API | Plausible | No aplica |

## Exfiltración

**W-TA11** · Sacar los datos. _Origen: ATT&CK Enterprise._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T1101](tecnicas/W-T1101.md) | Exfiltración por la API de la plataforma | L4 Nube/API | Plausible | No aplica |
| [W-T1102](tecnicas/W-T1102.md) | Clonado funcional por consultas | L3 Decodificación | Especulativo | No aplica |
| [W-T1103](tecnicas/W-T1103.md) | Canal lateral de consumo o telemetría | L1 Soporte vital | Especulativo | No aplica |

## Impacto

**W-TA12** · Daño final: viabilidad, integridad, privacidad, negocio. _Origen: ATT&CK Enterprise / ICS._

| ID | Técnica | Capa | Madurez | Reversibilidad |
|---|---|---|---|---|
| [W-T1201](tecnicas/W-T1201.md) | DoS fisiológico: muerte del cultivo | L5 Sustrato y cadena biológica | Plausible | Irreversible |
| [W-T1202](tecnicas/W-T1202.md) | Resultados de cómputo falsos pero verosímiles | L3 Decodificación | Plausible | Parcial |
| [W-T1203](tecnicas/W-T1203.md) | Pérdida del entrenamiento acumulado | L5 Sustrato y cadena biológica | Plausible | Parcial |
| [W-T1204](tecnicas/W-T1204.md) | Exposición de datos genéticos del donante | L5 Sustrato y cadena biológica | Plausible | Irreversible |
| [W-T1205](tecnicas/W-T1205.md) | Robo de propiedad intelectual | L4 Nube/API | Plausible | Irreversible |
| [W-T1206](tecnicas/W-T1206.md) | Consecuencias regulatorias y reputacionales | L0 Humano/físico | Plausible | Parcial |
| [W-T1207](tecnicas/W-T1207.md) | Pérdida de material derivado irrecuperable | L5 Sustrato y cadena biológica | Plausible | Irreversible |
