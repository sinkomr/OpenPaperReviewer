# Review of "From Growth to Devices: Oxygen-Controlled Superconductivity in BSCCO Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.14231, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper anneals sputtered Bi-Sr-Ca-Cu-O films on SrTiO3 over a range of temperatures and times, finds the highest transition temperature (Tc = 69 K) at 860 °C for 3 h, explains the trend by oxygen content and hole doping, and builds microbridges and a constriction presented as a Josephson junction. The annealing-transport map is shown with one film per condition, and superconductivity survives lift-off and focused-ion-beam patterning (the latter on one device). The oxygen-doping mechanism, the doping "dome" and the Josephson junction are not established. The single most important reason: the hole concentration is calculated from Tc with the dome formula itself, and neither oxygen content nor carrier density is measured.

**In plain language.** The authors found a heating recipe that makes their thin superconducting films work best, and showed that small wires made from them still superconduct. The explanation in terms of added oxygen is not tested by the measurements. The dome-shaped curve comes out of the formula used to draw it. The evidence for a special quantum junction device is weak.

## 2. What the paper establishes

- Among the films studied, 860 °C for 3 h gives the highest Tc, 69 K (C-01).
- Annealing moves 110 nm films from insulating-like to superconducting (C-03), and above 860 °C Tc falls and the transition broadens (C-06).
- The (00l) peak positions give c ≈ 24.3 Å and 30.56 Å for 2201 and 2212 (A-05), and the narrowest (0010) line among the three temperatures fitted is at 860 °C (A-02, in part).
- The films are a mixture of phases, so transport reflects an inhomogeneous network (C-13). The paper states this limitation.
- Devices made by lift-off and by FIB superconduct, so the films are compatible with both routes (D-01; FIB on one device). One 100 µm device kept nearly the same normalized transition after 60 days (D-09, in part).
- The one-variable annealing series, the AFM thickness steps and the displayed ΔTc fits are useful, checkable material.

## 3. Main problems

### 3.1 Critical

#### I-1: Oxygen content and doping are not measured, and the dome is assumed (B-08, C-09, C-10)

The only oxygen probe is a fitted share of the surface O 1s signal. p is obtained from each Tc through Tc/Tc,max = 1 − 82.6(p − 0.16)², and Fig. 4(f) plots Tc against that p on the same curve. The supplement says this is not an independent demonstration of a dome; the abstract presents it as one. Setting Tc,max = 69 K, the best film's own value, makes that film "optimally doped" (p = 0.16). With the 89 K of the crystals in the cited studies [C-001, C-002], the same formula gives p ≈ 0.11 (calculation; 0.10 for 95 K). The paper's own linear-R(T) analysis calls the 860 °C sample underdoped. Settling it needs Hall data or oxygen-only post-anneals on one film.

#### I-2: The Josephson junction and phase coherence are not demonstrated (D-03, D-07, D-04, D-05, D-06)

At 55 K, where Ic(B) is reported, V(I) rises smoothly from near zero current with no switching step (Fig. S16a), so the stated definition of Ic cannot apply and no other criterion is given. The field dependence is a smooth fall of about 9 µA with ripples of at most about 1 µA, spaced about 5-7 mT in one sweep, against "∼4 mT". The area estimate uses Φ0 = ΔB·A; for a junction across a thin narrow strip in perpendicular field the period is about 1.84 Φ0/W² [C-011]. Flux flow in a long constriction and accidental weak links in a multiphase film are not excluded [C-010]. Shapiro steps, raw V(I,B) with a stated criterion, and repeat sweeps would settle it.

### 3.2 Major

#### I-3: The XPS analysis does not support the oxygen-state conclusions (B-01, B-02, B-03, B-06, B-07)

A peak at 527 eV is called a satellite of the monochromated X-ray source, but its area relative to the main peak runs from 0.14 to 1.02 between films, which a source satellite cannot do. It sits in the denominator of every "lattice oxygen" percentage; without it the values are about 85, 59, 85, 100, 71, 90 % for 830-880 °C (calculation). After Ar+ etching the fits give about 30 % metallic Bi and 54-87 % Cu+ for 840-880 °C (87 % at 860 °C), the signature expected of a reduced surface [C-008]. The quoted Cu 2p3/2 and Bi 4f energies disagree with reported values for Bi-based cuprate (933.2 eV; Bi 4f7/2 158.5 eV) [C-009]. No spectra exist for times beyond 3 h.

