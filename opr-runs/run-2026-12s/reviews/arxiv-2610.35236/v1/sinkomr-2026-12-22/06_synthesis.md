# Review of "Control of the Electronic and Atomic Structure of the Altermagnetic α-MnTe Surface via Substrate-Induced Surfactants"

| | |
|---|---|
| Paper | arXiv:2610.35236v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares MnTe(0001) films on SrF2(111) and InP(111)A and a SrF2-grown film dosed with one InTe monolayer. The central result holds: InP-grown films carry In at the surface in a (1×1) telluride layer with a triangular line network, SrF2-grown films are In-free and (2×2), and the two terminations show different states near the Fermi level. No finding is Critical. Three are Major: universality of the InTe termination, the 1.6 eV gap, and the spin-texture and transport implications. The most important reason for caution is that several quantitative structural and spectroscopic numbers are not fixed by the data shown.

**In plain language.** The authors show that the material under a magnetic film changes what the film's top surface looks like: atoms from one substrate rise to the surface and form a thin extra layer. That part is well supported. Some finer numbers, such as how thick the layer is and how much its electronic gap changes, are less secure. Effects on electronic devices are suggested but not measured.

## 2. What the paper establishes

- MnTe on SrF2 is (2×2) and on InP (1×1) for the recipe used; one deposited InTe monolayer turns (2×2) into (1×1) (A-02, A-03). Three diffraction and imaging methods agree.
- A Te-adatom termination of the (2×2) surface is likely (A-04).
- In is present at the surface of InP-grown and InTe-dosed films only, and reaches it from the substrate in the former (C-01, C-10); its amount is about one monolayer or slightly more (C-03), bonded as a telluride (C-04).
- A quasi-periodic line network with 10-14 nm spacing appears on InTe-covered surfaces (B-01); this review's image power spectrum agrees. The mismatch estimate of at least about 2 percent is reasonable (D-04).
- Bulk bands are seen on all three surfaces (E-01). A surface state with (2×2) periodicity exists on the clean surface (E-02, E-04), and other two-dimensional states appear with InTe coverage (E-03, G-01).

The design with an In-free comparison and a deliberate deposition control is a strength.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Always InTe terminated" rests on one growth recipe (C-02)

All films were grown at about 360 °C with Te/Mn about 3. Independence of growth condition is not shown, and thickness series are not in the main text. The statement holds for the films grown this way. A temperature, flux and thickness series with LEED and XPS would settle it.

#### I-2: The size of the gap modulation is not measured (F-04)

At about 7 nm in Fig. 6c no valence-band signal appears up to the 0.4 V edge, where the 1.6 eV arrow ends. The figure marks the edge of the plotted window, not a located onset, and depends on the colour threshold. One line is shown, without setpoint or onset criterion, and the correlation with dark lines is uneven. A variation of the valence-band onset near the lines is visible. A spectroscopic grid with a wider bias range would settle it.

#### I-3: Spin texture and transport effects are not measured (G-02)

No spin-resolved photoemission, transport or surface calculation is reported. The statement that surface reconfiguration "alters the spin textures" and "directly impacts the transport characteristics" is a hypothesis.

## 4. Minor and cosmetic points

- The surface lattice formula should be a0/√2, and 4.10 and 4.15 Å belong to SrF2 and InP respectively (A-01).
- A (2×2) cell quarters the zone area and fills one site in four (A-05, A-06).
- 200 nm is about 1200 atomic layers, not 2000 (A-07).
- The network is irregular on InP, so "highly regular" overstates it; image similarity alone does not prove InTe (B-04, B-05).
- "About 3%" and "at least 2%" mismatch, and 4.2 Å without uncertainty (B-02, B-03).
- In alone does not separate models (1) and (2) for the deposited layer; over Te, Mn and In, model (2) is closer (root-mean-square 1.9 against 3.6 points). "About one In layer" stands; the stacking is not fixed (C-05).
- Subsurface In of 12 percent: model (3) matches In/Mn but predicts about 10 points more Te than measured; model (4) is closer overall (C-06).
- The persistence of (1×1) after overgrowth, the SIMS profile and annealing data are only in the unsupplied supporting information (C-07, C-08).
- The fitted depth of 6.8 Å, read as a one-unit-cell InTe layer, is about twice what one deposited InTe monolayer, which gives the same network, can be; the paper calls it an estimate (D-03).
- The surface-energy lowering is inferred, not quantified (C-09).
- Fit dip period (5-6 nm) differs from the quoted L = 12 nm (D-01); the Burgers vector value depends on an undefined a (D-02).
- Reference [16] does not report the InTe lattice constant (D-05); a composition mismatch does not measure bond strength (D-06).
- Dispersion drawn as guides; ±0.6 Å⁻¹ does not match the (2×2) vector (E-05). The 65 meV shift equals the chosen map offset (E-06).
- STS gap 1.25 eV against a low-temperature optical value near 1.41 eV (F-01); faint tail on (2×2) weakly shown (F-02); small InTe gap argument does not transfer to rock-salt InTe, which is metallic (F-03); strain origin untested (F-05).
- Other substrates and lateral confinement are extrapolations (G-03, G-04).
- ARPES temperature is given as 20 K (Fig. 4 caption) and 30 K (text).

