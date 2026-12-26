# Verification log

Done in a fresh context: yes (an agent with the phase files, not the reasoning that produced them)
Web access: yes, limited (some hosts refused by the proxy, publisher pages HTTP 403; these were not retried or routed around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Feng et al. 2007 | metadata | could not open | - | stays unverified; no verdict or severity rests on it |

Valid: C-001 to C-008 (8 sources).

- Records: all 9 entries matched by `verify_citations.py` (first author, year; titles compared).
- C-001, C-002, C-003, C-007, C-008: the recorded quotation was matched in the arXiv full text downloaded for this review. Published versions were not opened.
- C-004, C-005, C-006: abstract re-read from the OpenAlex record; quotations agree. Full text not read, so statements about their content go no further than the abstract.
- No outside source cited in phases 1-6 as evidence lacks an entry in the citations table. Reference-list records checked in Phase 1 only are not used as evidence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-2: calculated/measured AHC | 28; 6 | 28.1; 5.8 | 305/10.85; 63/10.85 | yes |
| I-3, F-05: resistivity ratio | 0.70 | 0.70, 0.70, 0.70 | 54.9/78.2, 67.9/97, 88.3/126.4 | yes |
| I-3, F-09: Δρ/2 and ratio | 0.032, 0.034, 0.023; 3.1-4.2 | 0.031, 0.035, 0.023; 3.1-4.2 | peak-to-peak in Fig. 6(a) 0.062, 0.069, 0.046; 0.129, 0.140, 0.072 over half of these. Figs. 6-7 re-read at 300 dpi | yes |
| F-07 (added here) | 0.23%, 0.21%, 0.08% | same | 0.129/54.9, 0.140/67.9, 0.072/88.3 | yes |
| D-01: Eq. (7) values | 4.4, 8.1, 10.3, 9.1, 5.4, 0.65 | 4.38, 8.06, 10.30, 9.11, 5.43, 0.65 | 11.08 sin(20.66° + 0.52 T) | yes |
| A-03: (002) positions | 44.95°; 4.060 Å | 44.95°; 4.060 Å | 2 asin(1.5406/4.030); 1.5406/sin 22.3°. 3.972 Å gives 45.64°, as the paper says, confirming the wavelength | yes |
| C-02: carrier density | 1.445e28 m^-3 | 1.445e28 | 1/(4.32e-10 × 1.602e-19) | yes |
| C-05: σAHE | 10.8, 0.80, 5.4 S/cm | 10.77, 0.80, 5.42 | ρAHE/ρxx² | yes |
| E-04 | 79% | 79% | 1 − 63/304 | yes |

## 3. Quotations

All 37 claim texts were compared mechanically with the plain-text extraction: 31 exact, 3 as words only (A-04, E-01, G-01), 3 not found (B-02, D-03, F-07). The last three were checked by hand: they are interrupted by an equation block (B-02) or a split AHE superscript (D-03, F-07), and are otherwise verbatim.

## 4. Consistency

`build_claims.py` built `claims.json` from the registry and blocks with no problems. Appendix A was updated by hand for E-06, F-05 and F-09 and `validate_review.py` run afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | The conclusions claim only "consistent with" and "suggests", and the fit is called no direct determination | partly | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major) | Sec. IV p.12 and Sec. III.D p.9 state the narrower form; Fig. 5 shows AHC depends on spin angle, so a possible link stands. Only "directly" fails. The rubric reserves Critical for a claim with no supported narrower form |
| D-03 | The wording is already hedged | no | none; answered with evidence | - (p.4 neutron trend against the model above 133 K is not reconciled) |
| E-05 | Lattice expansion, domains and canting explain the gap (p.10, p.5) | no | none; answered | - (abstract still claims support for the measured changes) |
| F-07 | Temperatures "do not coincide exactly"; only a suggestion (p.12) | no | none; answered with evidence (PHE/ρxx falls) | - |
| F-08 | Only says anisotropy evolves alongside the AHC (Sec. IV) | no | none; answered | - (that is the narrower form; hence Major) |
| G-01 | Calculations do establish the symmetry rule | yes | none | - |
| F-05 | The angular data may be the 6% film, and the claim concerns sign and temperature shape | partly | severity lowered (Major to Minor) | p.9: 6% film has lower ρxx; Fig. 7(a) and p.11: the claim states no absolute scale. It stands for the specimen measured; naming it is a clarification |
| F-09 | The paper's arguments use only sign and temperature dependence | no | severity lowered (Major to Minor) | p.11 claim wording and p.12 use no absolute amplitude; a scale factor changes no conclusion. The unexplained mismatch stays as a finding |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 rated Critical although the review itself states a narrower form that stands | Partially Supported, Major; no Critical finding remains | group_E.md, 06_synthesis.md, claims.json | E-06 | yes |
| 2 | F-05 and F-09 rated Major although the claims' conclusions survive with a clarification | Minor | group_F.md, 06_synthesis.md, claims.json | F-05, F-09 | severity only |
| 3 | E-03 said the energies put an intermediate angle above both Γ4g and Γ5g; they imply above Γ4g or below Γ5g | wording fixed | group_E.md, 06_synthesis.md, 00_extraction.md | E-03 | no |
| 4 | I-3 omitted that p.9 reports a lower resistivity for the 6% film | added | 06_synthesis.md, group_F.md, 05_methods.md | F-05 | no |
| 5 | Replies from the paper not stated in Major blocks | added | group_D.md, group_E.md, group_F.md | D-03, E-05, F-07, F-08 | no |

Final sweep: no source was marked as an error, so none needed removing.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Feng et al. 2007): the bulk lattice parameter and magnetization behaviour the paper takes from it (context for A-02, A-03, A-04). C-004, C-005 and C-006 were read as abstracts only.
