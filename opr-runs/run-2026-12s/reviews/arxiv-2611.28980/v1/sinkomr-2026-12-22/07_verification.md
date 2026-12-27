# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Rajeev et al., PRL 102, 083001 (2009) | abstract | could not open (full text); the abstract lacks the 6 TW/cm2 figure | — | kept as unverified; C-09 (Minor) does not rest on it for Critical or Contradicted |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records of all seven matched in the lookup (first author, year; titles of C-004 and C-005 compared by hand against markup in the record). Quotations of C-001 to C-006 were matched against the fetched full texts. The formulas behind the C-04 scale check were re-read in C-001 (Gamma proportional to E exp(-pi Eth/E), Eth = sqrt(m Delta^3)/(2 e hbar)) and C-006 (threshold Delta/(2 xi), exponent with pi). The record of C-005 lists a correction that was not read; it supports no Critical, Major or Contradicted finding.

## 2. Numbers

The solid curves of Fig. 3c,f,i are vector paths in the PDF and were fitted directly (page 4 converted to SVG). Data points were digitized separately from a 600 dpi crop.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, 0.56 eV plotted curve | E_th about 44 | 45.7 | fit of E^2 exp(-E_th/E) to the path, rms 0.002; 6.57 gives rms 1.35 | yes, value updated |
| C-05, 0.42 eV plotted curve | "does not match" 7.53 | 4.6 | same, rms 0.024 against 0.42 at 7.53 | yes |
| C-05, 0.38 eV plotted curve | "does not match" 9.02 | 9.3 | same, rms 0.004 against 0.015 at 9.02 | no: 9.02 is close; corrected |
| C-05 rise of 0.56 eV line | 14-fold, 9.14-14.26; 6.57 gives 3.1 | 17-fold, 9.03-14.47; 6.57 gives 3.4 | (14.47/9.03)^2 exp(6.57/9.03 - 6.57/14.47) | yes |
| C-02 free power law, 0.56 eV | E^5.6 | E^5.68 | least squares on 12 points | yes |
| C-03 free power law | E^1.75, E^2.1 | E^1.75, E^2.18; E^2.53 with log weighting at 0.38 | least squares on 9 and 12 points | yes, weighting dependence added |
| C-03 0.38 eV E_th range | -0.5 to 5.5 | -0.1 to 6.1 (uniform); 4.5 to 8.8 (log) | residual within (1 + 4/(n-2)) of minimum | partly; "compatible with zero" removed for 0.38 |
| C-04 Oka scale | 25 / 50 MV/cm | 24.8 / 49.6 | pi x 1.8 / (2 x 11.4 angstrom), doubled for vacuum | yes |
| C-04 Kane scale | 92 / 185 | 92.2 / 184 | pi sqrt(0.45 me) Delta^1.5/(2 e hbar) | yes |
| C-01 gamma_K (Eq. 23) | 2.6-2.9, 1.5, 1.3 | 2.89 (0.62 eV), 2.61 (0.56), 1.54, 1.30; 1.21 at 0.352 | omega sqrt(m* Delta)/(e E/2) | yes; range now written 1.2-2.9 |
| C-01 implied xi | 9.6 and 11.4 angstrom | 9.57 and 11.35 | xi = hbar omega/(gamma_K e E/2) from the top axes | yes |
| D-03 E_p | 54, 210, 312 meV (paper) | 54, 208, 308 | e^2 (E/2)^2/(4 m* omega^2) | yes |
| D-03 E_p/N | 18, 41, 52 meV | 18, 41.5, 51 | division | yes |

## 3. Quotations

All 34 claim texts were matched against the paper's text by `build_claims.py`: 33 exact, E-03 as words only (symbols), none missing. Source quotations were matched as in section 1.

## 4. Consistency