#### I-4: Causes are assigned from shared optima (B-04, C-04, C-05, C-12, E-01)

The chain annealing → oxygen → carriers and disorder → coherence has only its two ends measured. Normalized resistance cannot show "lowest normal-state resistance". Over time, peak width and O 1s share do not track.

#### I-5: Secondary-phase identification (A-03, A-04)

The 830 °C film is reported as 100 % amorphous Bi2O3 on the strength of a sharp line at 41.8°. That is where the SrTiO3 (200) reflection of Cu Kβ falls (41.77°, calculation), and its companions at 20.5° and 64.7° appear in Fig. 2(a) [C-007]. Other "Bi2O3" lines coincide with 00l positions of 2212 and 2201 (35.2°, 37.0°, 52.7°). A line at 28.0° remains unexplained.

#### I-6: Short-anneal disorder is not in the paper's own widths (A-11)

The 30-minute film is said to show incomplete crystallization "as evidenced by peak broadening". Its 2212 width (0.2448°) is within 0.005° of the 3 h value (0.2398°), and its 2201 width is narrower (0.2417° against 0.3991°). The cause given for its insulating behaviour therefore needs other evidence.

#### I-7: Scope and replication (C-02, C-07, D-09, E-04)

The abstract's "narrowest transition" is contradicted in part by the paper's table: the 4 h film has ΔTc = 6.15 K against 6.55 K at 3 h; only within the temperature series is 860 °C narrowest. The causes given for the duration optimum are not measured. Air stability is shown for one 100 µm device in normalized resistance. The recipe rests on one film per condition, and its offered reach to quantum devices depends on the junction.

## 4. Minor and cosmetic points

- A-01, A-08: the phase evolution trend holds, but intensity-based fractions and Bi volatility are not established.
- A-02, A-10, A-12: width and lattice trends rest on small differences without uncertainties; Fig. 2(b) disagrees with Table S2 (5 h 2212: about 0.32° plotted, 0.2743° tabulated).
- A-06, A-07: the thermal-strain attribution is untested, and 2212 is not "stable": it falls from 82 % at 870 °C to 28 % at 880 °C.
- A-09: the rods are not chemically analysed.
- A-13: phase purity is not maximal at 3 h (870 °C has more 2212 and less Bi2O3), and uniformity is not measured.
- E-03: several devices superconduct, but film-to-film spread is not reported.
- A-14: the ε header reads 100 times too small; 3 h and 5 h entries in Table S2 do not recompute.
- B-05: no CuO2-plane-specific information in an O 1s surface fit.
- C-08: 210 nm films also peak (by 1 K) at 860 °C/3 h; 60 nm films do not.
- C-11: underdoping is consistent with Fig. S10 but fit details are missing.
- D-02: FIB-induced shift is 6-8 K depending on criterion.
- D-08: broadening is clear only at 5 µm.
- D-10: no exfoliated comparison is given.
- E-02: scarcity of prior work was not evaluated.
- Fig. 3(b) and Fig. S9 give different 2 h lattice fractions (63.39 and 69.39 %).  The three 2 h labels in Fig. 3(b) sum to 94 %, so 63.39 % is probably a misprint. Reference 45 lacks a page number.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- Refs 11 and 14 (full text read) support a Bi-2212 dome measured by independent doping, and the parabolic relation; they support the paper's use only in part.
- Ref 49 (full text) is a high-pressure study and does not support the annealing-stress reading.
- Ref 50 (abstract) concerns band gaps of organosilicates; whether it discusses the satellite could not be judged.
- Refs 48 and 52 were confirmed as records only.

## 7. Methods

The annealing series is well designed and the ΔTc fits are shown. The gaps are: no composition or replicates; XRD without substrate-line or overlap control; XPS with energy-scale and etch-damage problems; Tc criterion not stated and p not independent; a junction test without the usual signatures; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Hall-effect carrier density, or oxygen-only post-anneals of one film, with Tc and resistivity.
2. On D3: raw V(I,B) with a stated criterion, up and down sweeps, microwave Shapiro steps, and an unconstricted control bridge.

