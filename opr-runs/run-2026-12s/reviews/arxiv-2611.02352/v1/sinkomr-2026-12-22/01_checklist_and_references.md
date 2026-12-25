# Checklist and reference triage

## A. Checklist

Techniques: scanning SQUID susceptometry (DR); scanning SQUID magnetometry with current inversion; voltage-biased TES transport; London modelling. Ad hoc items cover the first two and the fourth.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | end matter |
| P-2 | Do quoted quantities carry uncertainties and calibration? | C-UNCERTAINTY | Tc, Rn, %Rn, j, Λ |
| P-3 | Are there control or null measurements (zero current, normal state)? | C-CONTROLS | Figs. 2, 4, S9 |
| P-4 | Are alternative explanations tested? | C-CONTROLS | interpretations |
| P-5 | Are processing steps and parameters described and robust? | C-PROCESSING | S5 |
| P-6 | Is the evidence proportionate, and are conclusions matched to results? | C-EVIDENCE | Abstract, summary |
| P-7 | Do text, captions and supplement agree? | C-CONSISTENCY | throughout |
| P-8 | How many devices and repeats? | C-STATISTICS | throughout |
| P-9 | Does the reconstructed current integrate to I_TES and vanish outside conductors? | ad hoc (unverified judgement) | Figs. 2, 4 |
| P-10 | Is the DR interpreted within the field-coil-set resolution? | ad hoc (benchmark: Kaczmarek et al., ref. 26) [C-005] | DR claims |
| P-11 | Do the DR excitation and AC modulation leave the state unperturbed? | ad hoc (unverified judgement) | S2, S4 |
| P-12 | Is the London model compared quantitatively with independent Λ? | ad hoc (unverified judgement) | S7 |

Dropped: blinding and randomisation (C-CONTROLS 2), significance thresholds (C-STATISTICS 2): no statistical comparison is made.

## B. Reference triage

Record lookup run with the skill's script on 18 references with identifiers; ref. 35's lookup failed (HTTP 429) and is not checked. Ref. 21's arXiv record year (2012) differs from the cited journal year (2013), which is the preprint date; not an error. No notices were reported.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| 15 | support for "weak link" model description | p. 1 | matches | high |
| 16 | same | p. 1 | matches | medium |
| 17 | prior current-distribution inference | pp. 1, 4 | matches | high |
| 21 | support for "weak link" model description | p. 1 | matches | high |
| 25 | method of I_TES read-out | p. 2 | checked via arXiv:2410.01940 | medium |
| 26 | support for proximity interpretation | pp. 2, 5 | matches | high |
| 27 | fabrication | p. 2 | not checked | low |
| 29, 30 | reconstruction method | p. 2, S8 | 29 matches; 30 not checked | medium |
| 31 | London equations | p. 2 | not checked (textbook) | low |
| 32–35 | vortex/phase-slip dissipation | p. 3 | 33, 34 match | low |
| 37 | London solver | S14 | not checked | low |

Background, low priority: refs. 1–14, 18–20, 22–24, 28, 36 (those with DOI or arXiv identifiers match; refs. 1 and 2 appear to list the same chapter twice).

Incomplete citations: none in the text. S8 has a broken cross-reference ("Figs. and show").

Relevant work not cited: Harwin et al., Usadel-equation modelling of TESs with lateral normal-metal structures, arXiv:1703.10494 [C-007], which bears on the statement that existing models neglect such spatial variations.
