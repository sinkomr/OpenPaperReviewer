# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the sources, not the reasoning behind them; same model as the review)
Web access: yes (the publisher page of the paper and some hosts refused requests; not worked around)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Erratum to the paper's ref. [39] | metadata | could not open (record only; content not read) | none | entry added as unverified; no claim or finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013 (12 sources). Records looked up with `verify_citations.py`: 13 of 13 match.

How checked: recorded quotations of C-001, C-002 and C-003 were found in the arXiv copies Phase 4 saved; those of C-004, C-006 to C-011 and C-013 in abstracts fetched again from the recorded records (C-005 agrees apart from mathematical markup). Published versions of the arXiv-read sources were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 offsets from the minima | 0.44, 0.61 eV | 0.441, 0.605 eV | 0.476-0.035; 1.018-0.413 (digitization rerun) | yes |
| E-02, I-1 n-p difference | 0.16-0.19 eV | 0.16, 0.19 eV | minima; steepest slopes 0.577-0.384 | yes |
| E-03 sign | p lower by 0.15 eV | same | Phi(n)=Phi(ox)-0.45, Phi(p)=Phi(ox)-0.60; Phi(p)-Phi(n)=-0.15. Fig. 9(a,b) viewed again: minima 0.03/0.48 and 0.41/1.01; Fig. 9(d) draws EF(n) above EF(p) | yes |
| F-02 photo-hole density | at most 1e4 cm^-2 | 1e4 cm^-2; ratio 3e-12 | 1e19 x 1e-3 x 1e-12; /3e15. 1e19 photons of 5 eV = 8 W/cm^2 | yes (inputs are assumptions) |
| E-06 intrinsic density at 643 K | 1e13 to 1e14 cm^-3 | 1.0e13, 4.3e13, 1.2e14 | ni(300)=3.5e17 exp(-0.620/0.02585)=1.34e7; T^1.5 and exponential factors for Eg 1.2, 1.34, 1.23 eV (band parameters from recall) | yes |
| E-05 carriers needed | factor about 20 of intrinsic | about 14 per side | exp(0.15/0.0287)=186 = product; square root 13.6 | no, corrected |
| B-05 kinetic energy, thickness | 35 eV; 0.05 nm | 34.9 eV; 0.035-0.055 nm | 170-130.6-4.5; -L ln(1-6/90), L 0.5-0.8 nm | yes |
| F-09 film heights | 3-7 layers | 3, 5, 7 | C-013 abstract | yes |
| F-01 concentration ratio | about 7 | 6.9 | 2.4e18/3.5e17 | yes |

## 3. Quotations

All 46 claim texts were matched against the plain paper text: 42 exact, 3 as words only (B-05, D-06, D-10), 1 not found (D-03). The four were checked by hand: each is verbatim; the differences are a line-break hyphen (D-03), a page number inside the sentence (D-06) and symbols (B-05, D-10). Shorter quotations inside blocks were not all matched mechanically.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` when the phase started. After the corrections `claims.json` was rebuilt from the blocks and the appendix rows updated.

## 5. Defence pass

Each severity was rated again on the rubric's tests; none changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical) | The equation is a magnitude: 0.15 eV stands whichever surface is higher | partly | answered with evidence: the text compares it with the signed 1.29 eV (Fig. 9(c)), draws EF(n) above EF(p) (Fig. 9(d)) and argues from a "lower EFp" (p. 25). An unsigned difference supports neither retained type nor the transport argument, so no narrower form of the headline stands | — |
| F-02 (Critical) | The mechanism was established on InP(100) [12] and formulated in [23] | yes | none: [12] was read as an abstract that asserts it; [23] gives the concept, not the size; nothing is measured here | — |
| F-03 (Critical) | Transport follows chemical-potential gradients [1]; p. 19 says only "highly likely" | yes | none: [1] concerns evaporation-driven group-III material; the Abstract states the origin without hedge | — |
| F-05 (Critical) | A finite difference in Fermi level was measured | yes (E-02 is Supported) | none: the claim is that it influences transport, which is not measured, and its sign contradicts the model | — |
| A-04 (Major) | Video V2 is the control, and p. 7 says surroundings stay featureless without UV | partly | answered in the block: V2 was not available and no p-type UV-off test is described | — |
| B-02 (Major) | Fig. S4 shows n-type after cooling, without nanodroplets | yes | none: not available and not cited in the text; shown images stop near 180 C | — |
| D-03 (Major) | New droplets appear on cooling only on p-type, over a thin layer: layer plus island | partly | answered in the block and reworded: no nucleation on a layer or critical thickness is shown | — |
| D-10 (Major) | Offered only as "most likely", a schematic | partly | answered in the block: later sections use transport unhedged (Sec. 3.4, Sec. 4) | — |
| D-11 (Major) | "This qualitative description suggests" | no | answered in the block: p. 25 states the greater outflow as fact | — |
| E-04 (Major) | Any finite difference shows some memory of doping | partly | answered in the block: retained types require n above p under the paper's assumptions | — |
| E-05 (Major) | Phosphorus-rich evaporation plausibly removes dopants too | yes | none: not measured; pinning not considered | — |
| F-01 (Major) | The paper says the role of doping type or concentration "is not obvious" (pp. 19-20) | no | answered in the block: Abstract and Sec. 4 ignore the caveat | — |
| F-04 (Major) | The argument needs only that the two differ | yes | none: it names the p-type level as the lower | — |
| F-06 (Major) | The wording is "could influence" | yes | none: "experimental proof" of an influence of conductivity type still needs type isolated | — |

Contradicted verdicts not listed above: B-07 holds (the paper itself reports SK-like growth of In on p-type InP, so "FM mode for In on InP" conflicts with it); E-06 holds (more than 1000-fold margin); F-09 holds, with confidence lowered because the outside source was read as an abstract.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 cited In2O3 and clean InP work functions as agreeing with the sign convention; the oxide on the flat areas is not In2O3 | removed; added the signed 1.29 eV comparison and lateral-field distortion [C-001] | group_E, synthesis | E-03 | no |
| 2 | E-04 block said type "not determined" under a Contradicted verdict without saying why | reasoning and summary made explicit | group_E, synthesis, claims.json | E-04 | no |
| 3 | E-05 factor 20 | about 14 per side | group_E | E-05 | no |
| 4 | B-05 and synthesis treated mean free path as sampling depth | wording corrected | group_B, synthesis, claims.json | B-05 | no |
| 5 | p-type nanodroplet onset: b2 faint dots not dated | about 178 C added | group_B, synthesis | B-02 | no |
| 6 | D-03 said the morphology does not set p-type apart | reworded: droplets forming on cooling are seen only on p-type | group_D, synthesis, claims.json | D-03 | no |
| 7 | Hedges and caveats of the paper not addressed | added | group_A, group_D, group_F, group_B | A-04, D-10, D-11, F-01, B-07 | no |
| 8 | F-09 High confidence with an abstract-only source | Medium; paper p. 14 added | group_F, synthesis, claims.json | F-09 | no (confidence only) |
| 9 | Appendix B author strings garbled ("et al. or sole author") | rewritten | synthesis | none | no |
| 10 | Erratum DOI cited in triage without a citations entry | C-012 added, unverified | citations.json, synthesis | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (that an erratum exists for ref. [39]); no verdict rests on it.
