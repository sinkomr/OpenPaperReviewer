# Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the figures available, and analysis described? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given and carried into a, Tc, Hc1? | C-UNCERTAINTY | Fig. 1, 3, 5 |
| P-3 | Are instrument calibration, remanent field and holder background described? | C-UNCERTAINTY | p. 3, Fig. 3-5 |
| P-4 | Is there a control in which the superconducting signal is absent (empty holder, pure Cu, second batch)? | C-CONTROLS | p. 6-9 |
| P-5 | Are ordinary alternatives (impurity phase, holder or solder) tested by measurement? | C-CONTROLS | p. 9 |
| P-6 | Are background subtraction and other processing steps described? | C-PROCESSING | Fig. 3-5 |
| P-7 | Is evidence proportional to the claim of intrinsic superconductivity in a Cu-rich alloy? | C-EVIDENCE | title, p. 9 |
| P-8 | Do independent measurements support the headline claim? | C-EVIDENCE | p. 9 |
| P-9 | Do abstract and conclusion match the results? | C-EVIDENCE | p. 1, 10 |
| P-10 | Are compositions, values and figures consistent across the paper? | C-CONSISTENCY | p. 3-10 |
| P-11 | Can quoted numbers be recomputed (wt%, a, Tc)? | C-CONSISTENCY | p. 3-7 |
| P-12 | Is the number of independent specimens stated? | C-STATISTICS | p. 3 |

Blinding and randomization questions of the core cards are dropped as not applicable to a single-specimen materials study.

Ad hoc items were written for magnetometry, powder XRD and the high-entropy classification.

| Item | Question | Technique | Benchmark |
|---|---|---|---|
| P-13 | Is a superconducting volume (shielding) fraction computed from the ZFC signal? | magnetometry | unverified judgement |
| P-14 | Are Pb or Sn inclusions excluded? Trace precipitates (0.04 % by weight in one reference sample) give clear diamagnetic steps at 7.2 and 3.7 K | magnetometry | C-002 |
| P-15 | Are elemental Pb's Tc and critical field compared with the observed transition? | magnetometry | C-001 |
| P-16 | Is every reflection indexed, are phase limits and fit indices given, and is λ consistent with a? | XRD | Bragg's law (established) |
| P-17 | Does the composition meet a stated high-entropy criterion (at least 5 elements, 5-35 at.%, mixing entropy at least 1.5R)? | classification | C-003 |

## Part B: Reference triage

Records were matched with Crossref and the skill's verify_citations.py (33 match; [11] differs, see below).

| Ref | Role | Cited at | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] | discovery of the Ta-Nb-Hf-Zr-Ti superconductor | Intro | matches | none found | medium |
| [2] | review of HEA superconductors; pressure stability | Intro | matches | none found | medium |
| [3] | HEA effects; discovery | Intro | matches | none found | low |
| [6]-[22] | support "bcc or fcc instead of intermetallics" and "several HEA superconductors" | Intro | match, except [11] | none found | medium ([9], [19] read) |
| [23], [31] | stability under pressure | Intro | matches | none found | medium |
| [32] | cuprate superconductivity and Cu-O planes | Intro | matches | none found | low |

Background, low priority, records checked: [4], [5], [24]-[30], [33], [34] (all match). [11] does not match as cited: the list gives a 2023 arXiv preprint (arXiv:2301.09678), the matched record is the journal version (J. Mater. Sci. 59, 10347, 2024, doi:10.1007/s10853-024-09780-5, C-012; record only).

Incomplete citations: "[35]" (p. 3, for the XPress beamline) has no entry; the list ends at [34].

Relevant work not cited: the critical temperature and field of elemental Pb (C-001) and the magnetometric signature of trace Pb/Sn precipitates (C-002), which a reader would expect for a field-fragile transition near 7 K with a very small signal.
