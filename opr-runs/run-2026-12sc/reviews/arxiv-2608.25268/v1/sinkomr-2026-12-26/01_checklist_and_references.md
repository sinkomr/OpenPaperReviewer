# Phase 1: Checklist and references

Techniques: XRD, magnetotransport, SQUID/VSM-type magnetometry with Bean analysis, cryogenic MFM vortex imaging with point-pattern statistics, London-model sums. Ad hoc items written for transport, magnetometry and vortex imaging.

## Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | Data statement |
| P-2 | Do samples and values agree everywhere? | C-CONSISTENCY | all |
| P-3 | Can quoted derived numbers be recomputed from the figures? | C-CONSISTENCY | Hc2, ξ, fits |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-5 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 3, 5 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | two-film comparison |
| P-7 | Were selection and analysis protected from expectation? | C-CONTROLS | vortex extraction |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline interpretations |
| P-9 | Is evidence in proportion, with independent lines? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Does any value exceed an established limit? | C-EVIDENCE | Hc2 against the paramagnetic limit |
| P-12 | Is every processing step described and robust, with raw data shown? | C-PROCESSING | Jc, fp, MFM positions |
| P-13 | Are sample size and replication stated? | C-STATISTICS | films, images |
| P-14 | Do effect sizes carry uncertainties, with scatter consistent with noise? | C-STATISTICS | Figs. 4, 5 |
| P-15 | Are uncertainties stated, propagated, and instruments calibrated? | C-UNCERTAINTY | all quantities |
| P-16 | Is the double transition tested against bias current or I–V, as granular networks require? Benchmark: da Luz et al., cond-mat/0604460 [C-002] | ad hoc | Fig. 1 |
| P-17 | Are flux jumps excluded before a second M(H) maximum is read as pinning and used in Bean Jc? Benchmark: Yurchenko et al. [C-003, C-004] | ad hoc | Fig. 2 |
| P-18 | Do counted vortices match H/Φ0, and is image quality comparable between samples? Benchmark: flux quantization (unverified judgement) | ad hoc | Figs. 3–5 |

No core card was dropped.

## References

Record lookup: `verify_citations.py` on the 40 references with a DOI: 38 matched; two flagged on a formality (ref. 7 publication year; ref. 15 "dos Santos" printed as "Santos"). No retraction or correction notice was reported. Refs. 17, 30, 35 are books or old articles without DOI (not checked).

| Ref | Role; where cited | Record | Priority |
|---|---|---|---|
| 4 | support for two-step transition as granular signature (p. 3); GB weak links (p. 1) | matches | high |
| 15 | support for two-step transition (p. 3) | matches (name form) | high |
| 43 | source of λ(0) = 310 nm (p. 8) | matches | high |
| 39, 40 | basis of the dc = 2Lc formula (p. 7) | match | medium |
| 26, 27 | basis of Bsb(t) and δl/δTc (p. 5) | match | high |
| 6, 7 | GB regions as pinning sites (p. 9) | match (7: year) | medium |
| 14 | method: force-imbalance descriptor (p. 8) | matches | medium |
| 23, 24 | Dew-Hughes forms and h0 values (p. 4–5) | match | medium |
| 18–20 | SMP origins (p. 4) | match | medium |

Background, low priority: 1, 2, 3, 5, 8–13, 16, 21, 22, 25, 28, 29, 31–34, 36–38, 41, 42 (records match where they have a DOI).

No incomplete or placeholder citations. Relevant work not cited: thermomagnetic flux instability in superconducting nitride films, for example Yurchenko et al., Phys. Rev. B 76, 092504 (2007), cond-mat/0702683 [C-003], because the low-temperature M(H) traces in Fig. 2b are noisy and non-monotonic in temperature. Its films show avalanches only at much lower fields than the maxima here.
