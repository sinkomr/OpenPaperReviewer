# Review of "Nitride crystalline barrier epitaxial SIS Josephson junctions by MBE"

| | |
|---|---|
| Paper | arXiv:2611.14968v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports NbN/AlN/NbN trilayers grown by molecular beam epitaxy (MBE), with a wurtzite AlN barrier of 4.5–5 nm, patterned into junctions that show a gap step near 3.7 mV, hysteresis and a supercurrent modulated by magnetic field. Those observations hold. The quoted device figures do not stand as written: the critical current density of ~17 A/cm² and the IcRN of 2.5–2.9 mV come from the "knee" of the quasiparticle current, while the measured switching current, shown for the 3 µm junction, gives about 2 A/cm² and 0.4 mV. The gap-versus-temperature comparison with BCS implies a Tc near 8 K, not the 10.5–10.8 K measured for the electrodes, and the field pattern's side lobes are about four times those of the Airy form the text says it follows.

**In plain language.** The team built a superconducting "sandwich" with a crystalline insulator in the middle, and it does behave like a Josephson junction. But the strength of the supercurrent they advertise was estimated from a different part of the measurement; the supercurrent actually measured is several times smaller. Two statements that the data match textbook curves do not hold up as written.

## 2. What the paper establishes

- The AlN layer is crystalline wurtzite, seen by X-ray reciprocal space mapping and electron microscopy (A-03, A-04). Using two independent structural methods and X-ray reflectivity is well done.
- The barrier is continuous in the imaged sections, though rough (A-02), and thin electrodes were used to get it (A-01).
- The junctions show a quasiparticle gap step at about 3.7 mV for five sizes (B-01, B-02), with RN falling close to 1/area (D-01).
- At least one junction is hysteretic with a field-modulated supercurrent: an underdamped, leaky, SIS-like Josephson junction (C-04, C-05).
- The low-temperature resistance is not due to the electrode films (D-07).

## 3. Main problems

### 3.1 Critical

None. Each headline claim at issue survives in a narrower form.

### 3.2 Major

#### I-1: Critical current and IcRN are not the measured supercurrent (C-01, C-02, C-03)

Table S1's Ic is taken from the "knee-current" (p.6). The 3 µm junction switches at 0.15–0.16 µA (Figs. 2d, 6), which is 2.1–2.3 A/cm² and IswRN ≈ 0.4 mV, against the table's 12.9 A/cm² and 2.35 mV. Zero-bias spikes in Fig. 4(a) are at most about ±1.8 µA on any size, far below the currents implied by the table for the larger junctions. Comparing the knee current with (π/4)Vg is then not a test of Josephson coupling, and three entries exceed that value. The explanation offered, premature switching from noise, would need roughly 2 K of effective noise temperature (estimate; EJ/kB ≈ 27 K) and is not tested. The knee method is visible on p.6 and Fig. 2(c), but the abstract gives no 'inferred' label. The abstract (2.5 mV) and text (2.87 mV) also differ. Resolve by tabulating measured Isw for every junction, labelling inferred values as such, and measuring switching statistics against temperature.

#### I-2: Gap evolution is BCS-like only for a Tc near 8 K (D-05, D-10)

The inset of Fig. 5(b) reaches T/Tc = 1.00 although the highest temperature is 8.08 K, where the I–V is linear. With the measured Tc of 10.48–10.82 K (Fig. S3a), BCS gives Δ(8.08 K)/Δ(0) ≈ 0.74–0.77. The caption's "calculated independently … not fitted" agreement therefore does not follow. Sample heating above the thermometer reading, or a weaker superconducting layer at the interface, could explain the data; either would change the interpretation. Resolve with a stated Tc and thermometry at the sample.

#### I-3: Field pattern does not follow the Airy envelope (C-06)

Side maxima are about 0.54 of the central one (0.13 expected), the next lobe out is at least 0.25 (0.065 expected), and the second minimum is near ±19 mT where the plotted curve has its zero at ±14 mT. The data show field-modulated Josephson coupling but not "transport across the full junction area". Non-uniform current is a likely cause; SI S6 also raises thin-film screening and field tilt, without quantifying them. SI S6 acknowledges a deviation, but the main text still draws the full-area conclusion. A current-density reconstruction would help settle it.

#### I-4: Tunnelling through the full barrier is not shown (C-09, D-03, D-04)

