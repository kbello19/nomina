# Módulo de nómina – TransCaribeCol

**Actividad 3.4 – Reto de desarrollo** · SENA, Técnico en Programación de Software, Grupo 3 Mañana
**Autora:** Kerlys Bello Domecht · **Instructora:** Norma Caro

## Objetivo
Aplicación de consola en Python que registra trabajadores administrativos y operativos de TransCaribeCol, calcula su pago según las reglas de la guía, muestra un comprobante en pantalla y guarda los registros en un archivo `.txt`.

## Requisitos
- Python 3.8 o superior. No usa librerías externas.

## Cómo ejecutarlo
```
python 02_Programa_Nomina.py
```

## Menú
| Opción | Qué hace |
|---|---|
| 1 | Registra un trabajador, calcula su pago y muestra el comprobante |
| 2 | Muestra la lista de trabajadores registrados con su total a pagar |
| 3 | Guarda todos los registros en `03_Registros_Nomina.txt` |
| 4 | Lee y muestra el contenido del archivo TXT |
| 5 | Sale del programa |

## Reglas aplicadas
- **Administrativo:** $20.000 por hora y $25.000 por hora extra. ARL riesgo I (0,522 %).
- **Operativo:** $40.000 por hora con horas fijas por cargo (Conductor 160 h, Oficios Generales 100 h, Vigilancia 336 h). IBC del 40 %, salud 12,5 %, pensión 16 % y ARL según el cargo (riesgo II 1,044 %, riesgo I 0,522 %, riesgo IV 4,350 %).
- **Supuestos de trabajo (pendientes de confirmar con la instructora):** para el personal administrativo se descuenta salud 4 % y pensión 4 % sobre el devengado, y la ARL la paga la empresa. Para el operativo, los aportes se calculan sobre el IBC y se descuentan del salario.

## Archivos
| Archivo | Contenido |
|---|---|
| `01_Analisis_y_Diseno.pdf` | Análisis, reglas, pseudocódigo, variables y diseño de datos |
| `02_Programa_Nomina.py` | Código fuente |
| `03_Registros_Nomina.txt` | Registros generados por el programa |
| `04_Pruebas_y_Evidencias.pdf` | Casos de prueba, resultados y capturas |
| `README.md` | Este archivo |
