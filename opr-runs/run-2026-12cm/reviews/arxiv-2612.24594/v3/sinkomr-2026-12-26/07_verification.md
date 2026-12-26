# Verification log

Done in a fresh context: yes
Web access: yes (only identifier lookups in this phase; sources were read from the copies opened in Phase 4)

## 1. Sources

Record lookup (verify_citations.py): the 11 entries present at the start all match. Two notices on the paper's references, named in the synthesis but missing from the table, were added after a DOI lookup (C-012, C-013). Recorded quotations of C-001 to C-007 and C-009 were matched mechanically in the opened copies.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Kaindl et al. 2008 | full_text | error | unsupported | cited for the 3D detailed-balance relation, but its Eq. 10 is the 2D Saha equation; attribution removed from E-01 and E-02, relation marked as textbook |
| C-008 | Pascual et al. 1977 | metadata | could not open | — | stays unverified; not retried |
| C-010 | Pascual et al. 1978 | metadata | could not open | — | stays unverified; not retried |
| C-011 | Camassel et al. 1979 | metadata | could not open | — | stays unverified; not retried |
| C-012 | Erratum to ref. 2 | metadata | could not open | — | record found; text not opened |
| C-013 | Erratum for ref. 12 | metadata | could not open | — | record found; text not opened |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-009 (7 sources). One wording attached to C-006 ("Mott densities depend strongly on temperature and on the screening model") went beyond what the source states and was replaced by what it reports (1s-2p resonance above the Mott density).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, B-04 | 2.27 meV; Ry 3.03 meV | 2.275; 3.033 | 4.1357 x 0.55; x 4/3 | yes |
| E-01 | 3.4 (2.6-4.3); 1.6 (0.9-2.5) meV | 3.42 (2.64-4.33); 1.64 (0.88-2.49) | weighted refit of four Fig. 4b points, prefactor T^0 and T^1.5, range at chi2 + 1 | yes |
| E-02 | 7e3 s^-1; about 12 K | 7.0e3; 11.7 K | 9e-8 x 2.415e15 (mu T)^1.5 exp(-E_b/kT), mu = 1 | yes |
| B-08 | Bohr radius 2.1 nm; threshold 1.9 and 0.8 kV/cm | 2.09; 1.85 and 0.83 | a = 1.44/(2 eps E_b); E_b/(8 e a) | yes |
| B-08 | field inside 0.7 kV/cm | 0.70 if 4 kV/cm is incident; 2.19 if transmitted | 4 x 2/11.5; 4 x 11.5/21 | no: the paper words it as the transmitted field; corrected |
| C-02 | Debye estimate 2.6e17 cm^-3 | 2.6e17 arithmetically, but the gas is degenerate at 3 K | Fermi-Dirac screening, kappa a = 1.19, masses 0.8 and 4.3: 1.07e18 (eps 111), 2.9e16 (eps 50) | no: wrong regime; replaced |
| C-02 | 1.7e18; 3.9e17 | 1.71e18; 3.9e17 | (0.25/a)^3; 4.6e16 x 52.4/6.2 | yes |
| F-02 | 26 K Saha 0.09-0.59 (mu 3 to 0.3) | 0.09-0.59 | two-component Saha at 4.6e16 | yes; band masses (mu 0.68) give 0.39 |
| F-01 | bound fraction 0.61 at 500 ps | 0.61 | 2.7/(2.7+1.7) | yes |
| C-01 | 4.7e16 cm^-3 | 4.68e16 | 6.2e-6 x 0.75/(3.10 eV) / 2 um | yes |
| D-03 | log-log slope 0.91 | 0.910 | fit of four maxima | yes |
| B-09 | 50-70 meV | 51 and 69 | 3.10 - 3.049, 3.10 - 3.031 | yes |
| D-04 | slope 2, 1.33, 1 | same | (2n/e)/(1+2X/e) | yes |

Fig. 4e was looked at again: the map is above the measured symbols at every temperature.

## 3. Quotations

