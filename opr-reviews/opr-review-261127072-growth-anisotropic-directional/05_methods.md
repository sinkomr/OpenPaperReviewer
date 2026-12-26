# 05 Methods deep-dive

## Topic 1: Crystal growth and characterization of the grown crystals

**What the paper does.** Gives starting materials, purities, ratios, ampoule sealing, Sb-flux temperature profile and centrifuging temperature, CVT zone temperatures and duration (Sec. II). Removes a brown surface layer from Sb-flux crystals by razor blade. Bi-flux profile "similar to" Sb flux. Crucible material, Bi-flux decanting temperature, CVT crystal thickness and the number of growth runs are not stated. EDX was done but no composition is reported (A-04); SC-XRD occupancies were fixed at 1.

**What standard practice requires.** Full growth conditions, measured composition including flux or transport-agent uptake, checks for second phases and inclusions, and identification of which crystal was used for each measurement (T-CRYSTAL-GROWTH items 1, 3–5, 8). Other CrSb studies report EDX compositions [C-001, C-002].

**Assessment.** Gap. The Sb-flux and CVT recipes are reproducible; the Bi-flux recipe and all compositional information are incomplete. The paper's comparison of routes attributes differences to "disorder or compositional variations" and "stoichiometry" without any compositional data.

**Claims affected.** A-04, B-04, C-07, D-05 (cause only), F-02.

**What would close it.** Reported EDX or WDS compositions with uncertainties for each measured crystal, Bi and I detection limits, refined occupancies, and the full Bi-flux profile.

## Topic 2: Single-crystal X-ray diffraction

**What the paper does.** Bruker Quest/PHOTON III, Mo Kα, absorption correction, SHELXT solution, least-squares refinement on F² (Table I). Low R values; GOF 1.37–1.68. Temperature stated as 120 K in Methods, 250.00 K for CVT in Table I (B-06). One crystal per route.

**What standard practice requires.** Comparisons of lattice parameters across samples at a common temperature; CIF or deposition; refinement software cited correctly (T-XRD items 4, 6).

**Assessment.** Sound for the structure assignment (B-01). Gap for the lattice-parameter comparison: the temperature discrepancy makes the CVT c value non-comparable, and e.s.d.s understate between-run accuracy. The refinement program (SHELXL is usual) is not cited; [33] is cited without its title.

**Claims affected.** B-03, B-04, B-06.

**What would close it.** CVT data at 120 K (or confirmation of the temperature), CIFs, and refined occupancies.

## Topic 3: Electron microscopy

**What the paper does.** FIB lift-out lamellae on [001], HAADF-STEM with drift-corrected frame integration and average filter, SAED (Fig. 2). SAED a values with uncertainties agree with SC-XRD within ~2σ (B-05).

**What standard practice requires.** Description of preparation and processing (T-ELECTRON-MICROSCOPY items 1, 3, 4).

**Assessment.** Sound for its limited use: confirming the in-plane structure. The paper correctly states that SAED cannot resolve the SC-XRD differences or measure c. The "additional diffraction features" in Fig. 2(d, f, h) are mentioned but not explained.

**Claims affected.** none.

**What would close it.** Indexing or explanation of the additional SAED features.

## Topic 4: Magnetometry

**What the paper does.** MPMS3, crystals on quartz with GE varnish, both orientations, χ(T) at 0.1 T FC/ZFC, M(B) to 7 T (Fig. 3). Masses, background subtraction and demagnetizing corrections not stated.

**What standard practice requires.** Sample mass and conversion to χ, holder background compared with signal, exclusion of contamination for small extrinsic signals (T-MAGNETOMETRY items 1–5).

**Assessment.** Sound for the qualitative claims: the anisotropy χab > χc appears in χ(T) and M(B) for all crystals, and the features are far larger than typical holder backgrounds would distort. Gap for the Bi-flux low-temperature contribution: its size relative to the intrinsic c-axis signal is understated (C-06), and its origin is untested (C-07). The 100 K curve in Fig. 3(h) is missing.

