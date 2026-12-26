# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: loopback phase-noise spectra, multi-tone cross-talk injection, resonator sweeps, on-board glitch removal. Ad hoc items were written for the first, second and fourth.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the figures available or is their absence explained? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (PSD estimate, common-mode removal) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 1, 2 |
| P-3 | Do noise levels and isolation figures carry uncertainties? | C-UNCERTAINTY | Figs. 1, 2 |
| P-4 | Is the calibration of power and phase-noise scales described? | C-UNCERTAINTY | Figs. 1–4 |
| P-5 | Is there a comparison where the effect should be absent (no modulation; removal off)? | C-CONTROLS | Figs. 2, 4 |
| P-6 | Are ordinary alternatives for each interpretation tested? | C-CONTROLS | Secs. 2.2, 3.1 |
| P-7 | Is raw data shown beside processed data? | C-PROCESSING | Figs. 1, 4 |
| P-8 | Do results survive reasonable processing choices (modes removed, thresholds)? | C-PROCESSING | Figs. 1, 4 |
| P-9 | Does evidence match the size of each claim, and do conclusions match results? | C-EVIDENCE | Conclusion |
| P-10 | Do values and counts agree across abstract, text, captions? | C-CONSISTENCY | whole paper |
| P-11 | Do figures show what the text says, with readable axes? | C-CONSISTENCY | Figs. 1–4 |
| P-12 | Are numbers of independent units stated, and examples' selection rule given? | C-STATISTICS | Figs. 3, 4 |
| P-13 | Is loopback noise compared with a numerical requirement at the flight tone count, with tone-count scaling? | ad hoc (Essinger-Hileman et al., arXiv:2512.04816, Sec. II; C-001) | Sec. 2.2, Conclusion |
| P-14 | Does the spectral record reach the lowest frequency for which a 1/f statement is made? | ad hoc (same source, 1/f requirement; C-001) | Fig. 1 |
| P-15 | Is cross-talk isolation tested for more than one aggressor, with the margin above the noise floor stated? | ad hoc (unverified judgement) | Fig. 2 |
| P-16 | Is glitch removal characterised by efficiency, false-trigger rate and lost data at the expected rate? | ad hoc (Kane et al., arXiv:2311.04859, dead-time analysis; C-004) | Sec. 3.1 |
| P-17 | Are events identified as cosmic rays by coincidence or another test? | ad hoc (Kane et al., Sec. 4; C-004) | Fig. 4 |

No card was dropped. No concerns were given at intake, so there are no `user` items.

## Part B: Reference triage

Record checks by `verify_citations.py` and, for entries without an identifier, by web search.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Essinger-Hileman et al. 2026 | prior description of this prototype; basis of method | Sec. 1 | matches (arXiv:2512.04816; year differs: preprint 2025, journal 2026) | none found | high |
| [13] Bisigello et al. 2016 | sole source of the −40 dB number | Sec. 2.3 | matches (arXiv:1609.00163) | none found | high |
| [17] Kane et al. 2024 | one of two supports for array mitigation | Sec. 3.1 | matches (found by search: doi:10.1007/s10909-023-03044-3; arXiv:2311.04859) | none found | high |
| [16] Karatsu et al. 2019 | one of two supports for array mitigation | Sec. 3.1 | matches | none found | medium |
| [14] Planck 2014, [15] Rauscher & Fixsen 2025 | particle environment at L2 | Sec. 3.1 | match ([15] by search: doi:10.1088/1538-3873/adfb2f) | none found | medium |
| [1]–[3] PRIMA JATIS papers | background, mapping speed | Sec. 1 | match | none found | low |

Background, low priority: [4] matches; [5] found as arXiv:2511.10927 by search; [6] found as doi:10.1117/12.3020300 by search; [7]–[11] match. No retraction or correction notice was reported for any record looked up.

**Placeholder or incomplete citations:** none. References [4], [5] use book-style brackets but are complete.

**Relevant work not cited:** none that the review relies on.
