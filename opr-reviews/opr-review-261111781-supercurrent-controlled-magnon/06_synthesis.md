# Review of "Supercurrent-controlled magnon transport via suppression of the superconducting gap"

| | |
|---|---|
| Paper | arXiv:2611.11781, v1 (9 Nov 2026); related DOI 10.1103/jlhg-yy14 (Physical Review Applied) |
| Notices on the paper | none found (arXiv abstract page and Crossref record checked) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. One source the review mentions, Kupriyanov and Lukichev 1980 (C-005), could not be opened; no verdict rests on it. Bardeen 1962 (C-001) was read only as an abstract.

## 1. Summary

The paper places a superconducting Nb strip between a Pt magnon injector and a Pt detector on YIG and reports that a dc supercurrent in the Nb lowers the thermally excited nonlocal magnon signal by about 10-15% at 2-3 K, symmetrically in current, with no such change in a control device that has an AlOx spacer under the Nb, and none at 4-5 K. That observation is well supported on the one device shown, and heating of the contacts and the Oersted field are convincingly excluded (C-01, C-04, C-05, C-07, E-02). The paper attributes the effect to supercurrent-induced reduction of the superconducting gap, which increases magnon loss into Nb quasiparticles, and says a BCS model reproduces the data quantitatively. That attribution is only partly established (E-01). The single most important reason is that the quantitative agreement rests on a gap-versus-current relation, Eq. (2), that makes the gap vanish at the measured critical current; standard depairing theory keeps the gap at or above about 0.82 of its zero-current value, and with it the model predicts a change about six times smaller than observed (D-03, D-08). The agreement also depends on an unreported, cross-device normalization B (D-02).

**In plain language.** The authors show that running a lossless electrical current through a superconducting strip on a magnetic film reduces how many magnetic excitations (magnons) reach a detector on the other side, at very low temperature. This part is convincing. They explain it as the current weakening the superconductor so that it soaks up more magnons. The calculation offered as proof uses a formula that exaggerates how much the current weakens the superconductor; with the standard formula the calculated effect is much smaller than the measured one. So the effect is real for this device, but its cause is not pinned down.

## 2. What the paper establishes

- **A supercurrent modulates nonlocal thermal magnon transport (C-01, C-02, E-02).** In one YIG/Nb device, A2ω falls from about 126 nV to 106-110 nV at ±1.5 mA at 2 K and from about 97 to 84-88 nV at 3 K, many error bars, even in current, and on both polarities (Fig. 3).
- **The effect needs direct YIG/Nb contact (C-04, C-06, B-01).** A control device with 20 nm AlOx under the Nb shows no comparable change and no magnon-driven Nb voltage.
- **Ordinary artefacts are excluded.** Contact heating is ruled out by the control (C-05); the Oersted field is two to three orders of magnitude below the applied field and, being odd in current, could not produce an even effect (C-07, C-08); the Nb stays below the measured critical current throughout, consistent with Fig. 9 (C-03). The modulation uses a dissipationless supercurrent (E-04), and the device demonstrates a route to control magnons via superconductivity (E-05).
- **The model is specified well enough to reproduce.** The reviewer evaluated Eq. (3) with the paper's inputs and reproduced the Fig. 4(b) curves (D-07), confirmed that they are insensitive to δμ over 0.1-100 µeV (D-09), and that the heating estimate follows from Fig. 9 (D-04). All current densities and the correction factor recompute (A-10, D-02).
- Routine characterization holds: the 1ω/2ω behaviour (A-05, A-06), the cosine fit (A-07), Tc values and the hedged interpretation of the Tc shift (A-08, A-09), coercive field (A-04).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright: the observation stands, and the mechanism claims stand in a narrower form.

### 3.2 Major

**The gap-suppression relation, Eq. (2), overstates the effect of the current (D-03, D-08, D-10, E-01).** Eq. (2), Δ = Δ0 sqrt(1 − Is²/Ic²), is used with the measured Ic of a 10 µm × 20 nm strip and gives Δ = 0.66 Δ0 at 2 K and 1.5 mA. In Ginzburg-Landau depairing theory the reduced order parameter stays between √(2/3) ≈ 0.82 and 1 up to the depairing current (Clem and Kogan, C-007), so the gap does not vanish; at 75% of the depairing current it is about 0.95 Δ0. The paper's own fit of Ic(T) gives an exponent β = 0.504 (App. E), far from the depairing (1 − t²)^3/2 dependence (C-007), indicating that the measured Ic is not the depairing current and the true gap suppression is smaller still. The strip is also much wider than its Pearl length, so the current is not uniform, as both C-004 and C-007 require. With the GL relation, the reviewer's evaluation of Eq. (3) gives M(1.5 mA) ≈ 1.09 at 2 K instead of about 1.55 measured. The paper's explanation of the high-current discrepancy by a limited validity of Eq. (2) (D-10) goes the wrong way: a more accurate relation would lower the model curves. Resolution: measure Δ(Is) in the strip (tunnel junction, kinetic inductance), or compute it for the actual geometry, and redo Fig. 4(b).

