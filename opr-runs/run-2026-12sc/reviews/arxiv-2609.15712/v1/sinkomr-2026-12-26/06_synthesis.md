# Review of "Wrinkles and Magnetic Flux Trapping in Graphite Nanoflakes: A Possible Source and Manifestation of Room-Temperature Superconductivity"

| | |
|---|---|
| Paper | arXiv:2609.15712v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grinds HOPG, anneals portions in air or vacuum at 670 K, and reports that only the air-annealed powder has stripe-like wrinkles and a remanent moment whose sign follows the cooling field and that survives to about 390 K; it reads this as trapped superconducting flux from wrinkles. The offset of the field-cooled loops is visible in the plotted data. It is not shown to be superconducting flux: it survives sweeps to ±1 T, the sample was cooled from 300-350 K (below the claimed Tc of about 390 K), no time or cooling-field dependence is measured, and magnetic impurities at the ppm level are not excluded. The plotted magnetization scale also disagrees with the stated susceptibility by about a factor of 100 (a correction the sample comparisons survive). The single most important reason is that nothing measured separates this remanence from that of a minor magnetic phase.

**In plain language.** The authors find that one graphite powder keeps a tiny magnetization that remembers the direction of a magnet used while cooling it. They take this as a sign of superconductivity above room temperature. Ordinary magnetic contamination can behave the same way, and the tests that would tell them apart were not done.

## 2. What the paper establishes

- XRD and XPS show graphitic powders with little oxygen (A-01); as-prepared flakes show moiré fringes (A-03); the annealed powders look different in SEM (A-02).
- In the air-annealed powder, field-cooled M(H) loops at 10 K are offset from the zero-field-cooled loop, with opposite sign for +1 T and -1 T cooling (B-03). As a measured fact this is clear in the plotted points.
- A remanent offset of the same sign is recorded up to about 390 K (B-08, in part), and the air-annealed images show periodic stripe contrast visible before filtering (A-05, in part).
- Methods done well: a zero-field-cooled reference, both cooling-field signs, three treatments from one starting powder, solenoid demagnetization, and raw alongside filtered TEM images.

## 3. Main problems

### 3.1 Critical

#### I-1: The remanent offset is not shown to be superconducting flux (C-01, C-10, C-02, C-05)

The offset survives the sweep 0 → +1 → -1 → +1 T at 10 K (Fig. 6). In a critical state this needs a full-penetration field above 1 T, i.e. Jc above about 8×10^12 to 8×10^13 A/m^2 for pinning half-widths d of 100 to 10 nm (calculation; Jc = H/d with H = 8×10^5 A/m; d from the flake thickness and the "local current loops" of p. 13). That is at the upper end of, or above, the depairing scale quoted by Kopelevich et al. (10^7-10^9 A/cm^2 [C-001]). Micrometre-wide loops would ease this, and an ordinary soft ferromagnetic remanence would also be reversed by 1 T, so the history test leaves the origin open rather than settling it. Above about 200 K the two remanences after ±1 T in Fig. 7a nearly coincide, so the offset is large beside the part that field reversal changes. No relaxation measurement supports "stable persistent currents", no cooling-field dependence tests the critical-state model [C-004], and no second signature is offered. Pinned uncompensated moments give vertical loop shifts [C-009], and the group's earlier CoO-containing powder showed exchange bias [C-003]. The inference that wrinkles are a source of local superconductivity therefore rests on one positive sample with an unidentified signal. **Would resolve it:** remanence against cooling and reversal field, M(t), and erasure above a measured onset, with ppm analysis.

### 3.2 Major

#### I-2: Magnetic impurities are not excluded (C-08)

The argument is that controls have the same composition. Annealing atmosphere changes the chemistry of trace phases, and the loops of the three samples differ. A frozen moment equal to that of about 0.1-1 ppm of iron by mass would give the offset (13-130 ppm if the axes are 100 times low; estimate assumes M_s = 218 emu/g with 5-50% of it frozen). It would have to be hard or exchange-pinned to survive 1 T. XRD and survey XPS cannot see either; the EDS and AAS results referred to on p. 13 are not in the SI (C-07). The group's earlier abstract reports CoO ferromagnetism in ground graphite that changes on annealing [C-003], and Kopelevich et al. report oxidation-enhanced ferromagnetism [C-001].

#### I-3: The exchange-bias test does not discriminate (B-06, B-05)

