# Review of "Tuning the secondary electron yield and electronic conductivity of MgZnO multilayers synthesized by Atomic layer deposition"

| | |
|---|---|
| Paper | arXiv:2609.36919, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows ZnO/MgO films by atomic layer deposition with varied cycle ratios and periods, and measures composition, structure, conductivity and electron emission yield. The measurements show a large, useful spread: conductivity falls by about five decades as Zn drops to 50 %, long-period laminates conduct far better than 1:1 films of the same composition, and 16-cycle laminates combine a maximum yield near 5 with 100-180 Ω⁻¹m⁻¹. The combined-property claims hold in a narrower form: they are shown against this study's two pure films only. The main reason for caution about the outlook is that neither suggested application is shown: the "low-yield" films have higher maximum yields (3.4-3.9) than bare niobium (2.3), and the conducting laminates are far too conductive for microchannel plates. The theoretical composition curve and the strain/band-gap explanation also need correction.

**In plain language.** The authors can tune how well these coatings conduct and how many electrons they throw off when hit. The basic trends look real. The suggested uses, and some of the explanations, are not supported as written.

## 2. What the paper establishes

- Films across the full composition range were grown, with wurtzite structure from 50 % Zn upward and rock salt at 28 % and below (A-01, B-01, B-10, B-11, B-18).
- XPS composition of long-period films follows the top layer, as expected for a shallow probe (A-08).
- Mass gained per cycle is constant for MgO-rich films, about 44 ng/cm² (B-09).
- Conductivity falls roughly exponentially with decreasing Zn in wurtzite films (C-02, C-03), and at fixed 50 % Zn long periods conduct hundreds to thousands of times better (C-07).
- Maximum yield rises modestly from 100 to 50 % Zn and jumps for MgO-rich films (D-04, D-07); short periods show no period dependence (D-09); 16-cycle films reach 5.0 with 100-180 Ω⁻¹m⁻¹ (F-02).
- Methods done well: yields are reported both as received and etched with error bars, the unexplained top-layer independence is stated (D-11), and the MgO-rich values are flagged as possibly affected by charging.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Neither suggested application is shown by the data (F-08, F-09)

SRF cavities need a yield at or below the surface being coated. The paper's reference [11] gives bare niobium 2.3 and reports 1.25 with conditioned TiN; a 4.6-yield alumina coating caused a multipacting barrier [C-002]. The low-conductivity films here give maxima of 3.4-3.9 etched and about 2.8-3.1 as received (Fig. 10). Multipacting depends on the yield at 30-200 eV (p. 2), and neither that nor conditioned data are reported, so the outlook is unshown rather than disproved. For microchannel plates, ALD-coated plates have about 1-100 MΩ resistance [C-010, C-011]. Under the stated geometry assumptions (203 mm plate, 20 µm pores, L/d 60, 65 % open area, 40 nm film), R ≈ 5.6/σ Ω, so σ = 100 Ω⁻¹m⁻¹ gives about 0.06 Ω and 10 MΩ needs about 6e-7 Ω⁻¹m⁻¹. The gap exceeds six orders for any reasonable change of geometry. What would resolve it: conditioned yields below 2.3 (or a cap layer) for cavities; poorly conducting high-yield emission layers for plates.

#### I-2: The combined-property claims are narrower than written (F-01, F-03, F-04)

"Unattainable in single-phase materials" is shown only against the pure ZnO and MgO films of this study; no other single-phase materials are compared, and the 1:1 film used for the low/low regime is itself a single wurtzite phase by diffraction. "Low TEEY" (3.4-3.9) is above pure ZnO (2.9) and low only relative to MgO. Independent control is shown in one direction: similar yields with conductivities 250-450 times apart. Elsewhere the two co-vary, and no composition-by-period grid maps the accessible region (Figs. 10, 12). Restating the claims in these terms would resolve it.

## 4. Minor and cosmetic points

