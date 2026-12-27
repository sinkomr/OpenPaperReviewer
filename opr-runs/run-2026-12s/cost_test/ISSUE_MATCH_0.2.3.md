# Issue matching: OPR 0.2.3 against reference versions (0.2.2; and 0.2.1 for S0001, S0007)

Method. The reference issues are the distinct problems behind the Critical/Major claims of 0.2.2 (and 0.2.1 where present), grouped as the reference's 06_synthesis.md groups them. Issues the two references share are merged. "Ref severity" is the highest severity either reference gave. For each one I searched the 0.2.3 claims.json, 06_synthesis.md and, where needed, 03_scrutiny for the same substantive objection. It counts as raised only when the same objection is made, not when the same claim is flagged for another reason. When 0.2.3 makes the objection but drops a sub-argument the reference made at Major, the issue still counts as raised and the lost sub-argument is listed under "Sub-point losses".

Severity steps: Critical > Major > Minor > mentioned only (in scrutiny or a table, with no severity) > absent.

---

## S0001 (2610.14233, PLD SnTe films, WAL)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. The quoted 2α is about twice what Eq. (1) gives for the plotted fits (0.2.1 I-1: C-02, C-06; 0.2.2 I-1: C-04) | Major (both) | Raised, Major (I-1, C-08) | Same refit and the same factor of 2.0–2.2. Lost: 0.2.1's point that the fit runs to 2 T ≈ 0.4 B_tr with β free. It survives only in scrutiny and as Minor C-15 (L_e). |
| R2. WAL not shown to be 2D or surface-derived; bulk and Bi2Te3 buffer not separated; the reading as valley channels is asserted (0.2.1 I-2: C-07 Minor; 0.2.2 I-1 second half: C-07, G-03) | Major (0.2.2) | Raised, Major (I-2, C-02, C-11) | Same objection: no tilt test, no thickness series, no buffer-only film. |
| R3. Title and conclusion ("emergence ... upon structural refinement") do not follow: WAL is present in all films and coherence is largest in the least-annealed film (0.2.1 I-3: F-01, F-02; 0.2.2 I-2: G-01, G-02) | Major | Raised, Major (I-3, E-01, E-02) | Same. |
| R4. Improved crystallinity and epitaxy not shown: only an out-of-plane scan, no widths, rocking curves or φ-scans (0.2.1 I-4 / 0.2.2 I-2: A-06) | Major | Raised, Major (I-5, A-04) | 0.2.3 adds that the texture trend is not monotonic. A-05 ("epitaxial") is a separate Minor claim. |
| R5. Composition: Te:Sn ≈ 2:1 for the 100 °C film contradicts both "phase-pure" and the Sn-vacancy picture; EDS is in the missing supplement (0.2.1 I-4: A-03, A-10, B-03; 0.2.2 I-3: A-10) | Major | Raised, Major (I-4, A-08) | Same 1.7 % vs 33–50 % vacancy mismatch. Sub-parts dropped to Minor: phase purity (A-03, which was Major in 0.2.1), the Raman Te coincidence (A-06), and the vacancy attribution (A-09, which was Major as B-03 in 0.2.1). |
| R6. Dephasing mechanism inferred from one exponent (p = 0.7) over 2.5–10 K while L_φ crosses the thickness (0.2.1 I-5: D-03) | Major (0.2.1); Minor in 0.2.2 (D-04) | Minor (C-06, C-07) | One step lower than 0.2.1, the same as 0.2.2. |

New Major/Critical issues in 0.2.3: none. I-5's non-monotonic texture point was Minor in both references (0.2.1 A-04, 0.2.2 A-05), but the issue is the R4 epitaxy issue.

Citations behind C/M claims (confirmed+corrected / unverified):
- 0.2.1: 14 / 1 (13 confirmed, 1 corrected, 1 unverified)
- 0.2.2: 5 / 2 (3 confirmed, 2 corrected, 2 unverified)
- 0.2.3: 6 / 1 (5 confirmed, 1 corrected, 1 unverified)

