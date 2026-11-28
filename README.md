# Laboratorio 10: Implementación de Modelo de Calidad de Software

* **Estudiante:** Juan Sergio Zeballos Perez
* **Curso:** Calidad de Software (Semestre 8)
* **Institución:** Universidad Nacional de San Agustín de Arequipa (UNSA)
* **Repositorio:** https://github.com/JuanSergioZeballos/lab-10-calidad-software

---

## P1. Ficha del Proceso Piloto

| Campo | Detalle |
| :--- | :--- |
| **Versión** | 1.1 (Versión final verificada - commit `81f586a`) |
| **Objetivo y alcance** | Implementar y validar un proceso ágil de calidad basado en CMMI Nivel 3 para la función de cálculo de descuentos de una tienda (`total.py`), abarcando desde la línea base hasta la decisión de liberación. |
| **Brechas iniciales** | 1. Ausencia de pruebas unitarias automatizadas y análisis estático para verificar las reglas de negocio.<br>2. Falta de trazabilidad entre requisitos, defectos detectados y correcciones aplicadas. |
| **Entradas** | Especificación de requisitos (RQ-01, RQ-02, RQ-03) y código fuente inicial (`total.py`). |
| **Secuencia de actividades** | 1. Definir proceso -> 2. Establecer línea base y ejecutar controles -> 3. Registrar y corregir defectos -> 4. Re-ejecutar controles -> 5. Medir indicadores y decidir liberación. |
| **Responsable por actividad** | Juan Sergio Zeballos Perez (ejecuta todas las actividades y realiza la autorrevisión). |
| **Salidas** | Código corregido (`total.py`, `test_total.py`), registros de ejecución en GitHub Actions, matriz de trazabilidad y acta de revisión. |
| **Criterios de aceptación** | 100 % de pruebas aprobadas (4/4), 100 % de trazabilidad validada (3/3), 0 defectos altos abiertos y 0 hallazgos en análisis estático (Ruff). |
| **Adaptación y justificación** | Al ser un piloto individual y académico, el estudiante asume todos los roles y aplica una autorrevisión con lista de control; la revisión independiente, la formación y la adopción en múltiples proyectos quedan consignadas como pendientes organizacionales. |

---

## P2. Tablero Kanban

*Regla de flujo: Solo se mantiene una tarea activa a la vez en estado **En curso** y se exige evidencia antes de pasar a **Hecho**.*

