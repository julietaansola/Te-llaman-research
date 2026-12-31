# When Silence Can Be Trusted

TLR-005 · Julieta Ansola Berreaute · Te llaman Research · Hypothesis paper v0.1.1 · 31 December 2026

Research ongoing.

## Resumen

Una pasajera guarda el teléfono y vuelve a leer. Pasan diez minutos sin una vibración. ¿Sigue vigente la puerta de embarque? Para contestar hace falta saber qué cambios recibe el servicio, hasta cuándo se actualizaron los datos y si el aviso pudo llegar a la persona. El silencio, por sí solo, deja abiertas todas esas preguntas.

Proponemos estudiar la confianza en el silencio como una expectativa situada. Durante una espera concreta, ¿hasta qué punto cree una persona que se enteraría a tiempo si ocurriera un cambio relevante? Distinguimos esa expectativa de la fiabilidad observada y de la decisión de volver a consultar el tablero. Revisar una pantalla después de una interrupción del servicio puede ser una respuesta apropiada.

La matriz que acompaña este trabajo propone situaciones ficticias para una simulación futura. Incluye avisos correctos, omisiones, falsas alarmas, cobertura parcial y pérdida de conexión. El objetivo es averiguar cuándo una persona puede dedicar su atención a otra actividad y cuándo necesita una vía accesible de confirmación. Las hipótesis siguen abiertas y la matriz no es una escala validada.

## Four explanations for a quiet phone

Imagine a passenger who has agreed to receive gate updates. The phone stays quiet while a group nearby starts moving. The group could belong to a different flight. The passenger's flight could have changed gates without the service receiving an update. A correct message could be waiting on a disconnected device. The phone could even have displayed the alert without the passenger noticing it.

Would you go back to your book? A passenger who checks the board after a connection drops may understand the service perfectly. To interpret that glance, we need to reconstruct what the passenger could know at the time. Did an event occur? Did the service promise to cover it? Did the source report it? Did the device present the right instruction in time? Did the traveler understand what to do? Collapsing those questions into a single delivery rate makes it hard to identify where a remedy belongs.

This paper asks what would justify directing attention elsewhere while waiting. TLR-003 described the effort of staying ready. TLR-004 examined whether people can choose who keeps track. Here we consider the evidence someone has for trusting an arrangement before the next message arrives.

## Trust before an announcement

We use trust in silence as a provisional name for the expectation that a particular service would bring a relevant change to one's attention in time to act, even while one is doing something else. The expectation concerns a specified source, event type and time interval. A traveler might trust gate reassignments to appear on the phone and still want direct confirmation of a personal boarding call.

A closely related judgment concerns the meaning of a particular quiet interval. How likely is it that nothing requiring action happened while the phone was quiet? The answer depends partly on how often relevant events occur. Someone who expects very few changes could be confident that nothing happened while having little confidence in the alert service itself. These two judgments need separate questions in any future study.

A third issue is behavior. A traveler who checks a board despite trusting the service may have an imminent connection or simply enjoy watching departures. A person who never checks may lack a view of the board, have no accessible alternative or have given up. An observed decision to wait cannot by itself establish trust. Nor does a high confidence rating establish that it was reasonable to rely on the service.

### Figure 1. Evidence needed to interpret a quiet interval

1. Coverage — Identify the subscribed flight or queue and the event types the service has agreed to report.
2. Source — Establish which updates reached the service and the last time the source confirmed its current state.
3. Presentation — Establish whether a relevant message became available in an accessible form on the intended device in time.
4. Understanding — Establish whether the person recognized the change and could identify the required action.

A successful connection check concerns one link in this sequence. It cannot establish whether a spoken call entered the feed. In a simulation, an independently prepared event schedule lets investigators distinguish a quiet source from a missing update.

## What the research supports

Kohn and colleagues (REF-016) catalogued 30 ways of measuring trust in automation across self-report, behavior and physiology. Their review distinguishes accepting a recommendation from leaving an automated process to operate without intervention. For a waiting study this suggests observing what someone does when an alert arrives and separately what they do between alerts. Their review does not establish that either behavior uniquely measures trust in this setting.