**The normalization B rests on an unreported, injector-only correction (D-01, D-02).** M = (B − A(Is))/(B − A(0)) takes B from a different device, corrected by scaling its injector current so the injectors' local spin Seebeck amplitudes match (App. D). The detector side is not corrected, B is not reported, and its measurement is not shown. Without correction, B would be smaller than A(0). Estimated from the figures, B ≈ 156 nV at 2 K and ≈ 124 nV at 3 K, 27-35% above an I² scaling of the plotted control; since B − A(0) is only about a fifth of B, a 10% change in B changes M − 1 about twofold. The amplitude of the model-data agreement is therefore not a sharp test. Resolution: report B with raw data and an uncertainty; calibrate the detector; preferably use a same-device reference.

**The quasiparticle interpretation is indirect (B-02, B-04, E-03).** The Nb voltage of Fig. 2(b) shows that magnon spin current enters the Nb, but its identification as the quasiparticle inverse spin Hall effect is not tested, and its temperature dependence (largest at 3 K, negligible at 4-5 K) is the opposite of the cited study, where the signal appears just below Tc and decays deep in the superconducting state (C-002). The paper's own Eq. (3) predicts more magnon-induced quasiparticle excitation at 4-5 K than at 2 K (D-12). The supercurrent dependence of the quasiparticle signal itself is not measured, so "direct experimental evidence" of an interaction with quasiparticles overstates what is shown. Resolution: measure the Nb voltage against Is and through Tc on the same device.

**The mechanism is not separated from other effects of the current-carrying superconducting state (E-01).** Because the quantitative test is not decisive, other even-in-current effects that need the superconducting state and direct contact (edge Meissner currents, interfacial thermal effects, vortex-related dissipation near Ic) are not excluded. The control cannot test the gap-suppression step separately, because its Nb has a Tc about 2 K higher and an unreported Ic (C-06). The strongest reading is that the supercurrent modulates magnon transport through an interaction requiring direct YIG/superconductor contact and the superconducting state, consistent with but not establishing gap suppression.

## 4. Minor and cosmetic points

- The model's reason for the 4-5 K null differs from the one stated: Eq. (3) gives larger, not smaller, excitation at Is = 0 at 4-5 K; the null comes from a smaller relative sensitivity (D-11 Partially Supported, D-12 Contradicted).
- Eq. (3) replaces the thermal magnon-energy integral of the spin Seebeck theory it extends (Kato et al., C-003) by a single δμ (D-06).
- The damping increase at 2 K is within one combined uncertainty (A-02), so its attribution to GGG paramagnetism is not established (A-03); the 300 K inhomogeneous linewidth is negative by two uncertainties.
- "Epitaxially crystallized" is not supported by structural data (A-01).
- At 4 K the outermost YIG/Nb points are about 5 nV low, and the control has one-sided low points at −1.5 mA at 2-3 K; neither is discussed (C-02, C-04).
- The abstract states the decrease without its 2-3 K restriction (C-01).
- "Pave the way for energy-efficient magnonic devices" has no device metric (E-06); the framing sentence of the abstract is not testable (E-07).
- Error bars, lock-in settings, sweep order and the number of devices are not stated (Topic 1); the voltage criterion for "superconducting" is not given (C-03).
- Fig. 7 caption: the PDF text layer contains an overlapping "3.75 × 10⁹"; the rendered value 7.5 × 10⁹ A/m² is correct (C-08).

## 6. References

