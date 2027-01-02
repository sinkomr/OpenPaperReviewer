# Review of "Co2MnZ (Z = Al, Si, Ga, Ge, Sn) Heusler alloys as candidate materials for spintronic and microelectronic applications: Electronic structure, transport, and magnetism"

| | |
|---|---|
| Paper | arXiv:2512.20358v2 |
| Notices on the paper | none found on the arXiv page or the Crossref record of the journal DOI |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares five Co2MnZ alloys by X-ray diffraction, magnetometry, Hall effect, resistivity and PBE calculations. The measured moments, the split into two resistive (Al, Ga) and three low-resistivity alloys (Si, Ge, Sn), and the calculated half-metallicity of Co2MnSi stand. The broader links drawn between calculation and transport do not: the topological-semimetal state is not tested here, the correlation claimed in Fig. 10 is not in the tabulated numbers, and the low moment of Co2MnGa is not reproduced by any calculated defect. A clear factual error, which changes no conclusion but should be corrected, is that the Co2MnGa Hall coefficients in Table 3 do not reproduce the curve in Fig. 8b.

**In plain language.** The authors made five magnetic alloys and measured how they conduct electricity and how magnetic they are, and computed their electronic structure. The basic measurements look reasonable. Several conclusions about exotic "topological" behaviour go further than the data, and some numbers in the tables disagree with the figures or text.

## 2. What the paper establishes

- Magnetization saturates (C-01), and four alloys have moments near the Slater-Pauling values for their nominal formulas (C-02); Co2MnGa is clearly low, 3.29 muB (C-03).
- Co2MnAl and Co2MnGa are about ten times more resistive than the others, with resistivity minima and T^1/2 upturns (D-01 to D-03); Si, Ge, Sn are metallic with a T^2 law below 30 K (D-04).
- Signs of the normal Hall slopes (C-05).
- In PBE, ordered Co2MnSi is a half-metal with a gap of about 0.6 eV (B-03), in line with published calculations [C-011]; the moments and polarizations follow from the calculated DOS (B-01, B-02, B-06 to B-08, B-10).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every narrower form.

### 3.2 Major

#### I-1: Topological-semimetal and Weyl-point statements are not shown by this work (E-05, E-06, E-08, E-12)

No node is located, no spin-orbit calculation, Berry curvature or anomalous Hall conductivity is reported. Published work places four Weyl points slightly above E_F in ordered Co2MnAl [C-001] and Weyl lines near E_F in ordered Co2MnGa [C-006]; that supports a narrower, attributed statement. The measured Ga sample is reported as A2, not the ordered compound. Application statements rest on this assignment. *Resolve:* node search with spin-orbit coupling; anomalous Hall scaling on ordered single-phase samples.

#### I-2: Low moment and properties of Co2MnGa attributed to antisite defects (E-03, E-04)

Calculated defect moments are 3.72 and 5.91 muB against 3.29 measured. Alternatives are not examined: the reported composition counts to about 3.5 muB on a rigid Z - 24 estimate (an assumption for a disordered, non-half-metallic alloy), and the (110) line is split (I-5). XRD shows disorder, not the defect species. *Resolve:* random-alloy calculation at the measured composition; phase analysis.

#### I-3: Agreement and correlation between experiment and calculation (E-01, E-02)

Moments agree except for Ga, but nothing measured tests the calculated electronic structure. In Table 3 Rs peaks at Co2MnAl, not Co2MnGa, and minima fall on different alloys for different quantities. The spline curves of Fig. 10 go to negative |R0| and negative resistivity between points. *Resolve:* plot points only and state what correlates.

#### I-4: Half-metal and "usual ferromagnet" classification of Al, Ge, Sn (B-04, E-07)

For Al and Sn the calculated Gamma pocket is clear. For Ge it is about 0.1 eV above E_F with P = 92%, and an all-electron GGA study predicts half-metallic Co2MnGe [C-011] (abstract only), so the classification depends on method. No measurement here probes polarization. *Resolve:* convergence and all-electron check.

#### I-5: Single-phase A2 structure of the Ga sample is not shown (A-02)

The broad (110) line has a second maximum near 43 degrees, not discussed (the (211) line shows no matching one, so a second phase is not established either). A second phase would affect the moment, resistivity and Hall data of this sample. *Resolve:* refinement and BSE/EDS maps.

#### I-6: Large Rs read as a sign of topology (D-12)

Rs grows with resistivity; estimated anomalous conductivities rho_AH/rho^2 are about 470 S/cm (Al) and 50 S/cm (Ga, from the plot), not the intrinsic quantity of the cited single-crystal work. *Resolve:* report sigma_AH(T) and its scaling.

## 4. Minor and cosmetic points

