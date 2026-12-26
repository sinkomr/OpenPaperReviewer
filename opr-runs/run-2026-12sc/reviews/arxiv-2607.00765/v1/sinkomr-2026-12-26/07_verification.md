# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error. Valid: C-001 to C-014 (14 sources).

- Records: looked up by identifier. 13 matched. C-005 differed only in year (arXiv 2023, published 2025); its published DOI, 10.1103/qt3v-yypc, was found in Crossref and entered as the identifier. The DOI assigned in Phase 1 (10.1103/PhysRevB.111.245417) does not exist.
- Quotations: those of the 13 full-text sources were matched mechanically against the downloaded text. The C-012 quotation was matched against the OpenAlex abstract.
- Rereadings: C-004 (k_B T_F, lambda(0), xi, crossover passage), C-010 (Tc within 15 % with carrier density rising), C-001 (F = 45.8 T, m* = 0.15). The other sources were not reread beyond their quotation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, E_F | 37, 57, 35 meV | 36.9, 56.9, 34.7 meV | hbar^2 (2eF/hbar) / 2m*, F = 22, 54, 33 T | yes |
| E-07, E_F/Delta | 270-440 | 269-441 | Delta = 1.76 k_B 0.85 K = 0.129 meV | yes |
| E-08, Tc/T_F | 2e-3 | 2.1e-3 | 0.85 K x 0.0862 meV/K / 35 meV | yes |
| E-09, stiffness scale | 80 K | 80 K | 2.2 hbar^2 a / (4 mu0 e^2 lambda^2 k_B), a = 15 nm, lambda = 1.6 um; formula itself not checked | yes |
| D-06, hbar/(k_B tau) | 13-270 K, span about 20 | 13, 127, 268 K; 268/13 = 21 | hbar n e^2 rho / (m* k_B); inputs rechecked on Fig. 1c,d | yes |
| D-06, spans | 865, 70 | 865, 74 | 3.2e20/3.7e17; 5.2/0.07 | yes |
| B-05, n from F = 33 T | 1.1e18 cm^-3 | 1.07e18 | (2eF/hbar)^1.5 / 3 pi^2 | yes |
| B-04, n from F = 54 T | 2.2e18 | 2.24e18 | same | yes |
| C-02 to C-05, masses from inset traces | 0.17-0.19, 0.19, 0.27-0.31, 0.23-0.27 | 0.068, 0.116, 0.18, 0.08-0.11 over the whole field ranges | see below | **no** |

**The mass refit was wrong in its conclusion.** Paths were extracted again with `pdftocairo -svg`, axes calibrated on the tick marks, and each temperature's trace analysed two ways: FFT peak amplitude, and least-squares scaling of the lowest-temperature trace. Both used B = 2/(1/Bmin + 1/Bmax).

| Crystal | Quoted | Scaling, whole range | FFT, whole range | Higher-field windows |
|---|---|---|---|---|
| High purity | 0.069 | 0.066 | 0.068 | 0.17-0.33 (poor fits) |
| Disordered | 0.11 | 0.105 | 0.116 | 0.15-0.21 |
| Ca | 0.18 | 0.168 | 0.184 | 0.23-0.33 |
| (Y,Nd) | 0.11 (legend 0.10) | 0.085 (0.111 to 1/B = 0.3) | 0.076 | 0.23-0.27 |

The earlier values came from fitting at the field of single extrema. They are correct as a measure of window dependence, but the statements that the masses "do not follow from the traces" and that the Fig. 2f points decay more slowly than the traces were false: the whole-range amplitudes reproduce those points.

## 3. Quotations

All 43 claim texts were matched with `build_claims.py --paper`: 40 exact, E-08 matched on words only, B-01 and B-03 not matched (page break; hyphenation). The three were checked by hand and are verbatim. Quotations of the paper elsewhere in the review were not checked separately, except those behind Critical and Major findings.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after the changes. `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | 0.069 is what the FFT analysis of the data gives | no | verdict lowered to Partially Supported; severity Major to Minor | p. 3, Fig. 2b,f: the value is reproduced from the inset. No conclusion rests on it; the smaller Fermi surface rests on F (p. 3, Fig. 2e) |
| C-03 | Same | no | Contradicted to Partially Supported; Major to Minor | p. 3, Fig. 2a,f: traces give 0.105-0.116 and the plotted points. Only the unstated window remains |
| C-04 | Same, and heavier than disordered | no | Partially Supported to Supported; Major removed | p. 4, Fig. 2c,f: 0.18 reproduced; ratio to disordered holds at a common window |
| C-05 | Same | no | Unsupported to Partially Supported; Major to Minor | p. 4, Fig. 2d,f: about 0.1 reproduced. No conclusion rests on it |
| E-07 | "Moderately larger"; p. 5 also expects a short coherence length | yes | answered with evidence (larger masses do not rescue it) | - |
| E-09 | Hedged ("suggest", "may reside"); stiffness could fall far enough in dirty crystals; p. 5 threshold argument | partly | answered with evidence; stays Critical | - |
| D-01 | Zero resistance at the known Tc; ac-susceptibility points for disordered and high-purity crystals (Fig. 4b) | yes, in D-01 | none: nothing for Ca or (Y,Nd), no volume fraction | - |
| D-06 | p. 1 takes resistivity as the measure of scattering | yes | none: the span as written needs narrowing | - |
| E-04 | p. 5 also compares layered nitrides [32,33] | no | block corrected; verdict kept, two cases are not a survey | - |
| E-05 | Hedged ("suggests") | yes | none | - |
| E-08 | Coherence length 15 nm against 19 nm spacing [12]; p. 5 mentions short coherence length | yes, but one alternative was wrong | removed "from disorder" as an origin of the short length; verdict kept | - |
| E-10 | "Can be" weakly sensitive, given enough paired carriers | yes | none | - |
| F-01 | A narrower statement of insensitivity stands | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Main problem "effective masses do not follow from the traces" was false | Removed from summary and main problems (old I-4; old I-5 is now I-4); one Minor point on the unstated window; blocks rewritten; methods Topic 3 and P-10 corrected | group_C, 05, 06, claims.json | C-02 to C-05 | yes, all four |
| 2 | E-04 said SrTiO3 was the only comparison | Added layered nitrides | group_E, 06 | E-04 | no |
| 3 | E-08 gave disorder as a likely origin of the short coherence length | Removed | group_E | E-08 | no |
| 4 | E-09 did not address dirty-limit reduction of the stiffness | Added scaled estimate (about 6 K, still above Tc) | group_E, 06 | E-09 | no |
| 5 | C-005 identifier was the preprint only | Published DOI entered | citations.json | D-01, E-07 | no |

Final sweep: no source is marked as an error. A search of the phase files found no remaining use of the withdrawn mass statements. The checklist item P-15 still asks the question; its answer (window not stated) stands.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among cited sources (C-012 at abstract level). Not sources: the Emery-Kivelson stiffness formula and the dirty-limit relation are used from recall (E-09, E-10), as the synthesis states.