## S0002 (2611.02435, loss-induced topological circuit)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. A corner impedance response is shown, but not the transition, the topology, or the alternative that strong grounding simply shorts sublattices. Both lossy boards are far above γ̄_c, and there is no trivial lossy control (I-1: D-01, G-03) | Major | Raised, Major (I-1, F-01, F-04) | Same objection: 7.6× and 118× above threshold, no R sweep, no negative-control termination. |
| R2. Effective loss strength not established: the quoted ratios imply grounded-node \|Z\| ≈ 0.4–0.6 Ω against a passive bound \|Z\| ≤ R of 0.1 / 0.0066 Ω. Either there is an instrument offset, or the effective R is about 0.5 Ω, which puts γ̄ ≈ 25–38, near the threshold (I-2: C-02) | Major | Absent | 0.2.3 has only Minor C-01: R is "measured" vs "estimated", parasitics might add a few mΩ, and it concludes "the conclusions are insensitive to it because R_c = 0.78 Ω". That is the opposite of 0.2.2's finding. D-04 checks the ratios against the maps and finds them consistent, without applying the passive bound. |

New Major/Critical issues in 0.2.3: none.

Citations behind C/M claims:
- 0.2.2: 1 / 0 (1 confirmed)
- 0.2.3: 3 / 1 (3 confirmed, 1 unverified)

## S0003 (2609.06927, perovskite/TMD bright interlayer excitons)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. Headline PLQY (35.2 %, >50×, 65.3 %) rests on an unsupplied procedure; spectra give a raw ratio ≈ 11 against a PLQY ratio ≈ 36 (I-1: C-03, C-06, C-07, C-08, F-02) | Major | Raised, Major (I-1, B-02, B-04, B-05) | Same cross-check and the same factor of about 3. |
| R2. "Two orders of magnitude over direct IX" relies on a model correction (Note 3) and an unoptimised WSe2/MoSe2 reference (I-2: D-02, D-03) | Major | Raised, Major (I-2, C-04) | Same. 0.2.3 adds a radiative-rate bound (3–65×). |
| R3. Self-trapping untested and contradicted by the paper's numbers: calculated emission ≈ 0.98 eV vs 1.44–1.47 eV measured; S and ħω degenerate in the fit; no Stokes shift or T-dependent intensity/lifetime (I-3: E-01, E-11, F-03) | Major | Raised, Major (I-3, D-04, D-06, D-10, D-11; the fit degeneracy in I-5, D-07) | Same. |
| R4. Momentum delocalisation by localisation shown only as a schematic; the Gaussian-envelope weight at Δk is tiny unless the localisation is atomic-scale (I-4: E-02) | Major | Raised, Major (I-4, D-03, F-03) | Same. |
| R5. Generality rests on one device per combination in Fig. 4; two spectra are hidden (I-5: F-01) | Major | Raised, Major (I-6, E-03) | Same. "Universal" (E-04) is Minor in 0.2.3. |

New Major/Critical issues in 0.2.3: none counted. I-5 (single-mode Huang–Rhys fit; the weak-coupling benchmark contradicted by ref. 36) is split off R3(b). Its benchmark half was Minor in 0.2.2 (E-09), and the benchmark claim itself (D-08) is still Minor in 0.2.3.

Citations behind C/M claims:
- 0.2.2: 3 / 3 (2 confirmed, 1 corrected, 3 unverified)
- 0.2.3: 9 / 0 (9 confirmed)

## S0004 (2611.04858, ω phase in Ti–Mo)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. "Progressive suppression of ω evolution" is not monotonic in resistance and DSC (Ti-15Mo strongest), and Mo is not the only variable because Ti-15Mo has a different route and grain size (I-1: A-02, G-02) | Major | Raised, Major (I-1, G-06, C-05) | Same numbers. The processing confound appears inside I-1 and as a Minor bullet. The claim "progressively suppressed ω evolution" itself (G-01) is Supported, severity none, in 0.2.3; the objection is carried by G-06. |
| R2. DSC intensities do not decrease with Mo, and the heat-flow unit/baseline is undefined (24.6 mW/mg ≈ 570× the heat-capacity signal) (I-2: C-06, G-05) | Major | Raised, Major (I-1, C-05) | The intensity half is Major. The unit/scaling error is Minor (C-01), with the same calculation. |
| R3. The amount of α is judged from one 600 °C snapshot, which cannot separate delayed from reduced precipitation (I-3: G-03) | Major | Mentioned only | E-03 is Supported, severity none. The scrutiny notes "a single heating rate and a single temperature give only the kinetics-limited amount at 600 °C", and the synthesis table says "qualitatively". |
| R4. "Mo narrows the ω interval" is not progressive or defined (I-4: G-04) | Major | Raised, Major (I-1, G-03) | Same widths (392/320/295 etc.). |
| R5. "Excellent agreement" between techniques is overstated (I-5: E-04) | Major | Raised, Major (I-3, F-08) | Same. |

