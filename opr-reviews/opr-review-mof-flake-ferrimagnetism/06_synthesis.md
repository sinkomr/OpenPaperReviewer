# Review of "Multiscale Magnetometry Reveals Ferrimagnetism in Single-Crystalline Flakes of a Two-Dimensional Metal–Organic Framework"

| | |
|---|---|
| Paper | arXiv:2612.15430v1 (submitted 9 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the layered iron–chloranilate framework FeCA with SQUID on an aligned ensemble of crystals, RMCD on one exfoliated flake, and scanning NV microscopy (SNVM) on another flake. It claims to establish ferrimagnetism in flakes, a higher ordering temperature in the flake than in the ensemble, and higher coercivity at flake edges. The ensemble data firmly establish an out-of-plane easy axis with a square, high-remanence loop (B-03), and the RMCD temperature series establishes a hysteretic net moment in one flake up to at least ≈ 66 K (C-02). The rest is weaker. The "ferrimagnetic" character is taken from earlier work, not measured (E-01). The ordering temperatures being compared come from different criteria and different samples (C-07). The SNVM edge contrast is what a uniformly magnetized flake also produces, and the imaging controls needed to read it as edge coercivity are missing (D-05, D-06). The single most important reason: none of the measurements resolves sublattices, and the local-imaging interpretation rests on one unrepeated, uncalibrated iso-B field series.

**In plain language.** The authors show that crystals and a thin flake of this metal–organic material are magnetic, with the magnetization preferring to point out of the layers, and that the flake stays magnetic up to about 70 K. They call the magnetism "ferrimagnetic" because earlier studies said so, but their own measurements cannot tell ferrimagnetic from ferromagnetic order. Their nanoscale images show bright edges at some fields, which they read as edges being harder to flip. Bright edges are also what an evenly magnetized flake looks like with this kind of probe, so that reading is not yet shown.

## 2. What the paper establishes

- **Easy-axis anisotropy along c in the ensemble (B-01, B-02, B-03, B-05).** Twofold angular dependence, a moment ratio of 1.50 at 15 kOe (recomputed from the fit), and a square loop with remanence ≈ 0.85–0.9 of the 15 kOe moment along c versus a slanted loop in-plane. This agrees with ref. [36] [C-001] and adds continuous angular data. The easy axis is out of plane even though platelet shape favours in-plane magnetization.
- **Ensemble coercivity and low-field M(T) (B-06, B-07, B-09).** Hc ≈ 5.5 kOe at 2 K; ZFC maxima at ≈ 30 K (10, 100 Oe) and ≈ 15–22 K (1000 Oe); steepest drop of the moment near 52 K.
- **A hysteretic net moment in one exfoliated flake (C-01, C-02, C-03, C-05, C-09, C-10).** RMCD loops from 2 to ≥ 66 K, with Hc falling from ≈ 0.10 T at 14 K, halving every ≈ 16.5 K (recomputed θ ≈ 23.7 K from the plotted points). The paper reports the non-monotonic 2–10 K points and leaves them out of the fit openly.
- **Imported facts that check out:** interlayer spacing ≈ 1 nm (A-01) [C-002]; Fe(III) S = 5/2 and S = 1/2 radical spin carriers (A-05) [C-001]; prior easy axis (A-11) [C-001].
- **Good practice shown in the paper:** air-sensitive handling with h-BN encapsulation and only one cooling cycle per sample after Raman showed oxidation; outlying SQUID points shown rather than removed; the different criteria for the three ordering temperatures stated explicitly.

## 3. Main problems

### 3.1 Critical

**Higher coercivity at the flake edges is not shown (D-06).** The abstract's "suggesting enhanced coercivity near the flake edges" and the conclusion's "with the edges displaying higher coercive fields" rest only on edge contrast in iso-B SNVM images persisting from +0.1 to +0.5 T after the interior contrast has changed (Fig. 4d). No local loop at edge versus interior pixels is measured. For a uniformly magnetized out-of-plane flake, stray field emerges "predominantly from the edges" [C-007], so bright edges are expected whether or not the edges switch later; at a fixed microwave frequency the iso-B contour also moves with the bias field; topography, NV orientation and a reference image above the ordering temperature are not shown (Topic 3). The paper attributes edge structure in its RMCD map to optical effects (Fig. 3b) but edge structure in SNVM to magnetism, without a comparable check. Because this is one of the abstract's three findings and no narrower form of it is established, the rubric classes the failure as Critical; the abstract's hedged wording ("suggesting") is closer to the evidence than the conclusion's. To resolve: pixel-resolved contrast-versus-field loops at edge and interior over a full ± sweep, in quantitative ODMR mode or at remanence after each field step.

### 3.2 Major

**(a) Ferrimagnetism is assumed, not measured (E-01).** SQUID, RMCD and SNVM all measure net magnetization. No sublattice-sensitive probe is used, and the moment is not converted to μB per formula unit (no mass or background subtraction reported), so the expected 8 μB/f.u. of the ferrimagnetic model is not tested (Topic 1). The ferrimagnetic label comes from Fig. 1a and refs. [36]/[38] [C-001, C-003]. What stands: a hysteretic, out-of-plane net magnetization in crystals and in one flake of a compound earlier work identifies as ferrimagnetic. To resolve: the ensemble saturation moment in μB/f.u., or Fe-edge XMCD on a flake.

**(b) The "higher ordering temperature" in the flake compares unlike quantities (C-07; also B-10, C-06, C-08).** The flake's ≈ 70 K is where its loop is said to vanish; the ensemble's 52 K is the steepest drop of a ZFC moment that is near zero only by ≈ 60–65 K (Fig. 2d–f); the powder's 25 K (unverified, ref. [37] closed [C-002]) is a χT maximum. The text says no loop is resolved at 70 K, but Fig. 3d plots Hc ≈ 0.009 T at 70 K and fits it, and the 70 K trace in Fig. 3c shows a small opening (C-06, Contradicted, Minor). Sample-state alternatives are not tested: the paper's own data show Tc from 25 to 87 K with redox state (Fig. S1, unavailable) and partial oxidation on cycling (A-03), and in a closely related framework solvation alone moves the ordering temperature from 26 to 80 K [C-004]; ref. [37] describes the compound as a DMF solvate [C-002]. Only one flake was measured. What stands: RMCD hysteresis to ≥ 66 K in one flake, above the ensemble's 52 K feature. To resolve: remanence or Hc versus temperature for ensemble and several flakes from one batch, on one criterion, with solvent content determined.

**(c) The SNVM images do not yet show inhomogeneous magnetization reversal (D-04, D-05).** The images are iso-B PL contrast, which the paper notes is not a quantitative field map. No NV orientation, microwave frequency, stand-off distance, topography, or reference image above the ordering temperature is given; there is one sweep, on one flake (Topic 3). For a uniformly magnetized flake, the stray field emerges "predominantly from the edges" [C-007], so edge contrast does not by itself indicate edge pinning. At fixed microwave frequency the resonant contour also moves with the bias field. The +1 T image is not uniform, contrary to the text. What stands: field-dependent, spatially non-uniform contrast over the flake at 10 K, with the interior changing near ±0.1 T (consistent with the RMCD coercivity at 10 K). To resolve: remanent-state quantitative ODMR maps after each field step, pixel-resolved loops at edge and interior, and one image above T_order.

**(d) The multiscale "connection" is not made (E-03).** At 2 K the ensemble loop is square with Hc ≈ 0.55 T; the flake loop is slanted with Hc ≈ 0.06–0.07 T, a factor of about eight, which the paper does not mention. The samples, temperatures and criteria differ across techniques. Only the anisotropy direction is common. To resolve: ensemble Hc(T) and flake data from the same batch, with the coercivity difference explained.

## 4. Minor and cosmetic points

- A-02, A-03, A-07, A-09, D-03: evidence is only in Figs. S1, S2, S6, S8, not supplied (Cannot Evaluate).
- A-06: powder Tc ≈ 25 K could not be checked; ref. [37] is closed access and its abstract does not report it [C-002].
- A-04: "predominantly governed by intralayer exchange" is inferred from layer spacing only; the 55–58 nm flakes do not test it.
- A-08: ref. [39] reports a solvent-induced, not reduction-induced, Tc change [C-004]; only ref. [38] supports the sentence [C-003].
- A-10: refs. [19] and [32] report ferromagnetic, not ferrimagnetic, order [C-005, C-006].
- B-04: the 4θ term may be intrinsic (a uniaxial magnet below its anisotropy field gives higher harmonics); the "ensemble effect" explanation is untested.
- B-08: the ZFC peak shift explanation is untested; FC curves and ensemble Hc(T) are not shown.
- B-10: attributing 52 vs 25 K to criteria alone is untested; sample-state differences are equally possible.
- C-04: Fig. 3b shows ≈ −0.5 to −0.8 % at +1 T while Fig. 3a shows ≈ +0.33 % at +0.8 T for the same flake; sign and magnitude need explaining.
- C-08: surface ligand reduction is a hypothesis; the paper's own Raman data point to oxidation after cycling.
- RMCD loops at 30–70 K appear centred at a small positive field; the magnet's remanent field may not be corrected (Topic 2).
- D-01: resolution "better than 100 nm" is not measured; pixels in Fig. 4d are ≈ 100 nm.
- D-02: Fig. 4c is noise-like with no identifiable magnetic contrast.
- E-02: the priority claim found no counterexample in a limited search; it images net contrast, not "ferrimagnetic order".
- E-04: the outlook about chemical tunability is not tested on flakes.
- No uncertainties on any fitted or extracted quantity (Topic 6).
- No data or code availability statement; the SI is not posted with the preprint.
- Cosmetic: ref. [42] year (cited 2018, record 2019); ref. [32] first-author name form; funding text duplicated; "temperature that that observed" (Conclusion); T_ord described variously as "onset", "extremum", "minimum" and "structural characteristic temperature".

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Seven references were read (ref_19, ref_32, ref_36, ref_37, ref_38, ref_39, ref_52 in `04_references/`):

- [36] Wang et al. 2021, abstract: supports the easy axis and spin carriers; uses for glassy dynamics not checkable (Supports in part).
- [37] Sun et al. 2026, abstract: supports ≈1 nm spacing and the method; the cited powder Tc is not in the abstract (Could not access). It formulates the compound as a DMF solvate.
- [38] DeGayner et al. 2017, abstract: supports Tc enhancement by ligand reduction (Supports).
- [39] Jeon et al. 2015, abstract: reports a solvent-induced 26 → 80 K change, not reduction (Does not support).
- [19] Lobo-Checa et al. 2024, full text (arXiv): XMCD order, but ferromagnetic (Supports in part).
- [32] Isufi Neziri et al. 2025, abstract: XMCD order, called ferromagnetic (Supports in part).
- [52] Thiel et al. 2019, full text (arXiv): supports the use; also shows edge-dominated stray field for uniform magnetization (Supports).

All 54 reference records were checked by DOI: 52 match, 2 have minor mismatches, none carries a notice. Ref. [21] and others were not read beyond their records.

## 7. Methods

- SQUID ensemble (Topic 1): sound for anisotropy; mass, background subtraction, μB/f.u., FC curves and uncertainties missing.
- RMCD (Topic 2): informative temperature series; no detection or calibration details, Fig. 3a/3b sign mismatch, no data above 70 K, possible field offset.
- SNVM (Topic 3): imaging parameters and controls missing; the main weakness of the paper.
- Sample state (Topic 4): good air-free handling and one-cycle rule; solvation and redox state of each measured sample not determined.
- Cross-technique consistency (Topic 5): criteria differences acknowledged, yet used for a headline comparison; factor-of-eight coercivity gap unaddressed.
- Fitting (Topic 6): numbers recompute; no uncertainties or residuals.
- Replication and availability (Topic 7): one sample per technique; SI and data unavailable.

## 8. What would settle the open questions

1. **(Smallest set for the Critical finding.)** Pixel-resolved loops at edge versus interior from remanent-state, quantitative ODMR maps of the SNVM flake after each field step, with NV orientation, stand-off distance, topography and one image above T_order (D-06, also D-05).
2. The ensemble saturation moment in μB per formula unit (mass, background), compared with 8 μB/f.u.; or Fe-edge XMCD on a flake (E-01).
3. Remanence or Hc versus temperature for the ensemble and for several flakes from the same batch, on a common criterion, extending above 70 K (C-07, C-06, E-03).
4. Solvent content and ligand redox state of the powder, ensemble and measured flakes (B-10, C-07, C-08).
5. Release of Figs. S1–S8 and Table S1, and an explanation of the Fig. 3a/3b sign difference.

Item 1 alone would resolve the Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: ferrimagnetism established in flakes by multiscale magnetometry | established in part |
| B-03: ensemble SQUID shows pronounced easy-axis anisotropy | established |
| C-02: RMCD confirms magnetic ordering in an individual flake | established |
| C-07: flake ordering temperature higher than the ensemble's | established in part |
| D-05: SNVM resolves inhomogeneous magnetization reversal at the nanoscale | established in part |
| D-06: higher coercive field near flake edges | not established |
| E-03: ensemble properties connected with local magnetization reversal | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Interlayer distance 9.98 Å | 1 | Supported | none | High |
| A-02 | PXRD matches simulation | 1 | Cannot Evaluate | Minor | High |
| A-03 | Raman shows partial oxidation | 1 | Cannot Evaluate | Minor | High |
| A-04 | Intralayer exchange dominates | 2 | Unsupported | Minor | Medium |
| A-05 | Fe–radical AFM coupling gives ferrimagnet | 1 | Supported | none | Medium |
| A-06 | Powder Tc ≈ 25 K | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Fully reduced Tc ≈ 87 K | 2 | Cannot Evaluate | Minor | High |
| A-08 | Related frameworks: Tc up on reduction | 1 | Partially Supported | Minor | Medium |
| A-09 | Flake thickness 58/55 nm | 1 | Cannot Evaluate | Minor | High |
| A-10 | Prior XMCD "ferrimagnetic" order | 1 | Partially Supported | Minor | Medium |
| A-11 | Prior easy axis along c | 1 | Supported | none | Medium |
| B-01 | 180°-periodic angular response | 1 | Supported | none | High |
| B-02 | Fit values, ratio 1.5 | 1 | Supported | none | High |
| B-03 | Pronounced easy-axis anisotropy | 1 | Supported | none | High |
| B-04 | 4θ term is an ensemble effect | 1 | Unsupported | Minor | Medium |
| B-05 | Square loop along c | 1 | Supported | none | High |
| B-06 | Hc ≈ 5500 Oe | 1 | Supported | none | Medium |
| B-07 | ZFC maxima temperatures | 1 | Supported | none | Medium |
| B-08 | ZFC peak shift from domain motion | 1 | Unsupported | Minor | Medium |
| B-09 | T_ord ≈ 52 K | 1 | Supported | none | Medium |
| B-10 | T_ord naturally above powder Tc | 2 | Unsupported | Minor | Medium |
| C-01 | RMCD loop at 2 K | 1 | Supported | none | High |
| C-02 | RMCD confirms order in a flake | 2 | Supported | none | Medium |
| C-03 | RMCD sign reverses with field | 1 | Supported | none | High |
| C-04 | Uniform RMCD map at 1 T | 1 | Supported | none | Medium |
| C-05 | Hysteresis narrows with T | 1 | Supported | none | High |
| C-06 | No hysteresis at 70 K | 1 | Contradicted | Minor | Medium |
| C-07 | Flake ordering T above ensemble | 2 | Partially Supported | Major | Medium |
| C-08 | Surface ligand reduction raises T_RMCD | 2 | Unsupported | Minor | Medium |
| C-09 | Hc halves every 16.5 K | 1 | Supported | none | Medium |
| C-10 | Thermally assisted reversal | 1 | Supported | none | Medium |
| D-01 | SNVM resolution < 100 nm | 1 | Unsupported | Minor | Medium |
| D-02 | Magnetic contrast in Fig. 4c | 1 | Unsupported | Minor | Medium |
| D-03 | −1 T exceeds saturation | 1 | Cannot Evaluate | Minor | Medium |
| D-04 | Edge-enhanced contrast 0.1–0.5 T | 2 | Partially Supported | Major | Medium |
| D-05 | Inhomogeneous magnetization reversal | 2 | Partially Supported | Major | Medium |
| D-06 | Higher coercive field at edges | 2 | Unsupported | Critical | Medium |
| E-01 | Ferrimagnetism established in flakes | 2 | Partially Supported | Major | High |
| E-02 | First imaging of ferrimagnetic order in MOF flake | 2 | Partially Supported | Minor | Low |
| E-03 | Ensemble connected to local reversal | 2 | Partially Supported | Major | High |
| E-04 | Chemically tunable platform | 1 | Unsupported | Minor | Medium |

Totals: 17 Supported, 8 Partially Supported, 9 Unsupported, 1 Contradicted, 6 Cannot Evaluate (41 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Chem. Mater. 33, 8712 (2021) [36] | abstract | confirmed |
| C-002 | Sun et al., ACS Mater. Lett. 8, 1413 (2026) [37] | abstract | confirmed (for spacing and solvate formula; the Tc value is not in the abstract) |
| C-003 | DeGayner et al., JACS 139, 4175 (2017) [38] | abstract | confirmed |
| C-004 | Jeon et al., JACS 137, 15699 (2015) [39] | abstract | confirmed |
| C-005 | Lobo-Checa et al., Nat. Commun. 15, 1858 (2024) [19] | full text | confirmed |
| C-006 | Isufi Neziri et al., Adv. Sci. 12, 2415266 (2025) [32] | abstract | confirmed |
| C-007 | Thiel et al., Science 364, 973 (2019) [52] | full text | confirmed |
| C-008 | López-Cabrelles et al., Nat. Chem. 10, 1001 (2018) [21] | metadata | unverified |

## Appendix C: Limits of this review

- The Supporting Information (Figs. S1–S8, Table S1) was not supplied and is not on arXiv; six claims are Cannot Evaluate for that reason, and B-07, B-09, C-05, C-09 were judged from the main figures only.
- Refs. [36], [37], [38], [39], [32] were read at abstract level only (publisher full text not reachable from this session); the powder Tc ≈ 25 K from [37] could not be checked. Ref. [21] and other background references were checked only as records.
- Values read from figures (Hc, remanence, temperatures) carry reading uncertainty of roughly ±10 %.
- The priority claim (E-02) rests on a limited search.
- No sub-agent tool was available; all phases, including verification, ran in one context (see `07_verification.md`).
- No raw data were available.
