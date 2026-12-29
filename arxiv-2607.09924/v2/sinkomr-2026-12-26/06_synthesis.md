# Review of "A d-Electron Heavy-Fermion-Like Superconductor with Frustration-Induced Flat Bands"

| | |
|---|---|
| Paper | arXiv:2607.09924v2 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Mo4PtGa17, a polar R3m compound with a breathing-pyrochlore Mo sublattice, superconducting near 0.6 K, with a Sommerfeld coefficient of 121 mJ/mol/K² per formula unit and enhanced low-temperature spin susceptibility. The structure, the bulk superconductivity, the heat-capacity data, the ferromagnetic character of the spin fluctuations and the existence of narrow Mo-4d bands near the Fermi level stand. The heavy-fermion framing, the fully gapped s-wave state and frustration as the cause of the mass enhancement are established only in part or not at all. The main reason is that the paper's own numbers give a more modest picture: γ is about 2.6 times the value from its DFT density of states, the low-temperature heat capacity falls close to T² rather than exponentially, and the absolute resistivity behind the Kadowaki–Woods ratio is uncertain, by the Hc2 slope possibly several times too high.

**In plain language.** The authors made a new metal that becomes a superconductor below about half a degree above absolute zero. Its electrons behave as somewhat heavier than a standard computer model predicts, but much of the effect is already in that model. The data do not yet show what kind of superconductor it is, or that the special lattice geometry is the reason.

## 2. What the paper establishes

- A polar trigonal structure with a breathing-pyrochlore Mo sublattice (A-01, A-02); trace impurity does not affect the bulk magnetism (A-04).
- Bulk superconductivity near 0.6 K, seen in resistance, AC response and a heat-capacity jump (D-01), with Hc2, coherence length, critical current and jump ratio consistent with the plotted data (D-02 to D-05).
- No magnetic order or conventional spin glass (B-03, B-04).
- γ ≈ 121 mJ/mol/K², unaffected by 9 T (C-01, C-03); RRR ≈ 27 (C-05).
- A linear K–χ relation with negative hyperfine coupling (E-01, G-06), and enhanced low-temperature susceptibility of ferromagnetic character (E-06, E-07).
- A zero-field coherence peak and steep drop of 1/T1 in the NQR powder data (D-07).
- In DFT: narrow Mo-4d bands and DOS peaks near EF that persist with U (F-01, F-04). Kramers nodal lines follow from the space group (F-02).

The NMR spectrum assignment, supported by calculated field gradients and the NQR lines, and the checks for impurity and spin-glass behaviour are careful pieces of the work.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mass enhancement is moderate (C-04, G-01)

Fig. 4c gives N(EF) ≈ 20 states/eV/f.u., so the band value of γ is about 47 mJ/mol/K² and γ/γband ≈ 2.6 (about 2.2–3.0 for the reading error). The large molar γ is partly a 22-atom formula unit with a high band DOS (30 mJ/mol/K² per Mo). The superconducting jump shows these quasiparticles pair, so a superconductor with moderately enhanced mass is established. Exchange enhancement of the susceptibility is much larger, about 8–10 times the band value. Resolution: state N(EF) and m*/mband, ideally from quantum oscillations.

#### I-2: The resistivity scale does not support the Kadowaki–Woods argument (C-06, C-07)

In the dirty limit the quoted ρ0 and γ imply −μ0dHc2/dT ≈ 3.5 T/K, against 0.68 T/K measured (calculation in C-06; a single-band estimate, which very unequal bands could also undercut). A geometric factor from multidomain clusters, which scales A and ρ0 alike, would explain this; the paper gives no contact geometry. ρ(300 K) ≈ 4.1 mΩ cm is high, though not decisive for a low carrier density, where saturation sets in at larger values [C-006]. If the factor is five, the ratio is near 2×10⁻⁶ rather than 10⁻⁵ μΩ cm mol² K²/mJ². The ratio also depends on carrier density and other material properties [C-003]. The T² law itself stands. Resolution: a shaped single-domain sample.

#### I-3: A full gap is not established (D-06, D-10)

Cp/T in Fig. 3d falls nearly linearly from 0.18 at 0.47 K to 0.036 J/mol/K² at 0.11 K (C ∝ T^2.1). An isotropic BCS gap would give Ces/γT ≈ 0.016 at the lowest point against about 0.31 observed. The two-gap fit needs Δ1/kBTc ≈ 0.24 and is used where T ≥ Δ1. NQR gives a single 0.60 K gap, so the two probes do not agree. The NQR data, with a coherence peak and a drop faster than line nodes give, do support an s-wave-like gap in the powder; in the heat-capacity sample, nodes, strong anisotropy or inhomogeneity remain open. Resolution: heat capacity or thermal conductivity to lower temperature with nodal and multigap comparisons.

#### I-4: Frustration as the origin, and the unique route, are proposals (F-05, G-02, G-03)

