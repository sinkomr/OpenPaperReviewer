# Review of "Microstructure-Engineered High-Energy Cathode Materials from Earth-Abundant Metals"

| | |
|---|---|
| Paper | arXiv:2612.05451v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification: | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

**Two limits come first.** The posted PDF's reference list starts at entry 39, so references 1–38, cited throughout the text, cannot be identified. The Supplementary Information (6 notes, 20 figures, 6 tables, 1 video) is referred to but not supplied.

## 1. Summary

The paper reports a Co/Ni-free Li-rich layered oxide, Li1.2Cr0.2Mn0.6O2, that after an 80-pulse electrochemical treatment at 50 °C gives 256 mAh/g and 843 Wh/kg (active-material basis, Li half cell), about 756 Wh/kg after 100 cycles with a flat average voltage, and contains spinel-like nanoregions in a disordered layered matrix. The electrochemical data shown and the presence of spinel-like regions hold. The stronger structural and mechanistic statements are less secure: the ordered-core, disordered-shell picture rests on one line per depth slice in the one small field shown; the main text shows no structure after cycling or for other compositions; oxygen loss is not measured; and the average voltage falls by about 0.3 V during activation, which "eliminates voltage fade" does not mention. No finding removes a headline claim entirely; seven are Major and call for narrowing or more evidence.

**In plain language.** The authors made a battery cathode from manganese and chromium that stores a lot of energy and keeps its voltage over 100 charge cycles after a special "break-in" treatment. The break-in itself lowers the voltage somewhat. The detailed picture of what the material looks like inside, and why, needs more evidence than is shown.

## 2. What the paper establishes

- A layered Li1.2Cr0.2Mn0.6O2 with Cr3+, mixed-valence Mn and nearly the target cation ratio (A-01, A-02, A-04, A-07).
- Pristine C20 changes on ordinary cycling, and the same-route Ni analogue fades (B-01, B-02).
- After activation the cell shown gives 256 mAh/g and 843 Wh/kg, holds average voltage near 3.3 V for 100 cycles and keeps 89% of its capacity (B-04, B-06).
- The activated material has a changed diffraction pattern with broad spinel-type components and STEM contrast showing spinel-like pockets in a disordered layered matrix (C-01, C-02, C-06).
- Most Cr swings between 3+ and 6+ and Mn between about 3.4+ and 3.9+ in the first cycle after activation (D-03, D-05, D-06). The 256 mAh/g equals the nominal metal redox capacity (D-07).
- Capacity and retention vary with the Cr/Mn ratio (retention not strictly monotonically), and C35 shows less complete Cr reduction than C20 (E-01, E-03).

Sound practice in what is shown: a reference material made by the same route, standards measured alongside the X-ray spectra, two element-specific spectroscopies, and a detailed account of the ptychography reconstruction.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The voltage change happens during activation (B-07, F-01)

Pristine C20 delivers 682 Wh/kg at 190 mAh/g (p. 8), an average of 3.59 V (reviewer calculation); after activation the average is 3.29 V (p. 4; Fig. 2d). The paper gives these numbers but does not state the fall as a loss. The flat voltage that follows is well shown (Fig. 2f), but the statements that the design "eliminates" or "prevents voltage fade" should say that about 0.3 V is given up during a formation step, and that the 843 Wh/kg is the first discharge after it. The comparison that isolates the mobile ions is a Ni composition whose pulsed data are supplementary. Resolve by plotting average voltage for every cycle from the first, including activation, with replicate cells.

#### I-2: Saturation and reversibility are not shown beyond voltage (B-10, D-04)

No structural measurement after the 100 cycles is shown or referred to, and capacity falls 11%. (The capacity growth of the Cr-rich C30 and C35 in Fig. 5e is attributed by the paper to incomplete transformation, so it does not bear directly on C20.) The Cr3+/6+ swing is measured in one cycle on samples held 6 h at voltage (Methods p. 25), which can hide kinetic hysteresis. Charge capacity exceeds discharge capacity throughout Fig. 2f (297 vs 256 mAh/g at cycle 1; about 237 vs 228 at cycle 100, read from the plot), and no coulombic efficiency is stated. Resolve with structure and Cr spectroscopy after 100 or more cycles and a coulombic-efficiency trace.

#### I-3: The core–shell description is thinly supported (C-04)