The resistance rises with nominal thickness, but the decay constant 2κ ≈ 0.92 nm⁻¹ is about ten times smaller than reported for sputtered NbN/AlN/NbN (9.84 nm⁻¹, barrier about 1 eV) [C-003]; for an assumed m* = 0.3 m0 it corresponds to a barrier of about 0.03 eV. The thickness series gives no temperature or sample list, its 5 nm point (≈2.6 kΩ·µm²) is near the room-temperature and not the 18 mK value, and a point at zero thickness is drawn as data. Thin spots or defect-assisted paths, which the paper itself invokes elsewhere, are not excluded. Resolve with switching current against area and measured thickness at base temperature.

#### I-5: Hopping through oxygen states is not identified (D-06)

No oxygen "impurity eigenvalue" is shown anywhere. The defect density depends on an assumed localization length and bandwidth over orders of magnitude. The model requires the 4 µm low-temperature resistance to reach 1.9 kΩ; 1.16 kΩ was measured (on another chip).

#### I-6: Thick-barrier control does not scale with area (D-08)

In Fig. S6(b) the currents at 6 mV for 3, 4 and 5 µm are about 0.01, 0.13 and 0.57 nA, far steeper than area, and imply RA about 400 times the 10 nm point of Fig. 4(c). Check the current unit and report RA.

#### I-7: Priority statements are too broad (E-01, E-02)

PAMBE NbN/InAlN/NbN Josephson junctions (3 nm barrier) were published in 2025 [C-001, abstract], and MBE-grown MgB2/MgO/MgB2 junctions with Fraunhofer patterns in 2017 [C-002, abstract]; the paper cites both. A claim restricted to AlN-barrier NbN junctions with gap step, hysteresis and field modulation was not contradicted by anything found.

## 4. Minor and cosmetic points

- Rsg/RN = 245 for the 3 µm junction has no stated bias: its low-bias leakage is much smaller than the others', but at 2 mV (Fig. 2(c)) the ratio is about 4 (B-04).
- Barrier called smooth and uniform; it varies by 1–2 nm and pinholes cannot be excluded (A-02).
- SIMS depth scale about twice XRR; no calibration stated (A-05). Al polarity not measured (A-06).
- J2/J1 = 5.33 and J3/J2 = 3.3 cannot satisfy the SI's Jn/Jn−1 ∝ T < 1 (B-05).
- R and deff cannot both be fitted from one lobe (C-07). Field orientation stated inconsistently (C-08).
- RA on cooling: 15.7 (text), 16.5 (Table S1), about 14.5 kΩ·µm² (Fig. 4b) (D-02).
- Milling control: legend says milling time, caption says bias mode; curves differ (D-09).
- Fig. S3 text calls the electrodes metallic while their resistance rises on cooling.
- SI title differs from the main title; SI S4 cites "Fig. 3(e)" for SIMS (Fig. 3h); typos "pallette", "critial", "equisite".

## 6. References

[14] supports its use in part (abstract). [18] could not be read beyond its abstract, which reports MBE InAlN-barrier junctions. [20] counts against the abstract's unqualified opening sentence; whether it shows all three signatures cannot be told from its abstract. Other references were not checked against content.

## 7. Methods

Growth and structural work is solid for phase and average thickness. The weaknesses are in electrical analysis: Ic inferred from the quasiparticle branch, Rsg without a stated bias, Δ(T) without a stated Tc, a thickness series without its conditions, and data available only on request.

## 8. What would settle the open questions

Smallest set for the largest problems: items 1–3.

