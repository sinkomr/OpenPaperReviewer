# Review of "Quantum Well Resonant Tunneling Diode Probe of Correlated States in Twisted Bilayer MoS$_2$"

| | |
|---|---|
| Paper | arXiv:2609.39417, version v3 (16 Oct 2026) |
| Notices on the paper | none found on the arXiv listing; no published version found |
| Review | standard; started 2026-12-18, finished 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: the seven sources the findings rest on were opened (full text for [20], [3] and Britnell et al.; abstract level for [33], [34], [9] and [10]); eleven further entries of the paper's own reference list ([1], [2], [7], [22], [26], [28], [29], [35]–[38]) were matched by record only, and no finding rests on them. Phase 7 (verification) was done in a separate context; its log is 07_verification.md. The supplementary material of the paper (Secs. S1–S4) was not available, so one claim is Cannot Evaluate and several others are judged on the main text alone.

## 1. Summary

The paper builds a dual-gated vertical tunnelling device (probe few-layer graphene, a ≈ 2 nm h-BN barrier, near-AB-stacked twisted bilayer MoS$_2$) and maps dI/dV against two gate-derived coordinates, filling factor ν and displacement field D. In a 56.1° device it reports a conductance minimum at ν = 1 over D = +25 to −150 mV/nm, and a narrow dip near ν = 3/4 at large negative D that fades by about 12 K; a second, 56.4° device is said to show the same features. What holds: the ν = 1 minimum is robust, density-locked and lies where one electron per moiré cell is expected (my check of the stated capacitances gives 5.2–5.5×10¹² cm⁻² against 5.36×10¹² cm⁻² for 56.1°), which in a nearly four-fold degenerate band is evidence of an interaction-driven state, in line with an earlier report [20]. What does not hold as written: the minima are called "insulating", but at ν = 1 the dI/dV is negative (≈ −1.7 µS) next to a ≈ 9 µS peak, and no model of the tunnel current or second probe links such features to incompressibility; the ν = 3/4 evidence is a 10–25% dip in few traces; the second device reproduces ν = 1 but only faintly 3/4; and "establish QWRTD as a tool" is stronger than a one-material, two-device demonstration that the authors themselves caveat. The single most important reason is that the meaning of the dI/dV signal in this device is not established. No claim is rated Critical; five are Major.

**In plain language.** The authors made a small electronic device in which electrons tunnel through a very thin insulating layer from a twisted stack of MoS$_2$ sheets into graphene, and they watch how the current responds as they change the electron density and the electric field. They see a robust dip in conductance when there is one electron per moiré cell, which is consistent with an earlier report of an interaction-driven insulating state, and a smaller, more fragile dip near three-quarters filling. The paper is careful to say that this does not prove the fractional state is a Wigner crystal. What it does not yet show is that these dips are true insulating gaps and not features of the tunnelling process itself, nor that the device works as a general-purpose tool.

## 2. What the paper establishes

- A working dual-gated vertical tunnelling device on near-AB tMoS$_2$ gives reproducible, gate-tunable dI/dV maps (A-01, narrower form).
- The electrostatic transformation to ν and D is standard (B-01) and its inputs reproduce the moiré density for device 1 to within about 3% by my check (B-02, B-03): one electron per moiré cell sits at the ν = 1 feature, within a ±15–20% uncertainty.
- The ν = 1 conductance minimum is robust and density-locked, persists over D = +25 to −150 mV/nm in device 1 (D-01, narrower form), and is also present in device 2, clearly for |D| ≲ 100 mV/nm and more weakly beyond (F-01).
- A feature at one electron per moiré cell of a nearly four-fold degenerate band is evidence of a correlated state in near-AB tMoS$_2$, in agreement with [20] (G-01).
- The temperature scale of the ν = 3/4 dip (≈ 10–12 K, ≈ 1 meV) is not inconsistent with a charge-ordered state, as the paper words it, and the paper states that this does not establish charge order (E-03).
- Methods done well: the paper discloses that V_Probe sets both tunnelling bias and density, that minima may be offset from equilibrium fillings, and that probe and contact responses are not yet separated; it labels the fractional assignment as unproven; and it uses the density-locking of features across D (a vertical line in the map) as a test of density-tied origin.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: What the dI/dV minima measure (D-01, A-01)