The main-text evidence is one line of about 57 Å in each of three slices of the one field shown, about 7.5 × 7.5 nm (Fig. 3h). Empty 16c positions are boxed in part of the slice-4 trace only; that trace is also visibly noisier than the other two. The three slices span 105 Å, several times the 3.1 nm coherence length from diffraction, and the depth resolution (of order 2 nm by the reviewer's λ/α² estimate) is comparable to the slice and domain sizes. Spinel-like regions in the layered matrix remain supported (C-02). Resolve with 16c/16d occupancy maps with uncertainties over several domains and fields, checked on simulated data.

#### I-4: Absence of oxygen loss is not shown (D-10)

The first charge reaches about 345 mAh/g (Fig. 2c), about 90 mAh/g more than Cr3+→Cr6+ and Mn→4+ can supply (256 mAh/g). The excess has to come from something else: oxygen oxidation or release, electrolyte oxidation or another side reaction. An unchanged RIXS oxidized-oxygen feature between the first and last pulse measures retained oxidized oxygen, not released gas. Resolve with online gas analysis from the first charge.

#### I-5: The composition trend lacks structural data (E-02)

The main text examines the activated structure of C20 only. That more Mn3+ drives more extensive transformation rests on voltage and dQ/dV curves and, for C35 against C20, soft X-ray spectra (Figs. 5c-g). These are indirect measures of how much spinel forms. Resolve with refinement and microscopy of activated C15 and C35.

## 4. Minor and cosmetic points

- No comparison shows the activation protocol to be "optimal" (p. 4); the paper says it did "not yet attempt any optimization of the pulsing protocol to minimize its total time" (p. 7) (B-09).
- That Cr3+, Mn3+ and Mn4+ are all needed is a hypothesis from analogy, with no control lacking one ion; one supporting source (ref. 41) was not read [C-002, unverified] and ref. 37 is missing (E-06).
- The capacity "remainder" need not come from O redox: with Mn reduced to 3.36+, the measured metal swing gives about 251–261 mAh/g (D-08).
- Cr pre-edge intensity cannot exclude a Cr4+ intermediate (D-01).
- The average Mn valence "confirmed" by ICP-MS is a charge-balance value assuming O2 (A-03).
- "Monodisperse single crystals" is not shown by SEM over a 0.6–1.8 µm range (A-06).
- The no-beam-damage assumption is not backed by the sections of refs. 66 and 67 that were searched; the authors report seeing no change in their own acquisitions, without showing a test (C-07).
- Li at 8a sites needs simulation (C-03); the Rietveld results need uncertainties and phase fractions (C-05).
- Oxygen-redox reversibility and the comparison with Ni-based materials are stated more firmly than shown (D-09, D-11).
- The distinction from conventional degradation is not tested side by side (C-09).
- Peak assignments, fade mechanism, Mn migration path, removal of hysteresis and generality are conjectures or inferences (E-04, E-05, E-08, E-09, F-02).
- Cannot be evaluated without the supplement: A-05, A-08, A-10, B-03, B-05, B-08, B-11, C-08, D-02, E-07; A-09 is an untested novelty statement.
- No uncertainties, replicate numbers or data-availability statement are given.

## 6. References

Refs. 1–38 are missing from the posted list. Of those read: ref. 57 supports the immiscibility statement in part (computed, rock-salt phases) [C-003]; ref. 80 supports the U values [C-007]; ref. 59 supports the report of capacity growth [C-008]; refs. 66 and 67 do not state what the beam-damage sentence draws from them, in the text searched [C-005, C-004]; ref. 68 (preprint) used a lower dose [C-006]; ref. 39 could not be judged from its abstract, which reports large polarization, and extensive cation mixing that it says stabilizes the structure, with a distorted spinel at deep discharge [C-001]; ref. 41 could not be accessed [C-002, unverified].

## 7. Methods

- **Electrochemistry:** conditions well described; no replicates, spread or coulombic efficiency.
- **Activation:** pristine and activated values are both given; the voltage drop between them is not discussed.
- **Ptychography:** detailed and openly described; one field, no simulation, no raw data.
- **Diffraction:** synchrotron data and a reasonable two-phase model; no uncertainties or spinel fraction in the main text.
- **Spectroscopy:** standards and two probes; relaxed ex-situ states, fits supplementary.
- **Controls:** structure shown only for C20; no gas analysis.
- **Availability:** no data or code statement; supplement and 38 references absent.

## 8. What would settle the open questions

No Critical finding needs resolving. In order of value:

1. Post the supplement and the full reference list.
2. Average voltage and coulombic efficiency for every cycle from the first, with replicate cells.
3. Structure and Cr spectroscopy after 100 or more cycles.
4. Online gas analysis through first charge and activation.
5. Occupancy maps over several fields with simulated validation and a dose series.
6. Structure of activated C15, C35 and a matched control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: no voltage fade after activation, 89% retention | established |
| B-07: eliminates voltage fade; 843 Wh/kg, >750 Wh/kg after 100 cycles | established in part |
| B-10: transformation saturates | established in part |
| C-02: spinel pockets in a disordered layered matrix | established |
| C-04: ordered core, disordered shell | established in part |
| D-04: reversible three-electron Cr redox | established in part |
| F-01: mobile ions enable transformation and prevent fade | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-phase layered C20 | 1 | Supported | — | High |
| A-02 | Cr3+ and mixed Mn3+/4+ | 1 | Supported | — | Medium |
| A-03 | Average Mn valence from ICP-MS and XANES | 1 | Partially Supported | Minor | High |
| A-04 | Homogeneous Mn and Cr | 1 | Supported | — | Medium |
| A-05 | Nanoscale Mn oxidation-state clustering | 2 | Cannot Evaluate | Minor | Medium |
| A-06 | Monodisperse single crystals | 1 | Partially Supported | Minor | Medium |
| A-07 | Single-phase series for x ≥ 0.15 | 1 | Supported | — | Medium |
| A-08 | C5 and C10 segregate | 1 | Cannot Evaluate | Minor | High |
| A-09 | Mn3+/4+ mixing newly achieved | 2 | Cannot Evaluate | Minor | Low |
| A-10 | Cr3+ stabilizes the mixed-valence phase (DFT) | 2 | Cannot Evaluate | Minor | High |
| B-01 | Pristine C20 evolves on cycling | 1 | Supported | — | High |
| B-02 | N20 reference fades | 1 | Supported | — | High |
| B-03 | Pulsing accelerates N20 fade | 2 | Cannot Evaluate | Minor | High |
| B-04 | Capacity and energy after activation | 2 | Supported | — | Medium |
| B-05 | Lower overpotential after activation | 2 | Cannot Evaluate | Minor | High |
| B-06 | No voltage fade after activation | 2 | Supported | — | Medium |
| B-07 | Headline performance and no voltage fade | 2 | Partially Supported | Major | High |
| B-08 | Rate capability | 2 | Cannot Evaluate | Minor | High |
| B-09 | Protocol is optimal | 1 | Unsupported | Minor | High |
| B-10 | Transformation saturates | 2 | Partially Supported | Major | High |
| B-11 | Unprecedented Co/Ni-free performance | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | XRD changes after activation | 1 | Supported | — | Medium |
| C-02 | Spinel pockets in a disordered layered matrix | 2 | Supported | — | Medium |
| C-03 | Li at 8a sites | 2 | Unsupported | Minor | Medium |
| C-04 | Ordered core and disordered shell | 2 | Partially Supported | Major | Medium |
| C-05 | Two-phase Rietveld model | 2 | Partially Supported | Minor | Medium |
| C-06 | Spinel coherence length | 2 | Supported | — | Medium |
| C-07 | No beam damage at this dose | 2 | Unsupported | Minor | Medium |
| C-08 | Preferential 16d occupancy | 2 | Cannot Evaluate | Minor | High |
| C-09 | SLX differs from conventional degradation | 2 | Unsupported | Minor | Medium |
| D-01 | Cr3+/6+ without a Cr4+ intermediate | 2 | Partially Supported | Minor | Medium |
| D-02 | Cr6+ moves to tetrahedral sites | 1 | Cannot Evaluate | Minor | High |
| D-03 | Cr end states | 1 | Supported | — | Medium |
| D-04 | Reversible three-electron Cr redox | 2 | Partially Supported | Major | Medium |
| D-05 | Mn stays between 3+ and 4+ | 1 | Supported | — | Medium |
| D-06 | Both metals active over the window | 2 | Supported | — | Medium |
| D-07 | Capacity equals TM redox capacity | 1 | Supported | — | High |
| D-08 | Remainder attributed to O redox | 2 | Unsupported | Minor | High |
| D-09 | Reversible oxygen redox | 2 | Partially Supported | Minor | Medium |
| D-10 | No oxygen loss during activation | 2 | Unsupported | Major | High |
| D-11 | Weaker, more stable O redox than Ni LMRs | 2 | Unsupported | Minor | Medium |
| E-01 | Capacity and retention across the series | 1 | Supported | — | Medium |
| E-02 | Mn3+ content drives the extent of SLX | 2 | Partially Supported | Major | High |
| E-03 | C35 redox is less complete | 2 | Supported | — | Medium |
| E-04 | dQ/dV peak assignment | 2 | Unsupported | Minor | Medium |
| E-05 | Cause of fade in Mn3+-rich compositions | 2 | Unsupported | Minor | Medium |
| E-06 | All three ions are the key | 2 | Unsupported | Minor | Medium |
| E-07 | 4.5 V cut-off leaves transformation partial | 2 | Cannot Evaluate | Minor | High |
| E-08 | Activation removes Cr hysteresis | 2 | Partially Supported | Minor | Medium |
| E-09 | Cr6+ migration and Mn3+ disproportionation mechanism | 2 | Unsupported | Minor | Medium |
| F-01 | Mobile ions enable transformation and stop fade | 2 | Partially Supported | Major | Medium |
| F-02 | Generality to Mn-rich cathodes | 2 | Unsupported | Minor | Medium |
| F-03 | Only Mn and Cr as transition metals | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lyu et al., Probing reversible multielectron transfer and structure evolution of Li1.2Cr0.4Mn0.4O2 cathode material for Li-ion batteries in a voltage range of 1.0-4.8 V, Chem. Mater. 27, 5238 (2015) | abstract | confirmed |
| C-002 | Xiao, Zhan and Zhou, Synthesis of layered-structure LiMn1-xCrxO2 for lithium-ion batteries by the rheological phase method, Mater. Lett. 58, 1620 (2004) | metadata | unverified |
| C-003 | Kam, Wang and Ceder, Thermodynamic accessibility of Li-Mn-Ti-O cation disordered rock-salt phases, J. Mater. Chem. A 14, 34773 (2026) | full_text | confirmed |
| C-004 | Hau et al., Earth-abundant Li-ion cathode materials with nanoengineered microstructures, Nat. Nanotechnol. 19, 1831 (2024) | full_text | corrected |
| C-005 | Holstun et al., Accelerating the electrochemical formation of the delta phase in manganese-rich rocksalt cathodes, Adv. Mater. 37, e2412871 (2025) | full_text | confirmed |
| C-006 | Scherz et al., Crystallographic challenges in microscopy of multi-domain spinel materials, J. Mater. Chem. A 14, 36711 (2026) | full_text | confirmed |
| C-007 | Swathilakshmi, Devi and Sai Gautam, Performance of the r2SCAN functional in transition metal oxides, J. Chem. Theory Comput. 19, 4202 (2023) | full_text | confirmed |
| C-008 | Rowe and Dahn, Positive electrode materials in the Li-Mn-Ni-O system exhibiting anomalous capacity growth during extended cycling, J. Electrochem. Soc. 161, A308 (2014) | abstract | confirmed |
| C-009 | Miyaoka et al., A practical and sustainable Ni/Co-free high-energy electrode material: nanostructured LiMnO2, ACS Cent. Sci. 10, 1718 (2024) | full_text | confirmed |
| C-010 | Balasubramanian et al., In situ X-ray absorption study of a layered manganese-chromium oxide-based cathode material, J. Electrochem. Soc. 149, A176 (2002) | abstract | corrected |
| C-011 | Allars et al., Depth of field of multi-slice electron ptychography: investigating energy and convergence angle, J. Microsc. 300, 191 (2025) | abstract | corrected |
| C-012 | McCusker et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary notes, figures, tables and video were not supplied and are not among arXiv ancillary files; no published version was found.
- References 1–38 are absent from the PDF, so their use could not be checked, and uncited prior work was not assessed.
- Ref. 41 was not read (OpenAlex, arXiv and Semantic Scholar searched). Refs. 52 and 53 and refs. 45–51 were not opened. Refs. 63 and 70 (Zenodo software) were not checked because the registry host could not be reached.
- Refs. 57, 68 and 80 were read as preprints. Refs. 39 and 59 were read as abstracts only.
- Values read from plots carry reading error of a few mAh/g and a few hundredths in pre-edge ratio.
- No raw data were available. The novelty search was short and does not support any claim of priority either way.
