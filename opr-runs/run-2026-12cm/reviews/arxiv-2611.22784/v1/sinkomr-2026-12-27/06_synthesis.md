# Review of "From a High-T$\rm_C$ Spin-Gapless Semiconductor to a Spin-Glass: The Role of Disorder in NiMnCrAl"

| | |
|---|---|
| Paper | arXiv:2611.22784v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper calculates that ordered NiMnCrAl should be a nearly spin-gapless ferrimagnet with a high ordering temperature, and reports that the arc-melted material is instead chemically disordered, metallic and glassy below about 40 K. The central experimental picture holds: diffraction shows one cubic phase with strong site mixing, no ferrimagnetic ordering is seen up to 700 K, and memory and frequency-dependence measurements show glassy freezing. Two things need narrowing. The EXAFS fit does not test the disorder it is cited for, because its fixed coordination numbers do not fit the lattice or the refined occupancies. And no calculation shows that the refined disorder suppresses long-range order. Several quoted numbers (a Vogel-Fulcher ratio, τ0, the B2/A2 split) do not follow from the paper's own figures and tables.

**In plain language.** The authors predicted on a computer that this alloy could be a useful magnetic material if its atoms sat in perfect order. In the sample they made, the atoms are mixed up, and the magnetism freezes into a disordered "glass" at low temperature. That main result is reasonably well shown, but some of the supporting analysis and numbers are wrong or weaker than stated.

## 2. What the paper establishes