**Claims affected.** C-06, C-07.

**What would close it.** Masses, a background measurement, a Brillouin analysis of the excess moment, and a second Bi-flux crystal.

## Topic 5: Resistivity geometry and anisotropy

**What the paper does.** Four-probe Hall bars about 1.00 × 0.40 × 0.15 mm, a FIB Hall bar for Bi-flux in-plane (Fig. 8), ρ = R A/l. Dimensions per bar, their uncertainties, and how a ~1 mm bar along c was cut from a CVT plate with c out of plane are not given; the stated 0.40 mm width is larger than the 0.2 mm Bi-flux needle diameter. One bar per direction per crystal. Contact resistance < 30 Ω; 2 mA excitation (ac/dc not stated).

**What standard practice requires.** Stated dimensions and uncertainties, uniform current between voltage contacts, and for an anisotropy comparison either several bars per direction or a single-specimen method (T-TRANSPORT items 2, 5, 6).

**Assessment.** Gap. RRR, being a ratio, is robust (D-02, D-03), but absolute resistivities and the anisotropy are not: the phonon part of ρ differs by a factor ~2 between crystals for the same direction, exactly in the two geometrically hardest bars (D-07), and an outside CVT crystal shows nearly isotropic ρ [C-001]. Heating of the micron-scale FIB device by 2 mA is not discussed: assuming the device is about 1 µm thick (it is not stated) and taking the 10 µm scale bar in Fig. 8 to give a width of roughly 3 µm, the current density would be of order 10^9 A/m², which is high enough that self-heating should be checked (P-32).

**Claims affected.** D-07 (Unsupported); D-03 absolute values; E-04 absolute n_H; F-01, F-03.

**What would close it.** Dimensions and uncertainties for every bar; Montgomery-method or multi-bar anisotropy; an excitation-current check on the FIB device.

## Topic 6: Hall analysis

**What the paper does.** Antisymmetrization over four sweep segments (Eq. 1); single-band n_H at 300 K from the slope, clearly labelled as effective (Table III). No fit range, no uncertainty, no low-field Hall coefficients versus temperature, no multicarrier fit.

**What standard practice requires.** Offsets removed by field reversal (done); model assumptions tested (T-TRANSPORT items 3, 4); for a polarity claim, the low-field Hall coefficient at each temperature, as [31] uses [C-001].

**Assessment.** Sound processing; Table III recomputes from Fig. 6 (E-04). Gap in analysis: the polarity claim is judged visually, and the low-temperature sign of the Bi-flux in-plane Hall response is not discussed (E-06).

**Claims affected.** E-01, E-06, E-08.

**What would close it.** R_yxz and R_xzy (low-field and high-field) versus temperature for every crystal.

## Topic 7: Replication across crystals and routes

**What the paper does.** One crystal per route for each measurement; one additional Sb-flux crystal (Fig. 7) differs from the main one by a factor ~5 in MR and 1.6 in RRR. "Most samples" resemble the main data, without a count. Bi-flux in-plane data come from the only FIB device.

**What standard practice requires.** Number of crystals made and measured, independent growth runs, within-route spread compared with between-route differences (T-REPRODUCIBILITY items 1–3; C-STATISTICS item 1).

**Assessment.** Gap, and the one that matters most: every between-route claim (D-13, D-15, E-06, F-01, F-02, F-03) depends on it, and the paper's own Fig. 7 and the outside literature [C-001, C-002, C-004] show within-route variation as large as the between-route differences.

**Claims affected.** B-04, D-13, D-15, E-06, F-01, F-02, F-03.

**What would close it.** Several crystals per route from separate runs, reported with their spread.

## Topic 8: Data availability and internal consistency

