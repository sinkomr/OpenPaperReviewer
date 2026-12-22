# Review of "Composition Driven Band Alignment Evolution in Grafted Si/GeSn Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.17453, v1 |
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

The paper reports XPS (Kraut method) band offsets for three grafted Si/Al2O3/GeSn junctions with 8.8, 10.9 and 12.4 % Sn: valence-band offsets (VBO) of 0.29, 0.39 and 0.57 eV and effective conduction-band offsets (CBO) of 0.30, 0.25 and 0.12 eV. The Kraut arithmetic reproduces from the printed binding energies, and all three junctions come out type I. The size of the composition dependence is not established. The most important reason is that the whole VBO trend comes from the bare-GeSn core-level-to-valence-edge energy, which changes by 0.37 eV between samples (C-02), against a rough expected offset change of about 0.04 eV. Separately, the description of the buried-interface measurement conflicts with the paper's own spectra (B-02, B-04), and only one of the three band gaps behind the CBO is measured (D-02).

**In plain language.** The authors measured how the energy levels line up where silicon meets germanium-tin alloys with three tin contents. Their numbers change a lot with tin content, but the change comes from the reference measurements on the bare alloys and is much larger than one would expect. Some descriptions of how the buried junction was reached do not match the plotted data. The results are best treated as preliminary.

## 2. What the paper establishes

- Layer compositions, strain and polished roughness are documented by XRD, reciprocal-space maps and AFM, before and after polishing (A-01, A-02, A-03).
- Binding energies and valence edges are printed for every sample, and all nine Kraut combinations reproduce (C-01, arithmetic only). Doublet splittings are consistent between spectra.
- The junctions are correctly described as effective alignment across an Al2O3 interlayer (C-04).
- A silicon reference measurement is shown (B-01), and the Ge-Ge Raman counts fall with Sn (A-06).
- No earlier composition series for Si/GeSn was found (F-01).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The size of the composition trend and its uncertainty are not established (C-01, C-02, F-02)

Using Ge 3d, the bare-surface (core - VBM) energies are 29.06, 29.19 and 29.43 eV (Table 1), while the interface Si 2p - Ge 3d separation changes by only -0.07 eV. So the 0.28 eV rise in VBO is carried by the bare-surface measurements. Kraut et al. give 29.55 ± 0.02 eV for Ge 3d to the valence edge of Ge [C-001] (taken here, from recall, as the doublet centroid). The expected change in offset from 8.8 to 12.4 % Sn is about 0.04 eV (calculation: 0.55 eV Ge to Sn offset [C-004] times 0.036 = 0.02 eV, plus about 0.02 to 0.03 eV from strain with a recalled deformation potential). The same group's Si nanomembrane reference gives a core-to-edge energy 0.09 eV from the one here [C-003], so ± 0.02 eV is not a realistic total uncertainty. Their Ge (x = 0) junction gives 0.21 eV [C-003] and their 11 % Sn junction 0.43 eV [C-002]. There is one junction per composition and no Ge control in this series. Resolution: repeated core-to-VBM measurements with shown edge fits, a Ge control and an uncertainty budget.

#### I-2: The stated overlayer thickness conflicts with the depth profiles (B-02)

The text says about 188, 197 and 184 nm of Si remained after RIE. Ge 3d is nevertheless present at the first etch step (Figs. S4(d), S5(g), S6(g)). With an electron mean free path of about 3 nm (calculation; formula recalled [C-005], unverified), substrate electrons cannot cross 190 nm; the factor is of order 1e-26. Either the silicon over the analysed Ge was far thinner than stated, or Ge was exposed through defects. The same group states in a related study that comparable signals imply under 10 nm of Si [C-003]. Resolution: measured thickness and images of the analysed spot.

#### I-3: Two of three band gaps are not measured, so the CBO trend is weak (D-02, D-03)

The l-GeSn gap (0.53 eV) is taken from the literature (SI p. 31), although the main text calls the values experimentally determined. The h-GeSn value comes from Gaussian fits to a noise trace (Fig. S7(b)). The CBO also inherits I-1. The type-I ordering is likely to survive. Resolution: photoreflectance or higher-signal PL for l- and h-GeSn.