The conductance minima are labelled "insulating" on the operational rule that a minimum marks an insulating feature (p. 3). In Fig. 3b the ν = 1 minimum has dI/dV ≈ −1.7 ± 0.2 µS with a local current maximum near V_Probe ≈ 0.645 V, followed within ≈ 0.02 V by a ≈ 9 µS peak. The negative value is in the I–V curve itself, not only the derivative. Negative dI/dV does not by itself identify a gap: vertical graphene/h-BN tunnelling devices show a current peak and negative differential conductance from alignment and momentum matching [C-005], and whether an incompressible state can produce it here, where V_Probe also changes the density, is not modelled. The paper does not discuss it and shows no model of the tunnel current; Fig. 3a (0–5 µS) shows no negative values, its minimum along the same line reading ≈ 1.5 µS against −1.7 µS in Fig. 3b. V_Probe sets tunnelling bias and density at once (p. 3) and the contribution of probe and contacts "has not yet been separated" (p. 4). What stands: a robust, density-locked minimum at one electron per moiré cell. What would resolve it: a calculation of dI/dV(V_Probe, V_PG) with and without a gap, or an independent incompressibility or transport measurement on the same device.

#### I-2: The ν = 3/4 evidence is thin (E-01)

In Fig. 3b the dip near ν = 0.75 is ≈ 0.8 µS (≈ 24%) deep and Δν ≈ 0.05 wide on a ≈ 3.5 µS plateau; in Fig. 4a it is ≈ 10%; conductance never nears zero. It appears in one line cut (D ≈ −101.6 mV/nm), as a short streak in Fig. 3a at D ≈ −60 to −110 mV/nm (not for all D < −75 mV/nm), with no error bars, no line-cut series and no repeat cooldown, and the D of the temperature series is not stated. Density-locking across D favours a density-tied origin. What would resolve it: line cuts versus D with noise estimates, a repeat cooldown and an incompressibility measure.

#### I-3: Reproduction in the second device is partial (F-01)

Device 2 (Fig. 4c) reproduces the ν = 1 minimum clearly over a smaller D range (a weaker strip remains at larger |D|); its 3/4 feature is a faint streak in a hand-drawn box at |D| ≈ 118–175 mV/nm (device 1: ≈ 60–110), with no line cut. The Conclusion (p. 5) itself says the fractional features are "less well resolved" there; the abstract does not. The 4/7, 2 and 1/3 features are specific to device 2. The temperature dependence appears to come from device 1 and the field dependence from device 2 (assignment inferred; the paper does not state the device for Figs. 4a, 4d, 4e), so no feature is characterised fully in both. What would resolve it: the same line-cut analysis in both devices, and a third device.

#### I-4: "Establish QWRTD as a tool" is stronger than the evidence (G-02)

One material, two devices and one configuration are shown, with no test on a system with a known answer, no model of the signal (I-1), no homogeneity measurement over the ≈ 20 µm² active region (A-04) and a calibrated ν scale only for device 1 (B-03). The paper's own statements ("does not establish charge order", "has not yet been separated") are weaker than the abstract. What stands: a device concept with reproducible density-locked maps. What would resolve it: the same measurement on a known gapped or correlated system, with a signal model.

## 4. Minor and cosmetic points

- C-02 (Contradicted, Minor): Fig. 1c shows the lowest band spanning about −20 to +8 meV (W ≈ 28 ± 2 meV), not 15 meV; 15 meV matches only the K1–Γ–M part. With U ≈ 25 meV (unsupported, C-03) the ratio is ≈ 0.9, not clearly ≳ 1. C-01: the first band's top (+8) is at or above the second band's bottom (+6), so it is separated but not gapped; two red bands in Fig. 1c are unexplained.
- C-03: U ≈ 25 meV has no method or source and differs in scale from the ≈ 126 meV activated gap and < 10 meV bandwidth in [20].
- D-02: "visible up to 100 K" rests on one curve with a faint shoulder; no curves between 40 and 100 K are shown.
- D-03: "consistent with a Mott state" is not discriminated from other origins; flavour polarisation of a quarter-filled four-fold band is not discussed.
- D-04 (Cosmetic): the current axis of Fig. 3b is labelled "I(A)" but is of order µA.
- E-02: the "declining above 12 K" in Fig. 4b is comparable to its point-to-point scatter, and the ν = 0.75 maximum is at 24 K; no criterion or error bars for the 12 K scale.
- E-04: the ν = 1 markers drift by ≈ +0.03 at 9 T, nearly the same as the 3/4 markers (≈ +0.025), so a common drift explains the data as well as a Středa slope; the Chern number behind the red lines is not stated; a discontinuity near 4 T in Fig. 4d is unexplained.
- F-02: 4/7 is tracked below ≈ 4 T; ν = 2 and the 1/3 enhancement are not clearly resolved. F-03: the association with the moiré system is weakly supported.
- A-02 (Cannot Evaluate, Minor): the claim that the cutting h-BN suppresses edge and monolayer tunnelling rests on Supplemental Sec. S2, which was not supplied; the moiré-locked position of the ν = 1 minimum (B-03) shows the features come from the bilayer region, but parasitic current could still dilute dip depths. A-03: [33], [34] were read at abstract level only and support the concept and the h-BN probe separately. A-04: the active region is a triangle of ≈ 20 µm² (6–7 µm sides) with no homogeneity measurement.
- B-04: D values are quoted to four digits without uncertainty or a zero reference. B-02/B-03: ε = 3.3 has no source in the main text; the ν scale of device 2 cannot be checked.
- G-03: the novelty statement has no comparison with prior work (not tested by this review).
- Reference list: [4]=[14], [5]=[13], [16]=[32], [28]=[30] are duplicates; [6], [13], [14], [24] lack volume and page; [35]–[38] are cited only in the Supplemental Material.

