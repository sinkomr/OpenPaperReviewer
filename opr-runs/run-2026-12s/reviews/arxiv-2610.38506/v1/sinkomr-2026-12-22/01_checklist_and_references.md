# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: multi-terminal transverse thermovoltage (with IR thermography of the gradient), lock-in thermography (LIT) of the Peltier response, FEM electrothermal modelling. Ad hoc items written for the first two and the third.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and fitted values carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | Figs. 2-4, p. 3 |
| P-3 | Is there a control where the transverse effect should vanish, and is each alternative tested? | C-CONTROLS | Figs. 2-4 |
| P-4 | Are processing steps (LIT demodulation, circle binning, ROI averages, fits) described? | C-PROCESSING | Figs. 3, 4 |
| P-5 | Do several independent lines support each headline claim; do conclusions match results? | C-EVIDENCE | abstract, p. 5 |
| P-6 | Do text, figures and definitions agree, and do quoted numbers recompute? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of samples and of independent readings stated and used correctly; is scatter consistent with errors? | C-STATISTICS | Figs. 2c, 3g, 4k-l |
| P-8 | Is the signal off the sample at the noise level, as expected of a lock-in image? | ad hoc (LIT); unverified judgement | Figs. 3b, 4a-e |
| P-9 | Is the Peltier signal shown odd and linear in current, with phase stated against a defined reference? | ad hoc (LIT); unverified judgement | Figs. 3, 4 |
| P-10 | Are contact size, contact positions and gradient direction carried into the field angle? | ad hoc (multi-terminal); unverified judgement | Fig. 2 |
| P-11 | Are the thermal boundary conditions accounted for when a transverse signal is read as intrinsic? | ad hoc (transverse thermoelectrics); benchmark C-006 | p. 3-4 |
| P-12 | Are the FEM inputs stated so the calculation can be repeated? | ad hoc (FEM); unverified judgement | p. 2 |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

Record checks by Crossref, scripts/verify_citations.py.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 25 | Source of S_aa, S_cc, earlier MoSi2 work, FEM parameters, growth details | p. 1-3 | matches (record year 2025 online; volume 7 is 2026) | none found | high |
| 26 | Second support for S_aa, S_cc | p. 1-2 | matches | none found | high |
| 28, 29 | Mixed-dimensionality origin of ADCP | p. 1 | match | none found | medium |
| 4 | Framing of transverse thermoelectrics | p. 1 | matches | none found | medium |
| 24 | Formula for S_xy in a rotated frame | p. 1 | matches | none found | medium |
| 30, 31, 32 | FEM method, heat capacity, boundary condition | p. 2 | match | none found | medium |

Background, low priority: refs 1-3, 5-23, 27. Ref 9 carries a publisher correction (doi:10.1038/s41586-020-2584-2); only background leans on it. Ref 16: a Crossref search returned the cover record (10.1002/aenm.202470011); the article as cited is 10.1002/aenm.202302375, a cover/article matter and not an error in the paper. Ref 21: the DOI printed in the paper (10.1038/s41563-026-02678-4) resolves to the cited title. Ref 22 (chapter): the lookup was rate-limited, not checked beyond a title match.

Incomplete or placeholder citations: none found.

Relevant work not cited: none that was available before the v1 submission was identified. Takahagi et al., Sci. Adv. (published November 2026, C-005), reports LIT imaging of an off-diagonal Peltier effect in a single material; it appeared after v1 and is noted only as concurrent work.
