# Review of "Emergence of quantum transport in SnTe films upon structural refinement"

| | |
|---|---|
| Paper | arXiv:2610.14233, version v2 (16 Oct 2026) |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.1 (commit e9a5cda), skill, unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: seven of the twenty-nine outside sources remain unverified (C-001, C-002, C-003, C-015, C-025, C-026, C-027: record only, abstract only without the cited statement, or not reached), five more were confirmed from an abstract or landing page only (C-010, C-014, C-017, C-028, C-029), and the supplementary material of the paper was not available. A statement that rests on an unverified source is marked as such; no Contradicted verdict or Critical severity rests on any of them.

## 1. Summary

The paper reports transport and structural data on three 50 nm (nominal) SnTe films grown by pulsed laser deposition on a Bi2Te3-buffered sapphire substrate and annealed at 100, 150 and 200 C. It claims that annealing improves crystallinity and epitaxial alignment, that the films show weak antilocalization (WAL) analysed with the Hikami-Larkin-Nagaoka (HLN) model to give a phase coherence length and a number of coherent channels, that the high-temperature magnetoresistance collapses approximately under an empirical extended Kohler scaling, and, in the title, that quantum transport "emerges" upon structural refinement. What holds is the set of measured observations: a WAL-type cusp at 2.5-10 K in all three films, an out-of-plane (111) texture that is strongest at 200 C, p-type Hall densities of 3-5.5 x10^20 cm-3, positive MR of 0.2-0.35 %, and failure of ordinary Kohler scaling. What does not hold as written is the interpretation built on them. The most important reason is that the quoted alpha and L_phi values do not reproduce the plotted magnetoconductance when inserted into the paper's own Eq. (1) (the plot corresponds to about half the quoted alpha), the fits extend to 2 T with a free quadratic term, and the WAL is not separated into surface, bulk and buffer contributions. In addition the film with the lowest structural order has the longest coherence length and the largest alpha, which is the opposite of what the title states.

**In plain language.** The authors heated thin films of a tin-tellurium crystal to three different temperatures and measured how electricity flows in them at low temperature and in a magnetic field. All three films show a small, sharp quantum effect near zero field, and the hottest-annealed film has the best-ordered crystal structure. But the quantum effect is, if anything, slightly stronger in the least-ordered film, and the numbers the authors extract from it cannot be reproduced from their own figure and formula. Several explanations they give (surface states, low disorder, mixed scattering) are not tested, and part of the evidence is in a supplement that was not available.

## 2. What the paper establishes

- **Measured observations (Supported).** A WAL-type cusp in the magnetoconductance of all three films below 10 K, growing on cooling (C-01); metallic resistivity with small residual-resistivity ratios of 1.1-1.4, with a minimum near 125 K (about 3 % deep) and a dip near 8 K (below 1 %) in the 200 C film (B-07); linear Hall resistivity with positive slope in the 200 C film (B-02); the power-law exponent of L_phi(T) of about 0.7 from the plotted points (D-01); small, positive MR above 20 K that violates ordinary Kohler scaling (E-01, E-02); the extended-Kohler factors of Table I and the statement that they differ from the Hall-derived ones (E-03, E-04, E-06, E-07); a weak 20 K deviation hedged as a possible crossover (E-05); and a four-parameter fit that follows the 125 K minimum (B-09). The quoted L_phi values of 134, about 133 and 123 nm at 2.5 K agree with Fig. 3d (C-05).
- **Structure.** Out-of-plane XRD shows SnTe, Bi2Te3 and Al2O3 reflections, with a dominant (222) reflection in the 200 C film, i.e. a strong (111) fibre texture (A-04, A-06 in the narrower form).
- **Method.** The quoted lattice-mismatch change from the buffer is arithmetically right (A-01); the HLN functional form describes the cusp shape of Fig. 3 (refit with a free quadratic term: rms residual 0.0025 e2/h at 2.5 K, C-02); the Hall, resistivity and mobility values are mutually consistent (rho = 1/(e n mu) holds within reading error).
- **Done well.** The paper shows its raw MR and Kohler plots with the low-field noise floor, the scaling factors in a table, and states that the Kohler analysis does not uniquely attribute the 20 K deviation to WAL; it names the bulk-WAL alternative.

