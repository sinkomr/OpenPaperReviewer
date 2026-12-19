# Verification log

Done in a fresh context: no (single agent run, no sub-agent tool used; the checks below were made by the same agent that wrote the review, so they are weaker than an independent check)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Itoh et al., J. Lumin. 133, 149 (2013) | metadata | could not open | none | stays unverified; named only as an uncited relevant work (Phase 1) |
| C-016 | Erratum to ref. 37 (Wang 2025) | metadata | could not open (publisher page refused by the proxy) | none | stays unverified; no verdict depends on it |
| C-019 | Publisher Correction to ref. 51 | metadata | could not open | none | stays unverified; no verdict depends on it |
| C-020 | Publisher Correction to ref. 31 | metadata | could not open | none | stays unverified; no verdict depends on it |

Valid: C-001 to C-014, C-017, C-018 (16 sources). Of these, C-001, C-002 and C-003 were read in full text and the others at abstract level. For C-004, C-007 and C-009 the abstract does not contain the value the paper cites (5.88 nm/ps, the 100 cm-1 boundary, 32 cm-1); the review says so and rates those citation checks "Could not access". `verify_citations.py` matched all 20 records by first author and year, and by title where the reference gave one. One slip found and corrected: in a draft of `citations.json` I had written a first-author string for C-013 that is not the author of that paper (the paper is by Thomsen et al.). It was replaced before the final run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 7; B-07 | q(009) = 2.252 Å-1 | 2.2520 | 2π × 9 / 25.11 | yes |
| E-01 | f = 1.397 THz | 1.3968 ± 0.026 THz | 1 / 715.9 fs; error 13.2/715.9 | yes |
| B-07 | Δc/c = 0.049%, Δc = 0.0123 Å | 0.0488% (± 0.009%), 0.01226 Å | Δq/q = 1.1e-3 / 2.252; × 25.11 Å | yes |
| B-04 | Vs = 6.67 nm/ps; 6.25 with 16 ps; 13% above 5.88 | 6.667; 6.25; 13.4% | 100/15; 100/16; (6.667 - 5.88)/5.88 | yes |
| E-03 | acoustic fundamental about 29 GHz | 29.4 GHz | 5.88 nm/ps / (2 × 100 nm) | yes |
| A-08 | instrument response about 32 fs | 32.4 fs | sqrt(30² + 10² + 7²) | yes |
| E-09 | 26.6 degrees = 53 fs | 52.9 fs | 715.9 fs × 26.6/360 | yes |
| E-01, E-02 | τ/T = 0.575; Lorentzian width 0.77 THz | 0.575; 0.773 THz | 411.8/715.9; 1/(π × 0.4118 ps) | yes |
| Topic 3 | window resolution about 0.29 THz | 0.286 THz | 1 / 3.5 ps | yes |
| E-04 | 46.6 cm-1 | 46.60 cm-1 | 1.397 THz / 29.979 GHz per cm-1 | yes |
| E-04 | graphite 1.29 THz; MoS2 0.96 THz | 1.289; 0.959 | 43 and 32 cm-1 × 29.979 GHz | yes |
| C-02 | SHG amplitude drop 14% for intensity change -0.26 | 13.98% | 1 - sqrt(1 - 0.26) | yes |
| Topic 4; D-05 | -0.6 corresponds to about 41 K | 41.5 K | static intensity 11.5 at 300 K, 4.6 after a 0.6 drop; linear interpolation between 4.8 (340 K) and 3.5 (350 K) | yes (reading uncertainty from the plot, about ± 0.5 on the intensity axis, or about ± 4 K) |
| Topic 4 | -0.27 corresponds to about 18 K | 18.3 K | 8.4 between 9.8 (310 K) and 8.1 (320 K) | yes |
| Topic 4 | heat capacity 3.4 × 10^6 J m-3 K-1 | 3.38 × 10^6 | 7 atoms × 3R per formula unit (2.9e-22 J/K) / 85.8 Å^3 | yes (an assumption: Dulong-Petit value; real heat capacity at 300 K can be somewhat lower) |
| Topic 4 | 1.4 mJ cm-2, 38% of 3.7 | 1.404 mJ cm-2; 37.9% | 3.38e6 × 41.5 K × 100 nm = 14.0 J m-2 | yes |
| Topic 4 | implied c-axis expansion coefficient 1.2e-5 per K (1 ns), 6e-6 per K (100 ns) | 1.23e-5; 6.1e-6 | (Δq/q)/ΔT with Δq = 1.15e-3 and 0.25e-3 Å-1 | yes |
| Topic 4; D-03 | SR/XFEL Δq ratio about 1.7; lattice about 88% of maximum at 1 ns | 1.73; 0.885 | 1.3/0.75; 1.15/1.3 | yes |
| Topic 6 | SI Fig. 7a minimum near -0.08 against Fig. 2b -0.10 | ratio 0.8 | read from plots | yes (reading uncertainty about ± 0.01) |