The four-band model places a flat band at −0.10 eV by nearest-neighbour interference, but with the longer-range terms it spans about 0.3 eV, is not derived from or projected onto the DFT bands, and is compared by eye. No case with the interference removed is examined, and no measurement ties mass or Tc to the flat band. A new material with narrow Mo-d bands near EF is established; that frustration causes its susceptibility and mass is not. Resolution: Wannier downfolding and a comparison compound or calculation.

## 4. Minor and cosmetic points

- Moment per Mo is 2.35/√4 = 1.17 μB, not 0.59 μB (B-01); a cluster moment is not excluded (B-02).
- At 7 K the T⁴ heat-capacity term equals the T² term (C-02).
- The Korringa α matches the 71Ga constant; with the stated 69Ga it is about 0.24, not 0.15, close to the 1/4 crossover that applies for some transferred couplings [C-007] (E-04, E-07).
- χ(T) leaves the Curie–Weiss line below, not above, 100 K, and α exceeds 1 only near 200 K (B-05).
- K0 is about 0.11 %, not 0.011 % (E-02).
- Kspin and 1/T1T stop tracking each other above 70 K (E-03); RW is 3.2 without the χ0 subtraction (E-05).
- "The only close example is Fe-based" overlooks KNi2Se2, which the introduction cites [C-001] (G-04).
- Ref. 43 is about magnetism, not superconducting gaps [C-004] (D-08).
- Disorder as the cause of the small NQR gap is untested (D-09).
- Neutron data are shown without refinement (A-03); the DFT instability argument lacks convergence detail (F-03); absence of line broadening is shown at one temperature (G-05).
- Ga6 displacement parameters do not fit the site symmetry (A-01); Fig. S2 caption says "field" for frequency; Fig. 4 caption says Ga-3p where Ga-4p is meant.
- The DFT lattice constant (8.1747 Å) differs from the refined 8.189 Å.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. 44 supports the nodal-line statement. Ref. 21 supports the structure and ferromagnetism of the analogue. Ref. 39 gives the quoted Kadowaki–Woods value but stresses its material dependence. Ref. 15 supports its use in part and counts against the "only close example" sentence. Ref. 43 does not support its use. The quoted Z benchmarks agree with ref. 32 [C-008]. The γ and A comparison values from other materials were not opened.

## 7. Methods

XRD, the K–χ analysis and the multi-probe demonstration of superconductivity are sound. Gaps: sample counts and identities, resistivity geometry, low-temperature gap analysis, the isotope behind α, sensitivity to the χ0 subtraction, a downfolded model for the flat-band origin, and no data or code statement.

## 8. What would settle the open questions

Smallest set for the Major issues (there are no Critical ones): items 1 to 3.