All 41 claim texts were matched against the paper's text: 24 exact, 5 as words only, 12 not matched because the text extraction moves subscripts and symbols. The 17 not exact (B-03, B-06, B-09, B-10, B-11, C-02, C-03, C-04, D-01, D-02, D-03, D-06, D-07, E-01, E-02, E-04, E-05) were compared by eye with the layout extraction; no wording or location error was found. Quotations in the synthesis ("at each investigated temperature", p. 12; about 3 meV, p. 3-4) are present.

## 4. Consistency

claims.json was built from the registry and blocks. build_claims.py reports no problem. No verdict, severity or confidence differed between the blocks and the synthesis table before the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The resonance grows as the Drude weight falls and fades on warming | yes, I-1 | none | — |
| B-02, B-03 | 2.3 and 3 meV are of one order; literature energies are quoted to 1 meV | yes: the peak position is far sharper than the difference and impurity capture is untested | none | — |
| B-04, B-06 | The values follow from the assignment | yes (blocked by B-02) | none; B-06 sum-rule wording corrected | — |
| B-08 | The control was done and the effect is slight (p. 6) | yes, once the field is taken as transmitted: the estimate is near or above threshold | none; estimate corrected | — |
| C-02 | Fig. 4e draws the Mott density far above the data, and the resonance persists and grows linearly to the top fluence (Fig. 3a,b) | yes: the line has no inputs, persistence also occurs above the Mott density [C-006], and estimates bracket the densities | none; estimate redone | — |
| E-01 | Thermal dissociation is also shown by the rate size and by the loss of the resonance (Fig. 4b-d) | partly | severity lowered Major to Minor | p. 11, Fig. 4b (rate rises about 7-fold from 3 to 20 K) and p. 11-12, Fig. 4c,d (resonance lost). With a caveat on the energy match, thermal dissociation stands; the closing summary (p. 12-13) does not use the activation energy. Verdict unchanged |
| F-01 | A Drude term is plain at 500 ps and the probe effect is small (p. 6) | yes: the control is not supplied and the field may exceed threshold | none | — |
| F-02 | Fig. 4e shows the gap at every temperature, and band masses reproduce it | the stated reason (unstated masses) was weak | reason replaced by the probe and assignment dependence; blocked by F-01, B-02; verdict and severity unchanged | — |
| F-03 | Hot carriers are themselves nonequilibrium | no; the review had offered them against the claim | reason rewritten; blocked by F-02; verdict and severity unchanged | — |
| F-05 | The model follows all traces | yes (misses; assignment) | blocked-by changed from F-03 to B-02: the departure from equilibrium does not bear on this claim, the assignment does | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Probe field treated as incident; the paper describes the transmitted field | field inside given as about 2.2 kV/cm (0.7 if incident); "margin small to moderate" replaced | group_B, group_F, synthesis | B-08, F-01, F-02, F-03 | no |
| 2 | Mott estimate used non-degenerate Debye screening for a degenerate gas | Fermi-Dirac screening estimates and range | group_C, synthesis | C-02 | no |
| 3 | C-004 cited for a 3D relation | marked textbook; C-004 status corrected | group_E, methods, citations | E-01, E-02 | no |
| 4 | E-01 rated Major | Minor, moved to section 4 | group_E, synthesis | E-01 | severity Major to Minor |
| 5 | F-02 rested on unstated masses although the paper's map and band masses show the gap | reason and blocked-by revised; issues regrouped (I-2 now holds F-01 to F-03; F-05 in I-1) | group_F, synthesis | F-02, F-03, F-05 | no |
| 6 | Sum rule said to bound f from both sides | lower bound only | group_B | B-06 | no |
| 7 | Conversion of fitted coefficients by mu stated ambiguously | two-body coefficients divide by mu | group_D | D-06 | no |
| 8 | D-02 summary claimed an unchecked time for the 40% value | removed | group_D | D-02 | no |
| 9 | Notices on refs. 2 and 12 had no citation entries | C-012, C-013 added | citations, synthesis | — | no |
| 10 | C-006 wording beyond the source | replaced | group_C, ref_29 | C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The only source error (C-004) is corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008, C-010, C-011 (the paper's refs. 20, 21, 23): the absorption-spectroscopy values, including the 2 cm^-1 figure (A-02); no adverse verdict rests on them alone. C-012, C-013: that refs. 2 and 12 carry errata; no claim depends on this.
