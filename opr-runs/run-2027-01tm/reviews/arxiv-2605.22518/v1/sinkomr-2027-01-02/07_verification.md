# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). The record lookup matched all 9. The quotations of C-001 to C-008 were found in the arXiv texts by a normalized string match; C-009 was re-read as an abstract from Europe PMC (online 18 May 2026; the abstract states the reversal and the magnetic-injection model, and no light polarization).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-2 | A1 ×3.8, C ×4.5 | 3.84, 4.5 | 0.865/0.225; 0.149/0.033 (Fig. S3b) | yes |
| C-06 | lines reach zero near 5 µJ | 5.2 (A1), 5.6 (C) | straight line through the drawn end points | yes |
| E-02, E-03 | a = −0.092, c = −0.021 ps, τ = 0.226 ps | −0.093, −0.021 ps, 0.22 ps | own digitization of Fig. 2d, least squares D = aS + c dS/dt | yes |
| E-02 | 17%, 42 fs | 17%, 42 fs | (1−0.092)/(1+0.092) = 0.83; d = −2c | yes |
| D-04 | Fig. 1g keeps 0.65–0.71 at 61 K | 0.67–0.75 | own digitization, 1.7 V/cm subtracted | yes, range widened to 0.65–0.75 |
| D-04, synthesis | Fig. 1g β 0.25–0.36 | 0.30, 0.39 | fit with T_N = 68 K, 40–67 K | roughly; now 0.25–0.4 |
| synthesis | A1 = 0.13 at 61 K, set against Fig. 2e | 0.24 (S4d, Fig. 2e), 0.13 (S4b) | digitized points over 40 K values | no: two series were mixed; both now given |
| D-03, D-05 | SHG β about 0.33 | 0.32, 0.34 | slope of √I against T_N − T, Fig. 1d, no background removed | yes |

## 3. Quotations

All 37 claim texts were matched against the paper by the claim check: 34 exact, 3 as words only (A-01, C-04, F-02: symbols and numbers), none missing. Those three are not Critical or Major.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the validator compares it with the synthesis. One inconsistency between the D-04 block and the synthesis (A1 at 61 K) is listed above.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (was Critical) | Fig. 2a shows the circularly pumped trace for both domains, and it matches the reversal of both parts | no: dismissed as too coarse | verdict lowered to Supported; severity removed | Fig. 2a with Fig. 2d. The negated domain 2 trace is close to RCP (rms 1.0 V/cm), not LCP (2.8), and crosses zero with RCP. This assumes one helicity for both domains, as the text on p. 2 implies; kept as a caveat |
| C-02 (was Major) | The 75 K scan already shows that the optics give no helicity-odd signal, and C does not follow A1 | partly | verdict raised to Supported | Fig. S2b (own fit: sin2φ 0.008 ± 0.015 against 0.78) and Figs. 2c, S4a,b. A pump artifact of the needed size would show there, short of a waveform coincidence |
| E-02 (was Major) | Same; the required delay is large for a waveplate | no | verdict raised to Supported; caveat kept | Fig. S2b. The claim says "further supporting", which the data and the null allow |
| E-03 (was Major) | c/a is reproduced and the artifact is bounded | partly | severity lowered to Minor; blocked-by removed | Figs. 2d, 3c, S2b: the value stands under the paper's model; what is missing is its uncertainty's origin |
| D-05 (was Critical, Contradicted) | A1 and C come from the same scans, so run conditions cannot explain their difference; the HWP series agrees | no | verdict changed to Partially Supported; severity lowered to Major | Figs. 2c, S4a–d. The angle-scan terms do differ; only the step from those terms to the currents is in doubt because of Fig. 1g |
| D-04 | Two angle-scan series agree; Fig. 1g was a different run | partly | none (Contradicted, Major); reply added to the block | — |
| D-06 | The sentence is hedged ("can be attributed") | yes | none (Major): it is the link from unequal exponents to the assignment | — |
| C-06 | Heating or a calibration not described could account for the slope | yes | none (Major) | — |
| G-02 | The works are simultaneous, CrSBr is a device measurement, and no circular shift current is reported there | yes | none (Major): the priority clause still needs narrowing | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2a was said not to fix the sign of the helicity-odd term; a non-reversing signal was said to reproduce all data | Own comparison of Figs. 2a and 2d added | group_C, synthesis | C-01, C-03 | yes: C-03 Unsupported/Critical to Supported |
| 2 | The null in Fig. S2b was not used against the pump artifact | Bound added | group_C, group_E, 05_methods, synthesis | C-02, C-04, E-02, E-03 | yes: C-02, E-02 to Supported; E-03 to Minor |
| 3 | "Display offsets entered A1" was offered as a hypothesis. The 70–79 K curves of Figs. 2c, S4a and S4c coincide, and offsets cannot change the A2, C nonlinearity | Hypothesis removed | group_C, group_D, 05_methods, synthesis | C-06, D-04, D-05 | no |
| 4 | Fig. 2e's A1 is the HWP fit (S4d); the QWP fit (S4b) falls faster. The two were mixed | Both stated; figure redrawn with both | group_D, synthesis, figures/temperature_conflict.png | D-01, D-04 | no |
| 5 | The temperature finding was rated Critical although a narrower statement stands | Re-rated | group_D, synthesis | D-05 | yes: Contradicted/Critical to Partially Supported/Major |
| 6 | The 15 K versus 40 K difference in the helicity signal was listed as unexplained; the difference varies steeply near 0 ps | Dropped | group_C, synthesis | C-02 | no |

| 7 | (After the fresh-context pass, by the main review context.) Row 1 raised C-03 to Supported. The paper does not state the helicity of Fig. 2a, and Fig. 1f shows the two domains mirror each other only to about 1.6 V/cm rms under linear pumping (own digitization), comparable to the margin used | C-03 set to Partially Supported, Major, Medium; issue I-4 added | group_C, synthesis | C-03 | yes: Supported to Partially Supported/Major; this change was not re-checked in a fresh context |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-009 was read as an abstract only, and C-001 to C-008 as arXiv versions.