Wiczorek and Meyer (REF-017) studied 80 students performing visual quality-control decisions. The researchers varied the sensitivity of a decision aid and the availability of feedback. Participants underused the more sensitive aid and also used the less sensitive aid when doing so was disadvantageous. Feedback improved joint performance with the more sensitive system. It did not eliminate excessive use of the less sensitive one. A better explanation of past performance may therefore have uneven effects. The study used repeated visual decisions with feedback, a considerable distance from waiting for an occasional announcement.

Gilbert and colleagues (REF-007) found that confidence in memory explained part of the decision to use external reminders. Here the external service has a second job. It must learn about a change that the traveler could never have known in advance. A passenger may be certain they will remember to check the board and still doubt that the board will tell them about an individual call.

The accounts of waiting-room uncertainty reported by Selby and colleagues (REF-009) give a concrete reason to examine silence. A person may wonder whether their name has already been called. A reminder about the next call cannot settle that question. A current record of the previous call or an accessible way to reach staff might help. This is a proposed response to the problem, without an effectiveness estimate.

We used a targeted reading of the project register and open full texts on automation. Dixon and colleagues (REF-008) remain available to this project at abstract level only. Their findings are excluded. The selected evidence supplies no general ordering of the harm of false alarms and missed calls in travel or healthcare.

## What the numbers can hide

Consider a hypothetical simulation with 100 equal, non-overlapping observation windows and at most one relevant event per window. The event schedule is independent of the alert system. Coverage is complete and all windows are observable. For this example, each alert is either correct and on time or absent. There are no duplicates or incorrect instructions.

### Figure 2. A fictional system that misses half the changes

1. Correct alerts — Two windows contain a change and a timely alert.
2. Misses — Two windows contain a change but no alert.
3. False alarms — No window without a change produces an alert.
4. Correct silence — Ninety-six windows contain neither a change nor an alert.

Of the 98 silent windows, 96 were quiet for the right reason, about 98 percent. Yet only two of four changes produced an alert. Both statements are true. Missing half the changes would be easy to overlook if the dashboard showed only the proportion of silent windows without an event.

For a second fictional schedule, suppose 20 of 100 windows contain changes. Keep the same one-half detection rate and zero false alarms. Ten changes are missed. Of 90 silent windows, 80 now contain no change, about 89 percent. The device behaves the same way conditional on a change, but silence has a different meaning. Neither schedule estimates how often real flights change gates.

For a future simulation, specify the observation window and action deadline before collecting data. Estimate detection among covered relevant events, false alerts among predefined negative opportunities, and the fraction of evaluable silent windows with no relevant event. Report counts and denominators. When no window qualifies, leave the fraction undefined. Keep out-of-scope events, incomplete traces, late alerts and incorrect destinations visible in separate categories. Extending a quiet interval with arbitrary empty windows could otherwise improve a headline number without improving access.

## A matrix for designing the next comparison

[Download the proposed trust and reliability matrix in Spanish (CSV)](../docs/trust-matrix.csv)

The matrix pairs a scripted source state with what the traveler can observe. It includes candidate interface wording and a competing interpretation for each observation. It is a design aid, not a scoring key. No row establishes a person's mental state from a log.

For example, compare a correct quiet interval with an unreported gate change. If the visible interface is identical, the traveler has no evidence for treating the two situations differently. The investigator can distinguish them only because the script records the change. Blaming the traveler for failing to detect an invisible outage would turn a system defect into a supposed error of judgment.

Next compare an explicit loss of updates with a restored connection. When service resumes, the client may still lack events from the gap. Recovery requires reconciling the current authoritative state and identifying any history that cannot be reconstructed. A timestamp for the last successful connection should remain distinct from the time through which the source confirms the information. A clinical queue could have moved past a ticket while the device was offline.

A useful interface would state the scope of a quiet period in plain language, give the time of the last confirmed update and offer an accessible way to check. A persistent written status should remain available without a sound cue. Repeated reassurance messages could become another interruption. The proposal favors a visible change of status when the information changes, with the details available on demand.