| ID | Tarea | Estado | Responsable | Criterio de cierre | Enlace a evidencia |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T-01** | Diagnóstico y ficha del proceso (P1) | Hecho | Juan Sergio Zeballos Perez | Ficha P1 versionada en `README.md` | Ver sección P1 en este README |
| **T-02** | Establecer línea base y ejecutar controles | Hecho | Juan Sergio Zeballos Perez | Archivos base subidos (`4f55970`) y 1ra ejecución registrada | [Ejecución Actions 1 (Rojo)](https://github.com/JuanSergioZeballos/lab-10-calidad-software/actions/runs/46123092225/job/140911643711) |
| **T-03** | Registrar incidencia y corregir defecto | Hecho | Juan Sergio Zeballos Perez | Issue creado, código corregido (`eb68df8`, `81f586a`) y ejecución final al 100 % | [Issue #1 (INC-01)](https://github.com/JuanSergioZeballos/lab-10-calidad-software/issues/1) y [Ejecución Actions Final (Verde)](https://github.com/JuanSergioZeballos/lab-10-calidad-software/actions/runs/46127499334/job/140925246989) |
| **T-04** | Trazabilidad, indicadores y revisión de liberación | Hecho | Juan Sergio Zeballos Perez | Plantillas P4, P5, P6 completadas y decisión tomada | Ver secciones P4, P5 y P6 en este README |

---

## P3. Registro de Incidencias

| Campo | Detalle |
| :--- | :--- |
| **ID** | INC-01 ([GitHub Issue #1](https://github.com/JuanSergioZeballos/lab-10-calidad-software/issues/1)) |
| **Requisito y prueba** | RQ-02 (`test_umbral` y `test_mayor`) |
| **Versión inicial** | Commit `4f55970` |
| **Pasos de reproducción** | 1. Ejecutar el flujo `Calidad` en GitHub Actions sobre la línea base.<br>2. Invocar `total(100)` y `total(101)` mediante `unittest`. |
| **Esperado y observado** | **Esperado:** `90` para `100` y `91` para `101`.<br>**Observado:** Devuelve `100` y `101` sin descuento debido a la condición `monto > 100` y la falta de `- 10` en el retorno. |
| **Severidad** | Alta (incumple regla principal de negocio) |
| **Cambio correctivo** | Commit `eb68df8`: se modificó el condicional en `total.py` a `if monto >= 100:` y el retorno a `return monto - 10`. Adicionalmente, en el commit `81f586a` se ajustó el orden de importaciones en `test_total.py` tras detectarse el hallazgo de estilo `I001` mediante Ruff. |
| **Repetición** | Ejecución final en GitHub Actions: [Ver log aprobado (Verde)](https://github.com/JuanSergioZeballos/lab-10-calidad-software/actions/runs/46127499334/job/140925246989) -> 4/4 pruebas aprobadas, 0 hallazgos en Ruff. |
| **Estado** | Cerrada y verificada |

---

## P4. Matriz de Trazabilidad

| Requisito | Criterio de aceptación | Prueba(s) | Versión final | Ejecución | Resultado | Incidencia asociada |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RQ-01** | Sin descuento para compras menores a S/ 100 (`99 -> 99`) | `test_menor` | `81f586a` | [Actions Verde](https://github.com/JuanSergioZeballos/lab-10-calidad-software/actions/runs/46127499334/job/140925246989) | Aprobado (OK) | Ninguna |
| **RQ-02** | Descuento de S/ 10 para compras de S/ 100 o más (`100 -> 90`, `101 -> 91`) | `test_umbral`, `test_mayor` | `81f586a` | [Actions Verde](https://github.com/JuanSergioZeballos/lab-10-calidad-software/actions/runs/46127499334/job/140925246989) | Aprobado (OK) | [INC-01](https://github.com/JuanSergioZeballos/lab-10-calidad-software/issues/1) (Cerrada) |
| **RQ-03** | Rechazo de montos negativos mediante excepción (`-1 -> ValueError`) | `test_negativo` | `81f586a` | [Actions Verde](https://github.com/JuanSergioZeballos/lab-10-calidad-software/actions/runs/46127499334/job/140925246989) | Aprobado (OK) | Ninguna |

---

## P5. Tablero de Control de Indicadores

| Indicador | Línea base (1ra ejec.) | Valor final (ejec. final) | Meta | Evidencia | Decisión |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pruebas aprobadas** | 50 % (2/4) *(0 sin ejecutar)* | 100 % (4/4) | 100 % | Log de `unittest` en [Actions Verde](https://github.com/JuanSergioZeballos/lab-10-calidad-software/actions/runs/46127499334/job/140925246989) | Cumple meta |
| **Trazabilidad validada** | 66,7 % (2/3) | 100 % (3/3) | 100 % | Matriz P4 vinculada al commit `81f586a` | Cumple meta |
| **Defectos altos abiertos** | 1 (`INC-01`) | 0 | 0 | [Issue #1](https://github.com/JuanSergioZeballos/lab-10-calidad-software/issues/1) cerrado tras verificación | Cumple meta |
| **Análisis estático (Ruff)** | 1 hallazgo (`I001` en `test_total.py`) | 0 hallazgos | 0 | Log de `ruff check` en [Actions Verde](https://github.com/JuanSergioZeballos/lab-10-calidad-software/actions/runs/46127499334/job/140925246989) | Cumple meta |

---

## P6. Acta de Revisión, Preparación CMMI y Mejora

### 6.1 Revisión de preparación para evaluación CMMI Nivel 3

| Versión revisada | Criterio | Estado | Evidencia | Hallazgo | Acción | Responsable | Plazo | Decisión de liberación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `81f586a` | **Proceso definido** | Cumple | Plantilla P1 y P2 en `README.md` | Ficha versionada con alcance, roles, reglas Kanban y adaptación documentada. | Mantener plantilla P1 como estándar para futuros laboratorios. | Juan Sergio Zeballos Perez | Siguiente ciclo | **LIBERACIÓN AUTORIZADA** |
| `81f586a` | **Aplicación demostrada** | Cumple | [Issue #1](https://github.com/JuanSergioZeballos/lab-10-calidad-software/issues/1), commits `eb68df8` / `81f586a` y logs de Actions | Ciclo completo trazado: fallo inicial (`4f55970`), registro de incidencia, corrección y re-ejecución exitosa. | Automatizar el disparo del workflow en cada `push` además de `workflow_dispatch`. | Juan Sergio Zeballos Perez | Próxima iteración | **LIBERACIÓN AUTORIZADA** |
| `81f586a` | **Evidencia coherente** | Cumple | Matriz P4 y Tablero P5 sobre `81f586a` | Todos los indicadores cumplen la meta en la misma versión final verificada. | Conservar enlaces permanentes a los logs de ejecución en el repositorio. | Juan Sergio Zeballos Perez | Inmediato | **LIBERACIÓN AUTORIZADA** |
| `81f586a` | **Preparación organizacional** | Pendiente | Sección de adaptación en P1 | Por ser un piloto individual, faltan evidencias de uso en múltiples proyectos, capacitación formal y revisión independiente. | Solicitar revisión cruzada de un par (peer review) y replicar el flujo en otro módulo del curso. | Equipo / Docente | Fin de semestre | Condicionado a alcance piloto |

### 6.2 Decisión Formal de Liberación
* **Decisión:** **LIBERACIÓN AUTORIZADA** para la versión `81f586a`.
* **Justificación:** Se cumplen las cuatro metas establecidas en la regla de liberación (100 % de pruebas aprobadas, 100 % de trazabilidad validada, 0 defectos altos abiertos y 0 hallazgos en análisis estático) con evidencias verificables pertenecientes a la misma versión final del repositorio.
