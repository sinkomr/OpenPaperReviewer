# Review of "Direct observation of reversible ionic polarization at a buried solid-state battery interface"

| | |
|---|---|
| Paper | arXiv:2609.12626, v1 (11 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page, checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ToF-ERDA lithium depth profiles of one sputtered Cu/LiCoO2/LAGP/Fe2O3/Cu thin-film stack measured at 0 V, +1 V, 0 V and −1 V, and NDP of its total Li before biasing. It claims that ±1 V reversibly redistributes ≈ 9.3% of the Li at the buried LCO/LAGP interface with total Li conserved, and interprets this as reversible interfacial ionic (space-charge) polarization. What holds: in Fig. 3, the +1 V profile has less Li at cathode depths and more Li deeper, beyond the scatter of the other three curves, and the profile returns when the bias is removed, with the ERDA Li integral unchanged within ≈ 3–4% (C-01, C-03, C-07). What does not hold as written: the change is not confined to an interface but spans a few hundred nm (C-02, E-04); only +1 V produces it and the return happens on bias removal, not polarity reversal (C-09, C-10); the NDP inventory is 15–23 times below the paper's own ERDA Li integrals, so the absolute numbers and the NDP–ERDA "link" fail (A-03, D-01, D-02, E-01); and the effect rests on single measurements without uncertainty. The most important reason the interpretation is not established: the displaced charge (330 µC/cm² on the paper's own numbers) is at least ~40 times more than an uncompensated space charge can hold at 1 V across ≥ 10 nm, so the process must be electron-compensated, and no current was measured (E-03).

**In plain language.** The authors watched where lithium sits inside a tiny layered battery while applying one volt, and saw some of it move from the cathode toward deeper layers and move back when the voltage was switched off. That observation looks real in their data, though it was made only once. The paper's explanation, that the lithium piles up at one buried boundary as a kind of static electric "polarization", does not fit: the lithium moved over a region much wider than a boundary, and far more charge moved than a static polarization at one volt could hold. The paper's two lithium-counting methods also disagree with each other by more than tenfold.

## 2. What the paper establishes