Further: unetched XPS with full doublets; a bare-substrate XRD scan and Kβ-free optics; EDS on the rods; replicate films at 860 °C/3 h and 4 h; absolute R of narrow devices after ageing.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: link between annealing, oxygen and transport | established in part |
| C-01: 860 °C/3 h gives the highest Tc | established |
| C-02: and the narrowest transition | established in part |
| B-02: lattice-oxygen fraction is non-monotonic with temperature | established in part |
| B-08: lattice oxygen governs hole doping | not established |
| C-09: characteristic dome of Tc against doping | not established |
| D-01: lift-off and FIB compatibility | established |
| D-03: a planar Josephson junction | not established |
| D-07: phase-coherent weak-link transport at 55 K | not established |
| D-09: two-month air stability | established in part |
| E-04: practical guidelines | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | phase evolution with temperature | 2 | Partially Supported | Minor | Medium |
| A-02 | minimum FWHM 0.239° | 1 | Partially Supported | Minor | High |
| A-03 | amorphous Bi2O3 at 830 °C | 1 | Contradicted | Major | High |
| A-04 | Bi2O3 as the secondary phase | 1 | Unsupported | Major | Medium |
| A-05 | peak positions and lattice constants | 1 | Supported | none | High |
| A-06 | c expansion as thermal strain | 2 | Unsupported | Minor | Medium |
| A-07 | 2212 'remains stable' with temperature | 2 | Contradicted | Minor | High |
| A-08 | morphology and Bi volatility | 1 | Partially Supported | Minor | Medium |
| A-09 | rods are the Bi-rich secondary phase | 2 | Unsupported | Minor | High |
| A-10 | (0010) width minimum at 3 h | 1 | Partially Supported | Minor | High |
| A-11 | broad peaks at 30 min | 1 | Contradicted | Major | High |
| A-12 | c of 2201 contracts, 2212 expands | 1 | Partially Supported | Minor | High |
| A-13 | 3 h maximizes purity, quality and uniformity | 2 | Partially Supported | Minor | High |
| A-14 | microstrain values | 1 | Partially Supported | Minor | High |
| B-01 | the 527 eV peak as a Kα3,4 satellite | 2 | Contradicted | Major | High |
| B-02 | non-monotonic lattice-oxygen fraction with temperature | 2 | Partially Supported | Major | Medium |
| B-03 | oxygen loss at high temperature or long time | 2 | Unsupported | Major | High |
| B-04 | oxygen incorporation governs ordering | 2 | Unsupported | Major | High |
| B-05 | ordering within CuO2 planes | 2 | Unsupported | Minor | Medium |
| B-06 | Ar+ etch enables accurate analysis | 2 | Unsupported | Major | High |
| B-07 | Bi and Cu binding energies | 1 | Contradicted | Major | High |
| B-08 | lattice oxygen governs hole doping | 2 | Unsupported | Critical | High |
| C-01 | 860 °C/3 h gives the highest Tc | 1 | Supported | none | Medium |
| C-02 | narrowest transition | 1 | Partially Supported | Major | High |
| C-03 | insulator to superconductor | 1 | Supported | none | High |
| C-04 | lowest resistance, optimal carriers, minimal disorder | 2 | Unsupported | Major | High |
| C-05 | cause of suppression at high temperature | 2 | Partially Supported | Major | Medium |
| C-06 | Tc falls and ΔTc rises above 860 °C | 1 | Supported | none | High |
| C-07 | duration optimum and its causes | 2 | Partially Supported | Major | Medium |
| C-08 | optimum only for 110 nm | 1 | Partially Supported | Minor | High |
| C-09 | dome-like dependence on hole concentration | 2 | Unsupported | Critical | High |
| C-10 | p = 0.16 for the best film | 2 | Unsupported | Major | High |
| C-11 | samples are underdoped | 2 | Partially Supported | Minor | Medium |
| C-12 | oxygen governs carriers, disorder and coherence | 2 | Unsupported | Major | High |
| C-13 | transport is that of an inhomogeneous network | 1 | Supported | none | High |
| D-01 | lift-off and FIB both work | 1 | Supported | none | Medium |
| D-02 | FIB device Tc lower by about 8 K | 1 | Partially Supported | Minor | Medium |
| D-03 | a planar Josephson junction | 2 | Unsupported | Critical | High |
| D-04 | switching current at each field | 2 | Contradicted | Major | High |
| D-05 | reproducible 4 mT oscillations | 2 | Partially Supported | Major | Medium |
| D-06 | active area smaller than the constriction | 2 | Unsupported | Major | High |
| D-07 | phase-coherent weak link at 55 K | 2 | Unsupported | Critical | Medium |
| D-08 | size dependence | 1 | Partially Supported | Minor | Medium |
| D-09 | two-month air stability | 1 | Partially Supported | Major | High |
| D-10 | advantage over exfoliated devices | 2 | Unsupported | Minor | High |
| E-01 | direct link: annealing, oxygen, transport | 2 | Partially Supported | Major | High |
| E-02 | such studies are scarce | 1 | Cannot Evaluate | Minor | Low |
| E-03 | reproducible engineering | 2 | Partially Supported | Minor | Medium |
| E-04 | practical guidelines | 1 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sterpetti et al., Comprehensive phase diagram of two-dimensional space charge doped Bi2Sr2CaCu2O8+x, Nat. Commun. 8, 2060 (2017) | full_text | confirmed |
| C-002 | Wang et al., Superconductor-insulator transition in space charge doped one unit cell Bi2.1Sr1.9CaCu2O8+x, Nat. Commun. 12, 2926 (2021) | full_text | confirmed |
| C-003 | Presland et al., General trends in oxygen stoichiometry effects on Tc in Bi and Tl superconductors, Physica C 176, 95 (1991) | metadata | unverified |
| C-004 | Nichols et al., Measurement of bandgap energies in low-k organosilicates, J. Appl. Phys. 115 (2014) | abstract | confirmed |
| C-005 | Gayathri et al., Effects of Pb assisted cation chemistry on the superconductivity of BSCCO thin films, Phys. Chem. Chem. Phys. 23, 12822 (2021) | metadata | unverified |
| C-006 | Mark et al., Structure and equation of state of Bi2Sr2Can-1CunO2n+4+d from x-ray diffraction to megabar pressures, arXiv:2212.06790; Phys. Rev. Materials 7, 064803 (2023) | full_text | confirmed |
| C-007 | Schweizer et al., Epitaxial growth and scanning tunneling microscopy of LiV2O4 thin films on SrTiO3(111), arXiv:2302.10852 | full_text | confirmed |
| C-008 | Lindberg et al., Electronic structure of ceramics and thin-film samples of high Tc Bi2Sr2CaCu2O8+delta superconductors: Effects of Ar+ sputtering, O2 exposure, and Rb deposition, OSTI record 6749275 | abstract | confirmed |
| C-009 | Rietveld et al., Doping dependence of the chemical potential in cuprate high Tc superconductors II: (Bi,Pb)2Sr2Ca2Cu3O10+δ, arXiv:cond-mat/9406115 | full_text | confirmed |
| C-010 | Granata and Vettoliere, Nano Superconducting Quantum Interference device: a powerful tool for nanoscale investigations, arXiv:1505.06887 | full_text | confirmed |
| C-011 | J. R. Clem, Josephson junctions in thin and narrow rectangular superconducting strips, Phys. Rev. B 81, 144515 (2010) | full_text | confirmed |
| C-012 | JCGM 100, Guide to the expression of uncertainty in measurement (named in Phase 5, not relied on, dropped) | none | removed |

## Appendix C: Limits of this review

- References 48 and 52 were not read beyond their records; ref 50 only as an abstract; background references were not checked.
- X-ray line wavelengths, ξ of Bi-2212 and general XPS satellite behaviour are from recollection and arithmetic, not from an opened table; several reference hosts were blocked.
- Figure values were read from rendered figures by eye (±0.3 mT in Fig. 5(d), ±2 K in Fig. 5(b)).
- No raw data are available.
