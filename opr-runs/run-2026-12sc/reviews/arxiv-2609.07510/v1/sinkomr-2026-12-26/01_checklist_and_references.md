# Phase 1: Checklist and reference triage

Techniques: transport Hc2(T, θ); TDO vortex-melting determination; scaling analysis of anisotropy; (cited) ARPES. Ad hoc items written for the first three.

## Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or code available? | C-AVAILABILITY | whole |
| P-2 | Do quoted quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is the TDO background and departure criterion described and calibrated? | C-UNCERTAINTY, C-PROCESSING | Fig. 3 |
| P-4 | Do results survive other fit forms and fit ranges? | C-PROCESSING | Figs. 3, 4 |
| P-5 | Are alternatives to the interpretation tested by measurement? | C-CONTROLS | pp. 4–5 |
| P-6 | Do two independent methods support the headline? | C-EVIDENCE | Fig. 4 |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, p. 5 |
| P-8 | Are values consistent between text, figures and captions? | C-CONSISTENCY | whole |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 3 |
| P-10 | How many films, and does the "generic" conclusion follow? | C-STATISTICS | p. 4 |
| P-11 | Is every plotted Hm within the measured field range and marked if extrapolated? | ad hoc (Blatter et al., Rev. Mod. Phys. 66, 1125 (1994) for the melting-line framework; the range requirement itself is a matter of logic) | Figs. 3, 4 |
| P-12 | Is anisotropic-GL scaling applicable (3D continuum, orbital limit, sample much thicker than ξ)? | ad hoc (Blatter, Geshkenbein, Larkin, PRL 68, 875 (1992)) | p. 5 |
| P-13 | Are Pauli-limiting and thin-film parallel-field effects separated from mass anisotropy? | ad hoc (B. Y. Wang et al., Nat. Phys. 17, 473 (2021); Tinkham, Phys. Rev. 129, 2413 (1963)) | pp. 3, 5 |

No core card was dropped; blinding and randomization do not apply.

## Reference triage

Record check: `verify_citations.py` on all 58 references with identifiers: 58 match. Notices: corrections on [13], [14], [33] and [47] (the content of the corrections was not read). Refs. [59, 60] are facility URLs, not checked.

| Ref | Role | Where | Priority |
|---|---|---|---|
| 52 | basis for identifying HTDO with Hm | p. 3 | high |
| 32, 35 | sole support for γ gap "on the same films" | p. 5 | high |
| 57 | support for Josephson-vortex reading of nab | p. 4 | high |
| 53–56 | support for n = 1.5–2.0 as pancake range | p. 4 | high |
| 46, 58 | theoretical basis of γHm = λc/λab | p. 5 | high |
| 33, 34 | counter-evidence on γ band | pp. 1, 5 | medium |
| 39 | growth; prior TM | pp. 2–3 | medium |
| 41, 45 | prior Hc2 anisotropy of related films | p. 1 | medium |
| 51 | method for Hc2 fit | p. 3 | low |
| 12, 13, 15 | theory: apical-oxygen interlayer coupling | p. 5 | medium |
| 49, 50 | Tinkham, 3D GL | p. 3 | low |

Background, low priority: 1–11, 14, 16–31, 36–38, 40, 42–44, 47, 48 (records match).

Placeholder citations: none found. Uncited relevant work: no additional source beyond those listed; Ref. [41] is cited, but its low-temperature anisotropy (2.48) is not compared with the paper's result.