For a nearly straight M(H) with slope χ, a moment shift ΔM equals a field shift -ΔM/χ. Here ΔM = 1.43×10^-5 emu/g and the slope is -0.099×10^-5 emu/g per mT (figure units), so a 14 mT field shift removes the offset. Fig. S5 applied about 19 mT and 17 mT, overshooting. The test should in any case follow subtraction of the diamagnetic line, which the paper does not do. The "vertically translated" loops are also 45% wider than the ZFC loop.

![Two ways of removing the field-cooled offset](figures/shift_degeneracy.png)

*Left: moment shift. Right: field shift of 14.4 mT. The two overlays are practically identical, and in both the field-cooled loops stay wider than the zero-field-cooled one. Redrawn from the marker coordinates of the original-data panel of Fig. S5 of Saad et al., arXiv:2609.15712v1; replotted with shifts applied by this review.*

#### I-4: The protocol does not support a transition near 390 K (C-04, C-03, B-08)

Cooling starts at 300 K (pp. 11-12) or 350 K (Fig. S5), and demagnetization is at 380 K (p. 16): none reaches the claimed Tc ≥ 390 K, so "field cooling through the transition" did not occur, and on the paper's account the sample is never reset. Fig. 7b ends near 390 K with a flat, non-zero value; nothing shows persistence above 390 K, and no uncertainty is given.

#### I-5: The morphology contrast is narrower than stated (A-05, A-06, B-04)

Periodic stripes are seen only in the air-annealed images, but no height-sensitive method shows they are wrinkles rather than one-dimensional moiré or diffraction contrast, and no areal density is given. The vacuum-annealed images show many straight linear features (Fig. S3). Its offset is small but not zero (+0.26 and -0.18 against ±1.4) and its hysteresis loop is the widest of the three (2.8 against 1.1-1.6, units 10^-5 emu/g), although p. 14 itself equates remnant magnetization with trapped flux.

#### I-6: Replication is not shown (C-09)

No data from the "several independently prepared samples" are given. Ref. [39] (2018) reports the offset, unchanged within ±1 T, in air-annealed ground graphite [C-002]; ref. [40] reports CoO ferromagnetism rather than flux trapping [C-003]. Neither abstract reports the wrinkle correlation.

## 4. Minor and cosmetic points

- B-01: the text gives χ ≈ -1×10^-5 emu g^-1 Oe^-1; Fig. 6 gives 1×10^-3 emu/g at 1 T, i.e. -1×10^-7. Literature values for graphite are of the order of the text value [C-008], so the axes are probably labelled 100 times low. The sample comparisons survive; the absolute trapped moment does not until this is corrected.
- B-07: the 2.1×10^-5 emu/g quoted "below 350 K" is the 10 K value in Fig. 7b (about 0.4×10^-5 at 350 K); Fig. 6, with a different field history, gives 1.4×10^-5.
- D-01: Kopelevich et al. used electrodes 0.2 mm apart across bundles of many wrinkles, not a single wrinkle as p. 3 and p. 12 say [C-001]. Their claim of wrinkle-related superconductivity, which the paper relies on, is unaffected by this correction.
- A-04: the vacuum sample is called amorphous-like although its SAED has sharp spots and XRD sharp peaks.
- A-07, A-08, B-02, B-05, C-06, C-07: preparation and mechanism statements are untested; the 8% diamagnetism increase is within orientation or mounting effects.
- D-02, D-03, D-04: cited works report the opposite sign, a prediction rather than a demonstration, or no room-temperature state.
- D-05: ref. [38] studied nanotube deposits.
- Editorial: refs. [20] and [32] are identical; "exchange bias [ ]" has no reference; text points to Figure 5 for the low-field zoom (p. 12) where Figure 6 is meant; Fig. S5 caption says green where the trace is blue; SI title differs from the main title; publication dates are placeholders.

## 6. References

[13] supports wrinkle superconductivity claims of its own but not the single-wrinkle description. [39] supports an earlier observation of the offset (abstract only). [40] could not be judged beyond its abstract, which reports impurity magnetism. [41] supports the generic critical-state model only. [15] reports the opposite of what it is cited for. [17] is theory. [18]-[22] and [28]-[32] were judged from abstracts, none reporting room-temperature states from line defects. [7] and [12] support their use. All 42 records in the reference list matched on lookup, with no retraction notices reported. Ref. [14] and the other background references were not read.

## 7. Methods

- VSM: ZFC and symmetric FC references are sound; no uncertainties, blank or calibration, and the scale problem.
- Superconductivity tests: one cooling field, no relaxation, no onset.
- Impurities: XRD and XPS only shown.
- TEM: raw images show the stripes (filter does not create them); no height measurement or counting.
- Replication and data: one specimen per plot; raw data on request.

## 8. What would settle the open questions