- Jeon et al. 2020 [20] (C-002, full text): supports in part. Same system and signal type, but a transition-state effect near Tc with the opposite temperature trend.
- Kato et al. 2019 [33] (C-003, full text): supports in part. Coherence factor and kernel as used; the spin Seebeck case integrates over magnon energies.
- Anthore et al. 2003 [23] (C-004, full text): supports in part. Gap reduction by supercurrent in a narrow wire with uniform current; no support for Eq. (2) specifically.
- Bardeen 1962 [29] (C-001, abstract only): could not access the full text; the abstract restricts the treatment to specimens smaller than the coherence distance.
- Kupriyanov and Lukichev 1980 [22] (C-005): could not access; record confirmed.
- Cornelissen et al. 2016 [34] (C-006, full text): supports in part (µeV-scale chemical potentials, room temperature, electrical injection).
- Not on the reading list but read: Goennenwein et al. [24] (C-008), Cornelissen and van Wees [25] (C-009), Serha et al. [39] (C-010). Uncited but relevant: Clem and Kogan 2012 (C-007).
- All 41 reference records matched their DOIs; notices (publisher's note or correction) exist on [13], [16] and [39], none a retraction.

## 7. Methods

Sound: the nonlocal measurement and its symmetry check (Topic 1), the spacer control as a test of interfacial coupling (Topic 2), the heating estimate using the Nb as thermometer (Topic 5), and a model description precise enough to reproduce (Topic 8). Gaps: the B normalization (Topic 3), the gap-current relation and the nature of Ic (Topic 4), the identification of the Nb voltage (Topic 6), acquisition details and replication (Topic 1), FMR damping resolution (Topic 7), and no public data (Topic 8).

## 8. What would settle the open questions

Smallest set for the Major findings, marked *.

1. * Measure the gap under current in this Nb strip (tunnel junction or kinetic inductance), or compute it from depairing theory for the actual geometry, and redo the Eq. (3) comparison with it (D-03, D-08, E-01).
2. * Report B at each temperature with raw data and uncertainty, with a detector-side calibration or a same-device reference (D-01, D-02).
3. * Measure the Nb quasiparticle voltage as a function of Is, and through Tc, on the same device (B-02, E-03).
4. Repeat Fig. 3 on a second YIG/Nb device, and give error-bar definitions and sweep order (C-01, E-02).
5. Report the control's Ic(T) and compare the two samples at equal Is/Ic (C-06, E-01).
6. A field-induced gap suppression giving the same signal change for the same Δ would independently test the mechanism (E-01).
7. Evaluate Eq. (3) with the spin Seebeck magnon-energy weighting (D-06), and show its Is = 0 numerator versus temperature (D-12).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: magnon signal decreases as supercurrent increases | established |
| E-02: supercurrent-controlled magnon transport demonstrated | established |
| E-01: suppression originates from gap reduction enhancing dissipation via Bogoliubov quasiparticles | established in part |
| E-03: direct evidence of supercurrent-controlled magnon-quasiparticle interaction | established in part |
| E-04: magnon modulation without Joule heating | established |
| E-05: a new route to control magnons via superconductivity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | YIG sputtered and epitaxially crystallized | 1 | Partially Supported | Minor | Medium |
| A-02 | Damping increases at 2 K | 1 | Unsupported | Minor | High |
| A-03 | Increase due to GGG paramagnetism | 1 | Unsupported | Minor | Medium |
| A-04 | Coercive field 0.2 mT | 1 | Supported | none | High |
| A-05 | 1ω flat, 2ω angle dependent | 1 | Supported | none | High |
| A-06 | Low-T loss of electrical signal, cited | 1 | Supported | none | Medium |
| A-07 | Cosine fit for A2ω | 1 | Supported | none | High |
| A-08 | Tc values; 2 K lower on YIG/Nb | 1 | Supported | none | Medium |
| A-09 | Tc shift: exchange field or disorder | 2 | Supported | none | Medium |
| A-10 | Current densities | 1 | Supported | none | High |
| B-01 | Nb angle signal only on YIG/Nb | 2 | Supported | none | High |
| B-02 | Signal is quasiparticle ISHE | 2 | Partially Supported | Major | Medium |
| B-03 | Largest at 3 K, negligible at 4-5 K | 1 | Supported | none | High |
| B-04 | Governed by Δ and δμ, consistent with [20,21] | 2 | Unsupported | Minor | Medium |
| C-01 | Signal decreases with supercurrent | 2 | Supported | none | Medium |
| C-02 | Monotonic at 2-3 K, unchanged at 4-5 K | 2 | Supported | none | Medium |
| C-03 | Nb kept superconducting | 1 | Supported | none | Medium |
| C-04 | Control shows no dependence | 2 | Supported | none | Medium |
| C-05 | Contact heating ruled out | 2 | Supported | none | Medium |
| C-06 | Interfacial interaction indicated | 2 | Supported | none | Medium |
| C-07 | Oersted field negligible | 1 | Supported | none | High |
| C-08 | Oersted difference > 10³ below 30 mT | 1 | Supported | none | High |
| D-01 | Dissipation ∝ B − A(Is) | 2 | Partially Supported | Major | Medium |
| D-02 | B corrected by local SSE ratio | 2 | Unsupported | Major | Medium |
| D-03 | Eq. (2) gap vs supercurrent | 2 | Contradicted | Major | Medium |
| D-04 | Injector heating 0.7-1.35 K | 1 | Supported | none | Medium |
| D-05 | Tc 6.5 K, β = 0.504 | 1 | Supported | none | High |
| D-06 | Eq. (3) extends earlier models | 2 | Partially Supported | Minor | Medium |
| D-07 | Calculation agrees with data | 2 | Supported | none | Medium |
| D-08 | Quantitatively explained by gap suppression | 2 | Unsupported | Major | Medium |
| D-09 | Insensitive to δμ in 1-10 µeV | 1 | Supported | none | Medium |
| D-10 | High-current discrepancy from Eq. (2) validity | 1 | Unsupported | Minor | Medium |
| D-11 | 4-5 K null from inefficient excitation | 2 | Partially Supported | Minor | Medium |
| D-12 | DOS overlap already small at 4-5 K | 2 | Contradicted | Minor | Medium |
| E-01 | Gap reduction mechanism via quasiparticles | 3 | Partially Supported | Major | Medium |
| E-02 | Supercurrent-controlled magnon transport | 2 | Supported | none | Medium |
| E-03 | Direct evidence of magnon-quasiparticle interaction | 2 | Partially Supported | Major | Medium |
| E-04 | Modulation without Joule heating | 2 | Supported | none | Medium |
| E-05 | New route to control magnons | 2 | Supported | none | Medium |
| E-06 | Pave the way for energy-efficient devices | 1 | Unsupported | Minor | Medium |
| E-07 | Framing: interaction largely unexplored | 1 | Unsupported | Cosmetic | Medium |

Counts: 24 Supported, 7 Partially Supported, 8 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bardeen, Rev. Mod. Phys. 34, 667 (1962) | abstract | confirmed |
| C-002 | Jeon et al., ACS Nano 14, 15874 (2020) | full_text | confirmed |
| C-003 | Kato et al., Phys. Rev. B 99, 144411 (2019) | full_text | confirmed |
| C-004 | Anthore, Pothier, Esteve, Phys. Rev. Lett. 90, 127001 (2003) | full_text | confirmed |
| C-005 | Kupriyanov and Lukichev, Sov. J. Low Temp. Phys. 6, 210 (1980) | metadata | unverified |
| C-006 | Cornelissen et al., Phys. Rev. B 94, 014412 (2016) | full_text | confirmed |
| C-007 | Clem and Kogan, Phys. Rev. B 86, 174521 (2012) | full_text | corrected (quotation fixed in Phase 7) |
| C-008 | Goennenwein et al., Appl. Phys. Lett. 107, 172405 (2015) | full_text | confirmed |
| C-009 | Cornelissen and van Wees, Phys. Rev. B 94, 180402 (2016) | full_text | confirmed |
| C-010 | Serha et al., npj Spintronics 2, 29 (2024) | full_text | confirmed |
| C-011 | Cornelissen et al., Nat. Phys. 11, 1022 (2015) | full_text | removed |

## Appendix C: Limits of this review

- Bardeen 1962 [29], the cited source of Eq. (2), could be read only as an abstract (APS full text blocked); whether Eq. (2) appears in it was not checked. The D-03 verdict rests on the paper's own Ic fit and on Clem and Kogan (C-007), read in full.
- Kupriyanov and Lukichev [22] could not be opened.
- References [19], [21], [26]-[28], [32], [35] and [41] were not opened; no verdict rests on them.
- Full texts were read from arXiv versions, which may differ in detail from the published versions.
- The data are not public; values from Figs. 3, 4(b), 8 and 9 were read from rendered plots (±1 nV or ±0.02 mA), and B was estimated from them. The reviewer's evaluation of Eq. (3) used Ic values read from Fig. 9.
- The statement that the 10 µm strip is much wider than its Pearl length uses an assumed thin-Nb penetration depth of 100-150 nm (Λ ≈ 1-2.3 µm); this value was not taken from a source opened in this run.
- No supplementary material exists; none was missing.
- A single agent ran all phases; Phase 7 was not done in a fresh context (see `07_verification.md`).