- **Theoretical composition curve (A-03, A-04).** Eq. 2 divides thicknesses, giving a volume fraction. With the paper's densities the Zn:Mg areal cation ratio per cycle is 1.09, not 1.32. The plotted curve (61.5 % at 50 % cycles) also does not match Eq. 2 (57 %, range 55-59 %). The molar prediction at 1:1 is 52 % against 49-50 % measured, so the plotted 25 % discrepancy is about 4 %. A real Zn deficit remains in MgO-rich films (about 100 % relative at 1:16, not 185 %; reading-limited), which is where the paper's conclusion places it (p. 5). Recompute in moles.
- **Strain and band gap (D-14, E-01, E-02, E-03).** No band gap is measured. The gap is linear in small strain, so it cannot rise for both tension and compression [C-005]. The escape-depth sentence is inverted: electrons too slow to excite across the gap are the ones limited to phonon losses [C-008]. In series 1, c strain changes with Mg content; in series 2 the most compressed films give lower yields (3.8-4.1) than the relaxed ones (5.0-6.9). Measured gaps and strain varied at fixed composition would be needed. The Conclusion does not rest on this mechanism.
- **32*/32 conductivity (C-09).** The paper attributes the missing value to the thick MgO cap blocking current. That is plausible but untested; contacts through the cap, or a 32/32* film, would decide, and the stated optimum period (E-05) depends in part on it.
- Series 2 trend is stated backwards in one sentence (C-06); 16/16* and 8*/8 conductivities differ between text and figures (C-05); "twice the literature value" has no citation (C-04).
- MgO is called body-centred cubic; it is face-centred rock salt (B-02). The stated MgO reference constant 4.2506 Å does not match the plotted strains (B-06).
- MgO strain at 16 cycles (B-15) and MgO sublayer density trend (B-17) are contrary to the figures.
- Fig. 5 caption swaps colours; Figs. 7 and 11 captions describe panels that are not there; part of the Fig. 8 caption is hidden; text cites a Fig. 6c.
- SRF cavities are accelerated in TM010, not TE01 (F-11). Citation numbers are offset against the list and [17] is absent (D-01).
- The sample count is inconsistent: Table 1 lacks 2*/2 and lists 12*/12, for which no data appear (F-06).
- Electron-conditioned yields are announced and not shown (F-07); carbon and erosion data are not shown (A-05, A-06).
- Series 1 linearity, the 50 ± 2 % band, growth-rate ranges and the "six orders" figure need small corrections (A-02, A-07, B-08, F-05).
- Texture, amorphisation and hexagonal-cubic matching statements go beyond grazing-incidence data (B-03, B-04, B-07, B-13); XRR curves are not shown (B-12).
- Smaller interpretive points: C-01, C-08, D-02, D-05, D-06, D-08, D-10, D-12, E-04, E-05.

## 6. References

[11] supports its use and also sets the yield benchmark the outlook is not shown to meet. [10] is about two-level-system loss, not multipacting. [13], [35] and [36] could not be read. The numbering in the text is offset by one for many entries, so readers will land on the wrong papers.

## 7. Methods

Phase identification and the two-surface-state yield measurements are sound. Gaps: no film replicates (the two 1:1 films differ by 0.44 in yield, three times the bar), no four-point geometry or detection-limit derivation, no pulse parameters, no reflectivity curves, no grazing-incidence geometry, inconsistent values between Figs. 8, 10 and 12, and no data statement.

## 8. What would settle the open questions