## 5. Concerns raised at intake

None: this was a standard review in an automated run, and no concern was given.

## 6. References

- [20] (Wu et al.) was read (arXiv preprint): it supports a correlated ν = 1 state in the same material [C-001]. Its energy scales (gap ≈ 126 meV, bandwidth < 10 meV) differ from the paper's U and W (C-03). The published version carries a publisher correction (2025-07-25) whose text could not be opened.
- [33] (Luryi) and [34] (Jung et al.) support the concept and the h-BN-barrier probe at abstract level; neither describes this device [C-002, C-003].
- [3] (Xu et al.) was read (arXiv preprint): precedent for charge-ordered fractional states, with a stated T_c criterion the paper lacks [C-004]. [9], [10] were read at abstract level only, as generalized-Wigner-crystal precedents in WSe2/WS2 [C-006, C-007].
- Britnell et al., not cited by the paper, shows negative differential conductance in graphene/h-BN tunnelling devices [C-005].
- 17 resolvable reference records matched (the 11 not opened for a finding are listed as C-008–C-018, unverified); none carries a notice that changes a claim other than the [20] correction.

## 7. Methods

Sound: the dual-gate transformation (B-01), the ν scale of device 1 (B-03 check), the reporting of limits on interpretation, and the density-locking test. Gaps: no model of the tunnel current and no discussion of negative differential conductance (Topic 1); parasitic-path control in unseen supplement (Topic 2); uncertainties and D = 0 undefined (Topic 3); processing, noise and tracking undescribed (Topic 4); T and B analysis without criteria or common-drift subtraction (Topic 5); replication with two devices and no repeat cooldown (Topic 6); figure labelling and device attribution (Topic 7); no data statement and a placeholder supplement (Topic 8).

## 8. What would settle the open questions