## 5. Concerns raised at intake

None (standard review).

## 6. References

[7] supports lattice matching with a0/√2. [16] does not support the InTe lattice constant; it assigns states on MnTe/InP to a Te-terminated surface, which the paper does not discuss. Kriener et al. (full text) and [29] (abstract) give a ≈ 6.15 Å for NaCl-type InTe, which is metallic. [37] uses a 1.41 eV gap at 25 K, and [36] (abstract) gives 1.272 eV at room temperature. [38] was read in abstract only, which does not address the gap comparison (unverified); [21], [25], [26], [28], [35] and [39] were checked by record only.

## 7. Methods

Sound: In-free comparison and deposition control; multiple diffraction and imaging methods; two-angle XPS with explicit layer models (reproduced here to about 1 point); photon-energy dependence and a periodicity test in ARPES. Gaps: no growth series or sample counts; no XPS uncertainties or model misfit; no raw ARPES E(k) or fits; no STS procedure; supporting information and data not available.

## 8. What would settle the open questions

No finding is Critical, so the first three are the most decisive for the Major ones.

1. STS grid over several cells with wide bias range, stated setpoint and onset fit (F-04).
2. A growth-condition and thickness series (C-02).
3. Spin-resolved ARPES and transport on both terminations (G-02).
4. Cross-sectional STEM-EDS of the surface layer (thickness, stacking; D-03, C-05).
5. The supporting information, including overgrowth, SIMS and annealing (C-07, C-08).
6. Slab DFT of InTe/MnTe and (2×2) MnTe (E-02, E-03, F-03, F-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: identical growth and different reconstructions | established |
| B-01: dark-line network and depressions | established |
| C-01: In on InP films, none on SrF2 | established |
| C-02: always InTe terminated, any condition or thickness | established in part |
| C-04: surface layer is InTe, not In | established |
| E-02: surface state on the (2×2) surface | established |
| E-03: two non-dispersive states from the InTe layer | established |
| E-04: surface band follows (2×2) periodicity | established |
| F-04: gap rises from 1.2 to 1.6 eV at dislocations | established in part |
| G-01: distinct surface states per termination | established |
| C-10: In segregates from InP to the surface | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | surface lattice parameter formula | 1 | Contradicted | Minor | High |
| A-02 | identical growth and different reconstructions | 1 | Supported | none | High |
| A-03 | 1 ML InTe turns (2×2) into (1×1) | 2 | Supported | none | High |
| A-04 | (2×2) surface is Te terminated | 2 | Supported | none | Medium |
| A-05 | every second site occupied | 1 | Partially Supported | Minor | High |
| A-06 | (2×2) halves the surface Brillouin zone | 1 | Partially Supported | Minor | High |
| A-07 | 2000 atomic layers | 1 | Contradicted | Minor | High |
| B-01 | dark-line network and depressions | 2 | Supported | none | High |
| B-02 | mismatch of about 3 percent from the period | 2 | Partially Supported | Minor | Medium |
| B-03 | surface lattice constant 4.2 Å | 2 | Partially Supported | Minor | Medium |
| B-04 | control proves InTe termination on InP | 2 | Partially Supported | Minor | Medium |
| B-05 | highly regular hexagonal network | 2 | Partially Supported | Minor | Medium |
| C-01 | In on InP films, none on SrF2 | 2 | Supported | none | High |
| C-02 | always InTe terminated, any condition or thickness | 2 | Partially Supported | Major | High |
| C-03 | In coverage slightly above one ML | 2 | Supported | none | Medium |
| C-04 | surface layer is InTe, not In | 2 | Supported | none | Medium |
| C-05 | model (1) matches the deposited monolayer | 2 | Partially Supported | Minor | High |
| C-06 | subsurface In of 12 percent on InP films | 2 | Partially Supported | Minor | High |
| C-07 | bulk In below 1 percent | 2 | Cannot Evaluate | Minor | High |
| C-08 | persistence after overgrowth and annealing | 2 | Cannot Evaluate | Minor | High |
| C-09 | surfactant lowers surface energy | 2 | Partially Supported | Minor | Medium |
| C-10 | In segregates from InP to the surface | 2 | Supported | none | High |
| D-01 | elastic model reproduces the profiles | 2 | Partially Supported | Minor | Medium |
| D-02 | 90° partial dislocations | 2 | Partially Supported | Minor | Medium |
| D-03 | InTe layer is one unit cell thick | 2 | Contradicted | Minor | Medium |
| D-04 | mismatch at least 2 percent | 2 | Supported | none | Medium |
| D-05 | rock-salt InTe lattice constant from refs [16,29] | 1 | Partially Supported | Minor | High |
| D-06 | model (5) excludes van der Waals binding | 2 | Unsupported | Minor | High |
| E-01 | bulk bands seen on all three surfaces | 1 | Supported | none | High |
| E-02 | surface state on the (2×2) surface | 2 | Supported | none | Medium |
| E-03 | two non-dispersive states from the InTe layer | 2 | Supported | none | Medium |
| E-04 | surface band follows (2×2) periodicity | 2 | Supported | none | Medium |
| E-05 | surface band dispersion and maxima | 2 | Partially Supported | Minor | Medium |
| E-06 | Fermi level differs by 65 meV | 2 | Partially Supported | Minor | Medium |
| F-01 | STS gap of 1.25 eV agrees with optics | 2 | Partially Supported | Minor | Medium |
| F-02 | faint in-gap tail on (2×2) | 2 | Partially Supported | Minor | Low |
| F-03 | InTe in-gap peak explained by a smaller InTe gap | 2 | Unsupported | Minor | Medium |
| F-04 | gap rises from 1.2 to 1.6 eV at dislocations | 2 | Partially Supported | Major | High |
| F-05 | strain causes the modulation | 2 | Unsupported | Minor | High |
| G-01 | distinct surface states per termination | 2 | Supported | none | Medium |
| G-02 | states alter spin texture and transport | 3 | Unsupported | Major | High |
| G-03 | similar effects on other substrates | 2 | Unsupported | Minor | High |
| G-04 | dislocation net can confine states | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kriegner et al., Magnetic anisotropy in antiferromagnetic hexagonal MnTe, Phys. Rev. B 96, 214418 (2017) | full_text | confirmed |
| C-002 | Zhou et al., Surface-Dominated Anomalous Hall Effect in Altermagnetic MnTe Films (2026) | full_text | confirmed |
| C-003 | Kriener et al., Enhancement of superconductivity and its relation to lattice expansion in InTe (2022) | full_text | confirmed |
| C-004 | Banus et al., High-Pressure Transitions in A(III)B(VI) Compounds, Science 142, 662 (1963) | abstract | confirmed |
| C-005 | Krempaský et al., Altermagnetic lifting of Kramers spin degeneracy, Nature 626, 517 (2024) | full_text | confirmed |
| C-006 | Hajlaoui et al., Temperature dependence of relativistic valence band splitting induced by an altermagnetic phase transition, Adv. Mater. 36, 2314076 (2024) | full_text | confirmed |
| C-007 | Bossini et al., Exchange-mediated magnetic blue-shift of the band-gap energy in the antiferromagnetic semiconductor MnTe, New J. Phys. 22, 083029 (2020) | full_text | confirmed |
| C-008 | Ferrer-Roca et al., Temperature and pressure dependence of the optical absorption in hexagonal MnTe, Phys. Rev. B 61, 13679 (2000) | abstract | confirmed |
| C-009 | Misra et al., Synthesis and physical properties of single-crystalline InTe: towards high thermoelectric performance, J. Mater. Chem. C 9, 5250 (2021) | abstract | unverified |
| C-010 | Zeng et al., Non-altermagnetic spin texture in MnTe (2025) | full_text | confirmed |
| C-011 | Zhao et al., Emergent Anomalous Hall Effect from Surface States in the Altermagnet MnTe Thin Films (2026) | full_text | confirmed |
| C-012 | Damascelli, Hussain, Shen, Angle-resolved photoemission spectroscopy of the cuprate superconductors (2002) | full_text | confirmed |
| C-013 | Feenstra, Stroscio, Fein, Tunneling spectroscopy of the Si(111)2x1 surface, Surf. Sci. 181, 295 (1987) | metadata | unverified |
| C-014 | Seah, Dench, Quantitative electron spectroscopy of surfaces, Surf. Interface Anal. 1, 2 (1979) | metadata | unverified |
| C-015 | Devaraj, Bose, Narayan, Interplay of altermagnetism and pressure in hexagonal and orthorhombic MnTe, Phys. Rev. Materials 8, 104407 (2024) | metadata | unverified |
| C-016 | Springholz, Strain contrast in scanning tunneling microscopy imaging of subsurface dislocations in lattice-mismatched heteroepitaxy, Appl. Surf. Sci. 112, 12 (1997) | metadata | unverified |
| C-017 | Springholz, Wiesauer, Nanoscale dislocation patterning in PbTe/PbSe(001) lattice-mismatched heteroepitaxy, Phys. Rev. Lett. 88, 015507 (2001) | metadata | unverified |
| C-018 | Xu, Li, Chen, Si/Ge (111) semicoherent interfaces: responses to an in-plane shear and interactions with lattice dislocations, Phys. Status Solidi B 257, 2000274 (2020) | metadata | unverified |
| C-019 | Li et al., Metallization and photoconductivity properties of InTe under high pressure, Applied Materials Today 48, 103001 (2026) | metadata | unverified |
| C-020 | Allen, Lucovsky, Mikkelsen, Optical properties and electronic structure of crossroads material MnTe, Solid State Commun. 24, 367 (1977) | metadata | unverified |

## Appendix C: Limits of this review

- Supporting information (Fig. S3, XPS processing, SIMS, deposition, overgrowth, annealing, structural models) was not available.
- No raw data; values from figures were read by eye or from rasterised images.
- [21], [25], [26], [28], [35], [39] and most background references were not opened; [29] and [36] were read in abstract only; [38] in abstract only, without support for the gap comparison.
- The XPS layer model and image power spectrum used here are this review's own simplified checks.
