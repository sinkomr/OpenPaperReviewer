# Review of "Stabilization of LaH10 with Thorium: Superconductivity in (La,Th)H10 up to 232 K near 1 Mbar"

| | |
|---|---|
| Paper | arXiv:2611.20170, v1 (15 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 to 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports La–Th superhydrides made by laser-heating La–Th alloys with ammonia borane in diamond anvil cells: cubic XH10 and hexagonal XH9 (X = La,Th) as main phases, with the cubic phase surviving decompression to 93–95 GPa; resistive superconductivity with onsets of 190–232 K at 100–173 GPa, the highest (232 K) at 134 GPa; contactless RF anomalies near 200 K; a superconducting gap of 37 meV from critical-current data; and several minor phases. The phase identification, the stability range of the cubic phase, and superconductivity near 200–230 K with zero resistance and a field shift are established, and the Tc values are above those reported for (La,Ce)H9-10. What is not established is that the superconducting phase is a La–Th solid solution (no composition of the products was measured, and its lattice parameter coincides with that of ThH10 at 173 GPa), so "stabilizes LaH10" and "minimally suppressing" hold only in a narrower form; the gap is a fit parameter of a model whose conditions are not met; and the 253 K and 83 K features rest on RF anomalies without field dependence. The single most important missing piece is the La:Th ratio of the phase that superconducts at 232 K.

**In plain language.** The authors squeezed lanthanum–thorium alloys with a hydrogen source to over a million atmospheres and heated them, making new metal hydrides. Some become superconducting (losing all electrical resistance) at up to 232 K (−41 °C), higher than similar cerium-containing compounds, and keep their structure to somewhat lower pressures than pure lanthanum hydride. But the paper does not show how much thorium is actually inside the superconducting crystals, so it is not yet proven that thorium is what produces these effects. Several further claims, such as a possible superconductor at 253 K, rest on weak signals.

## 2. What the paper establishes

- **Main phases.** fcc XH10 and hcp XH9 are the main products, identified by Le Bail fits with raw diffraction images shown at 126 and 173 GPa (A-01); their volumes are close to those of LaH10 and ThH10 (A-05) [C-006, C-007].
- **Stability on decompression.** In one cell, the fcc phase persists to ~93–95 GPa and the hcp phase to ~90 GPa (A-03), below the ~135 GPa limit reported for Fm-3m LaH10 [C-001].
- **Superconductivity in the La–Th–H samples.** Resistance falls to near zero (residual below 10⁻⁴ of normal-state value, five orders of magnitude in the log plot) in several cells (C-05), with a resistive onset of 232 K at 134 GPa in DAC S1 (C-02), and the transition in DAC S3 shifts linearly by −1.65 K/T up to 16 T (C-06; recomputed 1.69 K/T). Transport results reproduce across five cells at 100–173 GPa (Topic 6), with three contact pairs agreeing in S3 (Topic 3).
- **Comparison with Ce analogues.** Onset Tc values at 100–140 GPa exceed those reported for (La,Ce)H9 and (La,Ce)H9-10 at similar nominal pressures (F-02) [C-002, C-003].
- **Secondary phases.** X3H11-x (B-01), nanocrystalline I4/mmm XH4 with 5–6 nm grains (B-02, recomputed Scherrer size 4.7 nm), XH6 and a possible large-cell XH16 phase stated with the appropriate hedge (B-05).
- **Consistency checks.** The Carbotte strong-coupling estimate (36–41 meV) reproduces and matches the fitted gap value, and the H3S gap used for comparison is correct (E-06) [C-010]; the two-gap preference is reported with its alternative explanation, sample degradation, which the paper documents (E-07); the empirical observation that plotted hydrides lie below Tc = 2P holds for the plotted data (F-07). The pulsed-current set-up includes an analysis of common-mode offsets (Topic 4), and the RF method uses Lenz lenses as established in the literature (D-01) [C-014, C-015].

## 3. Main problems

### 3.1 Critical

None. No headline claim was found to fail outright; the headline problems below leave narrower statements standing.

### 3.2 Major

**(a) The solid-solution premise is not shown (A-02, A-04, F-01, C-03).** The only composition measurement is a standardless EDX of the sputtered precursor (Fig. S2). The fcc product has a = 5.107 Å at 173 GPa, the same as fcc ThH10 at 171 GPa (5.11 Å) [C-006], and at 126 GPa lies between ThH10 and LaH10 [C-006, C-007]. fcc ThH10 alone survives to 85 GPa [C-006], so persistence of an fcc pattern to 93–95 GPa does not by itself show that a La-rich lattice was stabilized. Tc values of 190–216 K at 100–123 GPa exceed known La–H and Th–H phases [C-001, C-003], which does indicate a genuinely ternary superconductor, so the claim stands in narrower form: a La–Th hydride with an fcc XH10-type lattice exists to ~95 GPa, but its La:Th ratio, and hence whether Th "stabilizes LaH10" and costs only ~10 K of Tc relative to LaH10 (243 K at 138 GPa [C-001]), is not established. Pressure-scale differences between laboratories (Topic 1) add uncertainty to every one of these comparisons. *Resolve by* composition of the hydride grains (EDX/WDX of recovered or in-situ samples) and a LaH10 reference made and measured on the same pressure scale.

**(b) The 232 K headline value rests on one cell without field dependence (C-03).** DAC S1 at 134 GPa gives the 232 K onset, but no field, RF or XRD data at that pressure; the onset criterion is not defined and the transition is ~25–30 K wide. Other cells give 205–221 K at 132–140 GPa. *Resolve by* field-dependent R(T) and XRD on S1 at 134 GPa, with a common Tc criterion across cells.

**(c) "Verified by two independent methods" (D-04).** Transport is strong evidence. The RF anomaly near 200 K (D-02) is in a different cell at a different pressure, and its field series mixes carrier frequencies (0 T at 75 MHz, 2–4 T at 10 MHz; shift ~2 K between 2 and 4 T) (D-03). The methods were never applied to the same transition. *Resolve by* RF and transport, with field dependence, in one cell.

**(d) The gap is a model parameter, not a determination (E-03).** The self-field Jc method requires weak-link-free films with thickness ≤ λ [C-004]; the bridge is polycrystalline with intergranular barriers (the paper's own words) and ~2 µm thick against λL ≤ 220 nm. Fit parameters, their covariance and the origin of ±4.5 meV are not given; the cross section is 2×7 µm² in the main text, <1.5×7 µm² in the SI, and neither reproduces the plotted Jc (implied ~18 µm²); the sample degraded during the measurements (S24d); and the current path through "XH9 bridges" is a proposal (E-02). *Resolve by* a direct gap probe (tunnelling, as done for H3S [C-010]) or Jc(T) on a single-phase bridge with full fit reporting.

**(e) The 83 K and 253 K features rest on RF anomalies alone (D-07, D-05).** The 83 K feature in DAC S5 is a sub-mV step after polynomial background subtraction, at the minimum of the raw signal, with no field dependence, in a cell with four phases (B-04, whose assignments are themselves tentative); it appears in the abstract. The ~253 K feature in DAC SM would exceed LaH10's Tc at that pressure [C-001], has no field dependence or resistive counterpart at that pressure, and the XH18 predictions cited for it are at 350 GPa [C-011]. *Resolve by* field shifts at fixed frequency and reproduction in a second cell.

**(f) Phase assignments of the hP13/cF80/A15 mixture (B-04).** The S18 fit has an unrefined profile and an unexplained strong peak; lattice values for the same cell differ between Fig. 2d and Fig. S18/Table S2. The structure types exist in Y–H [C-012], but the La–Th assignments and the XH5.75–6.25 compositions are inferred.

## 4. Minor and cosmetic points

- E-09: "Bc1(0) = 166 Gauss > Bp(0)" contradicts the paper's own Bp(0) = 0.18–0.25 T (p. 9); 166 G is smaller.
- E-05: VF = 4.8×10⁵ m/s is above the 2.5–3.8×10⁵ m/s range the cited source gives as universal for hydrides [C-009].
- F-05: the cited theory [C-005] predicts (La,Th)H10 Tc of 210–242 K at 200 GPa, not ~1 Mbar, and does not (in the parts read) give a 20–30 K increase.
- F-04: "(La,Ce)4H23 … Tc ≈ 68 K … at 67 GPa" could not be confirmed; the source's abstract gives 78 K at 89 GPa [C-008]; the 83 K phase is unidentified.
- F-03: the 20–40 K gain over (La,Ce) compares different phases, La fractions and laboratories; ~15–40 K at nominal pressures.
- C-04: the "bell-shaped" Tc(P) above 134 GPa is not resolved from cell-to-cell scatter.
- C-07: Bc2(0) = 100–120 T is a linear extrapolation; WHH gives ~86 T.
- C-08: λ = 2.45 from a Bloch–Grüneisen fit over 240–300 K and a fixed ωlog/TD factor; DFT comparisons use ordered models at 180–200 GPa.
- C-01, C-09, E-02: phase assignments of transitions (cubic at 100 GPa, XH9 step at 190 K, XH9 bridges) are inferred.
- C-10: the 238–250 K deviation in DAC S3 has no field dependence.
- C-11, F-08: mechanism of low-pressure synthesis and the "cannot exceed ~140 K below 70 GPa" statement are asserted; the latter extrapolates an empirical envelope.
- A-06: non-stoichiometry ±1 H is not separated from the anharmonic and solid-solution effects the paper names.
- A-07: air stability of La2Th films is asserted without data.
- B-03: "single-phase" XH4 with Au residue and no detection limit.
- D-06: Bp(0) formula is given without derivation.
- E-01: "record-high" current has no comparison.
- E-04: ΔC/C = 0.8 is a fit parameter, not a heat-capacity measurement.
- E-08: an upper bound on λL cannot show λL is comparable to grain size.
- F-06: "stable below 100 GPa … Tc up to 232 K" combines properties of different phases at different pressures.
- Cosmetic: the RF text cites "Supporting Figure S18" (an XRD figure) for an RF signal; "Figure 29d" for S29d; the abstract gives 70–80 GPa for the 83 K anomaly measured at 81 GPa; Table S3 gives XH10 Tc(onset) 225 K while S24d gives 228 K and S22b 240 K; reference [68] prints Birch's given name as surname; references [36], [43], [52], [63] lack titles or venues; [15]'s pages are garbled; Table S3 cites "Hall effect measurements" that are not shown.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Deep-dives (04_references): [7] Sun et al. (LaH10 Fm-3m to 135 GPa, Tc 241–243 K at 136–138 GPa) supports the paper's comparison [C-001]; [8] Bi et al. and [9] Chen et al. support the (La,Ce)H values used [C-002, C-003]; [5] Semenok et al. supports the volume comparison but also shows fcc ThH10 stable to 85 GPa, which the paper does not discuss [C-006]; [32] Talantsev and Tallon supports the self-field method only in a regime the sample does not meet (supports in part) [C-004]; [14] Song et al. supports high-Tc (La,Th)H10 but at 200 GPa, not ~1 Mbar (supports in part) [C-005]. Read at abstract level: [26] (78 K at 89 GPa; the paper's 68 K at 67 GPa not found) [C-008]; [33] (universal VF range below the paper's value) [C-009]; [34] H3S gap supports [C-010]; [57] predictions at 350 GPa [C-011]; [21] supports the prototypes [C-012]. Record checks: 63 of 64 identifiable references match; [68] has a first-author mismatch; [39] carries two corrections and an addendum and [46] a correction, neither bearing on claims judged here; several references are incomplete (Phase 1).

## 7. Methods

- Topic 1, pressure: gap. Gauge and calibration not stated; comparisons with other laboratories span pressure differences comparable to inter-scale offsets.
- Topic 2, composition and phases: XRD work is careful (multiple cells, maps, raw images), but no product composition; solid solution inferred.
- Topic 3, transport: sound for superconductivity (zero resistance, field shift, multiple contact pairs); gap for the headline number (one cell, undefined onset).
- Topic 4, critical current and gap: model conditions not met, fit not reported, cross section inconsistent.
- Topic 5, RF: multi-channel agreement near 200 K is a strength; flexible anomaly criteria, unstated backgrounds and no reference runs weaken RF-only claims.
- Topic 6, replication: transport reproduced in five cells; the 232 K, 83 K and 253 K values are single-cell.
- Topic 7, data: on request only.

## 8. What would settle the open questions

1. **La:Th ratio of the superconducting fcc phase** (EDX/WDX of recovered grains, or XRD against same-scale LaH10 and ThH10 references) — decides A-02, A-04, F-01.
2. **Field-dependent R(T) and XRD of DAC S1 at 134 GPa**, with a numerical onset criterion applied to all cells — decides C-03, C-04.
3. **RF and transport on one cell at one pressure, with a zero-field RF curve at the same carrier frequency** — decides D-02–D-04.
4. **Field shift of the 253 K and 83 K RF features at fixed frequency, reproduced in a second cell** — decides D-05, D-07, F-04.
5. **Full report of the Jc fit** (free parameters, covariance, residuals, cross section used) and ideally a direct gap probe — decides E-02–E-04.
6. **Stated pressure gauge and calibration** for each value — affects all literature comparisons.
7. Deposit of raw R(T), I–V and RF data and the fitting script.

No finding is Critical, so there is no minimal set for Critical findings; items 1–2 are the smallest set that would decide the title claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: fcc XH10 and hcp XH9 are the main products | established |
| A-02: mixed La–Th metal sublattice | established in part |
| A-03: XH10 persists to 93–95 GPa, XH9 to ~90 GPa | established |
| A-04: Th stabilizes the LaH10 clathrate at ~1 Mbar | established in part |
| F-01: Th only minimally suppresses Tc | established in part |
| C-02: resistive onset 232 K at 134 GPa | established |
| C-03: 232 K is superconductivity of cubic (La,Th)H10 | established in part |
| D-04: superconductivity verified by two independent methods | established in part |
| E-03: single s-wave gap Δ(0) = 37 meV, 2Δ/kTc = 4.9 | established in part |
| F-02: Tc higher than in Ce-containing analogues | established |
| B-02: nanocrystalline XH4 with 5–6 nm grains | established |
| B-04: hP13, cF80, A15 XH5.75–6.25 at 70 GPa | established in part |
| B-05: XH6 and a possible XH16 | established |
| D-07: Tc ≈ 83 K for XH5.75–6.25 at 70–81 GPa | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | fcc XH10 + hcp XH9 main products | 1 | Supported | none | High |
| A-02 | mixed metal sublattice | 2 | Partially Supported | Major | Medium |
| A-03 | XH10 to 93–95 GPa, XH9 to 90 GPa | 2 | Supported | none | Medium |
| A-04 | Th stabilizes LaH10 clathrate | 2 | Partially Supported | Major | Medium |
| A-05 | volumes close to LaH10/ThH10/ThH9 | 1 | Supported | none | High |
| A-06 | non-stoichiometry ±1 H | 1 | Partially Supported | Minor | Medium |
| A-07 | La2Th films air-stable | 1 | Unsupported | Minor | Medium |
| B-01 | X3H11-x in S1 | 1 | Supported | none | Medium |
| B-02 | XH4 grains 5–6 nm | 1 | Supported | none | Medium |
| B-03 | XH4 single-phase | 1 | Partially Supported | Minor | Medium |
| B-04 | hP13, cF80, A15 at 70 GPa | 2 | Partially Supported | Major | Medium |
| B-05 | XH6 and possible XH16 | 2 | Supported | none | Medium |
| C-01 | cubic XH10, Tc > 190 K at ~100 GPa | 2 | Partially Supported | Minor | Medium |
| C-02 | resistive onset 232 K at 134 GPa | 2 | Supported | none | High |
| C-03 | 232 K is SC of cubic (La,Th)H10 | 2 | Partially Supported | Major | Medium |
| C-04 | bell-shaped Tc(P) | 1 | Partially Supported | Minor | Medium |
| C-05 | near-zero residual resistance | 1 | Supported | none | High |
| C-06 | dTc/dB = −1.65 K/T | 1 | Supported | none | High |
| C-07 | ξ(0), Bc2(0) = 100–120 T | 1 | Partially Supported | Minor | Medium |
| C-08 | TD, ωlog, λ ≈ 2.45 agree with DFT | 2 | Partially Supported | Minor | Medium |
| C-09 | 190 K step is XH9 | 2 | Partially Supported | Minor | Medium |
| C-10 | 238–250 K anomaly may be XH16 SC | 3 | Unsupported | Minor | Medium |
| C-11 | low-P synthesis ≠ decompression | 2 | Unsupported | Minor | Medium |
| D-01 | Lenz lenses raise filling factor | 1 | Supported | none | Medium |
| D-02 | ~203 K RF signal is (La,Th)H9-10 | 2 | Partially Supported | Minor | Medium |
| D-03 | RF transition shifts in 0–4 T | 2 | Partially Supported | Minor | Medium |
| D-04 | SC verified by two independent methods | 2 | Partially Supported | Major | Medium |
| D-05 | XH16 gives 253 K RF signal | 3 | Unsupported | Major | Medium |
| D-06 | Bp(0) ≈ 0.18–0.25 T | 1 | Partially Supported | Minor | Medium |
| D-07 | XH5.75–6.25 Tc ≈ 83 K at 81 GPa | 2 | Partially Supported | Major | Medium |
| E-01 | record-high 380 mA | 1 | Unsupported | Minor | Medium |
| E-02 | current limited by XH9 bridges, Tc(offset) 175 K | 2 | Partially Supported | Minor | Medium |
| E-03 | Δ(0) = 37 meV, 2Δ/kTc = 4.9 | 2 | Partially Supported | Major | Medium |
| E-04 | ΔC/C, λL ≤ 220 nm, κ ≤ 80 | 2 | Partially Supported | Minor | Medium |
| E-05 | VF typical for superhydrides | 1 | Partially Supported | Minor | Medium |
| E-06 | Carbotte estimate agrees | 1 | Supported | none | High |
| E-07 | two-gap fits better; degradation | 1 | Supported | none | Medium |
| E-08 | λL ~ grain size excludes Meissner | 2 | Unsupported | Minor | Medium |
| E-09 | Bc1(0) = 166 G > Bp(0) | 1 | Contradicted | Minor | High |
| F-01 | Th minimally suppresses Tc | 2 | Partially Supported | Major | Medium |
| F-02 | Tc higher than Ce analogues | 2 | Supported | none | Medium |
| F-03 | Ce→Th raises Tc by 20–40 K | 2 | Partially Supported | Minor | Medium |
| F-04 | Ce→Th raises A15 Tc to 83 K | 2 | Unsupported | Minor | Medium |
| F-05 | theory: +20–30 K near 1 Mbar | 2 | Partially Supported | Minor | Medium |
| F-06 | set stable <100 GPa with Tc to 232 K | 1 | Partially Supported | Minor | High |
| F-07 | max Tc = 2P not crossed | 2 | Supported | none | Medium |
| F-08 | no Tc well above 140 K below 70 GPa | 2 | Unsupported | Minor | Medium |

Counts: 14 Supported, 24 Partially Supported, 8 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sun et al., Nat. Commun. 12, 6863 (2021) | full_text | confirmed |
| C-002 | Bi et al., Nat. Commun. 13, 5952 (2022) | full_text | confirmed |
| C-003 | Chen et al., Nat. Commun. 14, 2660 (2023) | full_text | confirmed |
| C-004 | Talantsev and Tallon, Nat. Commun. 6, 7820 (2015) | full_text | confirmed |
| C-005 | Song et al., J. Phys. Chem. C 128, 2656 (2024) (arXiv v2 full text; published abstract) | full_text | confirmed |
| C-006 | Semenok et al., Mater. Today 33, 36 (2020) (arXiv version) | full_text | confirmed |
| C-007 | Drozdov et al., Nature 569, 528 (2019) (arXiv version) | full_text | confirmed |
| C-008 | Wang et al., JACS 148, 24000 (2026) | abstract | confirmed |
| C-009 | Talantsev, Matter Radiat. Extremes 7, 058403 (2022) | abstract | confirmed |
| C-010 | Du et al., Nature 641, 619 (2025) | abstract | confirmed |
| C-011 | Zhong et al., JACS 144, 13394 (2022) | abstract | confirmed |
| C-012 | Aslandukova et al., Sci. Adv. 10, eadl5416 (2024) | abstract | confirmed |
| C-013 | Timofeev et al., Rev. Sci. Instrum. 73, 371 (2002) | abstract | unverified |
| C-014 | Spengler et al., PLOS ONE 12, e0182779 (2017) | abstract | confirmed |
| C-015 | Meier et al., Sci. Adv. 3, eaao5242 (2017) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supporting Information was in the PDF; no ancillary files exist. Raw data are not available, so onset criteria, fits and RF background subtractions could not be re-done; values were read from figures.
- [14] was read as the arXiv v2 preprint plus the published abstract; the published full text (which differs, 242 K vs 210 K) was not read. [5] and [2] were read as arXiv versions.
- [26], [33], [34], [57], [21], [54], [55] were read at abstract level only; the "68 K at 67 GPa" value attributed to [26] could not be checked.
- C-013 (benchmark for the ad hoc RF checklist items P-56, P-57) was not verified: its abstract does not address those practices, so those items are unverified judgement.
- Incomplete references [36], [43], [52], [63] and [15] could not be identified or checked.
- No sub-agent tool was available; all phases ran in one agent, and the Phase 7 check is a self-check, not a fresh-agent verification (see 07_verification.md).