1. Resistivity on a single-domain shaped sample with measured geometry.
2. Heat capacity or thermal conductivity to about 50 mK.
3. N(EF) stated, with Wannier analysis of the near-EF bands.
4. Quantum oscillations or ARPES for effective masses.
5. State the isotope for 1/T1 and recompute α.
6. Refine the neutron data; deposit data and the CIF.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: noncentrosymmetric structure | established |
| A-02: breathing-pyrochlore Mo lattice | established |
| D-01: bulk superconductivity | established |
| E-07: dominant ferromagnetic fluctuations | established |
| F-01: flat bands and vHS from Mo-4d | established |
| F-02: Kramers nodal lines | established |
| F-04: robust to U | established |
| F-05: frustration as geometric origin | established in part |
| G-01: heavy-fermion-like superconductivity | established in part |
| G-02: frustration enhances DOS, susceptibility, mass | established in part |
| G-03: unique route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | noncentrosymmetric structure | 1 | Supported | none | High |
| A-02 | breathing-pyrochlore Mo sublattice | 1 | Supported | none | High |
| A-03 | phase purity from XRD and neutrons | 1 | Partially Supported | Minor | Medium |
| A-04 | trace impurity does not affect bulk magnetism | 1 | Supported | none | High |
| B-01 | moment per Mo | 2 | Contradicted | Minor | High |
| B-02 | small moment implies itinerancy | 2 | Partially Supported | Minor | Medium |
| B-03 | no long-range order | 1 | Supported | none | High |
| B-04 | spin glass excluded | 1 | Supported | none | Medium |
| B-05 | antiferromagnetic correlations above 100 K | 2 | Contradicted | Minor | High |
| C-01 | heat-capacity fit | 2 | Supported | none | High |
| C-02 | T⁴ term negligible below 7 K | 1 | Contradicted | Minor | High |
| C-03 | γ independent of field to 9 T | 1 | Supported | none | High |
| C-04 | γ shows strong correlations like heavy fermions | 3 | Partially Supported | Major | Medium |
| C-05 | metallic, RRR ~27 | 1 | Supported | none | High |
| C-06 | T² coefficient and Fermi liquid | 2 | Partially Supported | Major | Medium |
| C-07 | Kadowaki–Woods ratio | 3 | Unsupported | Major | Medium |
| D-01 | bulk superconductivity near 0.6 K | 2 | Supported | none | High |
| D-02 | Hc2(0) and Tc | 1 | Supported | none | Medium |
| D-03 | coherence length ~35 nm | 1 | Supported | none | High |
| D-04 | critical current | 1 | Supported | none | High |
| D-05 | specific-heat jump ratio | 2 | Supported | none | Medium |
| D-06 | two-gap fit shows full gap | 2 | Unsupported | Major | Medium |
| D-07 | coherence peak and activated T1 | 2 | Supported | none | Medium |
| D-08 | activated fit and reference 43 | 1 | Partially Supported | Cosmetic | High |
| D-09 | reduced gap explained by disorder | 2 | Unsupported | Minor | Medium |
| D-10 | consistent full-gap s-wave picture | 2 | Partially Supported | Major | Medium |
| E-01 | Knight shift follows susceptibility | 1 | Supported | none | High |
| E-02 | orbital shift value | 1 | Contradicted | Cosmetic | High |
| E-03 | similar temperature dependence of K and 1/T1T | 2 | Partially Supported | Minor | Medium |
| E-04 | Korringa parameter value | 2 | Contradicted | Minor | High |
| E-05 | Wilson ratio | 2 | Partially Supported | Minor | Medium |
| E-06 | Stoner Z near other nearly ferromagnetic metals | 2 | Supported | none | Medium |
| E-07 | dominant ferromagnetic fluctuations | 2 | Supported | none | Medium |
| F-01 | flat bands and van Hove features from Mo-4d | 2 | Supported | none | Medium |
| F-02 | Kramers nodal lines | 2 | Supported | none | High |
| F-03 | proximity to magnetic instability from DFT | 2 | Partially Supported | Minor | Medium |
| F-04 | features persist with U | 2 | Supported | none | High |
| F-05 | breathing pyrochlore as origin of flat band | 3 | Partially Supported | Major | Medium |
| G-01 | heavy-fermion-like superconductivity | 3 | Partially Supported | Major | Medium |
| G-02 | frustration enhances DOS, susceptibility and mass | 3 | Partially Supported | Major | Medium |
| G-03 | unique route distinct from other systems | 3 | Partially Supported | Major | Medium |
| G-04 | Fe-based as only close example | 2 | Contradicted | Minor | High |
| G-05 | no clear evidence for localized moments | 2 | Partially Supported | Minor | Medium |
| G-06 | no Knight-shift anomaly | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Neilson et al., PRB 86, 054512 (2012) | full text (preprint) | confirmed |
| C-002 | Gui et al., JACS 143, 14342 (2021) | full text (preprint) | confirmed |
| C-003 | Jacko et al., Nat. Phys. 5, 422 (2009) | full text (preprint) | confirmed |
| C-004 | Furukawa et al., PRB 110, 014439 (2024) | full text (preprint) | confirmed |
| C-005 | Xie et al., Nat. Commun. 12, 3064 (2021) | full text (preprint) | confirmed |
| C-006 | Gunnarsson et al., Rev. Mod. Phys. 75, 1085 (2003) | full text (preprint) | corrected |
| C-007 | Wiecki et al., PRL 115, 137001 (2015) | full text (preprint) | confirmed |
| C-008 | Jia et al., PRB 80, 104403 (2009) | full text (preprint) | confirmed |
| C-009 | paper ref. 8 | none | unverified |
| C-010 | paper ref. 10 | none | unverified |
| C-011 | paper ref. 12 | none | unverified |
| C-012 | paper ref. 17 | none | unverified |
| C-013 | paper ref. 26 | none | unverified |
| C-014 | paper ref. 27 | none | unverified |
| C-015 | paper ref. 28 | none | unverified |
| C-016 | paper ref. 29 | none | unverified |
| C-017 | paper ref. 30 | none | unverified |
| C-018 | paper ref. 31 | none | unverified |
| C-019 | paper ref. 33 | none | unverified |
| C-020 | paper ref. 40 | none | unverified |
| C-021 | paper ref. 41 | none | unverified |
| C-022 | paper ref. 42 | none | unverified |
| C-023 | paper ref. 45 | none | unverified |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions.
- Comparison values from refs. 8, 26–28, 40–42 and the Mo3Sb7 and Pd heat-capacity references (29, 30) were not opened; the Mo3Sb7 open copy was refused by this session's network settings. Refs. 10, 12, 17, 31, 33 and 45 were not opened either (C-009 to C-023).
- The dirty-limit slope, the hole count and Ioffe–Regel estimate, and the band susceptibility are the review's own estimates, not checked against an outside source.
- Values read from figures carry reading errors; raw data were not available.
- One model did the review; no person has checked it.