1. Measured Isw and retrapping current for every junction, with Rsg at one bias.
2. Sample thermometry and Δ(T) to above 11 K with a stated Tc.
3. Isw against area and STEM-measured thickness, with field patterns in a stated orientation.
4. A sample table for Fig. 4(c) and the 10 nm devices, with temperature and errors.
5. Switching-current histograms against temperature.
6. Deposited I–V data and scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: The barrier is crystalline wurtzite AlN | established |
| B-01: SIS-like quasiparticle characteristic | established |
| B-02: Gap voltage about 3.7 mV, independent of size | established |
| C-01: Critical current density about 17 A/cm² | established in part |
| C-02: IcRN agrees with Ambegaokar–Baratoff | established in part |
| C-04: Hysteretic current-biased characteristic | established |
| C-05: Underdamped SIS Josephson behaviour | established |
| C-09: Coherent tunnelling through about 4.5 nm of AlN | established in part |
| D-03: RA exponential in barrier thickness over three decades | established in part |
| D-05: BCS-like gap evolution (abstract) | established in part |
| E-01: First functional nitride crystalline-barrier junction by MBE | established in part |
| E-02: Crystalline-barrier SIS junctions elusive by MBE or MOCVD | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thickness restriction enables the junctions | 1 | Supported | none | Medium |
| A-02 | Barrier smooth, continuous and free of pinholes | 2 | Partially Supported | Minor | High |
| A-03 | The barrier is crystalline wurtzite AlN | 2 | Supported | none | Medium |
| A-04 | Layer thicknesses | 1 | Supported | none | High |
| A-05 | O and H peak in the barrier | 2 | Partially Supported | Minor | Medium |
| A-06 | Al polarity of the barrier | 2 | Unsupported | Minor | Medium |
| B-01 | SIS-like quasiparticle characteristic | 2 | Supported | none | High |
| B-02 | Gap voltage about 3.7 mV, independent of size | 1 | Supported | none | High |
| B-03 | Coupling ratio | 1 | Supported | none | Medium |
| B-04 | Subgap resistance of the 3 µm junction | 2 | Partially Supported | Minor | Medium |
| B-05 | Subgap feature from multiple Andreev reflections | 2 | Partially Supported | Minor | Medium |
| C-01 | Critical current density about 17 A/cm² | 2 | Partially Supported | Major | High |
| C-02 | IcRN agrees with Ambegaokar–Baratoff | 2 | Partially Supported | Major | High |
| C-03 | Suppressed switching current explained by noise | 2 | Unsupported | Major | Medium |
| C-04 | Hysteretic current-biased characteristic | 1 | Supported | none | High |
| C-05 | Underdamped SIS Josephson behaviour | 2 | Supported | none | Medium |
| C-06 | Field pattern follows the Airy envelope | 2 | Contradicted | Major | High |
| C-07 | Fitted magnetic thickness and radius | 2 | Unsupported | Minor | High |
| C-08 | Field applied perpendicular to the junction | 1 | Contradicted | Minor | Medium |
| C-09 | Coherent tunnelling through about 4.5 nm of AlN | 3 | Partially Supported | Major | Medium |
| D-01 | RN scales inversely with area | 1 | Supported | none | High |
| D-02 | Resistance–area product on cooling | 1 | Partially Supported | Minor | High |
| D-03 | RA exponential in barrier thickness over three decades | 2 | Partially Supported | Major | Medium |
| D-04 | Thickness dependence corroborates barrier-mediated tunnelling | 2 | Unsupported | Major | Medium |
| D-05 | BCS-like gap evolution (abstract) | 1 | Partially Supported | Major | High |
| D-10 | Agreement with an independent BCS curve | 2 | Contradicted | Major | High |
| D-06 | Hopping through oxygen states | 2 | Unsupported | Major | High |
| D-07 | Barrier origin of the cooling rise | 1 | Supported | none | Medium |
| D-08 | 10 nm barrier control | 2 | Partially Supported | Major | Medium |
| D-09 | Insensitive to Ar milling | 1 | Partially Supported | Minor | High |
| E-01 | First functional nitride crystalline-barrier junction by MBE | 2 | Partially Supported | Major | Medium |
| E-02 | Crystalline-barrier SIS junctions elusive by MBE or MOCVD | 2 | Partially Supported | Major | Medium |
| E-03 | Outlook: materials and integration | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lachowski et al., Commun. Mater. 6, 169 (2025) | abstract | confirmed |
| C-002 | Li et al., Adv. Eng. Mater. 19, 1600792 (2017) | abstract | confirmed |
| C-003 | Honda et al., arXiv:2610.04820 | full_text | confirmed |
| C-004 | Qiu and Terai, arXiv:2004.00922 | full_text | confirmed |
| C-005 | Wang et al., Appl. Phys. Lett. 102, 142604 (2013) | abstract | confirmed |
| C-006 | Supple et al., J. Vac. Sci. Technol. A (2024), doi:10.1116/6.0003518 | abstract | confirmed |
| C-007 | Kihlstrom et al., Phys. Rev. B 32, 1843 (1985) | abstract | confirmed |
| C-008 | Kleinsasser et al., Phys. Rev. Lett. 72, 1738 (1994) | abstract | confirmed |
| C-009 | Ambegaokar and Baratoff, Phys. Rev. Lett. 10, 486 (1963) | abstract | confirmed |
| C-010 | Nakamura et al., Appl. Phys. Lett. 99, 212502 (2011) | abstract | confirmed |
| C-011 | Knudsen et al., arXiv:2608.08500 | full_text | confirmed |

## Appendix C: Limits of this review

- Lachowski et al. could not be opened beyond the abstract (publisher returned HTTP 503); E-01 rests on that abstract.
- Li et al., Wang et al., Supple et al., Kihlstrom et al. and Kleinsasser et al. were read as abstracts only.
- Most of the paper's reference list was not checked for content; several were not record-checked because no identifier is printed.
- Raw data were not available. Values read from plots carry the stated reading uncertainties.
- The literature search for earlier MBE junctions was limited; absence of an earlier NbN/AlN/NbN result is not proof.
