# Te llaman Research

**Hearing accessibility & cognitive effort** · [Español](https://julietaansola.github.io/Te-llaman-research/) · [English](https://julietaansola.github.io/Te-llaman-research/en.html)

Can a personal alert reduce mental effort, worry about missing announcements and reliance on others during a wait? This exploratory project includes a proposed simulation and Spanish-language research materials. There is no open recruitment or evidence of efficacy yet.

> Accessibility is not only about receiving information. It is about being free from the constant effort of not missing it.

**Versión 0.1 · 29 de diciembre de 2026 · Diseño exploratorio**

Una persona puede enterarse de todos los anuncios y aun así pasar toda la espera mirando una pantalla. Queremos entender qué actividades deja de hacer, qué apoyos elige y cuándo puede confiar en ellos.

## Recorrido de lectura

1. [Qué sabemos](protocols/evidencia.md). Seis fuentes, sus límites y las preguntas que siguen abiertas.
2. [Qué queremos comprobar](protocols/hipotesis.md). Comparación en una sala de embarque simulada.
3. [Cómo escuchar experiencias](protocols/entrevista.md). Consentimiento y guía para entrevistas por escrito o en una conversación accesible.
4. [AMB-Q v0.1](protocols/amb-q.md). Ocho preguntas exploratorias sobre una espera pasada.
5. [Cómo medir una simulación](protocols/metricas.md). Definiciones, comparación dentro de cada persona y ejemplo ficticio.

La primera tarea es revisar la comprensión de las preguntas. La simulación queda para una etapa posterior. El [piloto institucional](https://github.com/julietaansola/Te-llaman/blob/main/docs/piloto.md) y las [pruebas sintéticas de voz](https://github.com/julietaansola/Te-llaman/blob/main/docs/benchmark-salas.md) responden otras preguntas. Ninguno valida el cuestionario.

## Cómo colaborar

Abrí un issue con el documento, la versión, el párrafo y una propuesta concreta. Para sumar una fuente indicá población, método, resultado, limitación y enlace estable. Para cambiar una pregunta, explicá qué interpretación alternativa encontraste y usá un ejemplo ficticio. Conservá versiones previas y documentá los cambios antes de comparar respuestas.

**En este repositorio público solo van materiales en blanco, ejemplos inventados y referencias.** Mantené fuera de Git, issues y PR todo contacto, consentimiento, código de participante, respuesta, cita y registro de sesiones. El sitio es informativo. No hay convocatoria abierta ni resultados de eficacia.

## Hoja de ruta

- [x] Describir la evidencia y proponer un protocolo inicial.
- [ ] Revisar la comprensión del AMB-Q, sobre todo Q1 frente a Q8 y la interpretación de Q6. Documentar cualquier nueva versión antes de comparar respuestas.
- [ ] Ensayar la simulación con eventos ficticios y comprobar el registro de fallas, demoras y respuestas.
- [ ] Revisar las condiciones éticas, el consentimiento y el resguardo de datos antes de iniciar un estudio con participantes.
- [ ] Informar resultados agregados, incertidumbre, limitaciones y efectos adversos.

[Diario de investigación](JOURNAL.md) · [Repositorio del producto](https://github.com/julietaansola/Te-llaman)

## Sitio estático

GitHub Pages sirve únicamente la carpeta `docs/` de `main`. El sitio no usa JavaScript, formularios, fuentes externas ni analítica. Para verlo localmente, ejecutá `python -m http.server 8765 --directory docs --bind 127.0.0.1` y abrí http://127.0.0.1:8765/.

Para probarlo, instalá Playwright para Python y Chromium (`python -m pip install playwright && python -m playwright install chromium`). Ejecutá `python tests/site.py`. Podés usar un navegador instalado indicando la ruta con la variable `CHROMIUM`.


## Documentos de trabajo

Textos de discusión en español con resumen en inglés. Cada documento distingue los antecedentes publicados de las propuestas propias. Ambos son borradores v0.1 sin revisión por pares.

1. [El esfuerzo de estar pendiente](docs/papers/01-estar-pendiente.pdf) · Síntesis narrativa sobre accesibilidad y espera.
2. [¿Menos esfuerzo o una pantalla más?](docs/papers/02-evaluar-alertas.pdf) · Comentario metodológico del protocolo de embarque.

Para una revisión, mantené alineados el HTML, el PDF y los resúmenes de las dos portadas. Conservá la versión citada del protocolo y registrá los cambios en el diario.

## Sprint 01B · Lectura crítica

[Biblioteca y matriz](bibliography/evidence-register.md) · [TLR-001 · Beyond Hearing: Staying Ready for a Public Call](research/TLR-001-beyond-hearing.md) · [Biblioteca web](docs/library.html)

Seis textos completos y dos resúmenes pendientes. Documento conceptual sin resultados propios.

## Sprint 02 · Espacios públicos

[TLR-002 · Waiting to Be Called: Confirming a Message in Healthcare and Air Travel](research/TLR-002-waiting-to-be-called.md) · [Versión web](docs/waiting-to-be-called.html) · [Fuentes y limitaciones](bibliography/evidence-register.md)

Revisión narrativa sobre salas de espera y aeropuertos, en inglés con resumen en español. Para actualizar la página desde el Markdown, ejecutar `python scripts/render_tlr002.py`. Verificar con `python tests/site.py`.

## Sprint 03 · Marco conceptual de AMB

[TLR-003 · Monitoring Burden: Who Keeps Track Between Announcements?](research/TLR-003-amb-framework.md) · [Versión web](docs/amb-framework.html) · [Biblioteca](bibliography/evidence-register.md)

Modelo provisional con dos listas y cuatro predicciones. Solo P1 corresponde directamente a la comparación principal vigente. Para regenerar TLR-002 y TLR-003, ejecutar `python scripts/render_tlr002.py` y verificar con `python tests/site.py`.

## Sprint 04 · Autonomía cognitiva

[TLR-004 · Who Gets to Look Away? Access, Shared Monitoring, and Choice While Waiting](research/TLR-004-cognitive-autonomy.md) · [Versión web](docs/cognitive-autonomy.html) · [Biblioteca](bibliography/evidence-register.md)

Dos listas y tres predicciones sobre el acceso directo, la posibilidad de delegar y la libertad de dirigir la atención durante la espera. Regenerar TLR-002 a TLR-004 con `python scripts/render_tlr002.py` y verificar con `python tests/site.py`.

## Sprint 05 · Confianza en el silencio

[TLR-005 · When Silence Can Be Trusted](research/TLR-005-trust-in-silence.md) · [Versión web](docs/trust-in-silence.html) · [Matriz de confianza y fiabilidad](docs/trust-matrix.csv)

La matriz contiene once situaciones ficticias para diseñar una simulación, con textos de interfaz y medidas candidatas. S03 y S04 reproducen fallos deliberados solo para el simulador. Editar el CSV y ejecutar `python scripts/render_tlr002.py` para regenerar las páginas TLR-002 a TLR-005. Verificar con `python tests/site.py`.

## Sprint 06 · Protocolo y medición

Research ongoing.

[TLR-006](research/TLR-006-measurement.md) · [Versión web](docs/measurement.html) · [Guía de factibilidad](research/pilot/README.md) · [Auditoría de Q1–Q8](research/pilot/audit.md) · [Diccionario](research/pilot/measures.csv) · [Guion ficticio](docs/gate-schedule.csv)

Para comprobar el guion y las reglas de cálculo sin datos personales, ejecutar `python tests/pilot.py`. Regenerar TLR-002 a TLR-006 con `python scripts/render_tlr002.py` y verificar con `python tests/site.py`. No hay convocatoria ni resultados de eficacia.

[Auditoría científica de los seis manuscritos · Sprint 07](research/audit-07.md)