#### I-4: The mechanism does not account for the size of the shift (E-02, E-03)

Alloying [C-004] and compressive strain (recalled) should raise the GeSn valence edge, but by an estimated few hundredths of an eV over this range. The Fermi-referenced GeSn VBM itself moves 0.11 eV while the VBO moves 0.28 eV. Strain is not monotonic (0.34, 0.26, 0.91 %). No calculation or orbital-resolved data is shown. Resolution: calculated offsets for these layers compared with replicated data.

## 4. Minor and cosmetic points

- Layers are partially, not fully, relaxed (A-04).
- Surface Sn fell on polishing (10.2 to 8.8, 11.7 to 10.9, 13.1 to 12.4 %), against the statement that it was preserved (A-05).
- The SI says the interfaces are oxide- and carbon-free, but O 1s signal (Figs. S4(f), S5(i), S6(i)) and SiOx components (Figs. 4-6(h)), largest for h-GeSn, are visible; the offsets are already stated as effective values across an oxide interlayer. Quantify O, Al and SiOx (B-04).
- Lattice relaxation does not explain the Raman trend (A-07).
- A stable Si 2p shape does not test crystallinity (B-03); interface core shifts and bare-surface shifts have untested alternative causes (B-05, E-01).
- The interlayer's passivation and coupling role is not tested (C-05).
- The introduction gives 0.23 eV where 0.29 eV is meant (C-03).
- The redshift is not shown by the PL data (D-01); a direct-gap transition is not shown (D-04); the SI says the gap increases with Sn (D-05).
- Processing was not identical between samples (F-03); no device evidence for the pathway claim (F-04).
- h-GeSn interface Ge 3d5/2 and Sn 4d5/2 differ between Fig. 6 and Table 1 (29.77/29.73, 24.73/24.77 eV); the mean VBO is unaffected.
- Fig. 3(g) labels the Si 2p doublet as d levels; Table S1, its text and the methods disagree on some CMP masses, pre-wet and slurry volumes; SI p. 24 labels a 'nearly relaxed line' R = 0.

## 6. References

[22] supports the statement that one composition had been reported (abstract) [C-002]. [25] supplies the Kraut formula; its abstract reports a highly precise edge-location method, which from recall is a model fit rather than the straight-line extrapolation shown here [C-001]. [26] could not be judged for the hybridization mechanism [C-006]. The first SI reference for the 0.53 eV gap used at 8.8 % Sn does not state that value in its text [C-007]; the others were not read.

## 7. Methods

- Samples: structural characterization is thorough in scope but lacks uncertainties; the three layers differ in more than Sn content.
- XPS offsets: complete printed inputs and reproducible arithmetic; no replication, control, fit windows or uncertainty budget.
- Depth profiling: overlayer thickness and sputter conditions are not reconciled with the data.
- Band gaps: only one of three measured.
- Availability: data on request only.

## 8. What would settle the open questions