- The calculation gives a nearly spin-gapless ferrimagnet with 1.99 µB for the ordered cell (A-01), and a mean-field ordering temperature near 1300 K (A-02). Other cited calculations report a half-metal instead [C-003, C-005; abstracts].
- The sample is one cubic phase (B-01), and the missing neutron (111) peak shows mixing within both sublattice pairs (B-05). The review's own estimate with tabulated scattering lengths [C-009] reproduces the weak (200) intensity from Table IV.
- No ferrimagnetic ordering appears in magnetometry up to 700 K (C-01).
- The glassy state is shown by zero-field-cooled memory, temperature cycling, stretched-exponential relaxation and a small ac frequency shift (C-04, C-08, C-09). Using several protocols, including one that separates glasses from non-interacting particles, is a strength.
- Resistivity is metallic and the Seebeck coefficient negative (D-01).
- The B2 calculation contains competing antiferromagnetic couplings (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: EXAFS does not test the disorder attributed to it (B-04, B-07)

The abstract says XRD, neutron diffraction and EXAFS together reveal B2-like disorder. The EXAFS coordination numbers are fixed (p. 12), at 0.9 times the counts of the ordered Y-type structure, so no antisite neighbour enters the fit. With a = 5.791 Å an atom has 8 neighbours at 2.51 Å and 6 at 2.90 Å, but the Mn-edge fit places Cr 4.1, Al 5.4 and Ni 3.1, 12.6 in all, at 2.44-2.49 Å (Table III). Neither edge includes the short like-atom pairs that Table IV implies, and the third shell is fixed to a single species. So the good R factor says nothing about which antisites exist. The disorder conclusion survives on diffraction alone, in the narrower form that both sublattice pairs are strongly mixed; the detailed occupancies (Table IV) come without uncertainties or agreement indices. Neutrons cannot separate Al from Cr well: spreading both evenly over all four sites gives nearly the same (200)/(220) ratio (0.37 against 0.38 in the review's estimate). A refit with multiplicities computed from Table IV and from alternative models would resolve it.

#### I-2: No calculation shows that long-range order is suppressed (E-02)

The conclusions say the calculations show the disorder suppresses long-range order entirely. The couplings were computed for ordered and ideal B2 cells only, no ground state was simulated, and p. 14 says the theory suggests both L21 and B2 disorder would still support ferrimagnetic order. What is shown is that B2 adds an antiferromagnetic Mn-Mn coupling that competes with Mn-Cr. A Monte Carlo calculation on the refined occupancies would settle it.

## 4. Minor and cosmetic points

- A-03, E-04: a mean-field T_C of an ideal lattice is compared with measured T_C and T_f.
- A-04: "vanishingly small" XA minority DOS is given as 0.65 states/eV f.u. in the same paragraph.
- A-06: the 500-600 K disordered T_C is not shown.
- A-07: Fig. 16a distances are about half the geometric values.
- B-02: as-cast data are not shown.
- B-06: Table IV is 60 % B2 + 40 % A2, not 80/20, under the usual mixture definition.
- B-08: the XRD fit with the Table IV model is not shown.
- C-03: the field dependence of the peak does not indicate antiferromagnetism.
- C-07: FC memory curve lies far below the reference, which the stated constant-field protocol does not explain.
- C-10: "rejuvenation" is claimed where the post-heating curve is flat.
- C-11: 100 Oe magnetizations in Figs. 7, 8, 9 disagree by factors of several; Fig. 7 matches the 1 kOe values of Fig. 4. The Fig. 6 unit also looks wrong, and its caption's waiting time differs from the text.
- C-12: the Fig. 4 inset II χ axis is off by about ten.
- C-13: ac peaks are at 40-42.5 K, not "near 37 K".
- C-15: τ0 from the plot is about 10⁻¹³ s, not 10⁻¹² s.
- C-16: E_a/(k_B T0) is about 6, not 2.5; the quoted value omits ln 10.
- C-17: the cluster-glass label rests on mixed indicators.
- D-03: transport argues against ideal SGS behaviour but does not by itself rule it out.
- E-05: Ref. [25] reports a half-metal with 1 µB, not a spin-gapless semiconductor.
- E-07: the cited Ref. [12] gives 620 K for CoFeMnSi, not 763 K.
- E-08 (cosmetic): Cr is at 4d in Table I, 4c in the conclusions.
- References: [21] is printed as article 08J106; the record for that work gives 08J103 [C-015]. [60] concerns BiSbTe, not Bi2Te3 [C-011].
- The introduction names temperature-dependent neutron diffraction, but only 300 K data are shown.

## 6. References

[24] supports the near-SGS prediction. [25] reports a half-metal in its abstract, against its use as support. [36] reports a transition near 40 K and favours compensated ferrimagnetism (abstract). [40] reports absent (111) and (200) XRD peaks and a half-metallic calculation (abstract). [45] supports the hierarchical reading of asymmetric cycling (abstract). [12] gives 620 K. [22] gives 1100 K for Co2FeSi. Uncited but relevant: Sasaki et al. [C-008] on memory effects without interactions.

## 7. Methods

Diffraction: the qualitative conclusion is sound; occupancies lack uncertainties and R factors. EXAFS: the fixed model does not test disorder. Magnetometry: varied and well chosen protocols, with unit and scale inconsistencies. Scaling fits: two parameters do not follow from the plots. Calculations: the refined disorder was not computed. No composition measurement or data statement.

## 8. What would settle the open questions

No Critical findings. In order:

1. EXAFS refit with path multiplicities from Table IV and alternative models (I-1).
2. Neutron + XRD joint refinement with free occupancies, uncertainties and R factors (I-1).
3. Monte Carlo on the refined occupancies (I-2).
4. Raw moments, masses and fields for Figs. 4 and 6-9.
5. A table of scaling-fit parameters; low-temperature neutron diffraction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Calculated ordered ground state | established |
| A-02: Calculated ordering temperature | established |
| B-01: Single cubic phase | established |
| B-04: Three probes show B2-like disorder | established in part |
| C-01: No ordering transition to 700 K | established |
| C-04: Glassy magnetic state | established |
| D-01: Metallic resistivity and negative Seebeck | established |
| D-02: Consistent with lost SGS | established |
| E-01: Competing couplings in B2 | established |
| E-02: Disorder suppresses order entirely | established in part |
| E-03: Strong sensitivity to disorder | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Calculated ordered ground state | 1 | Supported |  | Medium |
| A-02 | Calculated ordering temperature | 2 | Supported |  | Medium |
| A-03 | Comparison with Co-based Heuslers | 2 | Partially Supported | Minor | Medium |
| A-04 | XA disorder keeps the gapless state | 2 | Contradicted | Minor | High |
| A-05 | Moments under swap disorder | 1 | Supported |  | Medium |
| A-06 | Disordered ordering temperature | 2 | Unsupported | Minor | High |
| A-07 | Ordered-phase exchange couplings | 1 | Partially Supported | Minor | High |
| B-01 | Single cubic phase | 1 | Supported |  | High |
| B-02 | Annealing leaves properties unchanged | 1 | Cannot Evaluate | Minor | High |
| B-03 | XRD fits an Al/Mn mixed model | 1 | Supported |  | Medium |
| B-04 | Three probes show B2-like disorder | 2 | Partially Supported | Major | Medium |
| B-05 | Neutron (111) absence implies double mixing | 1 | Supported |  | High |
| B-06 | Model is 80% B2 plus 20% A2 | 1 | Contradicted | Minor | High |
| B-07 | EXAFS indicates disorder | 2 | Unsupported | Major | High |
| B-08 | Model also describes XRD | 1 | Cannot Evaluate | Minor | High |
| C-01 | No ordering transition to 700 K | 2 | Supported |  | Medium |
| C-02 | Broad anomaly and bifurcation | 1 | Supported |  | High |
| C-03 | Field dependence looks antiferromagnetic | 2 | Unsupported | Minor | Medium |
| C-04 | Glassy magnetic state | 2 | Supported |  | Medium |
| C-05 | Non-saturating low moment and hysteresis | 1 | Supported |  | High |
| C-06 | Stretched-exponential relaxation | 1 | Supported |  | Medium |
| C-07 | FC memory steps | 2 | Partially Supported | Minor | Medium |
| C-08 | ZFC memory dip | 2 | Supported |  | High |
| C-09 | Cooling cycle recovers relaxation | 2 | Supported |  | High |
| C-10 | Hierarchical over droplet | 2 | Partially Supported | Minor | Medium |
| C-11 | Magnetization values in memory runs | 1 | Partially Supported | Minor | High |
| C-12 | Field dependence of χ | 1 | Partially Supported | Minor | High |
| C-13 | ac peak position | 1 | Contradicted | Minor | High |
| C-14 | Mydosh parameter | 1 | Supported |  | Medium |
| C-15 | Power-law parameters | 2 | Contradicted | Minor | High |
| C-16 | Vogel-Fulcher ratio | 2 | Contradicted | Minor | High |
| C-17 | Cluster spin glass established | 2 | Partially Supported | Minor | Medium |
| D-01 | Metallic resistivity and negative Seebeck | 1 | Supported |  | High |
| D-02 | Consistent with lost SGS | 1 | Supported |  | Medium |
| D-03 | Transport rules out SGS | 1 | Partially Supported | Minor | Medium |
| D-04 | Thermal conductivity shows disorder | 1 | Supported |  | Medium |
| D-05 | Figure of merit | 1 | Supported |  | High |
| E-01 | Competing couplings in B2 | 2 | Supported |  | Medium |
| E-02 | Disorder suppresses order entirely | 2 | Partially Supported | Major | High |
| E-03 | Strong sensitivity to disorder | 2 | Supported |  | Medium |
| E-04 | Energy scale reduced tenfold | 2 | Partially Supported | Minor | Medium |
| E-05 | Earlier theory on NiMnCrAl | 1 | Partially Supported | Minor | Medium |
| E-06 | Prior compensated-ferrimagnet reading | 1 | Supported |  | Medium |
| E-07 | CoMnFeSi Curie temperature | 1 | Partially Supported | Minor | High |
| E-08 | Wyckoff sites in conclusions | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bainsla et al. 2015 | full_text | confirmed |
| C-002 | Nepal et al. 2022 | full_text | confirmed |
| C-003 | Ghellab et al. 2025 | abstract | confirmed |
| C-004 | Samatham et al. 2024 | abstract | confirmed |
| C-005 | Chakraborty and Nath 2026 | abstract | corrected |
| C-006 | Wurmehl et al. 2005 | full_text | confirmed |
| C-007 | Sun et al. 2003 | abstract | confirmed |
| C-008 | Sasaki et al. 2005 | full_text | confirmed |
| C-009 | periodictable 2.1.0 scattering lengths | full_text | confirmed |
| C-010 | Heusler review, arXiv:2111.14537 | full_text | confirmed |
| C-011 | Poudel et al. 2008 | abstract | confirmed |
| C-012 | Toby 2006 | abstract | confirmed |
| C-013 | Mydosh 2015 | abstract | confirmed |
| C-014 | Newville 2014 | abstract | confirmed |
| C-015 | Wurmehl et al. 2006, J. Appl. Phys. | abstract | confirmed |

## Appendix C: Limits of this review

- [25], [36], [40], [45] and C-011 to C-015 were read as abstracts only.
- Published versions of [12], [22], [24] were not opened; arXiv versions were read.
- Many background references were not checked (listed in the Phase 1 file).
- The NIST scattering-length page was blocked by the network policy; the values come from the periodictable package.
- Plot readings carry the uncertainties of the printed figures. Raw data were not available. Remarks marked as recollection in C-03, and on the general bias of mean-field T_C in A-02, were not checked against a source.