## 3. Main problems

There are no Critical findings. The nine Major findings are grouped into five issues (C-07, rated Minor after the Phase 7 defence pass, is discussed under I-2 with the findings it belongs to).

### 3.2 Major

#### I-1: The quoted WAL amplitudes (alpha, 2alpha) are not reproduced by the paper's own equation and figure, and the fit extends to 2 T, about 0.4 of the paper's own transport field (C-02, C-06)

With the paper's Eq. (1) and the reported alpha and L_phi, the magnetoconductance at 2 T is -1.43 e2/h (200 C, 2.5 K) against -0.60 e2/h plotted (ratio 1.9-2.4 at 0.1-2 T), and -0.56 against -0.23 e2/h at 10 K; for the 100 C film Eq. (1) gives -1.92 against about -0.92 (Group C, calculation 1; digitization uncertainty about 10 %). The factor is already there at 0.1-0.3 T, where the free quadratic term cannot matter (it would need beta of about 15 e2/h/T^2). The same prefactor (alpha e^2/(pi h), DeltaG in e2/h) is used in [18], [19] and [65], which reproduce their own plotted curves (C-007, C-008, C-009); a refit of the plotted curve gives 2alpha of about 1.3 (1.2 at 10 K) for the 200 C film instead of 2.74 (2.36), with L_phi of 126 nm (43 nm), which agrees with the quoted values; only alpha is off, by a factor of 2.0-2.1, and the quoted L_so (16.54 nm) agrees with the quadratic term of the plotted 2.5 K curve (D-04). The paper fits to 2 T with alpha, L_phi and beta all free while its own B_tr of 4-5 T makes 2 T about 0.4 B_tr and its L_e (8-9 nm for all films) is not reproducible from the printed n and mu (2.3-5.2 nm, or 10.5-26.8 nm with a 2D estimate); the sources it follows fit up to 0.2-0.3 T with fewer free parameters. No uncertainties are given on alpha or L_phi. The ordering of the films (the 100 C film has the largest amplitude) is supported; the absolute values of 2alpha, and the differences between films of 22 % in 2alpha and 8 % in L_phi, are not established. What would resolve it: the digitized data, the fit code and the parameters with covariance restricted to |B| <= 0.3 T.

#### I-2: Surface, bulk and buffer contributions to the WAL are not separated, and the "lower disorder" explanation is asserted (C-07)

