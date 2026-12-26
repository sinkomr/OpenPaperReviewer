# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by `verify_citations.py`; sources were checked in the copies saved by this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Fernandes & Venderbos (2020) | full_text | error | unsupported | patched: C-02 had cited it for strain rounding a transition; the source says a nematic-flop transition can survive strain |
| C-012 | Grüner (1988) | metadata | could not open | — | kept as unverified; no verdict rests on it |

Valid: C-001 to C-008, C-010, C-011, C-013 (11 sources). All 13 records matched by identifier. C-013 (the paper's Ref. 21) was cited in C-07 without a table entry and was added; its record now carries a different title from the copy read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | 6.0 and 10.6 kΩ, ratio 1.8 | 1.77 | 10.6 / 6.0 from ED 3c | yes |
| B-03 | ratio 2 at 50–60 mV/nm | 2.0 | 0.7 / 0.35 | yes |
| D-05 | 20 fW; 0.1 pW | 20 fW; 0.12 pW | 10 µV × 2 nA; 30 µV × 4 nA | yes |
| D-05 | 32 and 96 mK | 32.0 and 96.0 mK | √3 eV / 2πk_B at 10 and 30 µV | yes; "at least" in the synthesis was wrong |
| C-03 | 14.5% doping | 14.5% | 1 − 0.855 | yes |
| D-06 | 0.90–0.965 | 0.900–0.963 | dashed lines of ED 6b | yes |
| C-01, C-09 | ratio flat to 1.2 K at 33 mV/nm | −0.22 at 3 K, −0.29 near 1.6 K | traced from Fig. 3b at 500 dpi | no |

## 3. Quotations

The 38 claim texts were matched against the text extraction: 31 exactly, 3 ignoring symbols (B-03, C-01, C-09), 4 not found (C-02, E-05, E-06, F-03). The 7 were compared by hand with the PDF text and pages; the differences are end-of-line hyphens and mathematics. The quotation from the published Ref. 19 about antiferromagnetic order is verbatim (caption of its Extended Data Fig. 12, at ν = 1.023 and 4.6°).

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for B-03, C-01 and C-09.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | The caption claims only "comparable magnitude"; the sign change is what matters | no | severity lowered to Minor: replacing "nearly unchanged" by "comparable" changes no conclusion | ED Fig. 3 caption; the stripe case also rests on the temperature and gate dependences (Methods). The inhomogeneity test stays under B-04 |
| B-04 | The two pairs are not exact reciprocal partners, so inhomogeneity need not correlate them | partly | answered: near reciprocity still correlates many inhomogeneous conductors; a strong injection-point dependence would itself mean non-uniform current; wording narrowed | — |
| B-06 | The joint temperature and gate dependences argue against inhomogeneity | yes, in B-06 | none | — |
| C-01 (Major) | Fig. 3b does move near 2.5 K at 33 mV/nm | no | verdict raised to Supported | Fig. 3b, 33 mV/nm trace: the ratio goes from about −0.22 to −0.29 between 2.5 and 1.6 K |
| C-02 | Three observables change at one scale and the anisotropy grows on cooling | yes | none; the strain argument removed (C-009) | — |
| C-06, C-07 | Stripes include antiferromagnetic domains (Fig. 1a,b); at 4.6° the magnetic order lies within about 0.04 of ν = 1 | partly | answered in C-07; verdicts kept, since no period is detected | — |
| D-02, D-05 | Threshold, negative dV/dI and temperature onset match density-wave depinning | yes | none | — |
| E-07 | Comparable T_C and T_S′ and mirrored scaling point to related orders | yes | none | — |
| F-01, F-02 | Three devices at three angles repeat the anisotropy | yes | none | — |
| F-03 | The field-tuned transition is seen in two devices | yes | none; rests on C-07 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The ratio at 33 mV/nm was said to stay flat until about 1.2 K; it starts to move near 2.5 K, slightly | Re-read; C-01 and C-09 rewritten; I-3 cut to C-02; the Fig. 3 image removed | 00, group_C, 05, 06, figures | C-01, C-09 | C-01 Partially Supported, Major → Supported; C-09 Contradicted → Partially Supported, Minor |
| 2 | B-03 rated Major | Minor (defence pass) | group_B, 06 | B-03 | severity only |
| 3 | Reciprocity wording implied correlation for any inhomogeneous conductor, although the pairs are only nearly reciprocal | Narrowed; non-ohmic regime at the peaks noted | group_B, 05, 06 | B-04 | no |
| 4 | C-009 cited for the opposite of what it says | Rewritten | group_C, ref_50, 06, citations | C-02 | no |
| 5 | Heating estimate called a lower limit ("at least") | Called an order of magnitude; phonon cooling lowers it | group_D, 06 | D-05 | no |
| 6 | Theory preprint cited without an entry; 4.6° order range not stated | C-013 added; range stated | group_C, 06, citations | C-07 | no |
| 7 | Device 2 said to show scaling data | It shows ρ∥(T) across the field-tuned transition | group_F | F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Grüner 1988), cited under D-02 and D-05 for how density waves are identified; neither verdict rests on it. The paper's Refs. 5, 7 and 54 were not read.