New Major/Critical issues in 0.2.3:
- I-2 (F-01): partial dissolution of athermal ω is attributed from the resistance decrease but not shown; defect recovery is not excluded. In 0.2.2 this was only Minor (B-05: resistance interpretations rest on literature; Phase 7 found ref. [23] supporting the ω_ath assignment).
- I-4 (G-04): "transformation kinetics" is concluded from one heating rate. In 0.2.2 it was Minor (G-09: "kinetics" not analysed, one heating rate).

Citations behind C/M claims:
- 0.2.2: 1 / 2 (1 corrected, 2 unverified)
- 0.2.3: 3 / 4 (3 confirmed, 4 unverified)

## S0005 (2611.11353, neutron diffraction, MnSi-type helix / multi-k)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. The 0.535(3) μB moment is more precise than the evidence (statistical error only; DMC 8 % higher, 5.5σ; form factor not stated) and is unreconciled with the 0.4 / 0.385 μB of magnetization and μSR (I-1: E-01) | Major | Raised, Major (I-1, D-03, D-04) | Same. Both versions recompute and reproduce the value. |
| R2. The cubic metric does not favour the four-arm over the single-arm model: no detection limit, no predicted strain, and equal single-arm domains give the same average (I-2: B-06) | Major | Raised, Major (I-3, E-03) | Same core objection. Lost: 0.2.2's point that a fixed-phase four-arm state is orthorhombic (P2₁2₁2₁) by the paper's own Tables S10–S11. |

New Major/Critical issues in 0.2.3:
- I-2 (D-01): "support for the ideal limit" rests on reduced χ²; the free decomposition is significantly better in every dataset (F-test p ≤ 2×10⁻³, ideal curve 12–15 % low at {110}). In 0.2.2 this was a note under C-04 (Supported, "excess S 41–82 ... 4σ–11σ, the paper gives no significance") and the related Minor H-02; C-03 had been Major in the draft and was lowered to Supported in Phase 7.

Citations behind C/M claims:
- 0.2.2: 2 / 2 (2 confirmed, 2 unverified)
- 0.2.3: 3 / 2 (3 confirmed, 2 unverified)

## S0006 (2611.40044, time-resolved ptychography at HERMES)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. The "10 nm length scale" is not shown for the time-resolved images: no resolution estimate or acquisition parameters; the finest measured feature is about 50 nm (I-1: B-04) | Major | Minor | The outlook claim ("opens ... dynamics at the 10 nm length scale") is not extracted in 0.2.3. A-04 ("resolution proven 10 nm") is Supported from literature. The missing resolution for the dynamic data appears only as Minor (A-05: 25 nm waves; B-06: fine DW structure), as a methods gap, and as an FRC request in Sec. 8. |
| R2. "Magnetic resonances up to several GHz" is not what Sec. 3.5 reports: no amplitude or phase vs frequency, and the paper says it cannot relate the response to the resonance (I-2: F-01) | Major | Raised, Major (I-2, E-01) | Same. |

New Major/Critical issues in 0.2.3:
- I-1 (D-01, D-03): "spin-wave emission and propagation" not established: one frequency, no null or noise floor, no dispersion, and the paper's own suggestion that the waves come from DWs outside the field of view. In 0.2.2 this was Minor (E-02: hand-drawn 170 nm guide lines; E-04: neighbouring-DW explanation, Minor/Unsupported; E-05: TetraX Cannot Evaluate).

Citations behind C/M claims:
- 0.2.2: 3 / 0 (2 confirmed, 1 corrected)
- 0.2.3: 3 / 0 (2 confirmed, 1 corrected)