Values read off plots are my readings of rendered figures, with a reading uncertainty of about 5% of the axis range; they are marked as readings where they are used.

## 3. Quotations

All 51 claim texts in the registry were matched mechanically against the paper's text: 51 exact, 0 as words only, 0 not found (`build_claims.py --paper`). All quoted phrases of 25 characters or more in the scrutiny, deep-dive, methods and synthesis files were then matched mechanically against the paper's text, the three full-text sources and the abstract quotations. Six were not verbatim and were corrected: a quote from ref. 25 had dropped the word "with"; two quotes of the paper had dropped "in-plane" or had changed "apart from a" to "with a"; a phrase attributed to the paper in Topic 4 and the data-availability phrase in the synthesis were paraphrases and were rewritten as such. The remaining matches the check flagged were pairing artifacts of the check (text between two quoted phrases) and abstract quotations whose spacing differs from the source's (for example "YbFe 2 O 4− δ"); the citation quote for C-011 was made to match the source's spacing. The quotation lengths are within the limits.

## 4. Consistency

`claims.json` was built by `build_claims.py --write` from the registry and the verdict blocks, not retyped. The synthesis table in Appendix A was generated from `claims.json`. No difference between a scrutiny block, the synthesis table and `claims.json` was found. The headline severity rule holds for the five headline claims (four Partially Supported, Major, and one Supported). One consistency point recorded: Phase 0 listed eight headline statements, and the registry flags five (B-05, C-01, D-05, E-10, F-03); G-01 (Phase 0 headline 8) is not flagged because the abstract's operative conclusion is F-03, on which G-01 depends. The severity of G-01 (Major) is the same either way, since a narrower form (the early response) stands. This was settled on the merits and the reason is stated in section 9 of the synthesis; no tier, verdict or severity was changed to satisfy the validator. Phase 0 headline items 5 and 7 (D-07 and D-06) are treated in the same way, as extensions of the abstract's D-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-03 (conclusion not established) | The claim is limited to the initial response, which is resolved: SHG and superlattice move in under 0.25 ps and the strain wave takes 15 ps; "establish" refers to that ordering. | yes, in F-03's "Strongest reading" and in synthesis 3.2: the ordering is accepted, the mechanism and generality are not | none (verdict is Partially Supported, which already grants the ordering) |
| G-01 (speed limit, Unsupported) | The sentence says "can circumvent"; it states a possibility shown by a response that outruns the lattice. | yes, in G-01: no switching is measured, and ref. 8 shows the same early response in a conventional ferroelectric | none; reply considered, since the Introduction says the same of conventional ferroelectrics (p. 4) the contrast does not discriminate |
| D-05, D-07, D-08 (decay mechanism and heating) | The heating estimate is an assumed-parameter calculation, and a thermal rise would not give a 1 ns rise time; the SHG does not follow the static curve either. | yes, in Topic 4: the estimate is labelled an assumption; the review says it shows heating is not excluded and that a thermal account does not by itself predict the rise time; "does not predict the 1 ns rise" was already softened in Phase 3 | none |
| D-03, D-04 (not correlated) | The SR and XFEL data are different setups, and the lattice difference may be geometric, not a time-dependent growth. | yes, in Topic 4 and Topic 6 and D-03; the review reports it as an unexplained discrepancy and does not claim a cause | none |
| E-04 (mode assignment, Unsupported) | The assignment is stated as "suggests" and the frequency, non-acoustic character and in-plane sensitivity are all consistent with a shear. | yes, in E-04: the evidence is a frequency coincidence with weakly bonded layered materials, with a 46% to 8% spread between the two examples, and a THz CDW mode at 0.85 to 1.15 THz exists in LuFe2O4 | none; the verdict stands because the hedge in the text is not carried to the abstract's "phonon mode that follows, not drives" (E-10 is Partially Supported, not Unsupported, for this reason) |
| E-05, B-06 (breathing excluded) | The (0 0 9) channel shows no change in intensity or width over 50 ps, an upper bound by itself. | yes, in B-06 and Topic 3: the sampling (2 ps) cannot test a 0.72 ps period, and the paper gives no upper limit | none |
| E-08, F-01, F-04 (SHG insensitive to uIS) | The SHG is dominated by the in-plane charge-order and the observed trace is flat; no oscillation is visible. | yes, in E-08: the trace has a dip and a 0.1 rebound at the same delays and was not analysed | none |
| C-03 (SHG and superlattice the same η) | Both fall within the response time and the same sign, which is what the same η would give. | yes, in C-03: different amounts and different saturation, which is not what a common single variable gives without a calibration | none |
| C-02, C-01 (SHG as direct probe; collapse) | SHG intensity is proportional to the squared polarization, which is the standard use. | yes, in C-02 and Topic 2: a linear-optics control is not given and the bulk precedent (ref. 22) includes one | none |
| F-02, F-04 | The inference follows ref. 22's result in bulk. | yes, in F-02: ref. 22 measured the ac-plane, this paper did not | none |
| E-09 (phase) | A fitted phase of 26.6 ± 4.6 degrees is close to cosine regardless of details. | yes, in E-09 and Topic 3: the time-zero and the background are not stated, and 53 fs is comparable to the 32 fs response | none |

