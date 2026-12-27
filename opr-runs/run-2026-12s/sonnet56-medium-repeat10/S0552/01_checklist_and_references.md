# Checklist and references

## A. Checklist
| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, analysis details and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do TN, gap, transition fields and temperature ranges agree between text, figures and abstract? | C-CONSISTENCY | Secs. III-VI, Figs. 4, 5, 9 |
| P-3 | Do the figures show what the text says (splittings, plateaus, peaks)? | C-CONSISTENCY | Figs. 3, 4, 6, 8 |
| P-4 | Are derived numbers reproducible (theta/TN, gaps, fractions)? | C-CONSISTENCY | pp.3-5 |
| P-5 | Is there a comparison where an effect should be absent (paramagnetic spectra, other sites)? | C-CONTROLS | Figs. 4, 6 |
| P-6 | Are ordinary alternatives (site inequivalence, powder anisotropy, SRO/freezing, smoothing) tested? | C-CONTROLS | Secs. III-VI |
| P-7 | Does each headline have evidence in proportion, ideally a second method? | C-EVIDENCE | abstract |
| P-8 | Are abstract and summary no stronger than the results? | C-EVIDENCE | abstract, Sec. VII |
| P-9 | Are fits, smoothing and interpolation described and robust? | C-PROCESSING | Figs. 2, 7, 8, 9 |
| P-10 | How many samples/batches; is scatter consistent with error bars? | C-STATISTICS | Sec. II |
| P-11 | Do quoted quantities carry uncertainties and are calibrations given? | C-UNCERTAINTY | gaps, theta, TN, Hc |
| P-12 | NMR order: does the line split or broaden across the claimed TN, with the same site resolution below and above? | ad hoc (NMR); benchmark C-003 | Figs. 2, 4, 6 |
| P-13 | Is a power law or gap established over an adequate temperature window inside the ordered phase? | ad hoc (NMR T1); benchmark C-003 | Figs. 3, 5, 7 |
| P-14 | Does a claimed magnetization plateau show as a minimum of dM/dH? | ad hoc (magnetization); benchmark C-004 | Fig. 8 |
| P-15 | Is a supersolid assignment supported by spectra resolving the spin structure? | ad hoc (frustrated magnetism); benchmark C-003 | Sec. III, VI |

Techniques with ad hoc items: 31P NMR spectra, 31P T1, NMR-inferred magnetization, supersolid identification. No core card was dropped; the randomization/blinding part of C-CONTROLS does not apply.

## B. Reference triage
Record check: verify_citations.py on 38 references with a DOI located through Crossref in this run.

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| 39 | sole support for linear-T supersolid comparison; also Rb2Co2(SeO3)3 plateaus | III.B, VI | matches | none | high |
| 41 | sole support for gapless-supersolid consistency | VI | matches | none | high |
| 37 | synthesis and crystal structure | II | not checked ("to be published", no identifier) | - | high |
| 38 | sole support for SRO in quasi-2D systems | III.B | matches | none | medium |
| 40 | sole support for dome-like TN | IV.A | matches | none | medium |
| 15 | 2/3 plateau rarely seen (with 42); QSL background | VI | matches | none | medium |
| 42 | 2/3 plateau rarely seen | VI | mismatch: record authors are Momoi, Sakamoto, Kubo; paper prints "Momoi T and Totsuka K" | none | medium |
| 30 | bilayer dimer comparison | I, VI | matches | none | medium |
| 43 | Rb2Co2(SeO3)3 plateaus | VI | not checked (no matching record located) | - | low |

Background, low priority. Records match: 1-3, 5-9, 11, 13, 14, 16-28, 31-35. Mismatch: 10 (the cited locator Nat. Commun. 15, 7110 resolves to Seifert et al., "Spin-Peierls instability of the U(1) Dirac spin liquid", which has a publisher correction, not to the authors printed). Not checked (no record located): 4, 12, 29, 36.

Incomplete citations: ref 37 is "to be published". The structure of the compound has since appeared in print (below).

Relevant work not cited:
- C. Yin et al., Cryst. Growth Des. 26, 7247 (2026), doi:10.1021/acs.cgd.6c01028: single crystals, magnetization and aligned-crystal 31P NMR of this compound (abstract read).
- Inorg. Chem. (2026), doi:10.1021/acs.inorgchem.6c01962: synthesis, structure, susceptibility and heat capacity of this compound (abstract read).
A reader would expect both, since they report the same compound and bear on the magnetization and ordering claims.