## S0007 (2611.09510, BSCCO films, SF vs WAL)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. The control does not test "WAL emerges only in conjunction with SF": one insulating 120 nm film measured at 2 K only, not over 80–110 K (0.2.1 I-1: D-08, D-09; 0.2.2 I-3: E-01) | Critical (0.2.1); Major (0.2.2) | Raised, Major (I-3, E-03, D-08) | Same as 0.2.2. One step below 0.2.1's Critical. |
| R2. The 80–110 K cusp is assigned to WAL by choice of fit function; SF absence not shown. 0.2.2's core argument: for B_SF ≫ B the paper's own Maki–Thompson term reduces to the HLN form, so an HLN fit cannot separate the two. Also α′ and ℓφ behave unphysically and ℓφ ≈ thickness (0.2.1 I-2: D-03, F-06, G-04; 0.2.2 I-1: D-05, D-06, G-01) | Major | Raised, Major (I-2: D-03, D-06, D-07, D-09, G-04; I-3: D-08) | Raised through the parameter argument (α′ swings, ℓφ rises with T, Eq. 9 sign, ℓφ ≈ t) and through "SF does not exist" being read off a failed fit. Lost: the MT ≡ HLN identity. It appears nowhere in 0.2.3 (no "Maki", no equivalence). |
| R3. SF dominance "across the transition regime" rests on a few fitted temperatures with a free MT amplitude C, unreported parameters, use outside the perturbative regime, and no analysis below Tc (0.2.1 I-3: C-07, F-05, F-07; 0.2.2 I-2: C-04) | Major | Raised, Major (I-1, C-05, B-03, G-03) | Same. 0.2.3 adds inhomogeneity (a Tc distribution) as an alternative. |
| R4. BKT and quasi-2D transport said to be demonstrated: smooth α(T), heating not excluded, inconsistent T_BKT values, Pearl length (0.2.1 I-4: F-04; 0.2.2 I-4: B-08, B-11) | Major | Raised, Major (I-4, G-01) | Raised for quasi-2D/BKT, with Pearl length and stiffness estimates. The α = 3 and HN "confirmation" (0.2.2 B-08) is Minor in 0.2.3 (B-05, B-06). |
| R5. The Hall sign change is read as a change of carrier type, although the cited [52] attributes it to SF/vortex effects (0.2.1 I-5: E-03, E-04; 0.2.2 I-5: F-02, F-03) | Major | Minor (F-02–F-05) | Same substance, one step lower. |

New Major/Critical issues in 0.2.3: none. E-04 (reproducibility between B08D and B18) was Major in the 0.2.3 draft and was lowered to Minor in Phase 7.

Citations behind C/M claims:
- 0.2.1: 9 / 0 (8 confirmed, 1 corrected)
- 0.2.2: 9 / 1 (9 confirmed, 1 unverified)
- 0.2.3: 4 / 1 (4 confirmed, 1 unverified)

## S0008 (2610.38850, QUANTA agentic measurement)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. "Generalizable framework" is not established: two samples, one platform; the SI's own leakage audit says the cases "cannot be presented as material-held-out tests"; no baselines or repeats (I-1: E-01) | **Critical** | Raised, **Major** (I-1, E-03 + E-04) | Same claim text, the same evidence and the same requested resolution. Only the verdict changed: 0.2.2 had it Unsupported (and Phase 7 explicitly rejected treating "what was done" as a narrower statement that stands), so the headline rule made it Critical. 0.2.3 rates it Partially Supported, with the strongest reading "a working agent-plus-validator control system ... on two samples", so the same rule gives Major. Phase 7 of 0.2.3 confirmed Major. 0.2.3 also folds "beyond predefined routines" (E-04) into the issue; that was Minor in 0.2.2 (E-03/E-04). |
| R2. The TaP qualification demonstrations are narrower than the main text says: (a) timing not qualified, (b) fault recovery not shown valid, (c) current and SNR gates applied to the quadrature Y/I channel (I-2: B-11, B-12) | Major | Raised, Major (I-2, B-04, B-09) | 0.2.3 puts the quadrature-channel point (c) first and keeps (b) and (a) in the summary. Lost: the timing sentence contradicted by the SI (B-11, Major in 0.2.2) is now Minor (B-08, still Contradicted); Phase 7 lowered it because the limit is printed in Fig. 2d. |
| R3. The adaptive half of the TaP workflow is shown only as quotations; no symmetrised data, refined sequence or analysis output (I-3: C-08) | Major | Raised, Major (I-3, C-06) | Same. |

New Major/Critical issues in 0.2.3: none. E-04 ("beyond predefined routines") becomes Major, but it is merged into R1 and was Minor in 0.2.2.

