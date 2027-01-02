# Review of "Unconventional topological Hall response and anisotropic magnetotransport properties of a helical magnet EuAuAs"

| | |
|---|---|
| Paper | arXiv:2606.23140v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, magnetoresistance and Hall data on EuAuAs (TN about 6 K), DFT total energies for six magnetic configurations and a computed Fermi surface. It concludes that EuAuAs is a helical magnet with a giant two-part topological Hall effect from scalar spin chirality, weak antilocalization (WAL) described by two models, and transport anisotropy set by a quasi-2D Fermi surface. The measured anomalies are visible and several are plain: a Hall resistivity with two features of opposite sign for B || a, large negative magnetoresistance, and a c/a resistivity ratio of about 12 at 2 K. The interpretations are not established. The single most important reason is that the topological Hall signal is what remains after subtracting an anomalous Hall term with a constant coefficient, although the longitudinal resistivity in the same geometry changes about eightfold with field; and the helical structure offered as its origin varies in one direction only, which gives no emergent magnetic field. No diffraction measurement determines the magnetic structure.

**In plain language.** The material shows unusual electrical behaviour in a magnetic field. The paper explains it with twisted magnetic patterns and quantum interference. The data do show something unusual, but they do not show that these explanations are the right ones.

## 2. What the paper establishes

