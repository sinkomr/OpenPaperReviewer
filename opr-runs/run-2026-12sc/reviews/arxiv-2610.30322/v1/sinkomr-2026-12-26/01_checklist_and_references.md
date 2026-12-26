# Phase 1: Checklist and references

## A. Checklist

Techniques: VNA transmission (anticrossing, two-tone), spectrum-analyser pump–probe gain measurement, self-oscillation spectroscopy. Ad hoc items are written for pump–probe gain and magnon–photon hybridization.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data and analysis available or described well enough? | C-AVAILABILITY | whole paper |
| P-2 | Uncertainties on gain, bandwidth, g, shifts? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Calibration of power and gain reference described? | C-UNCERTAINTY | methods |
| P-4 | Control in which the effect should be absent (pump off, detuned, linear)? | C-CONTROLS | Figs. 2–4 |
| P-5 | Ordinary alternatives tested (pulling, interference, heating)? | C-CONTROLS | gain, self-oscillation |
| P-6 | Processing from SA traces to peak curves and bandwidths described? | C-PROCESSING | Figs. 2b, 3f |
| P-7 | Each conclusion matched to a result? | C-EVIDENCE | abstract, conclusions |
| P-8 | Values consistent across text, captions, figures; derived numbers recomputable? | C-CONSISTENCY | whole paper |
| P-9 | Number of devices, cooldowns, repeats? | C-STATISTICS | whole paper |
| P-10 | Is gain referenced to the same frequency with pump off, or to a calibrated through level (net gain)? Benchmark: Frasca et al., arXiv:2312.00748 | ad hoc | p. 4 |
| P-11 | Is gain–bandwidth product computed as √G × 3 dB bandwidth? Benchmark: Frasca et al.; Davoudi et al., arXiv:2512.03362 | ad hoc | p. 6 |
| P-12 | Is amplification shown to add little noise (noise measurement)? Benchmark: Frasca et al. | ad hoc | introduction, conclusions |
| P-13 | Is the hybrid-mode composition at the working field established (fit of both modes)? Benchmark: unverified judgement (two coupled oscillators) | ad hoc | Fig. 3 |
| P-14 | Are pump-power and probe-power dependences shown? Benchmark: Frasca et al. | ad hoc | p. 4 |

No core card was dropped. The protection-against-expectation question of C-CONTROLS does not apply.

## B. References

Record checks by identifier lookup (scripts/verify_citations.py), 2026-12-26.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 1, 10, 38, 39 | cited for the GBP definition | p. 6 | 1, 10, 38, 39 match | none | high (supplies a formula behind a quantitative conclusion) |
| 35 | design basis; 88 MHz coupling | p. 3 | matches | none | medium |
| 36, 37 | two-mode amplification schemes | p. 6 | match | none | medium |
| 40 | theory: amplification near threshold | p. 7 | matches | none | low |
| 41, 42 | interpretation of self-oscillation | p. 7 | 41 matches; 42 not checked | none found on 41 | high for 41 |
| 8, 9 | field compatibility of KIPAs | pp. 2, 8 | match | none | low |
| 14 | cited for "magnons" | p. 2 | matches | correction on the record | low (but topic mismatch) |
| 21 | cited for magnon–qubit entanglement | p. 2 | matches | none | medium (topic mismatch) |

Background, low priority: 2–7, 11–13, 15–20, 22–34, 43–46. Those with identifiers looked up (22, 25, 45) match, except that ref. 45 is printed as "2023, 9, 271" and the record gives volume 6, article 317. Others not checked.

- **Incomplete citations:** none with placeholders.
- **Uncited work:** none named.