**What the paper does.** No data or code statement; no CIFs. Internal inconsistencies: Table I temperature (B-06); "slightly lower" RRR (D-04); CVT ρxx RRR 6.4 in text vs 6.3 in Fig. 4(c); "I ∥ c (for simplicity b is used for [001])" alongside "b is used for [120]" (Sec. III.C p. 7) and "B ∥ ab" in Fig. 7; missing 100 K curve in Fig. 3(h); reference [33] without title and [16] with an unresolvable DOI.

**What standard practice requires.** C-AVAILABILITY, C-CONSISTENCY.

**Assessment.** Gap (reporting). None of these alone changes a conclusion except the Table I temperature, which affects B-03.

**Claims affected.** B-03, B-06, D-04.

**What would close it.** A data and CIF deposition; corrections of the listed inconsistencies.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described | complies | Topic 6 |
| P-3 | Same value everywhere | departs | B-06, D-04, Topic 8 |
| P-4 | Derived numbers recompute | complies | B-02, E-04 |
| P-5 | Figures show text | departs | C-06, E-01, E-06 |
| P-6 | Separate panels distinct | complies | Figs. 3–6 inspected; no duplicated panels |
| P-7 | Within-route control | departs | D-13, Topic 7 |
| P-8 | Alternatives tested | departs | D-07, C-07, E-06 |
| P-9 | Independent lines of evidence | complies | C-03 (χ and M); D-05 (RRR and MR); E-08 |
| P-10 | Conclusions match results | departs | F-01, F-02, F-03 |
| P-11 | Processing described | complies | Topics 3, 6 |
| P-12 | Robust to processing | not enough detail to tell | E-04 (fit range unstated) |
| P-13 | Number of samples stated | departs | Topic 7 |
| P-14 | Effect sizes with uncertainties | departs | E-01, E-03, Topic 5 |
| P-15 | Representative choice disclosed | departs | D-14 ("a subset", "most samples") |
| P-16 | Uncertainties stated, propagated | departs | Topic 5, E-04 |
| P-17 | Growth conditions reported | departs | Topic 1 (Bi-flux profile, crucible) |
| P-18 | Competing phases checked | not enough detail to tell | Topic 1, C-07 |
| P-19 | Composition measured | departs | A-04 |
| P-20 | Single grain, orientation | not enough detail to tell | A-02 (Laue not shown) |
| P-21 | Which crystal for which measurement | departs | Topic 1 |
| P-22 | Lattice parameters comparable | departs | B-03, B-06 |
| P-23 | Refinement plausible | complies | B-01 |
| P-24 | Phase purity detection limit | not applicable | no phase-purity claim is made from XRD |
| P-25 | FIB lamella, STEM processing | complies | Topic 3 |
| P-26 | SAED calibration, extra features | not enough detail to tell | B-05, Topic 3 |
| P-27 | Terminal configuration, ohmic contacts | complies | Sec. II (four-probe, < 30 Ω); ohmicity not shown |
| P-28 | Geometry and resistivity conversion | departs | D-07, Topic 5 |
| P-29 | Hall offsets | complies | Eq. 1, E-05 |
| P-30 | Single-carrier model justified | complies | E-04 (explicitly labelled effective) |
| P-31 | Uniform current | not enough detail to tell | D-07 |
| P-32 | Excitation and heating | not enough detail to tell | Topic 5 |
| P-33 | Mass, orientation, conversion | departs | Topic 4 |
| P-34 | Holder background | not enough detail to tell | Topic 4 |
| P-35 | Contamination excluded | departs | C-07 |
| P-36 | Number of crystals, typical vs best | departs | Topic 7 |
| P-37 | Independent growth runs | not enough detail to tell | Topic 7 |
| P-38 | Spread related to measured properties | departs | B-04, D-13 |
| P-39 | Comparison with other laboratories | complies | D-11, E-07 (with the mechanism label corrected in E-10) |

## Effect on verdicts

No verdict changed.
