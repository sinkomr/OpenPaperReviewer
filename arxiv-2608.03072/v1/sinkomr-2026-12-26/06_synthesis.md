# Review of "Pressure induced magnetic-field-free superconducting diode effect in NbSe2 flake"

| | |
|---|---|
| Paper | arXiv:2608.03072v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material (Methods, Figs. S1-S12) was not available.

## 1. Summary

The paper reports that a thin NbSe2 flake in a diamond anvil cell develops a superconducting diode effect at zero applied field, links it to pressure-broken inversion symmetry seen in second-harmonic generation (SHG), and argues that a mainly field-even diode shows that time-reversal symmetry need not be explicitly broken, challenging the prevailing theory. The data do show unequal critical currents of a few per cent at zero applied field in Device 1 in several states. The field-even behaviour shows that the applied field does not set the asymmetry, but not whether time reversal is broken, so nothing shown challenges the established symmetry requirement: an unswitched source or a heating process remains possible. The attribution to pressure is also weakened, because every large asymmetry followed a warm-up of the cell.

**In plain language.** A superconducting diode lets resistance-free current flow more easily one way than the other. The authors see this in a squeezed flake with no magnet switched on. That observation is visible in their plots. Their explanation of why it happens, and what it says about basic symmetry rules, is not yet shown.

## 2. What the paper establishes