- **Co2MnGa Hall coefficients do not match the plotted data (C-06).** Two readings of Fig. 8b give R0 = 87e-4 to 92e-4 and Rs = 4.2e-2 to 4.4e-2 cm3/C, against 61.8e-4 and 7.02e-2 in Table 3. Example: slope 8.7e-8 ohm cm/kOe gives R0 = 8.7e-8/(1000 Oe x 1e-8) = 87e-4; intercept 3.5e-6 ohm cm / (1e-8 x 8020 G) gives Rs = 4.4e-2. Signs and the ordering among alloys are unchanged, so no conclusion changes; Table 3, n and mobility need correcting.

![Fig. 8b: Hall resistivity of the five alloys](figures/fig8b_hall.png)

*What to look at: the slope and zero-field intercept of the blue (Co2MnGa) line. From Fig. 8b of Marchenkov et al., arXiv:2512.20358v2; CC BY 4.0; cropped and enlarged.*

- The high resistivity of Co2MnAl is only partly explained by low n: n differs from Si by 4.5 and resistivity by 15, so mobility matters too, and single-band n is not a reliable carrier count (D-06).
- Table 2 "down" column is wrong for Si (should be 0), Ge (0.06), Sn (0.29), Ga (0.58) (B-05).
- "Two to three orders of magnitude" for Rs/R0 holds only for Al; Table 3 gives 3 to 400 (C-04).
- Co2MnGe Hall magnitude disagrees with the inset (C-07).
- n for Al is about 1e22, not "~1e21" (E-09); Ge residual resistivity is 23.4, outside "15-20" (E-10); Sn Rs is 6.3e-3, outside "1e-4 to 1e-3" (E-11).
- Co1-xSix has no "HMF region"; the cited work attributes higher n to disorder-raised DOS [C-008] (D-07).
- The A coefficients do not follow n or Rs (D-11).
- L21 order in Al and Si is weakly shown; the Sn "211" peak is forbidden for fcc (A-01). Compositions shift electron counts by up to 0.5 (A-03).
- No Weyl point is identified when describing the Al to Si shift (B-09).
- Anomalous Hall conductivity unit is ohm^-1 cm^-1 (D-13).
- [42] could not be read (D-08).
- Typos and labels: "Z = Si, Ge, Si" should end in Sn; the Fig. 8b legend lists Co2MnSn twice (red should be Co2MnSi); magnetization temperature given as 5 K and 4.2 K.

## 6. References

[38], [45], [47] support their use (abstract only for [38]). [37] supports nodes near, not at, E_F. [32] supports Weyl lines in ordered Co2MnGa. [33] is quoted with a wrong unit. [46] reports a disorder-enhanced DOS in a semimetallic region, not the "HMF region" the paper names. [42] could not be accessed. [39] and [41] were not read.

## 7. Methods

A single preparation route and a full set of five alloys with four experimental probes is a sound design for a trend study, and the magnetometry and resistivity data are clean. Missing are uncertainties, structural refinement, Hall fits, a topology analysis and a disorder model matching A2.

## 8. What would settle the open questions