The paper presents 2alpha as a number of coherent surface-state channels (up to 8 for two surfaces of four Dirac cones). It has no field-angle dependence, no thickness series and no buffer-only film. In SnTe films a field-angle-independent bulk part exists and the 2D part then gives about one channel (alpha = 0.51 after subtraction in [57], C-012); [58] finds the WAL entirely bulk in doped nanoplates (C-013); [18] finds 2|alpha| of 0.7-1.0 after separating 2D from 3D (C-008). The 10 nm Bi2Te3 buffer is an additional parallel channel of possibly 19-65 % of the measured sheet conductance by an order-of-magnitude estimate scaled from a 36 nm film in [17] (C-011; not a measurement of the paper's evaporated buffer). The paper explains the larger 2alpha and L_phi of the 100 C film once by "lower disorder" and once, in the Fig. 4a caption, by "weaker coupling between the Dirac-valley channels", while its own structural and composition data give this film the lowest structural order, a Te-rich composition and the highest carrier density, which would also favour a larger bulk contribution. What would resolve it: the field-angle dependence of the magnetoconductance, a buffer-only film and a thickness series.

#### I-3: The title and the closing claim do not follow from the data in the direction stated (F-01, F-02)

All three films show WAL, so nothing "emerges" within the series, and no as-deposited film is shown. The structural quantity that improves with annealing temperature (the (222) texture, Fig. 1b) goes together with a small decrease of the coherence parameters (L_phi 134 -> 123 nm, 2alpha 3.5 -> 2.74, Figs. 3d, 4a). Annealing strongly changes the resistivity (a factor of 3.8 at low temperature, 2.8 at 300 K) and carrier density (1.8) of three single films, but the composition, texture and carrier density co-vary with one control variable, so their separate roles and an "interplay" are not isolated; no replicate films or uncertainties are given. What would resolve it: an as-deposited and a buffer-only film, replicates, and independent variation of composition and texture.

#### I-4: Epitaxy, phase purity and composition (and the vacancy interpretation) are not established (A-03, A-06, A-10, B-03)

The structural evidence is a single out-of-plane scan (Fig. 1b); it shows a (111) fibre texture, not in-plane epitaxial alignment, and gives no widths, rocking curves or phi scans. "Phase-pure SnTe without detectable secondary phases" is claimed while the paper's own EDS (supplement) gives Te:Sn of about 2:1 for the 100 C film, which cannot be a vacancy-doped single rock-salt phase; the Raman peaks at 91, 119 and 139 cm-1 that are offered as confirmation are also the first-order modes of trigonal Te (92/120-123/140 cm-1 in C-004, C-005, C-006) and are the same in all films. The EDS data themselves are only in the missing supplement. The Sn-vacancy attribution of the carrier density (B-03) is the usual inference but then rests on an unavailable composition measurement that conflicts with the phase-purity statement, and on an unmeasured film thickness. What would resolve it: rocking curves and phi scans, grazing-incidence XRD, Raman or XPS depth profile against a Te reference, EDS spectra with standards.

#### I-5: The dephasing mechanism is inferred from one exponent over a small range (D-03)

L_phi ~ T^-0.7 over 2.5-10 K lies between the 2D electron-electron value of 0.5 and the electron-phonon range of 1-2 (C-018); the paper reads it as a mixture with e-e dominant. The film is 50 nm thick (nominal) and L_phi falls from about 130 nm to 40-48 nm over the range, so the dimensionality changes inside the fit; the correlation of L_phi with alpha and beta in the fits (I-1) is not propagated; no data above 10 K constrain an e-ph term. [64] was read only at abstract level (C-015). What would resolve it: L_phi(T) up to 20-30 K with an explicit two-term fit and a thickness series.

## 4. Minor and cosmetic points

- A-04: the (222) intensity is not progressive in Fig. 1b (150 C weaker than 100 C); A-05: no widths; A-08: Raman does not discriminate SnTe from Te; A-11: no as-deposited film.
- B-01: "monotonically" is contradicted by the 200 C film's own minima (cosmetic); B-04 to B-06: nominal thickness; the lower bound 2x10^17 cm-3 is not in [18, 19]; the [22] numbers were not opened; B-08: the argument that n and mu are smooth is circular since mu_H = R_H/rho; B-10: granular-metal reading not tested against other ln T mechanisms.
- C-04: L_e of 8-9 nm not reproducible and 2 T is not "well above" B_tr; C-07: the "lower disorder" explanation is not tested and runs against the paper's own structural data (see I-2; Minor because no stated conclusion rests on it); C-08: [19] gives a maximum 2alpha of 4, not 8, at hole densities like the paper's; C-09: the comparison with the literature holds at 2 K only.
- D-02: L_phi falls below the film thickness at 10 K; D-04: L_so of 16.54 nm is not in Fig. 4b (11-14 nm), and L_phi of 47 nm at 10 K is about 43 nm in Fig. 3d and 40 nm in Fig. 4b; D-05: L_so is 1.3-1.9 L_e; D-06: beta_c as printed lacks the conductance factor and sign (cosmetic).
- Unavailable and unchecked: A-07 ([38] not opened), A-09 (XPS, Fig. S1), E-08 (Fig. S4a-c), F-03 (EDS in Fig. S2).
- The XRD text says (111) while the figure labels (222); the Introduction says "epitaxial" and "in-situ" annealing while the Methods say room-temperature deposition on a buffer (not an inconsistency of data).

## 5. Concerns raised at intake

Not applicable: standard review, intake question not asked because the run was automated.

## 6. References

Opened in full text: [17] (SnTe on Bi2Te3: ohmic interface, buffer degenerately n-type, no HLN analysis; the paper cites it only in a list of MBE growth work), [18], [19], [65] (same HLN prefactor as the paper; 2alpha of 0.7-3.4 depending on film and temperature; fits restricted to <= 0.2-0.3 T, [18] separates 2D and 3D by tilting), [57] (supports the paper's statement that a 3D bulk contribution exists in SnTe films), [58] (supports it, more strongly: all WAL is bulk in doped nanoplates), [69] (extended Kohler rule: supports in part; n_T is the carrier density only for single-band or similar-band systems, examples are bulk crystals with large MR). Abstract only or record only: [10] and [64] (theory and dephasing review; exponents were taken from a separate Lin-Li-Zhong source, C-018, which the paper does not cite), [22] (numbers for the sputtered-film comparison not verified), [38], [39], [41] (Raman references; [38] not opened, [39] and [41] abstract only). Extra sources opened: Te Raman references (C-004 to C-006), SnTe Raman references (C-021, C-022, C-024) and a neutron study (C-023), and Bi2Te3 film references (C-019, C-020). The record check of 67 of the paper's references found no mismatch; [5] and [33] carry corrigenda with no bearing on their use.

## 7. Methods

Sound: transport data are mutually consistent, MR and Kohler analysis shows its noise floor and its scaling factors, and the structure shows a clear (222) texture change. Gaps: no measured thickness, no buffer-only or as-deposited control, no field-angle dependence, no replicate samples or uncertainties, an HLN fit range of 2 T with a free beta and an unreproducible amplitude, XRD limited to an out-of-plane scan, Raman that cannot discriminate Te, EDS and XPS in the missing supplement, no data statement (Topics 1-9 of `05_methods.md`).

## 8. What would settle the open questions

In order of decision value (the first two are the smallest set that would settle I-1 and I-2):
1. The magnetoconductance data of each film, the fit code and the fit parameters with uncertainties and covariance for |B| <= 0.3 T, with the quoted alpha reconciled with the plotted amplitude (I-1).
2. Field-angle dependence of the magnetoconductance for each film, and a buffer-only film annealed in the same way (I-2).
3. Thickness of each annealed film, an as-deposited film, and replicate films at each temperature (I-3, I-4).
4. In-plane XRD, rocking curves, grazing-incidence XRD, and EDS or XPS depth profiles with standards, plus the supplementary Figs. S1-S4 (I-4).
5. L_phi(T) up to 20-30 K with a two-term dephasing fit, and a thickness series (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: improved crystallinity and enhanced epitaxial alignment along [111] | established in part (stronger (111) fibre texture at 200 C; epitaxy and crystallinity not shown) |
| B-03: carrier density, resistivity and Sn vacancies; 200 C near 1:1 | established in part (trend shown; composition evidence unavailable and conflicting) |
| C-01: cusp suggestive of WAL | established |
| C-02: HLN theory in the strong spin-orbit limit | established in part (cusp shape and L_phi reproduced; the quoted alpha is about twice the value the plotted curve gives under Eq. (1)) |
| C-05: longest L_phi (134 nm) in the 100 C film | established (as the plotted values; differences small, no uncertainties) |
| C-06: largest 2alpha, about 3.5, in the 100 C film | established in part (largest amplitude yes; absolute value not reproduced; not shown to count surface channels) |
| D-03: p = 0.7 means e-e plus e-ph dephasing | established in part (exponent shown; mechanism not identified) |
| E-04: approximate collapse of the MR between 50 and 250 K | established (as hedged; the collapse is largely built in by the free factor) |
| F-01: "Emergence of quantum transport ... upon structural refinement" | established in part (WAL present in all films; coherence parameters do not improve with refinement) |
| F-02: annealing strongly influences the interplay of stoichiometry, crystallinity and coherent transport | established in part (strong effect on n and rho; interplay not separated) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | This buffer layer was introduced to reduce the lattice mismatch bet... | 1 | Supported | - | Medium |
| A-02 | The films were deposited at room temperature with a nominal thickne... | 1 | Supported | - | Medium |
| A-03 | confirming the successful growth of phase-pure SnTe without detecta... | 2 | Partially Supported | Major | Medium |
| A-04 | the intensity of the (111) reflection increases progressively with ... | 1 | Partially Supported | Minor | Medium |
| A-05 | the diffraction peaks become sharper and more intense, suggesting i... | 1 | Partially Supported | Minor | Medium |
| A-06 | A post deposition annealing protocol was implemented to control the... | 2 | Partially Supported | Major | Medium |
| A-07 | the modes observed here become Raman active because of the local sy... | 1 | Cannot Evaluate | Minor | Low |
| A-08 | The peaks at 91cm-1 and 139 cm⁻¹ are attributed to the SnTe related... | 2 | Partially Supported | Minor | Medium |
| A-09 | This chemical shift indicates a well-formed SnTe compound rather th... | 1 | Cannot Evaluate | Minor | Low |
| A-10 | the 200 °C and 150 °C annealed samples have a Sn:Te ratio close to ... | 2 | Cannot Evaluate | Major | Low |
| A-11 | These results show that the annealing temperature modifies the stru... | 1 | Partially Supported | Minor | Medium |
| B-01 | We find that all samples exhibit metallic behavior, with resistivit... | 1 | Partially Supported | Cosmetic | High |
| B-02 | The Hall resistivity ρxy of the film annealed at 200 °C shown in Fi... | 1 | Supported | - | Medium |
| B-03 | The higher carrier density and lower resistivity seen in films anne... | 2 | Partially Supported | Major | Low |
| B-04 | The carrier density is largest and most weakly temperature dependen... | 1 | Partially Supported | Minor | Medium |
| B-05 | indicating that the carrier concentration in our PLD films is in go... | 1 | Partially Supported | Minor | Medium |
| B-06 | These values are lower relative to those of epitaxial films which r... | 1 | Partially Supported | Minor | Medium |
| B-07 | A minimum in resistivity is seen near 125 K, followed by a second s... | 1 | Supported | - | High |
| B-08 | these anomalies cannot be explained solely within the classical Dru... | 1 | Unsupported | Minor | Medium |
| B-09 | this behavior is well described by ρxx = a − b ln T + γT p ,with p~2.5 | 1 | Supported | - | Medium |
| B-10 | the logarithmic term can be understood within the metallic granular... | 2 | Partially Supported | Minor | Low |
| C-01 | The magnetoresistance of all samples at T < 10 K characterized by a... | 1 | Supported | - | High |
| C-02 | interpreted in the framework of the Hikami-Larkin-Nagaoka theory in... | 2 | Partially Supported | Major | Medium |
| C-03 | each independent channel therefore contributes α = 0.5 per independ... | 1 | Supported | - | Medium |
| C-04 | For all three films, Le is in the range of 8-9 nm, corresponding to... | 1 | Unsupported | Minor | Medium |
| C-05 | the 100 °C annealed film exhibits the largest phase-coherence lengt... | 2 | Supported | - | Medium |
| C-06 | the 100 °C annealed sample exhibits a significantly higher 2α of ap... | 2 | Partially Supported | Major | Medium |
| C-07 | suggests that lower disorder allows a larger number of coherent tra... | 2 | Unsupported | Minor | Medium |
| C-08 | Assuming that both the top and bottom surfaces of the film contribu... | 1 | Partially Supported | Minor | Medium |
| C-09 | The relatively higher values are comparable to those reported previ... | 1 | Partially Supported | Minor | Medium |
| D-01 | with extracted exponents p = 0.697±0.027, 0.711±0.023, and 0.723±0.... | 1 | Supported | - | Medium |
| D-02 | consistent with the Nyquist theory of expectations for dephasing in... | 2 | Partially Supported | Minor | Medium |
| D-03 | Our intermediate value of p = 0.7 suggests that both mechanisms con... | 2 | Partially Supported | Major | Medium |
| D-04 | obtain the spin-orbit scattering length as Lso = 16.54 nm | 2 | Partially Supported | Minor | Medium |
| D-05 | The persistent condition of ℒϕ >> Lso is consistent with the strong... | 1 | Partially Supported | Minor | Low |
| D-06 | We independently determine 𝛽𝑐 = 𝜇 2 𝐵 2 from the Hall mobility and ... | 1 | Partially Supported | Cosmetic | High |
| E-01 | At T > 20 K, the MR is small and positive | 1 | Supported | - | High |
| E-02 | this scaling law of MR does not collapse the data at all temperatur... | 1 | Supported | - | High |
| E-03 | indicating that the temperature dependence of the Hall-derived carr... | 2 | Supported | - | Medium |
| E-04 | An approximate collapse of the MR curves between 50 and 250 K is ob... | 2 | Supported | - | Medium |
| E-05 | The deviation at 20 K suggests a crossover between the low temperat... | 1 | Supported | - | Medium |
| E-06 | The 150 °C film shows the most consistent scaling, with the scaling... | 1 | Supported | - | High |
| E-07 | The 100 °C film shows the largest variation in this factor, while d... | 1 | Supported | - | High |
| E-08 | This approach also fails to collapse the curves because nT only res... | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | Emergence of quantum transport in SnTe films upon structural refine... | 2 | Partially Supported | Major | Medium |
| F-02 | These results demonstrate that post growth annealing strongly influ... | 2 | Partially Supported | Major | Medium |
| F-03 | the 150 °C film combines clear WAL, the most consistent magnetoresi... | 1 | Partially Supported | Minor | Low |
| F-04 | The influence of post-deposition annealing on the low – temperature... | 1 | Supported | - | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Sugai, K. Murase, H. Kawamura, Observation of soft TO-phonon in SnTe by Raman scattering, Solid State Commun. 23, 127-129 (1977) | metadata | unverified |
| C-002 | S. Ahmed et al., Tin Telluride Quantum Dots as a Novel Saturable Absorber for Q-Switching and Mode Locking in Fiber Lasers, Adv. Opt. Mater. 9, 2001821 (2021) | abstract | unverified |
| C-003 | Y. Su et al., Orientation-controlled synthesis and Raman study of 2D SnTe, Nanotechnology 34, 505206 (2023) | abstract | unverified |
| C-004 | F. J. Manjon et al., Anomalous Raman Modes in Tellurides, J. Mater. Chem. C 9, 6277-6289 (2021) (arXiv:2102.11580) | full_text | confirmed |
| C-005 | J.-K. Qin et al., Raman Response and Transport Properties of One-Dimensional van der Waals Tellurium Nanowires, arXiv:2001.05539v1 (2020); published as Raman response and transport properties of tellurium atomic chains encapsulated in nanotubes, Nature Electron. 3, 141-147 (2020) | full_text | corrected |
| C-006 | D. Spirito, S. Marras, B. Martin-Garcia, Lattice dynamics in chiral tellurium by linear and circularly polarized Raman spectroscopy: crystal orientation and handedness, J. Mater. Chem. C 12, 2544-2551 (2024) (arXiv:2510.27341) | full_text | confirmed |
| C-007 | B. A. Assaf et al., Quantum coherent transport in SnTe topological crystalline insulator thin films, Appl. Phys. Lett. 105, 102108 (2014) | full_text | confirmed |
| C-008 | R. Akiyama, K. Fujisawa, T. Yamaguchi, R. Ishikawa, S. Kuroda, Two-dimensional quantum transport of multivalley (111) surface state in topological crystalline insulator SnTe thin films, Nano Res. 9, 490 (2016) | full_text | confirmed |
| C-009 | R. Akiyama, K. Fujisawa, R. Sakurai, S. Kuroda, Weak antilocalization in (111) thin films of a topological crystalline insulator SnTe, J. Phys.: Conf. Ser. 568, 052001 (2014) | full_text | confirmed |
| C-010 | X. Li, Y. Yang, X. Wang, P. Zhu, F. Qu, Z. Wang, F. Yang, Weak Antilocalization in Polycrystalline SnTe Films Deposited by Magnetron Sputtering, Crystals 12, 773 (2022) | abstract | confirmed |
| C-011 | A. A. Taskin, F. Yang, S. Sasaki, K. Segawa, Y. Ando, Topological surface transport in epitaxial SnTe thin films grown on Bi2Te3, Phys. Rev. B 89, 121302(R) (2014) | full_text | confirmed |
| C-012 | S. Liu, E. Zhang, Z. Li, X. Zhang, W. Liu, A. Narayan, Z. G. Chen, J. Zou, F. Xiu, Cr doping-induced ferromagnetism in SnTe thin films, npj Quantum Mater. 9, 57 (2024) | full_text | confirmed |
| C-013 | J. Shen, Y. Xie, J. J. Cha, Revealing surface states in In-doped SnTe nanoplates with low bulk mobility, Nano Lett. 15, 3827 (2015) | full_text | confirmed |
| C-014 | S. Hikami, A. I. Larkin, Y. Nagaoka, Spin-Orbit Interaction and Magnetoresistance in the Two Dimensional Random System, Prog. Theor. Phys. 63, 707-710 (1980) | abstract | confirmed |
| C-015 | J. J. Lin, J. P. Bird, Recent experimental studies of electron dephasing in metal and semiconductor mesoscopic structures, J. Phys.: Condens. Matter 14, R501-R596 (2002) | abstract | unverified |
| C-016 | J. Xu et al., Extended Kohler's Rule of Magnetoresistance, Phys. Rev. X 11, 041029 (2021) | full_text | confirmed |
| C-017 | B. L. Altshuler, A. G. Aronov, D. E. Khmelnitsky, Effects of electron-electron collisions with small energy transfers on quantum localisation, J. Phys. C 15, 7367-7386 (1982) | abstract | confirmed |
| C-018 | J. J. Lin, T. J. Li, Y. L. Zhong, Electron dephasing near zero temperature: an experimental review, J. Phys. Soc. Jpn. 72 (Suppl. A), 7 (2003) | full_text | confirmed |
| C-019 | H.-T. He, G. Wang, T. Zhang, I.-K. Sou, G. K. L. Wong, J.-N. Wang, H.-Z. Lu, S.-Q. Shen, F.-C. Zhang, Impurity effect on weak anti-localization in the topological insulator Bi2Te3, Phys. Rev. Lett. 106, 166805 (2011) | full_text | confirmed |
| C-020 | P. Ngabonziza, Quantum transport and potential of topological states for thermoelectricity in Bi2Te3 thin films, Nanotechnology 33, 192001 (2022) | full_text | confirmed |
| C-021 | G. Jamwal, A. Kumar, M. Warish, S. Chakravarty, S. Muthiah, A. Kandasami, A. Niazi, Band degeneracy, resonant level formation and low thermal conductivity in dilute In and Ga co-doped thermoelectric compound SnTe (arXiv:2305.02046, 2023) | full_text | confirmed |
| C-022 | G. Scharf et al., Coherent control through phonon anharmonicity, Nat. Commun. 17, 5757 (2026) (arXiv:2503.10757) | full_text | confirmed |
| C-023 | Z. Li et al., Anomalous transverse optical phonons in SnTe and PbTe, Phys. Rev. B 105, 014308 (2022) (arXiv:2201.08031v1, titled Anomalous transverse optic phonons in SnTe and PbTe - revisited) | full_text | corrected |
| C-024 | M. M. Sharma, N. K. Karn, P. Sharma, G. Gurjar, S. Patnaik, V. P. S. Awana, SnAs: a 4K weak type-II superconductor with non-trivial band topology, Solid State Commun. 340, 114531 (2021) (arXiv:2109.10527) | full_text | confirmed |
| C-025 | M. Birkholz (with P. F. Fewster and C. Genzel), Thin Film Analysis by X-Ray Scattering, Wiley-VCH, Weinheim (2006) | metadata | unverified |
| C-026 | JCGM 100:2008, Evaluation of measurement data - Guide to the expression of uncertainty in measurement (GUM) | none | unverified |
| C-027 | C. Zhang, X. G. He, H. Chi, R. Zhong, W. Ku, G. Gu, J. M. Tranquada, Q. Li, Electron and hole contributions to normal-state transport in the superconducting system Sn1-xInxTe, Phys. Rev. B 98, 054503 (2018) | metadata | unverified |
| C-028 | T. H. Hsieh et al., Correction: Corrigendum: Topological crystalline insulators in the SnTe material class, Nat. Commun. 4, 1901 (2013) | abstract | confirmed |
| C-029 | S.-Y. Xu et al., Correction: Corrigendum: Observation of a topological crystalline insulator phase and topological phase transition in Pb1-xSnxTe, Nat. Commun. 7, 12505 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1-S4, Note S1) was not available: the paper's supplement is "[URL will be inserted by the publisher]", the arXiv record has no ancillary files and no published version was found. Claims whose evidence is there are marked Cannot Evaluate or Partially Supported (A-07 partly, A-09, A-10, B-09, B-10, E-08, F-03).
- The digitization of Fig. 3 (the amplitude check behind I-1) is from the rendered PDF, with an axis calibration uncertainty of about 3 % and a point scatter of 0.01 e2/h; the factor of about 2 between Eq. (1) and the plot is larger than that, and was reproduced independently on the same figures by a sub-agent and again in Phase 7 by a separate reading of the 300 dpi panel against its tick marks (ratio 1.9-2.4; refit 2alpha 1.3 against 2.74, L_phi 126 nm against 123 nm), but it is a reading of a figure and not a refit of the authors' data. The cause (prefactor convention, unit conversion or plotting) is not identified.
- Sources not opened in full: [10] (abstract), [64] (abstract), [62] (abstract), [22] (abstract), [38] (record only), [39] and [41] (abstracts), [45], [46], [47], [48], [49], [59], [61], [63], [66] (not opened). Published journal pages of several sources were not reachable (arXiv versions were read for [17], [18], [19], [57], [58], [65], [69]); the arXiv versions may differ from the published ones.
- Lattice constants used in A-01 (sapphire, Bi2Te3), a 3D electron-electron dephasing exponent of 3/4 (D-03) and the HLN validity condition L_so >> L_e (C-02, D-05) are recalled and were not verified from opened sources; none of them is the basis of a negative verdict.
- The buffer's parallel-conduction share is an order-of-magnitude estimate scaled from a different film (C-011), not a measurement.
- A single web search was made for the novelty claim (F-04).
- Sub-agents ran the reference reading (Phase 4) and the verification (Phase 7); their effort setting was not reported to this session.