- In Device 1 at 6.7 GPa the two critical currents differ (η = 4.9 %, B-01) and the outgoing and return branches coincide (A-02). Similar splits appear at 7.6, 8.4 and 9.2 GPa (D-01, H-01 in part).
- A square-wave drive switches the device between zero and finite voltage with polarity (B-03, with the caveat below).
- The asymmetry peaks at zero field (D-07), is mainly even over the measured range (D-08 in part), and so differs from the field-odd diode of ambient NbSe2 (D-09).
- The polarity stays forward at every loading with a diode from 6.3 GPa up (C-04).
- The sign survives inversion of the cell, so a static cryostat field is not its source (C-07). The asymmetry vanished after repeated cycling at 9.5 GPa (C-08) and does not follow pressure monotonically (C-06), both reported openly.
- The argument that a q3 coefficient must change sign under time reversal is correct (G-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Nothing shown challenges the symmetry requirement (G-03; G-01)

For equilibrium critical currents with only the applied field breaking time reversal, Ic+(B) = |Ic−(−B)| (Yuan and Fu, arXiv:2106.01909), so ΔIc is odd in B and zero at B = 0. A non-zero, mainly even ΔIc therefore points to something else: spontaneous order, a moment or local flux not reversed by ±1000 Oe, or a non-equilibrium process such as heating. The paper's own Discussion (p. 6) says as much: its model needs "implicit" breaking or a current-driven non-equilibrium mechanism. Both fall within existing requirements, so the abstract's "challenges the prevailing theoretical paradigm" is not established (G-03, Critical). The narrower inference that the source is not one the applied field reverses does stand in part (G-01, Major). A field-even zero-field diode interpreted as occurring under time reversal was also already reported for strained PbTaSe2 (arXiv:2406.08157). What would resolve it: field-training from ±B, pulsed-current measurements and heating controls.

### 3.2 Major

#### I-2: Pressure is not separated from thermal history, and the onset is not sharp (H-01, C-03, H-03)

Read from Fig. 2A, η is +0.6 % at 3.7 GPa, −0.4 % at 5.0 and 5.9 GPa, +1.2 % at 6.3 and +0.8 % at 7.2 GPa, all reached by loading except 5.9. Every value of 3 % or more (6.7, 7.6, 8.4, 9.2 GPa) followed a warm-up without loading. A split of 0.05 mA at 3.7 GPa equals that counted as a diode at 7.2 GPa, so either weak asymmetries precede the stated onset or such splits are within scatter. A forward split that persists from loading to loading does begin at 6.3 GPa. Device-design claims (H-03) rest on control that is not shown. What would resolve it: switching statistics, and pressure series separated from thermal cycles on several devices.

#### I-3: The field dependence is only approximately even (D-08)

At ±50 Oe ΔIc is 0.105 and 0.055 mA; at ±100 Oe, 0.050 and 0.016 mA. The claim holds in the narrower form "mainly even, with an unexplained unequal part at low field". Fine field steps with a calibrated zero and repeats would decide whether this is a field offset or an odd component.

![Fig. 3D: asymmetry versus field](figures/fig3d.png)

*Compare the points at +50 and −50 Oe, and at +100 and −100 Oe. From Fig. 3D of Zhu et al., arXiv:2608.03072v1; cropped and enlarged.*

#### I-4: Intrinsic origin and replication are not shown in what is available (A-03, E-01, E-02, E-03)

Branch overlap excludes hysteretic heating, not current-odd heating. The lead-swap test (Fig. S10) and Devices 2-5 (Figs. S6-S10) are not supplied. Even as described, a swap excludes the electronics, not contact or geometric thermal asymmetry; the cited FeSe work attributes a field-free diode to exactly such a thermoelectric cause (arXiv:2409.01715). A rough estimate from Fig. 3B says about 2 K of polarity-dependent temperature difference would be needed if the weak spot sits at the bath temperature, which argues against a weak Peltier effect but not against a contact hot spot.

#### I-5: Pressure-broken inversion symmetry and a polarization are not established (F-02, F-03, F-10, F-11)

The main text shows SHG only at 7.9-15.9 GPa, without an ambient reference, intensity scale or cell background, on a flake not identified as a transport device; the low-pressure null and onset are in Fig. S11. Odd-layer NbSe2 lacks inversion without pressure. The unequal lobes at 11.9 and 15.9 GPa do indicate broken three-fold symmetry, which under C1v allows a polar axis, but no net polarization is measured (F-10). The current-direction correlation is in Fig. S12. What would resolve it: SHG on the measured flake from ambient upward, with fitted tensor components.

#### I-6: The proposed model is not tested against data (G-02, G-05)

A zero-field asymmetry without field or ferromagnet is observed (G-02); whether it arises "without explicitly breaking TRS" is not determined. The q3 model writes no functional, assumes a time-odd order that is not observed, and is compared with no measurement.

## 4. Minor and cosmetic points

- "Over 100 cycles (1 hour)": at 0.008 Hz one hour holds about 30 cycles, as Fig. 1E's 120 s period shows (B-02, Contradicted).
- Text says polarity is robust across all fields, while ΔIc is negative at ±1000 Oe (D-06, Contradicted); "vanishes above 1000 Oe" has no data (D-10); the reversal is below point-to-point variation (D-11).
- Fig. 1E's 3.13 mA at 11.0 GPa matches no plotted V-I curve; at 10.5 GPa both critical currents are below it (B-03).
- η at 7.6 GPa is about 3 % in Fig. 2A and 4.5-5 % in Fig. 3B (D-04).
- Ref 52 gives an empirical Ic(T) law for another material, not BCS behaviour of Ic (D-02). Ic is not followed to Tc (D-03).
- Unsupported asides: contact explanation at 2.2 GPa (C-02), implicit locking mechanism (C-05), distinction from magnetochiral anisotropy (C-10), "must induce" inversion breaking (F-01), global SHG (F-07), sliding/stretching (F-08), generalisation (G-06), magnetic order (G-08).
- Narrower than written: recovery at 10.5 GPa (C-11), armchair assignment (F-04), C1v fit (F-09), q3 asymmetry (G-04), prior-work summary (H-02).
- Cannot be judged: C-09, F-05, F-06.
- Fig. 3D's right axis reads "η / 100%" for values in per cent.

## 6. References

Refs 8 and 10 support their use. Refs 19 and 58 support it in part (other material; no pressure). Ref 37 reports a field-free diode but attributes it to a thermoelectric mechanism the paper does not mention. Ref 52 does not support the BCS statement (preprint read). Refs 23 and 51 could not be read.

## 7. Methods

Sound: four-branch sweeps, warming the magnet, fields of both signs, the cell-inversion test. Gaps: no switching statistics or uncertainties; no test of current-odd heating; pressure confounded with thermal history; no even/odd analysis; SHG without reference; supplement and data unavailable.

## 8. What would settle the open questions

1. (Smallest set for I-1) Pulsed Ic+ and Ic− versus pulse width and duty, and field training from ±B, on a device showing the effect.
2. (Smallest set for I-1) Fine, repeated ΔIc(B) near zero with calibrated field, split into even and odd parts.
3. Switching-current histograms at each pressure.
4. Thermal cycles at fixed load, and loading without cycles.
5. SHG on the transport flake from ambient pressure, with tensor values and cell background.
6. Posting Figs. S1-S12 and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| H-01: pressure-induced zero-field SDE | established in part |
| D-08: diode is even in B | established in part |
| G-01: evenness implies no explicit TRS breaking | established in part |
| G-02: diode without explicit TRS breaking | established in part |
| G-03: challenges the paradigm | not established |
| F-02: pressure breaks inversion (SHG) | established in part |
| E-02: intrinsic origin | established in part |
| E-03: replicated in multiple devices | not established |
| H-03: platform for field-free devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | flake thickness | 1 | Supported | none | Medium |
| A-02 | sweeps coincide | 1 | Supported | none | High |
| A-03 | thermal effects negligible | 2 | Partially Supported | Major | High |
| B-01 | 4.9 % efficiency at 6.7 GPa | 2 | Supported | none | High |
| B-02 | 100 cycles in 1 hour | 2 | Contradicted | Minor | High |
| B-03 | rectification at 11.0 GPa | 2 | Partially Supported | Minor | Medium |
| C-01 | two steps at 2.2 GPa | 1 | Supported | none | High |
| C-02 | incomplete contact | 1 | Unsupported | Minor | Medium |
| C-03 | onset at 6.3 GPa | 2 | Partially Supported | Major | Medium |
| C-04 | polarity preserved | 2 | Supported | none | High |
| C-05 | implicit mechanism | 2 | Unsupported | Minor | Medium |
| C-06 | non-monotonic | 1 | Supported | none | High |
| C-07 | flip test | 2 | Supported | none | Medium |
| C-08 | SDE vanishes at 9.5 GPa | 2 | Supported | none | High |
| C-09 | no recovery in field | 2 | Cannot Evaluate | Minor | High |
| C-10 | distinct from magnetochiral mechanism | 2 | Unsupported | Minor | High |
| C-11 | recovery at 10.5 GPa | 2 | Partially Supported | Minor | Medium |
| D-01 | asymmetric peaks | 1 | Supported | none | High |
| D-02 | BCS temperature dependence | 1 | Unsupported | Minor | High |
| D-03 | all vanish at Tc | 1 | Partially Supported | Minor | High |
| D-04 | values at 7.6 GPa | 2 | Partially Supported | Minor | High |
| D-05 | Ic falls with field | 1 | Supported | none | Medium |
| D-06 | polarity robust across fields | 2 | Contradicted | Minor | High |
| D-07 | peak at zero field | 2 | Supported | none | High |
| D-08 | even in B | 3 | Partially Supported | Major | High |
| D-09 | contrasts with ambient film | 2 | Supported | none | High |
| D-10 | vanishes above 1000 Oe | 2 | Unsupported | Minor | High |
| D-11 | reversal and finite momentum | 2 | Unsupported | Minor | Medium |
| E-01 | lead inversion | 2 | Cannot Evaluate | Major | High |
| E-02 | intrinsic origin | 2 | Partially Supported | Major | Medium |
| E-03 | multiple devices | 2 | Cannot Evaluate | Major | High |
| F-01 | pressure must induce IS breaking | 1 | Unsupported | Minor | High |
| F-02 | pressure alone breaks IS | 2 | Partially Supported | Major | Medium |
| F-03 | SHG onset 5.7 GPa | 2 | Cannot Evaluate | Major | High |
| F-04 | lobe directions | 2 | Partially Supported | Minor | Medium |
| F-05 | thickness dependence from literature | 2 | Cannot Evaluate | Minor | High |
| F-06 | SHG vanishes above 20 GPa | 2 | Cannot Evaluate | Minor | High |
| F-07 | global IS breaking | 2 | Unsupported | Minor | High |
| F-08 | sliding and stretching | 2 | Unsupported | Minor | High |
| F-09 | C1v fit | 2 | Partially Supported | Minor | Medium |
| F-10 | net electric polarization | 3 | Partially Supported | Major | Medium |
| F-11 | current parallel to polarization | 3 | Cannot Evaluate | Major | High |
| G-01 | even-in-B implies no explicit TRS breaking | 3 | Partially Supported | Major | Medium |
| G-02 | diode without explicit TRS breaking | 3 | Partially Supported | Major | High |
| G-03 | challenges the paradigm | 3 | Unsupported | Critical | Medium |
| G-04 | q3 model | 2 | Partially Supported | Minor | Medium |
| G-05 | model explains the data | 2 | Unsupported | Major | High |
| G-06 | generalisation | 2 | Unsupported | Minor | Medium |
| G-07 | q3 coefficient odd under T | 2 | Supported | none | High |
| G-08 | in-plane magnetic order under pressure | 2 | Unsupported | Minor | High |
| H-01 | pressure-induced zero-field SDE | 3 | Partially Supported | Major | High |
| H-02 | prior field-free SDEs without TRS evidence | 1 | Partially Supported | Minor | Medium |
| H-03 | platform for devices | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yuan and Fu, PNAS 2022 (arXiv:2106.01909v3) | full_text | confirmed |
| C-002 | Bauriedl et al., Nat. Commun. 2022 (arXiv:2110.15752v2) | full_text | confirmed |
| C-003 | Liu et al., Sci. Adv. 2024 (arXiv:2406.08157v1) | full_text | confirmed |
| C-004 | Nagata et al., PRL 2025 (arXiv:2409.01715v2) | full_text | confirmed |
| C-005 | Yu et al., JACS 2024 (arXiv:2310.05532v1) | full_text | confirmed |
| C-006 | Wickramaratne et al., PRX 2020 (arXiv:2005.05497v3) | full_text | confirmed |
| C-007 | Younus et al., J. Phys. Chem. Lett. 2024 | none | unverified |
| C-008 | Ma et al., Commun. Phys. 2025 | none | unverified |

## Appendix C: Limits of this review

- The Supplemental Material was not on arXiv; E-01, E-03, F-03, F-05, F-06, F-11 and C-09 could not be judged, and Methods details are unknown.
- Refs 23 and 51 were not read (publisher refusals and unreachable hosts). No Critical or Major finding rests on them.
- Sources were read as arXiv preprints, not published versions.
- Figure values were read from embedded images; small splits carry about ±0.015 mA per critical current.
- Checklist items P-15 to P-17 are unverified reviewer judgement.
- No raw data were available.