1. A model or calculation of the tunnel current for this stack (with and without a gap at ν = 1), and the NDC of Fig. 3b explained. This addresses I-1, I-4. This, with items 2–3, is the smallest set that would resolve the Major findings on the signal.
2. An independent measurement of incompressibility or transport on the same states (I-1, I-4).
3. Line-cut series versus D and T with noise estimates and error bars, and a repeat cooldown, in both devices, with the device and D stated on every panel (I-2, I-3).
4. Supplemental Secs. S1–S4, and a control from a monolayer-only or edge-only configuration (A-02, B-03).
5. The definition of W, the derivation of U, and the red bands of Fig. 1c (C-01–C-03).
6. A common-drift analysis of the field data and the Chern number behind the Středa lines (E-04).
7. A test of the device on a known gapped or correlated system (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: a new platform, the QWRTD, to probe the electronic landscape of tMoS$_2$ | established in part |
| D-01: a robust integer insulating feature at ν = 1 across the measured D range | established in part |
| E-01: a fractional insulating feature near ν = 3/4 for D < −75 mV/nm | established in part |
| E-03: temperature dependence consistent with a generalized Wigner crystal | established (as hedged) |
| F-01: the features are also observed in a second device | established in part |
| G-01: evidence of correlated states in near-AB tMoS$_2$ | established |
| G-02: establish QWRTD as a tool for strong correlations in vdW heterostructures | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | new QWRTD platform to probe tMoS$_2$ | 2 | Partially Supported | Major | Medium |
| A-02 | cutting h-BN suppresses parasitic tunnelling | 2 | Cannot Evaluate | Minor | Low |
| A-03 | QWRTD architecture [33, 34] | 1 | Partially Supported | Minor | Medium |
| A-04 | localized tunnelling spectroscopy | 2 | Partially Supported | Minor | Medium |
| B-01 | ν and D linear in V_Probe, V_PG | 1 | Supported | none | Medium |
| B-02 | d0 ≈ 2 nm, ε = 3.3 | 1 | Supported | none | Medium |
| B-03 | ν–D transformation of raw maps | 2 | Partially Supported | Minor | Medium |
| B-04 | D ≈ −101.6 mV/nm | 1 | Partially Supported | Minor | Medium |
| C-01 | lowest band well isolated | 1 | Partially Supported | Minor | Medium |
| C-02 | W ≈ 15 meV | 1 | Contradicted | Minor | Medium |
| C-03 | U ≈ 25 meV, U/W ≳ 1 | 2 | Unsupported | Minor | Medium |
| D-01 | robust integer insulating feature at ν = 1 | 2 | Partially Supported | Major | Medium |
| D-02 | ν = 1 minimum visible to 100 K | 1 | Partially Supported | Minor | Medium |
| D-03 | consistent with a Mott state | 2 | Partially Supported | Minor | Medium |
| D-04 | Fig. 3b shows I–V and dI/dV | 1 | Partially Supported | Cosmetic | High |
| E-01 | fractional insulating feature near ν = 3/4 | 2 | Partially Supported | Major | Medium |
| E-02 | 3/4 minimum lost above 12 K | 1 | Partially Supported | Minor | Medium |
| E-03 | T dependence consistent with a GWC | 2 | Supported | none | Medium |
| E-04 | 3/4 closer to a Středa trajectory | 1 | Partially Supported | Minor | Medium |
| F-01 | features also seen in a second device | 2 | Partially Supported | Major | Medium |
| F-02 | additional minima at 4/7, 2, 1/3 | 1 | Partially Supported | Minor | Medium |
| F-03 | reproducibility supports moiré association | 2 | Partially Supported | Minor | Medium |
| G-01 | evidence of correlated states | 2 | Supported | none | Medium |
| G-02 | QWRTD established as a tool | 3 | Partially Supported | Major | Medium |
| G-03 | extends tunnelling studies to electron-doped TMD moiré | 1 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Wu et al., Phys. Rev. Lett. 131, 256201 (2023) [paper ref. 20]; arXiv:2311.16655v1 read | full_text | confirmed |
| C-002 | S. Luryi, Appl. Phys. Lett. 52, 501 (1988) [ref. 33] | abstract | confirmed |
| C-003 | S. Jung et al., Nano Lett. 17, 206 (2017) [ref. 34] | abstract | confirmed |
| C-004 | Y. Xu et al., Nature 587, 214 (2020) [ref. 3]; arXiv:2007.11128 read | full_text | confirmed |
| C-005 | L. Britnell et al., Nat. Commun. 4, 1794 (2013) | full_text | corrected (quotation re-recorded verbatim) |
| C-006 | E. C. Regan et al., Nature 579, 359 (2020) [ref. 9]; arXiv:1910.09047 abstract read | abstract | confirmed |
| C-007 | H. Li et al., Nature 597, 650 (2021) [ref. 10] | abstract | confirmed |
| C-008–C-018 | the paper's own references [1], [2], [7], [22], [26], [28], [29], [35]–[38], record-matched in Phase 1 | metadata | unverified (no finding rests on them) |

## Appendix C: Limits of this review

- The Supplemental Material (Secs. S1–S4) was not supplied and does not exist in the arXiv listing or source; claims that rest on it are Cannot Evaluate (A-02) or are judged on the main text (B-01, B-03, C-01, C-02).
- [20] and [3] were read as arXiv preprints, not as published versions; the correction notice on [20] could not be opened. [33], [34], [9] and [10] were read at abstract level only; [1], [2], [7], [22], [26], [28], [29] and [35]–[38] were record-matched only.
- Values read from plots (Figs. 1c, 3a–b, 4a–e) carry reading uncertainties given where used (typically ±1 meV, ±0.005 V, ±0.01–0.02 in ν).
- No prior-literature survey of tunnelling studies of electron-doped TMD moiré systems was made (G-03).
- The calculations (moiré density, capacitance, Středa slopes, Coulomb energy) use stated assumptions; the ε_r range for the Coulomb scale is a speculation.
- The device attribution of Figs. 4a, 4d and 4e is inferred, since the paper does not state it.
- This is an AI-assisted draft for a qualified person to check.