1. ppm-level elemental analysis (ICP-MS or AAS) of all three powders, plus a high-purity graphite processed identically. **(smallest set)**
2. Trapped moment against cooling field and reversal field, and against time, on the air-annealed powder. **(smallest set)**
3. Raw moments and masses, with a blank and reference run, to fix the scale. **(smallest set)**
4. Cooling from above the temperature at which the memory vanishes, to find an onset (needs an oven option above 400 K).
5. AFM wrinkle densities across several batches, related to the signal.
6. An independent superconducting signature, such as screening or transport on individual wrinkled flakes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: air annealing forms high-density wrinkles | established in part |
| A-06: none in the other samples | established in part |
| B-03: cooling-field-dependent loop offset | established |
| B-04: controls trap negligibly | established in part |
| B-08: persists to 390 K and above | established in part |
| C-01: the sample reveals flux trapping | not established |
| C-09: reproduced in independent samples | established in part |
| C-10: wrinkled regions are a source of superconductivity | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD and XPS show pure carbon with trace O | 1 | Supported |  | High |
| A-02 | Basal-plane modification in SEM | 1 | Supported |  | Medium |
| A-03 | Moiré fringes in as-prepared flakes | 1 | Supported |  | High |
| A-04 | Vacuum sample is amorphous-like | 2 | Contradicted | Minor | Medium |
| A-05 | Air annealing forms dense wrinkles | 2 | Partially Supported | Major | Medium |
| A-06 | No wrinkles in the other samples | 2 | Partially Supported | Major | Medium |
| A-07 | Air annealing is an effective preparation route | 2 | Partially Supported | Minor | Medium |
| A-08 | Wrinkles are remnants of grinding strain | 2 | Unsupported | Minor | Medium |
| B-01 | Stated diamagnetic susceptibility | 1 | Contradicted | Minor | High |
| B-02 | Larger diamagnetism due to defect healing | 2 | Unsupported | Minor | Medium |
| B-03 | FC loops offset with cooling-field sign | 2 | Supported |  | High |
| B-04 | Controls trap negligibly | 2 | Partially Supported | Major | Medium |
| B-05 | Vertical shift gives full overlap | 2 | Contradicted | Minor | High |
| B-06 | Horizontal shift cannot explain offset | 3 | Contradicted | Major | High |
| B-07 | 2.1e-5 emu/g established below 350 K | 2 | Partially Supported | Minor | High |
| B-08 | Persists to 390 K and above | 3 | Partially Supported | Major | Medium |
| C-01 | Sample reveals flux trapping | 3 | Unsupported | Critical | High |
| C-02 | Stable persistent currents | 3 | Unsupported | Major | High |
| C-03 | Moment set at superconductivity onset | 3 | Unsupported | Major | High |
| C-04 | Field cooling through Tc of 390 K | 3 | Contradicted | Major | High |
| C-05 | Consistent with critical-state model | 3 | Unsupported | Major | Medium |
| C-06 | Distribution of Tc | 3 | Unsupported | Minor | Medium |
| C-07 | No magnetic phases detected | 2 | Partially Supported | Minor | High |
| C-08 | Impurities are not the cause | 3 | Unsupported | Major | High |
| C-09 | Reproduced in independent samples | 2 | Partially Supported | Major | Medium |
| C-10 | Wrinkles are a source of superconductivity | 3 | Unsupported | Critical | High |
| D-01 | Drops across a single wrinkle in ref. 13 | 2 | Contradicted | Minor | High |
| D-02 | Wrinkles reduce resistance in graphene | 2 | Partially Supported | Minor | Medium |
| D-03 | Wrinkling demonstrated to control spin | 2 | Partially Supported | Minor | High |
| D-04 | Line defects give room-temperature states | 3 | Unsupported | Minor | Medium |
| D-05 | Flux trapping reported in graphite | 2 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kopelevich et al., Global Room-Temperature Superconductivity in Graphite, Advanced Quantum Technologies 7, 2300230 (2024) | full_text | confirmed |
| C-002 | Saad et al., Observation of Persistent Currents in Finely Dispersed Pyrolytic Graphite, JETP Letters 107, 37 (2018) | abstract | confirmed |
| C-003 | Saad et al., Ferromagnetism of Graphite Nanopowders with Cobalt Oxide Impurity and Its Evolution at Moderate Annealing, Inorganic Materials: Applied Research 14, 118 (2023) | abstract | confirmed |
| C-004 | Prozorov, On the trapped magnetic moment in type-II superconductors, Superconductor Science and Technology 37, 115032 (2024) | full_text | confirmed |
| C-005 | Xu, Cao and Heath, Scanning tunneling microscopy characterization of the electrical properties of wrinkles in exfoliated graphene monolayers, Nano Letters 9, 4446 (2009) | abstract | confirmed |
| C-006 | Gupta, Mattur and Yakobson, Mechanical crease in 2D materials: a platform for large spin splitting and persistent spin helix, Matter 8, 102378 (2025) | full_text | confirmed |
| C-007 | Tsebro, Omelyanovskii and Moravskii, Persistent currents and magnetic flux trapping in fragments of carbon deposits containing multiwalled nanotubes, JETP Letters 70, 462 (1999) | full_text | confirmed |
| C-008 | Esquinazi and Höhne, Magnetism in carbon structures, Journal of Magnetism and Magnetic Materials 290-291, 20 (2005) | full_text | confirmed |
| C-009 | Mumtaz et al., Exchange Bias and Vertical Shift in CoFe2O4 nanoparticles (2006) | full_text | confirmed |
| C-010 | Wang et al., Graphene wrinkling: formation, evolution and collapse, Nanoscale 5, 4454 (2013) | abstract | confirmed |
| C-011 | Wang, Yang and Wang, Strain induced highly oriented graphene wrinkles, Materials Research Express 4, 075601 (2017) | abstract | confirmed |
| C-012 | Berger and Ratsch, Line defects in graphene: How doping affects the electronic and mechanical properties, Physical Review B 93, 235441 (2016) | abstract | confirmed |
| C-013 | Meng et al., Flat bands and superconductivity induced by periodic strain in monolayer graphene, Physical Review B 110, 235128 (2024) | abstract | confirmed |
| C-014 | Champi, Precker and Esquinazi, Hints of granular superconductivity in natural graphite verified by trapped flux transport measurements, New Journal of Physics 25, 093029 (2023) | full_text | confirmed |
| C-015 | Scheike et al., Can doping graphite trigger room temperature superconductivity?, Advanced Materials 24, 5826 (2012) | full_text | confirmed |
| C-016 | Nilsson et al., Localized resistance measurements of wrinkled reduced graphene oxide using in-situ transmission electron microscopy, Carbon 113, 340 (2017) | abstract | confirmed |
| C-017 | Singh et al., Atomic-scale observation of rotational misorientation in suspended few-layer graphene sheets, Nanoscale 2, 700 (2010) | abstract | confirmed |
| C-018 | Zhu et al., Critical annealing temperature for stacking orientation of bilayer graphene, Small 14, 1802498 (2018) | abstract | confirmed |
| C-019 | Bud'ko et al., Notes on remanent magnetization measurements in superconductors and hard ferromagnets (2026) | full_text | confirmed |
| C-020 | Sepioni et al., Limits on intrinsic magnetism in graphene, Physical Review Letters 105, 207205 (2010) | full_text | confirmed |
| C-021 | Kawashima, Possible room temperature superconductivity in conductors obtained by bringing alkanes into contact with a graphite surface, AIP Advances 3, 052132 (2013) | abstract | confirmed |
| C-022 | Ladak et al., Observation of wrinkle induced potential drops in biased chemically derived graphene thin film networks, Carbon 64, 35 (2013) | metadata | unverified |
| C-023 | Yao et al., Electric field induced superconductivity in bilayer octagraphene, Chinese Physics Letters 42, 067504 (2025) | abstract | confirmed |
| C-024 | Ji et al., Unconventional superconductivity in magic-strain graphene superlattices, SSRN preprint (2024) | abstract | confirmed |
| C-025 | Ji et al., Phonon-mediated superconductivity in magic-strain bilayer graphene, Physical Review B 112, 064507 (2025) | abstract | confirmed |
| C-026 | Chen et al., Signatures of tunable superconductivity in a trilayer graphene moiré superlattice, Nature 572, 215 (2019) | abstract | confirmed |
| C-027 | Park et al., Tunable strongly coupled superconductivity in magic-angle twisted trilayer graphene, Nature 590, 249 (2021) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. [10], [15], [16], [18]-[22], [27]-[33], [39], [40] were read as abstracts only and [14] not at all; findings that use them are marked Medium or rest also on the paper itself. Publisher pages returned errors or refused access, and mathnet.ru is blocked in this environment.
- PPMS VSM noise and remanent-field specifications could not be opened (hosts blocked), so no finding rests on them.
- Values from figures were taken from the PDF vector markers (Figs. 6, S5) or read by eye (Fig. 7, TEM). Raw data were not available.
- The Jc and ppm numbers are order-of-magnitude estimates with the stated assumptions.
- No person has checked this review.
