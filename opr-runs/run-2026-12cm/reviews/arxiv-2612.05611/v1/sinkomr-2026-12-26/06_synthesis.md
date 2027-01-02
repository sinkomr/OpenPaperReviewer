# Review of "Magnetic and Electronic Properties of ferromagnetic C15 Laves phases SmX2 (X = Rh, Ir) with a Pyrochlore Lattice"

| | |
|---|---|
| Paper | arXiv:2612.05611v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that polycrystalline SmRh2 and SmIr2 are C15 ferromagnets and supports this with XRD, magnetometry, resistivity, heat capacity, XPS and DFT+U. The experimental core holds: both compounds form in the C15 structure and have a bulk transition into a state with a spontaneous moment, near 21 K and 36 K. Several statements built on that core do not hold as written. The abstract calls the kagome-derived network magnetic, although it is the Rh/Ir sublattice, which the paper's own calculation finds essentially non-magnetic. It says the calculations accurately reproduce the measured moments, although they give 0.76 and 0.52 muB against 0.33 muB measured. It says J acts through enhanced spin polarization, although the tables show the spin moment falling as J rises. The SmIr2 effective moment is also well below the free-ion value it is said to match. The most important reason for caution is that the abstract's account of the calculations does not agree with the paper's own figures and tables.

**In plain language.** The two materials do become magnet-like when cooled, and the measurements show that well. The computer modelling does not match the experiments as closely as the summary says. One explanation of how the model works is the reverse of what the paper's tables show. These can be fixed by rewording and some added analysis.

## 2. What the paper establishes