What became of the S0008 Critical: it survives as the first Major issue with identical substance. 0.2.3 has no Critical. The drop from Critical to Major comes from the verdict (Unsupported → Partially Supported, i.e., whether "a demonstration on two samples" counts as a narrower form of "generalizable"), not from any new evidence or from the objection being dropped.

Citations behind C/M claims:
- 0.2.2: 1 / 0 (1 confirmed)
- 0.2.3: 1 / 0 (1 confirmed)

## S0009 (2609.19467, extrinsic Raman bands in α-MnTe)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. The intrinsic-origin alternative is untested and the strongest outside evidence ([23]: lines in every crystal, anomalies at T_N, polarisation, coherent phonons) is not discussed; the 90 cm⁻¹ band overlaps E₂g (I-1: F-01, F-02, F-06) | Major | Raised, Major (I-1, G-01, G-02) | Same. |
| R2. The capped control is single and unmatched (instrument, power, exposure), and the "consistent with pristine MnTe [23, 21, 24, 25]" sentence cites works that report the lines as intrinsic (I-2: C-05) | Major | Raised, Major (I-2, D-01, D-02, C-05) | Same. 0.2.3 adds the missing air-vs-laser isolation (vacuum data not shown). |
| R3. The Te-rich layer is not shown to be elemental Te: EDS gives about 26 % excess, and [32] found MnTe₂ (I-3: E-04) | Major | Raised, Major (I-3, F-01, F-04) | Same calculation and the same [32] point. |
| R4. Laser-driven nucleation/crystallisation and "unambiguous" resolution not shown; heating and photo-oxidation open (I-4: F-04, F-05) | Major | Raised, Major (I-4, G-05, G-10) | Same. |

New Major/Critical issues in 0.2.3: none.

Citations behind C/M claims:
- 0.2.2: 7 / 0 (6 confirmed, 1 corrected)
- 0.2.3: 8 / 0 (4 confirmed, 4 corrected)

## S0010 (2610.39841, YIG/GGG/Pt-nanoparticle/YIG magnon junction)

| Reference issue | Ref severity | 0.2.3 status / severity | Note |
|---|---|---|---|
| R1. What carries the transmission is not identified: the Pt particles in the spacer (6–9 nm, touching T-YIG) could carry spin by electron-mediated accumulation as in the YIG/Pt/YIG valve [7]; there is no non-transmitting control (thick GGG, no B-YIG), and MJR does not change with thickness (I-1: D-05) | Major | Absent | 0.2.3 treats the particles only structurally (A-03, A-04 Supported) and electrically (A-02 Supported: 41.6 GΩ, "not forming a conducting path"), which addresses lateral conduction only. D-01 ("clear magnon junction effect") is Supported. The vertical Pt-particle spin path is never raised. I-1 mentions single-layer SSE controls and the GGG transport length only as alternatives to the coupling claim. |
| R2. Crystalline quality and reduced magnon loss relative to NiO junctions are not shown: single-film stand-ins, 11× linewidth, high coercivity (I-2: C-06, C-07, F-05) | Major | Raised, Major (I-2, C-03, F-03) | Same core objection. 0.2.3 adds that 43 % lies inside the range [8] reports for NiO junctions. Lost: "preserves good crystalline quality" (C-06, Major in 0.2.2) is not extracted as a C/M claim; the 6–11× linewidth is Minor (C-02). |
| R3. Coupling is inferred, not measured, and "coupling enhances MJR" is a correlation (I-3: E-05, E-09) | Major | Raised, Major (I-1, E-02, E-03) | Same. |

New Major/Critical issues in 0.2.3:
- I-3 (D-05): the 43 % MJR is a maximum from one device at one temperature, without uncertainty, with V_AP read where there is no plateau. In 0.2.2 this was Minor (E-01, discussed at length with the same reading-field argument).

Citations behind C/M claims:
- 0.2.2: 5 / 2 (5 confirmed, 2 unverified)
- 0.2.3: 4 / 0 (2 confirmed, 2 corrected)

---

## Citations behind Critical/Major claims: summary

Counted as citations whose used_for includes at least one Critical/Major claim id. No "removed" citation backs a C/M claim in any version.

