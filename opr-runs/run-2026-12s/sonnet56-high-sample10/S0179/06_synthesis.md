# Review of "Symmetry-Dependent Polarity Reversal of Bulk Spin-Orbit Torque in Single-Layer MnCoGa"

| | |
|---|---|
| Paper | arXiv:2610.12031, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports current-induced switching of single MnCoGa films, 3 to 20 nm thick, on GaAs, with the opposite switching sense at 3 nm, and explains the reversal by a strain gradient. The reversal itself is well shown: switching loops and second-harmonic Hall data agree. The explanation is not. The paper's own depth profile, with its own fitted lengths, keeps the more distorted material in the upper part of the film at 3, 6 and 10 nm, so the proposed transfer of the spin-current source from top to bottom does not occur where the torque changes sign. Only the local slope at the very top surface changes sign, and no torque model says why that slope should set the torque. Strain was never varied independently of thickness, and the exclusions of other origins rest on supplementary material that is not posted.

**In plain language.** The authors passed electric current through very thin magnetic films and could flip their magnetization. The thinnest film flipped the opposite way from the thicker ones, and that observation holds up. The reason offered, that uneven stretching of the crystal causes it, has not been shown, and the paper's own formula does not support the way it is argued.

## 2. What the paper establishes

- **Films.** Oriented, cube-on-cube epitaxial films with some chemical order, an out-of-plane lattice constant of 6.05-6.21 Å that rises and then falls with thickness, and perpendicular anisotropy at all five thicknesses (B-01, B-04, B-06, B-08).
- **Switching.** Partial, field-assisted current-induced switching at 3, 6, 10 and 20 nm, none at 40 nm up to the current applied (C-01, C-02, C-05, C-06).
- **Sign reversal.** The 3 nm film switches with the opposite sense and gives a negative damping-like field; 6-20 nm give positive values. The anomalous Hall sign is the same for all, so this is not a readout effect (C-03, C-04, D-04). This is the paper's strongest result, and using two methods for it is sound practice.
- **A torque in a single layer.** No heavy-metal layer is present and H_DL/J does not fall as 1/t from 6 to 20 nm (D-09, in this narrower form; D-06).
- **Calculation.** For the modelled Mn1.5Co1.5Ga cells the intrinsic spin Hall conductivity is several hundred Ω⁻¹cm⁻¹, rises with c and keeps one sign (E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The mechanism does not follow from the paper's own profile (F-02, F-04, F-05, F-06)

Eq. (3) is c(z) = c0(1 − e^(−z/ts)) e^(−z/tr) + c∞, with ts = 1.61 nm and tr = 41.4 nm. By construction the layer at the GaAs interface, c(0) = c∞, is the least distorted in every film, so c(top) − c(bottom) is positive at 3, 6, 10 and 20 nm. The upper half of the film is more distorted than the lower half at 3, 6 and 10 nm (calculation: averages of c − c∞ in units of c0 are 0.70/0.34, 0.83/0.52, 0.82/0.64; at 20 nm they are nearly equal, 0.70/0.73). The statement that the larger distortion shifts to the substrate side, and that spin-current generation therefore moves from top to bottom, is contradicted (F-05).

What is true is narrower: ∂c/∂z turns negative above z* = 5.3 nm, so the slope **at the top face** is positive at 3 nm and negative at 6 nm and above (F-04). A model in which only that local slope sets the torque would reproduce the sign change, but the paper gives no such model, and in the gradient picture of a related Heusler study the net torque follows the difference between the two faces, each weighted by its spin absorption [C-001]. Unequal absorption that is the same in all films would not rescue the profile, because c at the top face is lower at 20 nm than at 3 nm. The crossing point is also poorly determined (4.3-6.7 nm in refits with a plausible c∞), so even the sign of the top-face slope at 6 nm is not fixed. The profile itself is an assumption fitted to five thickness averages (F-02). No torque is computed from it, so the headline statement that distortion-induced symmetry breaking causes the reversal is unsupported (F-06).

A magnitude check points the same way (calculation, with assumptions). Within the gradient picture, with equal absorption at the two faces, the net efficiency is at most |σ(top) − σ(bottom)|·ρ ≈ 300 Ω⁻¹cm⁻¹ × 220 µΩ cm = 0.07 to 0.13, depending on the unit convention, against 0.33 measured at 20 nm. The resistivity is not reported; 220 µΩ cm is a value for Co2MnGa films [C-012], and the bound scales linearly with it, so 0.6-1.1 mΩ cm would close the gap. If only one face absorbed, the bound would rise to σ(top)·ρ ≈ 0.11-0.22, still below the measured value.

**Would resolve it:** a spin-diffusion calculation of the torque from σ_SH(c(z)) for each thickness, together with a measured c(z) and resistivity.

### 3.2 Major

#### I-2: Strain control of the polarity is not established (B-05, F-07, F-09, F-10)

Only thickness was varied, which changes c, magnetization, order, interface weight and heating together. In-plane lattice constants were not measured, so neither c/a nor the strain is known. The rise of c from 3 to 10 nm is read as strain accumulating, although coherent substrate strain is normally largest in the thinnest film; other causes are not excluded (B-05). No undistorted control shows that distortion enables the torque (F-09). What stands is thickness-dependent reversal (F-07, F-10).

**Would resolve it:** equal-thickness films on buffers with different lattice constants, with in-plane and out-of-plane lattice constants.

#### I-3: The torque does not track the distortion above 3 nm (D-15, D-16, D-17)

The 3 nm film has both the smallest c and the negative torque, but among 6-20 nm the two do not track each other: c peaks at 10 nm and then falls, while ξ_DL rises from 0.09 to 0.33 between 10 and 20 nm (D-16). A uniform tetragonal distortion keeps the z → −z mirror, so it cannot by itself produce a net torque; a depth-dependent one could, but none is measured (D-17). The torque was not measured at 40 nm, where c (6.13 Å) is still larger than at 3 nm; the absent switching may come from the larger coercivity and the current limit (D-15).

**Would resolve it:** harmonic data at 40 nm, and a depth-resolved lattice constant.

#### I-4: Other origins of the torque are not excluded (D-09, D-12, D-13)

Interface torques from GaAs [C-004] or the capped surface are not discussed and were not varied; a negative interface term competing with another contribution would give the observed reversal without any gradient sign change (speculation, not tested by the paper or this review). The exclusion of composition gradients rests on S5, which is not available (D-12). The argument that the thickness trend is inconsistent with composition is not supported: composition-driven torques have been reported to grow with thickness [C-006] and to change sign with composition [C-016, C-005] (D-13). The single layer is shown; a volume origin is shown only in part (D-09).

**Would resolve it:** vary cap and buffer; depth-profile the composition at 3, 6 and 20 nm; post S5.

#### I-5: Harmonic magnitudes are uncorrected (D-05)

The analysis applies no planar Hall correction and separates no thermoelectric signal. An anomalous Nernst voltage from a vertical temperature gradient has the same field symmetry as the damping-like signal and grows in relative weight in thick films [C-003]. The fits are forced through zero; with a free intercept the 10 nm slope changes from 10.3 to 15.6 × 10⁻⁷ Oe cm²/A (calculation from Fig. 3c). With free intercepts the values still rise from 6 to 20 nm, so the fits alone do not remove the trend. The sign change survives these points; the values and, if thermal signals are large, their rise with thickness may not.

**Would resolve it:** planar Hall resistance, thermally separated harmonic data, and free-intercept fits at each thickness.

#### I-6: Scope of the first-principles conclusions (E-07, F-01)

That the conductivity does not change sign holds for the ordered, uniformly strained Mn1.5Co1.5Ga cells, not necessarily for the 3 nm film, whose magnetization is half that of the 6 nm film (F-01). The attribution of the conductivity to topological band structure needs a Berry-curvature decomposition; the main text shows band plots on one path and refers Weyl points to S7 (E-07).

**Would resolve it:** k-resolved spin Berry curvature; calculations with disorder and the measured composition.

## 4. Minor and cosmetic points

- ξ_DL is given as 0.303 (20 nm) and −0.042 (3 nm); the figure, Eq. (2) and the paper's ξ/t give 0.33 and −0.040 (D-07).
- References [26-28], on Mn2CoAl and Mn2CoGa, are cited for the spin Hall effect of Co2MnGa (A-04); [38], on 5d oxides, for Heusler compounds (E-10).
- [22-25] concern related alloys, not Mn-rich MnCoGa (A-05). Of [31-33], only [32] is on Mn-rich Mn-Co-Ga, and none shows a composition-driven transition from Co2MnGa (A-06). The published title of [33] has Mn1+xCo2−xAl.
- c/a is not measured: tetragonality is very likely, its size unknown (B-03).
- The abstract calls the 3 nm film strongly strained, but it has the smallest c of the five; the adjective should go (F-08).
- Eq. (1) has no planar Hall term (D-02); no χ_FL value is reported (D-03); the "1/t" comparison applies to H_DL/J, not ξ_DL (D-08).
- K_U rests on S1; the V1ω curvature of Fig. 3(a) implies H_K ≈ 9 kOe and about half the plotted K_U at 20 nm (B-09). Calculated K_U and M_s agree only in part (E-02, E-05).
- Disorder, ordering and degree of order are asserted without measurement (B-02, D-14, E-04).
- DMI and σ_z exclusions, model details, spin-resolved bands and Weyl points are in missing supplements (D-10, D-11, E-01, E-08, E-11).
- ts and tr carry no uncertainty and are poorly constrained (F-03).
- Eq. (5) prints t where z belongs. Fig. 2(f) gives a switching ratio of about 27 % at 6 nm; panels (b) and (c) give about 17 % (C-05).
- Other minor scope points: B-07, B-10, E-09.

## 6. References

[37] is applied in its simplified form without showing the condition for it. [23] supports intrinsic SHE in Co2MnGa and also reports a current-axis-dependent sign that bears on this paper. [26] does not support its use (full text); [27] and [28] were read in abstract only and concern other compounds. [38] is about oxides. [32] supports tetragonality and anisotropy in Mn-rich Mn-Co-Ga films on MgO and shows the value of measuring a. [7] and [17] show what composition-driven and bulk torques look like. The erratum to [26] was not reached. [24] carries a correction to a figure axis unit [C-025], which does not affect its use here. [19], read in abstract, reports polarity control of self-generated torque by gradient engineering in Co/Pt multilayers [C-024]. References not listed here were checked for their bibliographic record only, or in abstract.

## 7. Methods

Diffraction, magnetometry and the two-method demonstration of the sign change are sound. The gaps are: no in-plane lattice constants or depth profile; no planar Hall or thermoelectric separation; current axis, device numbers, dimensions, resistivity and uncertainties not stated; K_U and all origin exclusions dependent on supplements; no control that varies strain alone; calculation conventions and convergence not given in the main text.

## 8. What would settle the open questions

The first two are the smallest set that addresses the Critical findings.

1. Vary strain at fixed thickness (different buffers), with fixed cap, and measure a, c and the torque.
2. Compute the torque from the depth-dependent conductivity with spin diffusion, using a measured c(z) and the measured resistivity.
3. Change cap and buffer at 3 nm and 10 nm to test interface torques.
4. Depth-profile composition (SIMS or STEM-EDS).
5. Separate thermoelectric and planar Hall terms in the harmonic data; add 40 nm.
6. Pattern devices along [100] and [110].
7. Post S1-S7.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Switching from 3 to 20 nm | established |
| C-03: Opposite polarity at 3 nm | established |
| D-04: Sign reversal of χDL | established |
| D-09: Bulk SOT in a single layer | established in part |
| E-06: Sizable SHC, enhanced without sign change | established |
| E-07: The SHC originates from topology | not established |
| F-01: Reversal is not an SHC sign change | established in part |
| F-04: Gradient changes sign between films | established in part |
| F-05: Spin-current source moves from top to bottom | contradicted |
| F-06: Reversal from distortion-induced symmetry breaking | not established |
| F-07: Strain-controlled reversal | established in part |
| F-09: Distortion enables the switching | established in part |
| F-10: A new control of bulk SOT | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Why SOT control matters | 1 | Supported | none | Medium |
| A-02 | Mirror symmetry cancels the net torque | 1 | Supported | none | High |
| A-03 | Co2MnGa has a large spin Hall effect | 1 | Supported | none | High |
| A-04 | References [26-28] show it | 1 | Unsupported | Minor | Medium |
| A-05 | Mn-Co-Ga as an intrinsic-SHE platform | 1 | Partially Supported | Minor | Medium |
| A-06 | Mn substitution gives tetragonality and PMA | 1 | Partially Supported | Minor | Medium |
| B-01 | Oriented epitaxial growth | 1 | Supported | none | High |
| B-02 | Degree of crystalline order | 1 | Partially Supported | Minor | High |
| B-03 | Tetragonal distortion | 2 | Partially Supported | Minor | Medium |
| B-04 | c against thickness | 1 | Supported | none | Medium |
| B-05 | Strain accumulates during growth | 2 | Unsupported | Major | Medium |
| B-06 | Perpendicular anisotropy at all thicknesses | 1 | Supported | none | High |
| B-07 | PMA from tetragonal distortion | 2 | Partially Supported | Minor | Medium |
| B-08 | Saturation magnetization range | 1 | Supported | none | Medium |
| B-09 | Anisotropy energy values | 1 | Cannot Evaluate | Minor | Medium |
| B-10 | Loss of PMA at 40 nm and relaxation | 2 | Partially Supported | Minor | High |
| C-01 | Switching from 3 to 20 nm | 2 | Supported | none | High |
| C-02 | No switching at 40 nm | 1 | Supported | none | High |
| C-03 | Opposite polarity at 3 nm | 2 | Supported | none | High |
| C-04 | Sign of the effective torque depends on thickness | 2 | Supported | none | High |
| C-05 | 3 nm switching ratio and critical current | 1 | Supported | none | Medium |
| C-06 | Critical current falls with thickness | 1 | Supported | none | High |
| D-01 | Harmonic signal shapes | 1 | Supported | none | High |
| D-02 | Extraction formula | 2 | Partially Supported | Minor | High |
| D-03 | Damping-like dominates | 1 | Partially Supported | Minor | Medium |
| D-04 | Sign reversal of χDL | 2 | Supported | none | High |
| D-05 | χDL grows from 6 to 20 nm | 2 | Partially Supported | Major | Medium |
| D-06 | ξDL increases with thickness | 1 | Supported | none | High |
| D-07 | The quoted ξDL values | 1 | Contradicted | Minor | High |
| D-08 | Contrast with 1/t behaviour | 1 | Partially Supported | Minor | Medium |
| D-09 | Bulk SOT in a single layer | 2 | Partially Supported | Major | Medium |
| D-10 | DMI excluded | 2 | Cannot Evaluate | Minor | High |
| D-11 | Out-of-plane spin current excluded | 2 | Cannot Evaluate | Minor | High |
| D-12 | Reversed Mn gradient test | 2 | Cannot Evaluate | Major | High |
| D-13 | Trend inconsistent with composition mechanisms | 2 | Unsupported | Major | High |
| D-14 | Disorder at 3 nm and ordering | 2 | Unsupported | Minor | High |
| D-15 | Suppression at 40 nm by relaxation | 2 | Unsupported | Major | High |
| D-16 | Behaviour correlates with distortion | 2 | Partially Supported | Major | Medium |
| D-17 | Distortion breaks z symmetry | 2 | Unsupported | Major | Medium |
| E-01 | The calculated structure model | 1 | Cannot Evaluate | Minor | High |
| E-02 | Calculated Ms within experiment | 1 | Partially Supported | Minor | High |
| E-03 | Calculated Ms about 8 % low at 6.21 Å | 1 | Supported | none | High |
| E-04 | Disorder explains the 3 nm discrepancy | 2 | Unsupported | Minor | High |
| E-05 | Calculated KU agrees with experiment | 2 | Partially Supported | Minor | High |
| E-06 | Sizable SHC, enhanced without sign change | 2 | Supported | none | Medium |
| E-07 | The SHC originates from topology | 2 | Cannot Evaluate | Major | Medium |
| E-08 | Spin-resolved band shifts | 1 | Cannot Evaluate | Minor | High |
| E-09 | Fermi level meets t2g and eg at L and X | 1 | Partially Supported | Minor | Medium |
| E-10 | Prior work on t2g/eg positioning in Heusler compounds | 2 | Unsupported | Minor | Medium |
| E-11 | Weyl points and band changes enhance the SHC | 2 | Cannot Evaluate | Minor | High |
| F-01 | Reversal is not an SHC sign change | 3 | Partially Supported | Major | High |
| F-02 | Phenomenological strain profile | 3 | Partially Supported | Major | High |
| F-03 | Build-up and relaxation lengths | 2 | Partially Supported | Minor | High |
| F-04 | Gradient changes sign between films | 3 | Partially Supported | Major | High |
| F-05 | Spin-current source moves from top to bottom | 3 | Contradicted | Critical | High |
| F-06 | Reversal from distortion-induced symmetry breaking | 3 | Unsupported | Critical | High |
| F-07 | Strain-controlled reversal | 3 | Partially Supported | Major | High |
| F-08 | The ultrathin film is strongly strained | 2 | Contradicted | Minor | Medium |
| F-09 | Distortion enables the switching | 2 | Partially Supported | Major | High |
| F-10 | A new control of bulk SOT | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aoki et al., Nano Lett. 23, 6951 (2023) | full text | confirmed |
| C-002 | Hayashi et al., Phys. Rev. B 89, 144425 (2014) | full text | confirmed |
| C-003 | Avci et al., Phys. Rev. B 90, 224427 (2014) | full text | confirmed |
| C-004 | Chen et al., Nat. Commun. 7, 13802 (2016) | full text | confirmed |
| C-005 | Liu et al., Appl. Phys. Rev. 9, 021402 (2022) | full text | confirmed |
| C-006 | Liu et al., Phys. Rev. B 101, 220402 (2020) | abstract | confirmed |
| C-007 | Jadaun et al., PNAS 117, 11878 (2020) | full text | confirmed |
| C-008 | Ouardi et al., Phys. Rev. Lett. 110, 100401 (2013) | full text | corrected |
| C-009 | Xu et al., Phys. Status Solidi RRL 18, 2300499 (2024) | abstract | confirmed |
| C-010 | Shahi et al., Phys. Rev. B 106, 245137 (2022) | abstract | confirmed |
| C-011 | Leiva et al., Phys. Rev. B 103, L041114 (2021) | abstract | confirmed |
| C-012 | Ji et al., New J. Phys. 24, 053027 (2022) | full text | confirmed |
| C-013 | Kubota et al., Phys. Rev. Materials 6, 044405 (2022) | full text | corrected |
| C-014 | Yu et al., Chin. Phys. Lett. 36, 067502 (2019) | abstract | confirmed |
| C-015 | Qin et al., Appl. Phys. Lett. 124, 202406 (2024) | abstract | confirmed |
| C-016 | Zhang et al., Phys. Rev. B 101, 214418 (2020) | abstract | confirmed |
| C-017 | Qiao et al., Phys. Rev. B 98, 214402 (2018) | full text | confirmed |
| C-019 | Schulz et al., Phys. Rev. B 110, 054419 (2024) | abstract | confirmed |
| C-020 | Wang et al., Adv. Sci. 12, 2407171 (2025) | abstract | confirmed |
| C-021 | Wang, Commun. Phys. 4, 55 (2021) | abstract | confirmed |
| C-022 | Yang et al., Nat. Commun. 15, 1814 (2024) | abstract | confirmed |
| C-023 | Zheng et al., Nat. Commun. 12, 4555 (2021) | abstract | confirmed |
| C-024 | Liu et al., Appl. Phys. Rev. 13 (2026), [19] | abstract | confirmed |
| C-025 | Correction to [24], Adv. Sci. 12, 2504185 (2025) | abstract | confirmed |
| C-026 | Erratum to [26], Phys. Rev. Lett. 122, 059901 (2019) | metadata | unverified |

## Appendix C: Limits of this review

- **Supplementary material S1-S7** is not posted with the preprint. Claims that rest on it are Cannot Evaluate. The run was automated, so it could not be requested.
- **Sources read in abstract only:** [7] (published version), [8], [10], [11], [12], [19], [22], [24] and its correction, [27], [28], [29], [31], [33]. Several publisher and repository hosts refused access.
- **[38]** was read through web fetches that pass the page through a small model; that it does not mention Heusler compounds rests on those reads (two, one of them in verification).
- **Records** were checked through OpenAlex, not through every publisher. The erratum to [26] was not read (publisher refused access); no finding rests on it.
- **Values read from figures** carry the reading uncertainties given in 00_extraction.md. Refits and depth averages are this review's calculations.
- **Not evaluated:** raw data, film composition, device geometry and resistivity, which are not reported.
- No search was made for earlier reviews of this paper or for information about its authors.