- A magnetic ordering transition near 6 K (A-02), with an easy direction along a (A-06) and EDS composition near 1:1:1 (A-01).
- Metallic resistivity above 35 K (B-01), hole conduction with a density of a few 10^20 cm^-3 and single-band mobilities that differ by about 11 between the two current directions (D-01, D-02).
- Positive low-field and large negative high-field magnetoresistance at 2 K in all four geometries (B-02, B-06). The magnetoresistance curves are smooth and well sampled, and the I || c transverse result agrees with an earlier study of the compound [C-001].
- A c/a resistivity ratio of about 12 at 2 K (E-01).
- DFT bands showing a metal with states near Gamma crossing the Fermi level (E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The topological Hall signal is not isolated (D-03)

The paper computes rho_THE = rho_yx - R0 B - Rs mu0 M with constant Rs (Eq. 5). At 2 K in the same geometry, rho_xx (digitized from Fig. 3c) is about 600 uOhm cm at zero field, 785 at 0.5 T and 93 at 7 T. With the anomalous term scaled as (rho(B)/rho(7 T))^beta M/Ms and normalized to the fitted 0.75 uOhm cm, its value at 1.2 T is 0.45 (beta = 0), 2.4 (beta = 1) or 13 uOhm cm (beta = 2), against a claimed hump of 3.6; using the product of c-axis and in-plane resistivities instead of rho_c^2 gives about 3.7 (calculation; M read from Fig. 6c, in-plane values from Fig. 3f as a stand-in). Scaling with rho_xx or rho_xx^2 is standard [C-008], and the sister-compound study the paper cites uses rho^2 M [C-004]. The sharp negative extremum is not removed by such scaling, but neither is it shown to be topological. The raw anomaly is real; its division into parts is not determined.

#### I-2: The proposed structure cannot give the effect, and no noncoplanar texture is shown (D-05)

The offered structure is a helix of ferromagnetic ab layers with the field in the ab plane. A fan distortion is coplanar, so S_i . (S_j x S_k) = 0. More generally, a texture that varies along c only has zero emergent field n . (d_i n x d_j n). A finite chirality needs two-dimensional texture, multi-q order or fluctuations, none measured. The paper raises a field-induced multi-Q texture as a possibility (Sec. III D) but shows no second wave vector. In EuCuAs the corresponding conclusion rested on neutron diffraction [C-005].

#### I-3: The helical magnet is not established (F-01)

The title and conclusion rest on DFT energies among six commensurate states (the helices lie 0.73 meV/Eu below the best collinear one) and on a Hall anomaly that is not specific to a helix. There is no neutron or resonant x-ray measurement. Neutron data for the related EuAuSb [C-007] are for a different compound.

#### I-4: Weak antilocalization is not demonstrated (C-01, C-03, C-04)

The large positive magnetoresistance in the abstract is at 2 K and is not fitted; ref. [45] ties it to the metamagnetic transition [C-001]. All fits are at 15-100 K, where the positive part is below 1 %, appears only for I || c, and changes sigma at 0.4 T by 15 to 30 times the estimate for one 3D WAL channel (calculation, [C-003]). The HLN fit returns alpha of order 1e5, which follows from the plotted amplitudes only after multiplying by the 0.37 mm thickness (not stated as a step) and is about 100 times what that many coherence-length layers could give. Eq. (4) puts the mean free path where its source has the phase coherence length, and the source treats films of 7-45 nm, not a 0.37 mm crystal [C-002]. With the stated d, l_e and k the curve would saturate far faster than the fits drawn in Fig. 4c.

### 3.2 Major

#### I-5: The fitted amplitudes disagree with the measured magnetoresistance (C-02, C-06)

At 50 K, Fig. 3c implies Delta-sigma of about -1.3e-3 uOhm^-1 m^-1 at 0.4 T; Fig. 4a shows -5.4e-3. At 100 K the values are -2.7e-3 and -4.1e-3; at 15 K they agree. The l_phi(T) values, the fit parameters A and B and the value of alpha all come from Fig. 4a.

#### I-6: The sharp low-field feature and its explanations (D-06, D-08)

rho_yx(B || a, I || c) has two features of opposite sign, but their topological label and separation are not shown. Domain-wall scattering is not observed, and Sec. V states it more firmly than Sec. III D.

#### I-7: Anisotropy attributed to the Fermi surface without a transport calculation (E-02)

No conductivity is computed, and the c/a ratio changes from about 6 at 300 K to 12 at 2 K, so magnetic scattering also matters.

#### I-8: Claims of significance that rest on the above (F-02, F-03)

The "noncoplanar spin texture" platform and the inference of spin-orbit coupling from WAL inherit I-2, I-3 and I-4.

## 4. Minor and cosmetic points

- A-03 (Cannot Evaluate): The fit is shown only in the missing Fig. S1.
- A-04 (Contradicted): Fig. 2c shows about 6.55 muB for B || c, not 6.76.
- A-05 (Partially Supported): A dM/dB maximum near 0.3 T is shown; the transition character rests on a very small hysteresis.
- B-03 (Contradicted): Fig. 3e shows positive LMR at 100 K for I || c, and no isotherm supports "above 60 K".
- B-04 (Contradicted): The 30 % maximum is at 0.47 T, not 1 T.
- B-05 (Contradicted): Fig. 3d peaks at 3.5 % at 1.5 T, a higher field.
- B-07 (Contradicted): At 100 K TMR exceeds LMR for I || c, and the text also gives 30 K.
- B-08 (Partially Supported): For I || c the resistivity keeps rising until 4.8 K.
- B-09 (Unsupported): No second sample or error estimate is shown.
- C-05 (Partially Supported): alpha of order 1e5 needs an unstated thickness factor.
- C-07 (Unsupported): l_e is extracted from a formula in which the source has l_phi.
- C-08 (Unsupported): No angle dependence or current-jetting test, and no excess at 50 K.
- D-04 (Partially Supported): The number is the residual of one subtraction, and sister compounds report about 7 uOhm cm.
- D-07 (Partially Supported): The 87 % drop is shown; coupling to M does not follow from it.
- D-09 (Unsupported): The cited double-Q model is for a square lattice under out-of-plane magnetization [C-006, read as a preprint; the published Letter lists a correction not read here]; no second wave vector is shown here.
- D-10 (Partially Supported): A smooth curve shows no visible anomaly, not the absence of an anomalous term.
- E-03 (Unsupported): Band shape sets effective masses, not by itself the scattering rate, and neither is computed.
- E-05 (Partially Supported): Among six commensurate states at U = 5 eV helices are lowest by 0.73 meV per Eu.
- E-06 (Unsupported): No U = 6 eV energies are given.
- No claim: Sec. III D cites Fig. 2a for the magnetization isotherm; the Fig. 5c legend lists 7 K twice; the Fig. 6 caption mentions a derivative that is not plotted; "Mallick" and "Malick" both appear; the author list of ref. [44] omits the first author of the arXiv record [C-010].

## 6. References

- [45]: supports in part. It already reports the TMR for I || c, mentions possible incommensurate or canted order, and assigns the positive 2 K maximum to the metamagnetic transition.
- [61]: does not support Eq. (4) as written.
- [72]: supports a non-monotonic 2Q Hall response in a model, not the claimed match with these data.
- [29], [43], [74]: support the use made of them.
- [66]-[71] and other background references were not opened; some records were checked.

## 7. Methods

Crystal characterization and magnetometry are clear and the magnetoresistance data are smooth and mostly self-consistent. Gaps: no crystal or contact list, no uncertainties, no data statement, no current-jetting test, fits inconsistent with the raw curves, a Hall decomposition with an untested assumption, and no direct structural probe.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. Neutron or resonant x-ray diffraction on EuAuAs at 2 K in zero field and B || a (I-2, I-3).
2. Hall analysis with rho_xx-dependent anomalous terms, or a conductivity-tensor analysis, with raw +B and -B loops on one crystal (I-1, I-6).
3. Angle- and thickness-dependent low-field magnetoresistance above TN analysed with 3D theory (I-4).
4. The raw data behind Fig. 4 plotted with Fig. 3, and fit tables with units (I-5).
5. Boltzmann transport on the computed bands (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Ordering at about 6 K | established |
| B-02: MR positive at low, negative at high field below TN | established |
| C-01: Positive MR from WAL | not established |
| C-03: TMR WAL captured by HLN | not established |
| C-04: LMR described by generalized AA | not established |
| D-03: Hall anomaly is a topological Hall effect | not established |
| D-05: THE from scalar spin chirality | not established |
| D-06: Two-component Hall anomaly | established in part |
| E-01: c/a resistivity ratio about 12 at 2 K | established |
| E-02: Anisotropy reflects the Fermi surface | established in part |
| F-01: EuAuAs is a helical magnet | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The representative EDS spectra of a crystal, as shown in Fig… | 1 | Supported | none | High |
| A-02 | Ordering at about 6 K | 1 | Supported | none | High |
| A-03 | The value of effective magnetic moment along both crystallog… | 1 | Cannot Evaluate | Minor | High |
| A-04 | The observed values of saturation magnetization are 6.76 and… | 1 | Contradicted | Minor | High |
| A-05 | the M (B) curves below 6 K exhibit an upward curvature accom… | 2 | Partially Supported | Minor | Medium |
| A-06 | This suggests that the a axis is the easy axis of magnetizat… | 1 | Supported | none | Medium |
| B-01 | In both cases, ρxx decreases with decreasing temperature dow… | 1 | Supported | none | High |
| B-02 | MR positive at low, negative at high field below TN | 1 | Supported | none | High |
| B-03 | With increasing temperature, TMR becomes positive above 60 K… | 1 | Contradicted | Minor | High |
| B-04 | MR increases gradually with increasing field, exhibiting a c… | 1 | Contradicted | Minor | High |
| B-05 | However, in this case, the cusp appears at a slightly lower … | 1 | Contradicted | Minor | High |
| B-06 | MR reaches a maximum (negative) value ∼ 54 % at 2 K and 9 T.… | 1 | Supported | none | High |
| B-07 | For I ∥ a, the LMR is larger than the TMR. On the other hand… | 1 | Contradicted | Minor | High |
| B-08 | The sharp drop in resistivity below 6 K is attributed to the… | 1 | Partially Supported | Minor | Medium |
| B-09 | Several independent magnetotransport measurements were perfo… | 1 | Unsupported | Minor | Medium |
| C-01 | Positive MR from WAL | 2 | Unsupported | Critical | High |
| C-02 | The transverse MC fits reasonably well with the modified HLN… | 1 | Partially Supported | Major | Medium |
| C-03 | TMR WAL captured by HLN | 2 | Unsupported | Critical | High |
| C-04 | LMR described by generalized AA | 2 | Unsupported | Critical | High |
| C-05 | The fit reveals α ∼ 105 , which is significantly larger than… | 2 | Partially Supported | Minor | Medium |
| C-06 | The fit to data (solid line) yields lϕ (0) = 625 nm, A = 1.4… | 2 | Unsupported | Major | Medium |
| C-07 | The value of le ∼ 1 nm, which is much smaller than d, indica… | 2 | Unsupported | Minor | Medium |
| C-08 | This excess magnetoconductivity in LMR at high temperature w… | 3 | Unsupported | Minor | Medium |
| D-01 | The carrier concentration is of the order of 1020 cm−3 , con… | 1 | Supported | none | Medium |
| D-02 | At 2 K, we obtain µ = 22 cm2 V−1 s−1 for I ∥ c, whereas, for… | 1 | Supported | none | Medium |
| D-03 | Hall anomaly is a topological Hall effect | 3 | Unsupported | Critical | High |
| D-04 | The peak exhibits a maximum value of ∼ 3.5 µΩ cm at 2 K, a s… | 2 | Partially Supported | Minor | Medium |
| D-05 | THE from scalar spin chirality | 3 | Unsupported | Critical | High |
| D-06 | Two-component Hall anomaly | 2 | Partially Supported | Major | Medium |
| D-07 | The ρTyxHE1 amplitude drops by 87% at 5 K, indicating strong… | 1 | Partially Supported | Minor | High |
| D-08 | Such a transition in frustrated systems can proceed via nucl… | 3 | Unsupported | Major | Medium |
| D-09 | This theoretical behavior is perfectly captured by our doubl… | 3 | Unsupported | Minor | High |
| D-10 | For the configuration with current along a-axis, ρyx shows n… | 1 | Partially Supported | Minor | Medium |
| E-01 | c/a resistivity ratio about 12 at 2 K | 1 | Supported | none | Medium |
| E-02 | Anisotropy reflects the Fermi surface | 2 | Partially Supported | Major | Medium |
| E-03 | This pronounced mobility anisotropy is due to the cylindrica… | 2 | Unsupported | Minor | Medium |
| E-04 | The overall band structure is metallic, with noticeable band… | 1 | Supported | none | Medium |
| E-05 | our detailed theoretical calculations reveal that a helical … | 2 | Partially Supported | Minor | Medium |
| E-06 | Upon increasing the Hubbard U , the relative stability of th… | 1 | Unsupported | Minor | Medium |
| F-01 | EuAuAs is a helical magnet | 3 | Unsupported | Critical | High |
| F-02 | These results establish EuAuAs as a unique platform for expl… | 3 | Unsupported | Major | High |
| F-03 | At low magnetic fields, EuAuAs exhibits the WAL effect, sign… | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Malick, J. Singh, A. Laha, V. Kanchana, Z. Hossain, D. Kaczorowski, Electronic structure and physical properties of EuAuAs single crystal, Phys. Rev. B 105, 045103 (2022) | full_text | confirmed |
| C-002 | C. J. Lin et al., Parallel field magnetoresistance in topological insulator thin films, Phys. Rev. B 88, 041307 (2013) | full_text | confirmed |
| C-003 | H.-Z. Lu, S.-Q. Shen, Weak antilocalization and localization in disordered and interacting Weyl semimetals, arXiv:1411.2686 | full_text | confirmed |
| C-004 | A. Laha et al., Topological Hall effect in the antiferromagnetic Dirac semimetal EuAgAs, Phys. Rev. B 103, L241112 (2021) | full_text | confirmed |
| C-005 | S. Roychowdhury et al., Interplay between Magnetism and Topology: Large Topological Hall Effect in an Antiferromagnetic Topological Insulator, EuCuAs, J. Am. Chem. Soc. 145 (2023) | full_text | confirmed |
| C-006 | S. Ohgata, S. Hayami, Large anomalous Hall effect in double-Q magnets without net scalar spin chirality, Phys. Rev. B 113, L180401 (2026) | full_text | confirmed |
| C-007 | J. Sears et al., EuAuSb: An odd-parity helical variation of altermagnetism, Phys. Rev. B 112, 094455 (2025) | full_text | confirmed |
| C-008 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, N. P. Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-009 | G. Kimbell, C. Kim, W. Wu, M. Cuoco, J. W. A. Robinson, Challenges in identifying chiral spin textures via the topological Hall effect, Commun. Mater. 3, 19 (2022) | full_text | confirmed |
| C-010 | Lipika et al., Intrinsic magnetotransport and orientation dependent topological Hall effect in EuAuBi, arXiv:2604.25365 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Table S1 and Figs. S1-S3 were not available.
- No raw data: magnetoresistance values were digitized from the vector curves in the PDF; Hall, magnetization and Fig. 4 values were read from the plots.
- The calculation in I-1 takes M/Ms from Fig. 6c (about ±0.07) and rho(0) = 600 uOhm cm from Fig. 3b; the in-plane resistivity it would need for this Hall geometry was not measured; it tests scaling forms and does not determine the true one.
- The 3D WAL estimate assumes one isotropic channel; strong anisotropy or several channels would change it by factors of a few.
- Refs. [29], [45], [61], [72], [74] were read as arXiv versions. The correction listed for [72] was not read.
- The 0.605 prefactor of the 3D formula is the standard form and was not checked against an opened source.
- C-010 was read as an abstract page only; it is used for its author list.