- **A bias-driven, reversible change in the Li depth profile (C-01, C-03, C-07).** In one sequence on one sample, the +1 V ERDA profile is ≈ 3–4 at.% lower over the LCO depth range and ≈ 3–4 at.% higher over a deeper range; it is a change of shape, not a rigid shift; the second 0 V profile returns to the first within the ≈ ±2 at.% scatter. The three unbiased-like curves in Fig. 3 agree closely with each other, which gives the reader an internal reproducibility check and shows the +1 V difference is larger than that scatter.
- **No net Li loss within the ERDA depth range (C-04, strongest reading).** Integrated over the full range of Fig. 3, the +1 V Li content equals the others within ≈ 3–4% (reviewer's digitization).
- **The stack is resolved (B-01, A-02).** Fig. 2 shows the intended layer sequence, with Li/Co ≈ 1 in the cathode, consistent with LiCoO2 stoichiometry and with a sound ERDA quantification; the areal-density depth to the lower collector matches the stated ≈ 450 nm.
- **The theoretical background is correctly cited (A-05).** Swift & Qi [C-001] predict interfacial potential drops and Li+ space-charge layers in LixCoO2-based solid-state batteries.
- **Method choice.** Heavy-ion ToF-ERDA for multi-element light-element profiling, with NDP calibrated against a certified boron standard, is an appropriate combination for this question (Topics 1–2).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The NDP inventory contradicts the ERDA data, so absolute quantities and the NDP–ERDA link fail (A-03, D-01, D-02, E-01)

The NDP total Li, 2.21 ± 0.08 × 10^16 cm−2 (p. 4), is 15–23 times smaller than the Li areal density obtained by integrating the paper's own ERDA profiles: ≈ 3.3 × 10^17 cm−2 (Fig. 2) and ≈ 5.1 × 10^17 cm−2 (Fig. 3, "0V, 1st"). Fig. 2's Co integral with Li/Co ≈ 1 corresponds to ≈ 100 nm of LiCoO2, i.e. ≈ 3 × 10^17 Li/cm²; the NDP value would correspond to ≈ 7 nm (A-03). (Speculation: 2.21 × 10^16 / 0.0759 ≈ 2.9 × 10^17, so the NDP figure may be the 6Li content; untested.) The redistributed areal density 2.06 × 10^15 cm−2 and the charge 1.7 × 10^−5 C (p. 5) are correct arithmetic on this inventory, but the ERDA data imply ≈ 4–5 × 10^16 cm−2 and ≈ 3.5 × 10^−4 C, about 20 times more (D-01, D-02). NDP was measured only before biasing (pp. 3–4), so it cannot support conservation after biasing, and it does not match ERDA, so it does not "link" the profiles to an independent inventory (E-01). **Resolve:** show the NDP spectrum and analysis (6Li vs total, abundance, area), repeat NDP after the bias sequence, and reconcile it with the ERDA integral.

#### I-2: The "ionic polarization" mechanism is not established; the displaced charge is far beyond 1 V electrostatics and no current was measured (E-03, F-01, F-04)

An uncompensated charge separation at 1 V can hold σ ≤ ε0 εr V/d: ≤ 9 µC/cm² for d ≥ 10 nm even at εr = 100 (E-03 table). Fig. 3's displacement is tens to hundreds of nm (centroid shift ≈ 23 nm; depletion and accumulation centres ≈ 100–300 nm apart). The displaced charge is 330 µC/cm² on the paper's numbers (≥ 37× the limit) or ≈ 7000 µC/cm² on the ERDA inventory (≥ 800×). The Li movement must therefore be charge-compensated by electrons (external current or internal redox), i.e. a faradaic or pseudocapacitive process, or the profile change is not a pure Li displacement. The paper reports no current, charge, impedance or open-circuit voltage, and does not define its polarity convention; as written ("+1 V to the anode", p. 4), the observed motion is opposite to simple Li+ electromigration (C-01). The space-charge framing in the abstract ("insight into the physics of space-charge formation") and the general claim about buried interfaces (F-01) inherit this gap; the main claim (F-04) holds only as a reversible bias-driven redistribution of undetermined mechanism, shown once. **Resolve:** chronoamperometry during each bias step, with the integrated charge compared with the ERDA displacement; a stated polarity convention.

#### I-3: The redistribution is not localized at the interface, and the depth resolution is not quantified (C-02, E-04, A-04)

The +1 V excess spans ≈ 3300–6000 × 10^15 at./cm² (above half its maximum over ≈ 1300, ≈ 140 nm), at least as wide as the whole LAGP layer in Fig. 2 (≈ 1150 × 10^15 at./cm²) and about twice the widest layer transition there; 40–85% of it, depending on how Fig. 3's axis registers to Fig. 2's, lies deeper than the LAGP, at depths Fig. 2 assigns to Fe2O3, the lower Cu and the substrate (C-02). Together with the depletion over the LCO, the change covers ≈ 450 nm, most of the stack, not "a nanometer-scale region" in the paper's own sense of the term, which it uses for scales finer than NDP's "few tens of nanometers" (p. 3, pp. 7–8; E-04). Fig. 3 shows no marker elements, and its unbiased profile differs from Fig. 2's (B-03), so the layers cannot be placed exactly on Fig. 3's axis. "Nanometer-scale resolution" (abstract) is not quantified for this set-up at ≈ 300 nm depth; ref. [13] (abstract only) reports ~10 nm-class Li resolution only near the surface at grazing incidence with light ions (A-04, C-002). **Resolve:** biased profiles with Co, P, Ge, Fe and Cu on the same axis, and a calculated or measured resolution at the interface depth.

#### I-4: The effect size and the conservation rest on single measurements with no uncertainty or stated method (C-04, C-06)

The 9.3% is reproducible from Fig. 3 as the Li lost from the cathode range (8.5–9.9% by the reviewer's digitization), but the same metric gives 3–6% between nominally equivalent states, and Fig. 2's and Fig. 3's unbiased profiles differ by more than the effect (B-03). One sample, one cycle, no error bars, no description of the computation (C-06). Conservation holds within ≈ 1–4% when the integral reaches ≈ 5000 × 10^15 at./cm² or the end of the profile; a window ending at the bottom of the LAGP, as the paper states, gives a 3–8% deficit at +1 V depending on where that layer lies on Fig. 3's axis, and no uncertainty is given (C-04). **Resolve:** report the integrals, windows and uncertainties; repeat the cycle on the same and fresh spots and on a second sample.

#### I-5: The abstract attributes the effect to ±1 V and its reversal to polarity reversal; the data show neither (C-09, C-10)

The sequence is 0 V → +1 V → 0 V → −1 V. The profile is already restored at the second 0 V step (C-07); −1 V produces no distinct change (C-08). So "±1 V results in a reversible redistribution" holds for +1 V only, and "Upon polarity reversal, the lithium redistribution is completely reversed" describes the bias removal (C-09, C-10). The abstract's "9.3% of lithium in the interface region" also differs from the body's "9.3% of the total lithium content in the system" (C-10). **Resolve:** a +1 V → −1 V sequence without the intermediate 0 V step, −1 V from the pristine state, and one stated denominator.

## 4. Minor and cosmetic points

- A-01: "amorphous" is asserted from the deposition temperature; no structural data.
- B-02: Fig. 2 shows Li tracking Co through the whole LCO layer, not "concentrated primarily at the cathode/electrolyte interface".
- B-03: Fig. 2 and Fig. 3 "0V, 1st" are both called the pristine distribution but differ by ≈ 75 nm in Li centroid and 55% in Li integral; their relation (spot, sample, analysis) is not stated.
- C-05: conservation of the total does not show that no Li entered the collector or substrate; 40–85% of the +1 V excess lies below the LAGP.
- C-08: −1 V "restores" cathode Li that was already restored at the preceding 0 V step.
- E-02: recovery after one cycle excludes large persistent changes, not sub-resolution interphases or bias-coupled beam effects; no fluence or spot data, although ToF-ERDA is known to damage battery films [C-002].
- E-05, E-06: the "limited mobile population" and shallow/deep-well interpretations are untested (no time, voltage or temperature dependence); the paper presents the latter as a possibility.
- F-02: the priority claim ("no direct experimental evidence has yet been found") is made without a survey; candidate prior work located at record level only (C-003, C-004, C-005; unverified).
- F-03: "establishes a way for connecting … interfacial resistance" — no electrochemical quantity was measured; the paper elsewhere calls this future work.
- Cosmetic: "2.06 × 10^15 Li atoms per cm−2" (p. 5); ref. [1] lacks venue and pages; [13] lacks its article number.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [6] Swift & Qi [C-001], full text: supports the general p. 2 statement that theory predicts interfacial potentials and space-charge layers (LiPON, open circuit); it does not address bias-driven displacement or its size.
- [13] Mathayan et al. [C-002], abstract only: supports in part the "nanometer-scale resolution" statement (~10 nm-class near the surface with light ions at grazing incidence; coarser otherwise), and warns of higher beam damage for ToF-ERDA in batteries.
- Records of 22 of the 23 references were found and match as cited (ref. [1] has no venue and could not be checked); no notices. [23] and the other medium-priority references were not read beyond their records.

## 7. Methods

- ToF-ERDA (Topic 1): appropriate and the stack is resolved; resolution at depth, analysis code, background, fluence and spots are not stated.
- NDP (Topic 2): calibration reference stated; the result disagrees with ERDA by 15–23× and was not repeated after biasing.
- Sample (Topic 3): sequence and total thickness consistent; no structural or per-layer data.
- Biasing (Topic 4): no current, charge, impedance or polarity convention; the gap with the largest effect on interpretation.
- Processing (Topic 5): the 9.3% and the conservation integral are not described; reproducible from the figure only under particular choices.
- Replication (Topic 6): one sample, one cycle; good agreement among the three unbiased-like curves of Fig. 3.
- Availability (Topic 7): no data or code statement.

## 8. What would settle the open questions

No finding is Critical. The smallest set that would resolve the Major findings is marked (*).

1. (*) The current integrated over each bias step, compared with the ERDA-measured Li displacement, with the polarity convention stated (I-2).
2. (*) The NDP spectrum and analysis (6Li vs total, abundance, area), NDP repeated after biasing, and reconciliation with the ERDA Li integral (I-1).
3. (*) Fig. 3 replotted with Co, P, Ge, Fe, Cu from the same biased measurements, and the depth resolution at the LCO/LAGP depth (I-3).
4. (*) Repeated +1 V/0 V cycles on the same and fresh spots and on a second sample, with the redistributed fraction and the conservation integral given with uncertainties and stated windows (I-4).
5. (*) A +1 V → −1 V sequence without an intermediate 0 V step, and −1 V from the pristine state (I-5).
6. A 0 V ion-fluence series on one spot (E-02); the bias duration and time dependence of the redistributed fraction (E-05).
7. XRD or electron diffraction of a companion film (A-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: ToF-ERDA with nanometer-scale resolution | established in part |
| C-01: +1 V depletes the cathode and accumulates Li deeper | established |
| C-04: total Li conserved | established in part |
| C-06: ≈ 9.3% of Li redistributed | established in part |
| C-07: profile returns on bias removal | established |
| C-09: polarity reversal completely reverses the redistribution | established in part |
| C-10: ±1 V gives a reversible 9.3% redistribution in the interface region | established in part |
| E-03: reversible interfacial ionic polarization, not loss or interphase | established in part |
| F-01: buried interfaces as electrically reconfigurable ionic regions; space-charge insight | established in part |
| F-04: reversible field-driven Li polarization at the buried LCO/LAGP interface | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layers are amorphous | 2 | Unsupported | Minor | Medium |
| A-02 | Stack thickness ≈ 450 nm | 1 | Supported | none | Medium |
| A-03 | NDP total Li 2.21 × 10^16 cm−2 | 2 | Contradicted | Major | High |
| A-04 | ToF-ERDA nanometer-scale resolution | 2 | Partially Supported | Major | Medium |
| A-05 | Theory predicts interfacial space-charge layers | 1 | Supported | none | High |
| B-01 | Fig. 2 resolves the layer sequence | 1 | Supported | none | High |
| B-02 | Li concentrated at the cathode/electrolyte interface | 2 | Contradicted | Minor | High |
| B-03 | Fig. 3 shows the same pristine distribution | 1 | Contradicted | Minor | Medium |
| C-01 | +1 V depletes the cathode and accumulates Li deeper | 2 | Supported | none | Medium |
| C-02 | Accumulation at the LCO/LAGP interface | 2 | Contradicted | Major | Medium |
| C-03 | Not a uniform shift | 1 | Supported | none | High |
| C-04 | Total Li conserved within uncertainty | 2 | Partially Supported | Major | Medium |
| C-05 | No Li losses into collector or substrate | 2 | Unsupported | Minor | Medium |
| C-06 | 9.3% of total Li redistributed | 2 | Partially Supported | Major | Medium |
| C-07 | Removal of bias restores the profile | 2 | Supported | none | Medium |
| C-08 | −1 V restores cathode Li | 2 | Partially Supported | Minor | Medium |
| C-09 | Polarity reversal completely reverses the redistribution | 2 | Partially Supported | Major | High |
| C-10 | ±1 V gives a reversible 9.3% redistribution in the interface region | 2 | Partially Supported | Major | High |
| D-01 | 2.06 × 10^15 Li/cm² redistributed | 2 | Unsupported | Major | High |
| D-02 | ≈ 1 × 10^14 atoms and 1.7 × 10^−5 C over 5 mm² | 2 | Unsupported | Major | High |
| E-01 | NDP/ERDA combination links local changes to the total inventory | 2 | Unsupported | Major | High |
| E-02 | Recovery excludes trapping, decomposition and beam effects | 2 | Partially Supported | Minor | Medium |
| E-03 | Reversible interfacial ionic polarization rather than loss or interphase | 3 | Partially Supported | Major | Medium |
| E-04 | Redistribution over a nanometer-scale region | 2 | Contradicted | Major | Medium |
| E-05 | Only a limited mobile population; the majority immobile | 2 | Unsupported | Minor | Medium |
| E-06 | Shallow-well ions respond, deep-well ions do not | 2 | Unsupported | Minor | Medium |
| F-01 | Buried interfaces as electrically reconfigurable ionic regions; space-charge insight | 3 | Partially Supported | Major | Medium |
| F-02 | No prior direct evidence of reversible field-driven Li redistribution | 3 | Unsupported | Minor | Low |
| F-03 | Establishes a link to space-charge effects, interfacial resistance, low-voltage response | 2 | Unsupported | Minor | High |
| F-04 | Main claim: reversible field-driven Li polarization at the buried LCO/LAGP interface | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Swift & Qi, PRL 122, 167701 (2019) | full_text | confirmed |
| C-002 | Mathayan et al., J. Appl. Phys. 130, 125306 (2021) | abstract | confirmed |
| C-003 | Fuller et al., ACS Energy Lett. 6, 3944 (2021) | metadata | unverified |
| C-004 | Moradpour et al., Adv. Mater. 23, 4141 (2011) | metadata | unverified |
| C-005 | Fuller et al., Adv. Mater. 29, 1604310 (2017) | metadata | unverified |
| C-006 | Zhukovskii et al., PRL 96, 058302 (2006) | metadata | unverified |
| C-007 | Schäfer & Weitzel, Mater. Today Phys. 5, 12 (2018) | metadata | unverified |
| C-008 | Nagpure et al., Electrochim. Acta 56, 4735 (2011) | metadata | unverified |
| C-009 | Dobrovodský et al., NIM B 575, 166118 (2026) | metadata | unverified |
| C-010 | Bard & Faulkner, Electrochemical Methods, 2nd ed. (2001) | none | unverified |

## Appendix C: Limits of this review

- All quantitative findings from the figures rest on the reviewer's digitization of Figs. 2–3 (reading uncertainty ±0.5 at.% and ±50 × 10^15 at./cm²); the underlying data are not available.
- Publisher and repository hosts were unreachable from this session; only arXiv and Crossref were. Ref. [13] was read at abstract level; refs. [7], [9], [10], [15], [23] and the uncited candidate prior work (C-003, C-004, C-005) were confirmed at record level only and not read, so the priority claim (F-02) could not be checked against them.
- The 6Li hypothesis for the NDP value uses a recalled natural abundance (≈ 7.6%) that was not verified in this run; no finding depends on it.
- No supplementary material exists; the experimental details listed as missing in `00_extraction.md` §4 could not be obtained.
- The electrostatic estimate (E-03) is an order-of-magnitude bound with assumed εr (5–100) and separation (0.3–30 nm); its conclusion fails only for sub-nm separation, which Fig. 3 excludes.