1. (Smallest set, with 2 and 3.) Repeat bare-surface core-to-VBM and interface measurements on several pieces per composition with a Ge control, showing VBM fits.
2. Report the measured Si thickness at the analysed spot and quantified O, Al and SiOx.
3. Measure the gaps of l- and h-GeSn.
4. Calculate offsets for the measured compositions and strains.
5. Deposit raw spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: offset values and uncertainty | established in part |
| C-02: systematic increase with Sn | established in part |
| D-03: CBO falls | established in part |
| E-02: mechanism of evolution | established in part |
| F-01: novelty | established |
| F-02: framework established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | as-grown compositions | 1 | Supported |  | Medium |
| A-02 | polished roughness | 1 | Supported |  | High |
| A-03 | polished composition and strain | 1 | Supported |  | Medium |
| A-04 | relaxed layers | 1 | Partially Supported | Minor | High |
| A-05 | CMP preserves Sn | 1 | Contradicted | Minor | High |
| A-06 | Raman intensity falls | 1 | Supported |  | Medium |
| A-07 | cause of intensity fall | 1 | Partially Supported | Minor | Medium |
| B-01 | Si reference | 1 | Supported |  | Medium |
| B-02 | overlayer thickness | 2 | Contradicted | Major | High |
| B-03 | Si line shape | 1 | Unsupported | Minor | Medium |
| B-04 | oxide-free interface | 2 | Contradicted | Minor | High |
| B-05 | origin of interface shifts | 2 | Unsupported | Minor | Medium |
| C-01 | offset values and uncertainty | 2 | Partially Supported | Major | Medium |
| C-02 | systematic increase with Sn | 2 | Partially Supported | Major | Medium |
| C-03 | range stated in introduction | 1 | Contradicted | Cosmetic | High |
| C-04 | effective offsets | 1 | Supported |  | High |
| C-05 | role of interlayer | 2 | Unsupported | Minor | Medium |
| D-01 | PL redshift | 1 | Unsupported | Minor | High |
| D-02 | measured gaps | 2 | Contradicted | Major | High |
| D-03 | CBO falls | 2 | Partially Supported | Major | Medium |
| D-04 | direct-gap transition | 2 | Unsupported | Minor | High |
| D-05 | sign of gap trend | 1 | Contradicted | Cosmetic | High |
| E-01 | core-level shifts | 2 | Unsupported | Minor | Medium |
| E-02 | mechanism of evolution | 2 | Partially Supported | Major | Medium |
| E-03 | VBM shift maps to VBO | 2 | Unsupported | Major | High |
| F-01 | novelty | 1 | Supported |  | Medium |
| F-02 | framework established | 2 | Partially Supported | Major | Medium |
| F-03 | consistent platform | 1 | Partially Supported | Minor | High |
| F-04 | device pathway | 2 | Unsupported | Minor | High |

Counts: 7 Supported, 8 Partially Supported, 6 Contradicted, 8 Unsupported (29 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. A. Kraut, R. W. Grant, J. R. Waldrop, S. P. Kowalczyk, Precise Determination of the Valence-Band Edge in X-Ray Photoemission Spectra: Application to Measurement of Semiconductor Interface Potentials, Physical Review Letters 44, 1620 (1980) (doi:10.1103/PhysRevLett.44.1620) | abstract | confirmed |
| C-002 | Y. Liu et al., Band Alignment of Grafted Si/Ge0.89Sn0.11 Heterojunction Determined by X-Ray Photoelectron Spectroscopy, Advanced Materials Interfaces (2026) (doi:10.1002/admi.70670) | abstract | confirmed |
| C-003 | P. Vashishtha et al., Band Alignment of Grafted versus Directly Bonded Si/Ge Heterostructures, arXiv:2611.02259 (2026) (arXiv:2611.02259) | full_text | confirmed |
| C-004 | K. Gawarecki, J. Ziembicki, P. Scharoch, R. Kudrawiec, Electronic and spectral properties of Ge1-xSnx quantum dots: an atomistic study, arXiv:2311.18682 (2023) (arXiv:2311.18682) | full_text | corrected |
| C-005 | S. Tanuma, C. J. Powell, D. R. Penn, Calculations of electron inelastic mean free paths. V. Data for 14 organic compounds over the 50-2000 eV range, Surface and Interface Analysis 21, 165 (1994) (doi:10.1002/sia.740210302) | metadata | unverified |
| C-006 | S. Karthikeyan et al., Lattice matched GeSn/InAlAs heterostructure: role of Sn in energy band alignment, atomic layer diffusion and photoluminescence, Journal of Materials Chemistry C 11, 9472 (2023) (doi:10.1039/d3tc01018j) | abstract | confirmed |
| C-007 | S. Ghosh et al., Dark Current Analysis on GeSn p-i-n Photodetectors, Sensors 23, 7531 (2023) (doi:10.3390/s23177531) | full_text | confirmed |

## Appendix C: Limits of this review

- Several cited works were read only as abstracts or not at all ([22], [25], [26] abstracts; [27] (= SI [1]) full text; [23], [24], [28]-[30] and SI [2]-[5] not read); [1]-[21] were not checked.
- The inelastic-mean-free-path formula and the valence-band deformation potential are recalled, not verified.
- Raw spectra were not available; intensities and features were read from rasterized figures with log axes without numbered ticks.
- A preprint by the same group [C-003], not peer reviewed, was used as comparison data because it shares the paper's method.