After the changes, `claims.json` was rebuilt from the registry and blocks, and the Appendix A rows of changed claims were updated. No difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (was Unsupported, Critical) | 5- and 6-photon laws are excluded; the 0.56 eV fit has the expected scale; steps sit at Delta/N | partly | verdict lowered to Partially Supported, severity to Major | Fig. 3c,f,i (dashed against solid curves), Fig. 3a,d,g: a narrower statement (not lowest-order multiphoton, consistent with tunneling) stands |
| F-01 (was Unsupported, Critical) | Same, plus frequency dependence | partly | verdict lowered to Partially Supported, severity to Major | Fig. 3 and p. 4: "consistent with nonadiabatic tunneling" survives; "direct evidence" does not |
| C-02 (was Partially Supported, Major) | The sentence claims departure from E^8 and a tunneling fit, not uniqueness | no | verdict lowered to Supported | Fig. 3c: E^8 dashed curve fails and the solid curve (E_th 45.7) follows the points; non-uniqueness is carried by C-04 |
| C-03 (was Unsupported, Major) | The curves do follow the points and fixed-order laws fail | partly | verdict lowered to Partially Supported (severity unchanged) | Fig. 3f,i; "non-perturbative origin" still not confirmed |
| C-05 (Contradicted, was Major) | The main text rests on the plotted fits, which follow the data; SI calls the values effective scales | no | severity lowered to Minor | Fig. 3c,f,i and p. 4; SI Sec. 5, p. 22: main conclusions do not use the quoted numbers |
| C-07 (was Major) | The text says a and b become comparable, not isotropic; SI reports the harmonics | no | severity lowered to Minor | p. 4 and SI Sec. 5, Table I: the paper states the resolved anisotropy |
| D-04 (was Major) | A threshold is the onset of the rise; onsets match 0.62, 0.40, 0.35 eV | partly | severity lowered to Minor | p. 5 and SI Sec. 6 ("observed steps near 0.62, 0.4, and 0.35 eV"), Fig. 3a,d,g |
| D-03 (Major) | Same; with onsets the two-photon offset vanishes and shifts track E_p/N | no | kept Major; block revised, the two-photon offset argument removed | — (field dependence still not measured) |
| B-03 (Minor) | Yield onset and exponent change coincide near Delta/2 | no | verdict lowered to Supported (found while checking D-03) | Fig. 2e and inset |
| F-02 (was Unsupported, Major) | SI toy model shows the frequency structure | partly | verdict lowered to Partially Supported, severity to Minor | SI Sec. 11, Fig. S18: qualitative agreement holds |
| F-04 (was Major) | A closing suggestion in the Discussion | no | severity lowered to Minor | p. 6: no result uses a timescale |
| C-01 (Major) | The SI says gamma_K is an estimate and may shift slightly | yes | none: the text still concludes tunneling from gamma_K < 1 | — |
| C-08 (Major) | SI states the sensitivity limit | yes | none: the main text still uses isotropy as evidence | — |
| E-04 (Major) | Redshift is explained as gap reduction; toy model gives the blueshift | yes | none: the Hubbard results still do not show the blueshift trend | — |
| F-03 (Major) | Steps persist to 0.36 eV and fits follow the data | yes | none: no field evidence identifies tunneling there | — |

The change of C-04 and F-01 from Critical turns on whether "consistent with tunneling" counts as a narrower form of the headline; experts might weigh this differently. Confidence stays Medium.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ratings of C-04, F-01 | see section 5 | group_C, group_F, synthesis, claims.json | C-04, F-01 | yes |
| 2 | Quoted-threshold finding said all three values misfit | 9.02 agrees with its curve; values now 45.7, 4.6, 9.3 | group_C, synthesis, methods | C-05, C-06 | severity only |
| 3 | "Threshold compatible with zero" at 0.38 eV holds only for one weighting | weighting dependence stated | group_C, synthesis | C-03 | yes (section 5) |
| 4 | Threshold positions judged by half height only | onset reading added | group_B, group_D, synthesis | B-03, D-03, D-04 | B-03 yes |
| 5 | Other defence-pass changes | see section 5 | group_C, group_F, synthesis | C-02, C-07, F-02, F-04 | yes for C-02, F-02 |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (the avalanche onset intensity compared in C-09). The leading nonadiabatic correction used in C-06 is recalled, not checked.