1. Release rho_xy(H) and fits; correct Table 3 (Section 4).
2. Rietveld and phase mapping of Co2MnGa (I-2, I-5).
3. Node search with spin-orbit coupling, and sigma_AH scaling (I-1, I-6).
4. Random-alloy calculation at measured composition (I-2).
5. Convergence and all-electron check for Co2MnGe (I-4).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Co2MnSi half-metal, 0.6 eV gap (calculated) | established |
| B-04: hole pockets remove half-metallicity in Al, Ge, Sn | established in part |
| C-02: moments consistent and Slater-Pauling | established |
| E-01: experiment agrees with DFT | established in part |
| E-03: Ga moment explained by antisites | established in part |
| E-04: antisites determine Ga properties | established in part |
| E-05: Weyl points at E_F in Al and Ga | established in part |
| E-06: nodes deeper for Si, Ge, Sn | established in part |
| E-07: Ge and Sn usual ferromagnets | established in part |
| E-08: TSM state confirmed | established in part |
| E-12: use in fast microelectronics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | L21 order in four alloys | 1 | Partially Supported | Minor | Medium |
| A-02 | A2 structure of Co2MnGa | 2 | Partially Supported | Major | Medium |
| A-03 | Stoichiometry | 1 | Partially Supported | Minor | High |
| B-01 | Al moment agrees with literature | 1 | Supported | none | Medium |
| B-02 | Al DOS and polarization | 1 | Supported | none | Medium |
| B-03 | Co2MnSi half-metal with 0.6 eV gap | 2 | Supported | none | Medium |
| B-04 | Half-metallicity lost in Al, Ge, Sn | 2 | Partially Supported | Major | Medium |
| B-05 | Table 2 minority-spin column | 1 | Contradicted | Minor | High |
| B-06 | Ge polarization | 1 | Supported | none | Medium |
| B-07 | Sn polarization | 1 | Supported | none | Medium |
| B-08 | Ga not half-metallic | 1 | Supported | none | Medium |
| B-09 | Shift of Weyl point from Al to Si | 2 | Partially Supported | Minor | Medium |
| B-10 | Antisite moments | 1 | Supported | none | Low |
| C-01 | Saturation above 10 kOe | 1 | Supported | none | High |
| C-02 | Moments and Slater-Pauling | 1 | Supported | none | Medium |
| C-03 | Ga moment below expectation | 1 | Supported | none | High |
| C-04 | Rs/R0 ratio | 1 | Contradicted | Minor | High |
| C-05 | Signs of Hall coefficients | 1 | Supported | none | Medium |
| C-06 | Co2MnGa Hall coefficients | 2 | Contradicted | Minor | High |
| C-07 | Co2MnGe Hall coefficients | 1 | Contradicted | Minor | Medium |
| D-01 | High resistivity and minima | 1 | Supported | none | High |
| D-02 | Metallic, tenfold lower resistivity | 1 | Supported | none | High |
| D-03 | Square-root temperature dependence | 1 | Supported | none | Medium |
| D-04 | Quadratic law below 30 K | 1 | Supported | none | High |
| D-05 | Disorder indicated by T^1/2 | 1 | Supported | none | Medium |
| D-06 | High resistivity due to low n | 2 | Partially Supported | Minor | High |
| D-07 | Analogy to Co1-xSix | 1 | Contradicted | Minor | Medium |
| D-08 | Comparison with Co2MnAl films | 1 | Cannot Evaluate | Minor | Low |
| D-09 | Comparison with single crystal | 1 | Supported | none | Medium |
| D-10 | Cited T^1/2 result | 1 | Supported | none | High |
| D-11 | T^2 coefficient correlations | 2 | Unsupported | Minor | High |
| D-12 | Large Rs may indicate TSM | 2 | Unsupported | Major | Medium |
| D-13 | Quoted anomalous Hall conductivity | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Experiment agrees with DFT | 2 | Partially Supported | Major | High |
| E-02 | Correlation in Fig. 10 | 2 | Contradicted | Major | High |
| E-03 | Ga moment explained by antisites | 2 | Partially Supported | Major | High |
| E-04 | Antisites determine Ga properties | 2 | Partially Supported | Major | Medium |
| E-05 | Weyl points at E_F in Al and Ga | 2 | Partially Supported | Major | Medium |
| E-06 | Nodes deeper for Si, Ge, Sn | 2 | Partially Supported | Major | Medium |
| E-07 | Ge and Sn as ordinary ferromagnets | 2 | Partially Supported | Major | Medium |
| E-08 | Calculations confirm TSM state | 3 | Partially Supported | Major | High |
| E-09 | Carrier concentration about 1e21 | 1 | Contradicted | Minor | High |
| E-10 | Residual resistivity range | 1 | Contradicted | Cosmetic | High |
| E-11 | Anomalous coefficient range | 1 | Contradicted | Cosmetic | High |
| E-12 | Application potential | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Kubler et al. (doi:10.1209/0295-5075/114/47005) | full_text | confirmed |
| C-002 | R.Y. Umetsu et al. (doi:10.1063/1.2836677) | abstract | confirmed |
| C-003 | K. Manna et al. (doi:10.1103/PhysRevX.8.041045) | full_text | confirmed |
| C-004 | S.N. Guin et al. (doi:10.1038/s41427-019-0116-z) | full_text | confirmed |
| C-005 | L.J. Zhu et al. (doi:10.1038/srep42931) | full_text | confirmed |
| C-006 | I. Belopolski et al. (doi:10.1126/science.aav2327) | full_text | confirmed |
| C-007 | P. Li et al. (doi:10.1038/s41467-020-17174-9) | full_text | confirmed |
| C-008 | A. Molinari et al. (doi:10.1021/acsaelm.3c00095) | full_text | confirmed |
| C-009 | S. Tong et al. (doi:10.1103/PhysRevB.101.184434) | abstract | confirmed |
| C-010 | I. Galanakis et al. (arXiv:cond-mat/0205129) | full_text | confirmed |
| C-011 | S. Picozzi et al. (doi:10.1103/PhysRevB.66.094421) | abstract | confirmed |
| C-012 | M. Jourdan et al. (doi:10.1038/ncomms4974) | full_text | confirmed |
| C-013 | S.-Q. Wang et al. (doi:10.1016/j.jmmm.2023.170771) | metadata | unverified |

## Appendix C: Limits of this review

- The published journal version was not opened; findings refer to arXiv v2.
- [38], [44] and Picozzi were read as abstracts only (no open copy found); [42] not at all. [32], [33], [15], [45], [47] were read as preprints.
- [39], [41] and the Nagaosa review were not read.
- Values read from figures carry the stated reading uncertainties; no raw data are available.
- The DFT calculations were not rerun.