## How errors might change the next wait

A false alarm may prompt a trip to the desk and make a later alert easier to dismiss. A missed change can leave the traveler unaware of the failure until another source reveals it. The discovery itself has a time. Record when the event occurred, when an alert appeared and when the person learned that the system had been wrong. An increase in checks before discovery cannot automatically be attributed to knowledge of the error.

Error costs depend on what remains possible. A wrong destination may send someone away from the correct gate. A duplicate clinic call may interrupt a private conversation. An omitted notice may be recoverable if staff repeat it in an accessible format. Reporting each failure separately allows the study to examine recovery time and consequences without imposing a universal penalty score.

## Three predictions for a future simulation

Prediction one concerns scope. Compare equally legible status displays that differ in whether they explicitly identify excluded events. Hold the flight schedule and notification behavior fixed. We expect clearer scope to improve recognition of which calls require another channel. If people merely report greater confidence in every event type, including excluded calls, the display may be encouraging misplaced confidence. A comprehension check would help separate unfamiliar wording from a failed hypothesis.

Prediction two concerns the interval after an interruption. Compare a connection-only message with a message that also identifies the last verified state and a direct route to confirmation. We expect more appropriate verification during the gap and fewer unresolved questions after reconciliation. If the second message increases checking throughout the next stable interval without improving correct responses or perceived clarity, it may have prolonged the burden.

Prediction three concerns attention. When the service has demonstrated timely coverage, we expect fewer spontaneous checks across both phone and board among people who want to pursue another activity. A drop in board checks offset by phone checks suggests that monitoring changed location. If effort falls while missed events increase, investigate disengagement and delivery failures. A reduction in checking alone would provide weak evidence of benefit.

These comparisons would require separate review, accessible instructions and fictional events only. Explain that simulations can include failures, preserve essential supports, allow stopping and review the actual sequence afterward. Counterbalance order and record prior exposure because learning about an omission can affect the next block. Compare outcomes by assigned condition, including incomplete blocks. The same person can reasonably prefer a different strategy after learning what a service cannot do.

## What the existing protocol can tell us

The current simulation asks about confidence in receiving changes with all available supports before and after a block. That rating combines trust in the service, the board, one's own attention and any companion. It cannot be converted into a predicted probability of successful device delivery. The current 30-second response window is a simulation convention. The existing protocol does not prescribe the equal observation windows used in Figure 2.

A later study could elicit separate predictions for covered changes and quiet intervals, then compare each with the corresponding observed frequency across repeated opportunities. A small number of events per person would make individual calibration estimates unstable. Report uncertainty and refrain from labeling someone overconfident on the basis of one missed call. These proposals leave the current instruments and primary comparison unchanged.

The practical question is whether someone can return to a chosen activity while knowing what the service covers and how to recover an instruction. Sometimes the most useful message is an explicit acknowledgment that the service cannot confirm the current state.

## References and reading notes

REF-007 · Gilbert et al. (2020). [Optimal use of reminders](https://doi.org/10.1037/xge0000652). Experiments 1–3.

REF-009 · Selby et al. (2026). [Reducing health inequalities in the deaf community](https://doi.org/10.1186/s12913-025-13935-8). Discussion of uncertainty around calls.

REF-016 · Kohn et al. (2021). [Measurement of Trust in Automation](https://doi.org/10.3389/fpsyg.2021.604977). Behavioral measures and general measurement recommendations.

REF-017 · Wiczorek and Meyer (2019). [Effects of Trust, Self-Confidence, and Feedback on the Use of Decision Automation](https://doi.org/10.3389/fpsyg.2019.00519). Experimental design, results and limitations.

Excluded from synthesis · REF-008 · Dixon et al. (2007). [Compliance and reliance](https://pubmed.ncbi.nlm.nih.gov/17702209/). Abstract only.

Project materials · [Monitoring burden](../docs/amb-framework.html) · [Cognitive autonomy](../docs/cognitive-autonomy.html) · [Measurement plan](https://github.com/julietaansola/Te-llaman-research/blob/main/protocols/metricas.md)