- Both compounds crystallize in C15 with a few per cent or less of Sm2O3 (A-02).
- Both order in bulk, with hysteresis, remanence, Arrott curvature, resistivity kinks and large heat-capacity anomalies (B-01, B-11, D-01, D-02).
- Above TC the susceptibility is well described by modified Curie-Weiss forms with positive Curie-Weiss temperatures (C-01, B-06), and ZFC/FC curves split at low field (B-05).
- Within the DFT+U scheme used, J strongly changes the net Sm moment (E-03); the full U-J tables are given, which lets a reader test the conclusions. 4f states contribute little at the Fermi level (E-08), and N(EF) is larger for SmIr2 (E-06, F-01). The SmIr2 anisotropy inference is suitably cautious (B-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The kagome-derived network is not the magnetic one (A-01)

Sm occupies the 8a (diamond) sites; the corner-sharing tetrahedra are Rh or Ir (p. 3). Page 9 and Tables S2-S3 put the whole moment on Sm. The compounds contain a pyrochlore network of transition-metal atoms, not a kagome-derived magnetic network. Rewording resolves it, unless a sizeable Rh/Ir moment can be shown.

#### I-2: Calculated and measured results are said to agree more closely than they do (E-01)

Ordered moments: 0.76 and 0.52 muB calculated, 0.33 muB measured at 5 T in both (p. 9, Fig. 3). Spectra: the convoluted DOS misses much of the XPS weight between about -9 and -5 eV for SmRh2 (Fig. 7a); SmIr2 is closer but not quantitative (Fig. 8a). The body says the moments are larger than measured, the SmRh2 agreement worse, and that room-temperature spectra are compared with a ferromagnetic calculation; the abstract says "accurately reproduce" and the conclusions say the moments are consistent with the measurements. What stands: a strongly spin-orbit-compensated Sm moment below 1 muB and a d-band of about the right width.

#### I-3: The stated mechanism is the reverse of the tables (E-04)

For SmIr2 at U = 6.5 eV the spin moment falls from 5.00 to 3.64 muB as J goes from 0.25 to 1.25 eV while the orbital moment grows from -2.52 to -3.12 muB (Table S2); In SmRh2 the spin moment also falls (4.94 to 4.07 muB at U = 5.5 eV, J = 0.75 to 1.25 eV, Table S3), though the orbital moment is not monotonic. The exception is the quenched J = 0.5 eV solution, which the paper calls metastable. J does control the net moment, but not through a larger spin polarization.

#### I-4: The SmIr2 moment is not shown to match Sm3+ (C-02)

The free-ion ground-multiplet value is 0.845 muB. SmRh2 (0.77(4), 0.805) is compatible; SmIr2 (0.56(5), 0.607) is about 30 % low. Crystal fields can reduce Sm moments [C-002, abstract only], but none is fitted here. A crystal-field analysis or a valence measurement would settle it.

## 4. Minor and cosmetic points

- TC = 21.3 K for SmRh2 comes from no single method; values run 20 to 22.5 K and no uncertainty is given (B-02).
- SmRh2 1 T susceptibility near TC lies about 1 K above the Arrott isotherms taken at the same field; SmIr2 agrees within 0.25 K (B-03).
- Reference [50], cited for earlier TC of these compounds, is a study of SmRu2 (B-04; abstract read).
- The free-ion 6H7/2 moment is 3.28 muB, not 2.58; with the degeneracy factor of Eq. 2 the comparison value is 3.78 muB (C-04).
- Curie constant of SmRh2 is 0.074(9) in the text and 0.079(4) in Fig. S1; the SmIr2 moment uncertainty does not follow from C (C-03).
- M(H) of SmRh2 at 25 K is curved, not linear (B-10). "Soft" is applied to coercivities of 0.15 and 0.36 T (B-08). The SmIr2 loop is not closed by 5 T (B-07).
- S_mag decreases above about 60 K, so the background is not reliable (D-08); gamma is not determined and for SmRh2 lies below the calculated band value, reading p. 9's "unit cell" as the two-formula-unit primitive cell (D-07).
- The low-temperature upturn is unlikely to be a crystal-field Schottky term; a nuclear term estimated here is about 100 times too small (D-05). The 4 K anomaly has no in-field data shown (D-06).
- Magnetoresistance is "weaker" in SmIr2 only fractionally (D-03); only one non-zero field per compound in Cp (D-04).
- U is not fixed by a stated criterion, XPS specimen state is not given and the promised carbon-tape spectra are missing (E-02). The Rh-Ir moment difference vanishes at a common U = 5.5 eV (E-05). Flat bands are assigned to 4f without orbital weights (E-07).
- Le Bail and Rietveld are both named (A-03); Table S1 gives Z = 3 instead of 8 (A-04); reference [48] has a placeholder link.
- Not judged: the SmRh2 literature lattice constant (A-05) and the absence of any bulk SmIr2 lattice constant (A-06).

## 6. References

[50] does not support its use. [49] supports the structure type for nanoparticles; its supplement was not read. [37] and [66] were read as abstracts only and [57] does not show the cited expression in its abstract. [8] and [64] could not be read. [19], whose abstract reports Curie points of MIr2 Laves phases, was read as an abstract only and may bear on the novelty statement A-06. See `04_references/`.

## 7. Methods

Sound: several independent probes of the transition; a tabulated U-J scan. Gaps: no fit ranges for the susceptibility; heat-capacity background not constrained; XPS surface treatment and DFT numerical settings (k-mesh, cutoff, sphere radii, magnetization direction) not stated; data on request only.

## 8. What would settle the open questions

1. Reword the three calculation and structure statements (I-1 to I-3); no new data needed.
2. Crystal-field fit and fit-range study for SmIr2, or XAS for the valence (I-4).
3. Slow-sweep M(T) of SmRh2 and TC values with uncertainties.
4. Heat capacity with a La analogue and to lower temperature in field.
5. Clean-surface photoemission with carbon-tape background and calculated spectra at several U.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: kagome-derived magnetic network | established in part |
| B-01: bulk ferromagnetic ordering | established |
| C-01: modified Curie-Weiss, positive theta | established |
| C-02: moments consistent with Sm3+ | established in part |
| E-01: DFT accurately reproduces electronic structure and moments | established in part |
| E-03: J strongly controls the moment | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Kagome-derived magnetic network | 2 | Partially Supported | Major | High |
| A-02 | Phase and structure | 1 | Supported | none | High |
| A-03 | Refinement method | 1 | Partially Supported | Minor | High |
| A-04 | Formula units per cell | 1 | Contradicted | Cosmetic | High |
| A-05 | Lattice constant agreement | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | No bulk SmIr2 lattice constant | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Ferromagnetic order near 21 and 36 K | 2 | Supported | none | High |
| B-02 | Transition temperatures from four probes | 1 | Partially Supported | Minor | High |
| B-03 | d chi/dT transition temperatures | 1 | Partially Supported | Minor | High |
| B-04 | Agreement with earlier TC | 1 | Partially Supported | Minor | Medium |
| B-05 | ZFC-FC bifurcation | 1 | Supported | none | High |
| B-06 | Positive Curie-Weiss temperatures | 1 | Supported | none | High |
| B-07 | Coercive fields | 1 | Partially Supported | Minor | Medium |
| B-08 | Soft magnetic behaviour | 1 | Unsupported | Minor | Medium |
| B-09 | Larger anisotropy in SmIr2 | 1 | Supported | none | Medium |
| B-10 | Linear M(H) above TC | 1 | Contradicted | Minor | High |
| B-11 | Arrott TC ranges | 1 | Supported | none | High |
| C-01 | Modified Curie-Weiss behaviour | 1 | Supported | none | High |
| C-02 | Moments consistent with Sm3+ | 2 | Partially Supported | Major | Medium |
| C-03 | Conventional fit moments | 1 | Partially Supported | Minor | High |
| C-04 | Excited multiplet against free ion | 1 | Contradicted | Minor | High |
| C-05 | Saturation suppression mechanism | 2 | Partially Supported | Minor | Medium |
| D-01 | Metallic resistivity | 1 | Supported | none | High |
| D-02 | Resistivity transition temperatures | 1 | Supported | none | Medium |
| D-03 | Weaker magnetoresistance in SmIr2 | 1 | Partially Supported | Minor | Medium |
| D-04 | Field dependence of the Cp anomaly | 1 | Partially Supported | Minor | High |
| D-05 | Origin of the low-T upturn | 2 | Unsupported | Minor | Medium |
| D-06 | Sm2O3 and the 4 K anomaly | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | Debye and Sommerfeld values | 2 | Unsupported | Minor | Medium |
| D-08 | Magnetic entropy near R ln 6 | 2 | Unsupported | Minor | High |
| E-01 | DFT reproduces structure and moments | 2 | Partially Supported | Major | High |
| E-02 | Choice of U and J | 2 | Partially Supported | Minor | Medium |
| E-03 | J controls the moment | 2 | Supported | none | High |
| E-04 | Mechanism: enhanced spin polarization | 2 | Contradicted | Major | High |
| E-05 | Rh moment larger than Ir | 2 | Partially Supported | Minor | High |
| E-06 | Fermi-level environment | 1 | Supported | none | Medium |
| E-07 | Flat bands from 4f | 1 | Unsupported | Minor | Medium |
| E-08 | Small 4f weight at EF | 1 | Supported | none | High |
| F-01 | N(EF), RKKY and TC | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. S. Arrott, Criterion for Ferromagnetism from Observations of Magnetic Isotherms, Physical Review 108, 1394 (1957) | abstract | confirmed |
| C-002 | K. H. J. Buschow, A. M. van Diepen, H. W. de Wijn, Moment Reduction in Magnetically Ordered Samarium Intermetallics, Physical Review B 8, 5134 (1973) | abstract | confirmed |
| C-003 | H. J. Gotsis, I. I. Mazin, Ferromagnetism and spin-orbital compensation in Sm intermetallics, Physical Review B 68, 224427 (2003) | abstract | confirmed |
| C-004 | Y. Amakai, M. Sato, S. Murayama, N. Momono, H. Takano, Magnetic properties of C15 the laves-phase compound SmRu2, Journal of the Korean Physical Society 63, 377 (2013) | abstract | confirmed |
| C-005 | S. Zhang et al., Laves phase Ir2Sm intermetallic nanoparticles as a highly active electrocatalyst for acidic oxygen evolution reaction, Chemical Science 14, 5887 (2023) | full_text | confirmed |
| C-006 | R. P. Elliott, Laves phases of the rare earths with transition elements, IIT Research Institute report to the US Atomic Energy Commission | full_text | confirmed |
| C-007 | V. B. Compton, B. T. Matthias, Laves phase compounds of rare earths and hafnium with noble metals, Acta Crystallographica 12, 651 (1959) | metadata | unverified |
| C-008 | M. Mitric et al., Magnetic properties of trivalent Sm ions in SmxY2-xO3, Journal of Alloys and Compounds 485, 473 (2009) | metadata | unverified |
| C-009 | J. Y. Kim et al., Magnetic anisotropy and magnon gap state of SmB4 single crystal, Journal of Applied Physics 107, 09E111 (2010) | abstract | unverified |
| C-010 | R. M. Bozorth et al., Magnetization of Compounds of Rare Earths with Platinum Metals, Physical Review 115, 1595 (1959) | abstract | confirmed |
| C-011 | B. Mondal et al., Long-range ferromagnetic ordering and universality class analysis of polymorphic SmIr3, Journal of Magnetism and Magnetic Materials 655, 174348 (2026) | metadata | unverified |
| C-012 | J. Pospíšil et al., SmPd2Al3 magnetometry and neutron diffraction, Physical Review B 87, 214405 (2013) | abstract | confirmed |
| C-013 | J. G. Checkelsky et al., Flat bands, strange metals and the Kondo effect, Nature Reviews Materials 9, 509 (2024) | metadata | unverified |
| C-014 | IEC 60404-1, Magnetic materials, Part 1: Classification | none | unverified |

## Appendix C: Limits of this review

- Compton and Matthias (1959) and Mitric et al. (2009) could not be read (publisher refused; no open copy found). Buschow et al., Gotsis and Mazin, Amakai et al., Arrott, Kim et al. and Bozorth et al. were read as abstracts only.
- References without a printed identifier that are background were not checked.
- Data points were recovered from the vector figures and read from insets; raw data were not available. No calculation was rerun.
- The soft-magnet threshold (IEC 60404-1, not opened) and the nuclear-moment constants used in one estimate are not verified.
- [65] and [67] were checked as records only; no finding rests on them.