No finding needed to be lowered or removed after this pass. This pass was done by the same agent that wrote the review, so the replies are the ones that agent could think of.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Group E summary line had the verdict counts 4/4/3 | corrected to 4 Supported, 5 Partially Supported, 2 Unsupported | 03_scrutiny/group_E.md | none | no |
| 2 | A phrase of the paper was quoted with a word missing (E-08, "apart from a partial recovery") | corrected | 03_scrutiny/group_E.md | E-08 | no |
| 3 | "directly probes the polarization" quoted without "in-plane" (C-02) | corrected | 03_scrutiny/group_C.md | C-02 | no |
| 4 | "a degree of freedom to which SHG is insensitive" (D-08) lacked "in-plane" | corrected | 03_scrutiny/group_D.md | D-08 | no |
| 5 | Ref. 25 quotation lacked "with" (F-04) | corrected | 03_scrutiny/group_F.md | F-04 | no |
| 6 | Two paraphrases printed as quotations ("independent of the strain wave"; "available upon reasonable request") | rewritten as paraphrase or quoted exactly | 05_methods.md, 06_synthesis.md | D-05, methods | no |
| 7 | Methods Topic 8 said "no code"; the paper says no custom code was used | reworded | 05_methods.md | none | no |
| 8 | Methods Topic 1 linked the SH penetration depth (3.1 eV) to the pump; the probe is 1300 nm and the SH light 650 nm | rewritten with the actual wavelengths | 05_methods.md | C-02 | no |
| 9 | Methods close-out marked P-19 "complies" although the overlap of SI Fig. 7a with Fig. 2b disagrees | changed to "not enough detail to tell"; count in the synthesis corrected | 05_methods.md, 06_synthesis.md | none | no |
| 10 | First-author string in a draft of C-013 | corrected to Thomsen | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there are none).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (an earlier ultrafast LuFe2O4 study, named in Phase 1 as uncited relevant work; its content is unverified), C-016, C-019 and C-020 (the existence of an erratum and two corrections, content not opened). No verdict rests on an unverified source. Nine of the twelve deep-dive references and four benchmark or notice sources were read at abstract level only, so the "supports" results for those cover what the abstracts report; three specific values (ref. 42, 43 and 45) could not be seen. No Critical severity and no Contradicted verdict was issued.