| Paper | 0.2.1 conf+corr / unverified | 0.2.2 conf+corr / unverified | 0.2.3 conf+corr / unverified |
|---|---|---|---|
| S0001 | 14 / 1 | 5 / 2 | 6 / 1 |
| S0002 | – | 1 / 0 | 3 / 1 |
| S0003 | – | 3 / 3 | 9 / 0 |
| S0004 | – | 1 / 2 | 3 / 4 |
| S0005 | – | 2 / 2 | 3 / 2 |
| S0006 | – | 3 / 0 | 3 / 0 |
| S0007 | 9 / 0 | 9 / 1 | 4 / 1 |
| S0008 | – | 1 / 0 | 1 / 0 |
| S0009 | – | 7 / 0 | 8 / 0 |
| S0010 | – | 5 / 2 | 4 / 0 |
| **Total (10 papers)** | (2 papers: 23 / 1) | **37 / 12 (76 % verified)** | **44 / 9 (83 % verified)** |

---

## Totals

37 reference issues (union of 0.2.2 and, for S0001/S0007, 0.2.1). The reference severity is the highest either version gave.

| Outcome in 0.2.3 | Count | Issues |
|---|---|---|
| Raised at the same severity | 29 | S0001 R1–R5; S0002 R1; S0003 R1–R5; S0004 R1, R2, R4, R5; S0005 R1, R2; S0006 R2; S0007 R2, R3, R4; S0008 R2, R3; S0009 R1–R4; S0010 R2, R3 |
| Raised one step lower | 5 | S0008 R1 (Critical → Major); S0007 R1 (Critical in 0.2.1 → Major; same as 0.2.2); S0007 R5 Hall (Major → Minor); S0006 R1 10 nm (Major → Minor); S0001 R6 dephasing (Major in 0.2.1 → Minor; same as 0.2.2) |
| Raised lower than that, or only mentioned | 1 | S0004 R3 α from one 600 °C snapshot (mentioned only) |
| Absent | 2 | S0002 R2 passive-bound inconsistency / effective loss; S0010 R1 Pt-particle spin path |

Against 0.2.2 alone (36 issues: everything above except S0001 R6, which 0.2.2 rated Minor; S0007 R1 counts at 0.2.2's Major): 30 raised at the same severity, 3 one step lower (S0008 R1 Critical → Major, S0007 R5, S0006 R1), 1 mentioned only (S0004 R3), 2 absent (S0002 R2, S0010 R1).

Critical findings: the references had 2 (S0008 R1 in 0.2.2, S0007 R1 in 0.2.1); 0.2.3 has 0. Both survive as Major with the same substance.

New Major/Critical issues in 0.2.3: 5, all Major, and all raised by the reference at Minor or as a note:
1. S0004 I-2: athermal-ω dissolution attributed, not shown (0.2.2: Minor, B-05)
2. S0004 I-4: "kinetics" from a single heating rate (0.2.2: Minor, G-09)
3. S0005 I-2: the ideal-limit fit is significantly worse than the free fit; "support" rests on reduced χ² (0.2.2: note under Supported C-04; Minor H-02)
4. S0006 I-1: spin-wave emission and propagation not established (0.2.2: Minor, E-02/E-04)
5. S0010 I-3: 43 % MJR is a one-device maximum without uncertainty (0.2.2: Minor, E-01)

Not counted as new: S0003 I-5 (split from the reference's Major I-3(b)) and S0008's E-04 (merged into R1).

Sub-point losses inside matched issues (a sub-argument the reference made at Major that 0.2.3 drops or makes Minor):
- S0007 R2: the formal identity of the Maki–Thompson and HLN forms for B_SF ≫ B (absent). This was the strongest reason an HLN fit cannot show WAL.
- S0005 R2: a fixed-phase four-arm state is orthorhombic by the paper's own tables (absent).
- S0008 R2: the timing sentence contradicted by the SI (B-11, Major → Minor B-08).
- S0004 R2: DSC unit/scaling error (Major issue text → Minor C-01).
- S0010 R2: "preserves good crystalline quality" despite 11× linewidth and high coercivity (C-06, Major → Minor C-02).
- S0001 R1/R5: fitting to 2 T ≈ 0.4 B_tr with β free (0.2.1) is in scrutiny only; phase purity and the vacancy attribution (Major in 0.2.1) are now Minor inside I-4.