1. Conditioned yield curves, including 30-200 eV, against bare Nb (smallest set for I-1, with 2).
2. Sheet resistance matched to the intended device.
3. Molar recalculation of Eq. 2 with the actual inputs.
4. A composition-by-period grid with both quantities and repeats.
5. Optical band gaps and a fixed-composition strain test.
6. Contacts through the MgO cap on 32*/32, or a 32/32* film.
7. Deposited data, reflectivity fits, TEEY pulse conditions, corrected bibliography.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: ALD growth of differing ZnMgO films | established |
| C-02: exponential fall of conductivity | established |
| C-07: layering raises conductivity | established |
| F-01: combinations unattainable in single-phase materials | established in part |
| F-02: high yield with relatively high conductivity | established |
| F-03: low yield with low conductivity | established in part |
| F-04: independent modulation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ALD growth of ZnMgO films | 1 | Supported | none | High |
| A-02 | Zn ratio follows the cycle ratio | 2 | Partially Supported | Minor | High |
| A-03 | Deviation of XPS ratio from Eq. 2 attributed to reduced ZnO growth | 2 | Partially Supported | Minor | High |
| A-04 | Size of the plotted theory-experiment gap | 2 | Partially Supported | Minor | High |
| A-05 | Carbon removal by etching | 1 | Cannot Evaluate | Minor | High |
| A-06 | Etch leaves the coating intact | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Series 2 composition near 50 % for thin periods | 1 | Partially Supported | Cosmetic | High |
| A-08 | Thick-period deviation from XPS depth weighting | 1 | Supported | none | High |
| B-01 | Which structure appears at which composition | 1 | Supported | none | High |
| B-02 | MgO structure type | 1 | Contradicted | Cosmetic | High |
| B-03 | ZnO preferred orientation shifts | 1 | Partially Supported | Minor | Medium |
| B-04 | MgO orientation shifts toward (111) | 1 | Partially Supported | Minor | Medium |
| B-05 | ZnO lattice parameters vary with composition | 1 | Supported | none | Medium |
| B-06 | MgO reference constant and strain | 1 | Contradicted | Minor | High |
| B-07 | Hexagonal-cubic adaptation picture | 2 | Unsupported | Minor | Medium |
| B-08 | Growth per cycle in two regimes | 1 | Partially Supported | Minor | High |
| B-09 | Constant mass per cycle | 2 | Supported | none | Medium |
| B-10 | Density versus composition | 1 | Supported | none | Medium |
| B-11 | Growth order does not matter structurally | 1 | Supported | none | Medium |
| B-12 | Well-defined layers from eight cycles (XRR) | 2 | Cannot Evaluate | Minor | High |
| B-13 | ZnO becomes amorphous at long periods | 2 | Unsupported | Minor | Medium |
| B-14 | c-axis strain relaxes at long periods | 1 | Supported | none | Medium |
| B-15 | MgO strain at 16 cycles | 1 | Contradicted | Minor | High |
| B-16 | ZnO sublayer density approaches bulk | 1 | Supported | none | Medium |
| B-17 | MgO sublayer density approaches bulk | 1 | Contradicted | Minor | High |
| B-18 | Short periods are alike | 1 | Supported | none | Medium |
| C-01 | Films not shown are below the detection limit | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | Exponential fall of conductivity | 1 | Supported | none | High |
| C-03 | Value for pure ZnO | 1 | Supported | none | Medium |
| C-04 | Twice the literature value | 1 | Unsupported | Minor | High |
| C-05 | Laminate conductivities | 1 | Contradicted | Minor | High |
| C-06 | Stated direction of the series 2 trend | 1 | Contradicted | Minor | High |
| C-07 | Layering raises conductivity | 2 | Supported | none | High |
| C-08 | Transport governed by sublayer thickness and density | 2 | Partially Supported | Minor | Medium |
| C-09 | 32/32 unmeasurable because of the top MgO | 2 | Unsupported | Minor | Medium |
| D-01 | Sample-current TEEY method | 1 | Contradicted | Minor | High |
| D-02 | X-ray pre-irradiation is harmless | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | Contamination flattens as-received differences | 1 | Supported | none | Medium |
| D-04 | Yield rises modestly from 100 to 50 % Zn | 1 | Supported | none | Medium |
| D-05 | MgO-rich plateau is a charging artefact and a lower bound | 2 | Unsupported | Minor | Medium |
| D-06 | MgO yield agrees with literature | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | Sharp rise between 50 and 27 % Zn | 2 | Supported | none | Medium |
| D-08 | Structural transition drives the jump | 2 | Unsupported | Minor | Medium |
| D-09 | Short-period yields are independent of architecture | 1 | Supported | none | Medium |
| D-10 | Yield rises with period from 16 cycles | 2 | Partially Supported | Minor | High |
| D-11 | 16-cycle yields do not depend on the top layer | 2 | Supported | none | Medium |
| D-12 | No structural correlate of yield | 1 | Cannot Evaluate | Minor | Medium |
| D-13 | Yield increases with c-axis compression | 2 | Supported | none | Medium |
| D-14 | Strain plays a role in the yield | 2 | Unsupported | Minor | High |
| E-01 | Band gap rises for either sign of strain | 2 | Contradicted | Minor | Medium |
| E-02 | Which electrons escape furthest | 1 | Contradicted | Minor | High |
| E-03 | Wider gap from strain explains higher yield | 2 | Unsupported | Minor | High |
| E-04 | Anisotropy explains the joint rise | 2 | Unsupported | Minor | Medium |
| E-05 | Optimum layer thickness | 2 | Partially Supported | Minor | Medium |
| F-01 | Combinations unattainable in single-phase materials | 2 | Partially Supported | Major | High |
| F-02 | High yield with relatively high conductivity | 2 | Supported | none | Medium |
| F-03 | Low yield with low conductivity | 2 | Partially Supported | Major | High |
| F-04 | Independent modulation | 2 | Partially Supported | Major | Medium |
| F-05 | Conductivity far more sensitive than yield | 1 | Partially Supported | Cosmetic | High |
| F-06 | Library of 18 samples | 1 | Contradicted | Cosmetic | High |
| F-07 | Yield studied under conditioning states | 1 | Partially Supported | Minor | High |
| F-08 | Promising for SRF cavities | 2 | Unsupported | Major | Medium |
| F-09 | May benefit microchannel plates | 2 | Unsupported | Major | Medium |
| F-10 | Earlier TiN work removed multipacting | 1 | Supported | none | Medium |
| F-11 | SRF accelerating mode | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Padamsee, History of gradient advances in SRF, arXiv (2020) | full_text | confirmed |
| C-002 | Y. Kalboussi et al., Multipacting mitigation by atomic layer deposition: the case study of Titanium Nitride, arXiv (2024) | full_text | confirmed |
| C-003 | Y. Kalboussi et al., Reducing two-level system dissipations in 3D superconducting Niobium resonators by atomic layer deposition and high temperature heat treatment, arXiv (2024) | full_text | confirmed |
| C-004 | J. Guo et al., Theoretical and experimental investigation of secondary electron emission characteristics of MgO coating produced by atomic layer deposition, Ceramics International 46, 8352 (2020) | metadata | unverified |
| C-005 | M. R. Wagner et al., Effects of strain on the valence band structure and exciton-polariton energies in ZnO, arXiv (2013) | full_text | confirmed |
| C-006 | Y. Sharma et al., Single Crystal High Entropy Perovskite Oxide Epitaxial Films, arXiv (2018) | full_text | confirmed |
| C-007 | Q. Yan, P. Rinke et al., Strain effects and band parameters in MgO, ZnO, and CdO, Appl. Phys. Lett. 101, 152105 (2012) | metadata | unverified |
| C-008 | H.-Y. Chang et al., Monte Carlo modeling of low-energy electron-induced secondary electron emission yields in micro-architected boron nitride surfaces, arXiv (2019) | full_text | confirmed |
| C-009 | A. Shih, J. Yater, C. Hor, R. Abrams, Secondary electron emission studies, Applied Surface Science 111, 251 (1997) | none | unverified |
| C-010 | S. Shin et al., Advances in the Large Area Picosecond Photo-Detector (LAPPD): 8x8 MCP-PMT with Capacitively Coupled Readout, arXiv (2022) | full_text | confirmed |
| C-011 | D. Miehling et al., Lifetime and Performance of the very latest Microchannel-Plate Photomultipliers, arXiv (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- Guo [13], Yan [35] and Shih [36] were not read (publisher or repository hosts not reachable; Shih has no identifier). Zhu, Tynell, Kathrein, Gnanasambandan, Hoffmann, Pung and Kang were not checked, so the paper's imported values (ZnO yield 2, ZnO and MgO conductivities, growth rates) are unverified.
- Checklist benchmarks for diffraction geometry, pulse conditions and four-point practice are unverified judgement.
- No raw data, fit files or reflectivity curves were available. Figure readings carry the stated reading errors.
- The microchannel-plate estimate assumes a geometry and film thickness stated in I-1.
