# Designing backwards from an incident

Suppose we can see rising latency. Could an operator distinguish dependency delay from a saturated local pool with the evidence available during the incident?

For each critical failure mode, name a competing explanation. Design the evidence that would distinguish them. Link service identity, owner, dependency, deployed version and time window across configuration records and live telemetry. Check whether the incident-time topology can be reconstructed.

Reference lead: Dheeraj Kapur and Deepak Choudhary, Tools Are Not Enough for Platform Agents, KubeCon Japan 2026, pp. 10–11, 17–18 and 22–23. Their demonstration separates precomputed context from live evidence and pauses when a symptom is confirmed but causality remains uncertain.

Try a blind investigation. Record where evidence runs out. Feed missing instrumentation to development, recurring design risks to EA, control gaps to security and reusable defaults to the platform team. Compare business outcomes to the original prediction. Can a different team resolve the next case with less guesswork?
