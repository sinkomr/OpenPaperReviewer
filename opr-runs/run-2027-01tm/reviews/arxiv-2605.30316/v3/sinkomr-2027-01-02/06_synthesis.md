# Review of "Visualizing orbital magnetism in electron doped rhombohedral multilayer graphene"

| | |
|---|---|
| Paper | arXiv:2605.30316v3 |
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

The paper images the magnetization of eight rhombohedral graphene devices with a scanning nanoSQUID. The measurements of the quarter metal are strong: a sharp magnetization peak of order 10 µB per electron, and gate-history-controlled reversal imaged directly. The evidence that the superconducting state in one tetralayer device breaks time-reversal symmetry through valley polarization is also sound. Several statements go further than the data. On the trajectory where the magnetization is quantified, its value is the 1 µB per carrier expected from spin alone. The bound of 0.1 µB on the change at the superconducting transition holds on the measured trajectory, though it comes without an uncertainty analysis. The resistance-switching mechanism is demonstrated only in a metal.

**In plain language.** The authors mapped tiny magnetic fields above stacked graphene sheets. They show clearly that the electrons can make the sheet magnetic and that gate voltages can flip it. They also show that the superconducting state is magnetic in one sample. Some finer statements, such as how big the extra "orbital" magnetism is in the superconductor and why switching happens there, need more support.

## 2. What the paper establishes

- Fringe-field maps in 3, 4, 5, 6, 13 and 15 layers, with a magnetization peak at finite density (B-01, B-02, B-05).
- Valley (orbital-degree) time-reversal-symmetry breaking in the superconducting state of the 4L device (C-02, C-03, E-06), using spin-orbit locking of spins out of plane (A-02). Independent imaging of five-layer devices points the same way [39].
- Resistance classes that follow magnetic domain states in a 13-layer metal, recorded on the same sweeps (D-01), and reversal of the whole device by gate history without transport current (D-03, D-04, D-06), consistent with a double-well picture (D-05).
- No step in the magnetization visible in the two phase-diagram maps at the superconducting contour (E-01), a bound of about 0.1 µB per carrier on the change at the transition along one trajectory (E-02), and a conservative bound on superfluid stiffness (E-05).
- Position-dependent loss of the low-density magnetization in two 6-layer devices (F-01).
- Methods done well: same-sweep transport and magnetometry; shown electric-field subtraction; static nSOT heating identified and removed; a reference-independent differential check for 6L-1.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A finite orbital moment in the superconducting state is not shown quantitatively (C-01, C-05)

Along D = 1.02 V/nm the moment is 1.0 µB per carrier (Fig. 4f) and the fit of the zero-resistance image peaks at 1.0 (Fig. E2c). That is the spin moment, and page 7 says it is consistent with a vanishing orbital part. The Methods (pp. 13-14) reply that easy-axis anisotropy shows orbital magnetism even at 1 µB. It shows valley polarization [31], so symmetry breaking stands, but it gives no size for an orbital moment. One fitted image at D = 1.05 V/nm reaches 2.0 µB per carrier (Fig. E2d); if robust, it would supply the missing evidence, but it has no uncertainty and differs from the nearby trajectory without explanation. The chiral-superconductivity statement in the Discussion uses "finite orbital magnetization" as its criterion and inherits this. To resolve: m with error bars at several D in the superconducting region.

#### I-2: The switching mechanism is shown only in a metal (D-02)

Correlated resistance and magnetometry come from a 13-layer device at 350 mK with no superconductivity. In the superconducting regime, transport switching and ΔB bistability are shown separately. Ref. [39] supports domains as a source of resistive states there, but with field and current control. To resolve: simultaneous R and δB on sweeps into the zero-resistance region.

#### I-3: The model does not account for the size or the peak of the magnetization (B-03)

The 13L model (Fig. 1h) rises monotonically to 4.8×10^12 µB cm^-2 at 2.5×10^12 cm^-2, where Fig. 1d reads 25×10^12, a factor of about five (about 3.4 if 1 µB of spin per carrier is added). The D values differ, and the paper does not discuss the gap. Agreement with the ring-of-fire picture holds for the rise with density only. To resolve: the calculation along the measured trajectory, with interactions.

#### I-4: Competition with a nonmagnetic state is not established as the cause of device variation (F-03)

The position-dependent loss of low-density magnetism stands (F-01). Its link to superconductivity rests on two 6-layer devices whose hBN dielectrics are 18/19 nm and 35/42 nm thick, and on a contact dependence within 6L-2, where the superconducting contacts only "appear to" touch the magnetized half (p. 8). The within-device observation is not explained by the dielectric difference, but it is qualitative. To resolve: contact-resolved transport registered to magnetic images, or matched devices.

## 4. Minor and cosmetic points

- A-03: the square-wave heating test states no amplitude, and page 7 invokes modulation heating.
- E-02: no step fit or uncertainty on m; one position and one D. A smooth hump of about 0.2 µB per carrier just below the low-density boundary lies where valley polarization sets in.
- F-01: Methods list B∥ = 0 for the 6L-2 images (Fig. 5d,f), unlike the in-plane-field logic for a zero-signal reference; state how they are zeroed.
- A-04: seven devices stated; eight described and tabulated (cosmetic).
- A-05: Fig. E2a density 2.44×10^12 disagrees with Fig. 1; probably 1.44×10^12.
- A-06: the preparation of the Fig. 3f state in the Methods disagrees with the text and gives a D outside the 13L map.
- B-04: magnetization of order 10 µB is shown calibrated for 4, 6 and 13 layers only.
- E-03: the value of 1 µB per carrier "across the entire superconducting regime" holds along one trajectory.
- F-02: strain is not measured; it is a hypothesis.
- F-04: "fully magnetized" 4L does not cover the region of Fig. 4d.
- Text and caption give 2.3 and 2.2×10^12 cm^-2 for the Fig. 3b images; Fig. 2a field sign differs between caption and Methods; the Fig. E2 caption points to "Fig. 2f" for 13L data; Ref. [9] is printed with volume 2010 (it is 82).

## 6. References

[2], [5], [13], [17], [25], [31] and [39] support their uses. [29], cited for ubiquitous switching in quarter metals, concerns hole-doped superconductivity; its preprint has no such report and the published version was not opened. The statement itself holds on [2] and [39]. Refs. [1] and [31] carry published corrections, whose content was not read.

## 7. Methods

Gate-modulated magnetometry is sound for the large signals. The conversion from fringe field to magnetization has no stated uncertainty. Spin and orbital parts are separated by symmetry, which shows valley polarization but not the size of an orbital moment. Static heating is controlled well; modulation heating less so. Data and code are available on request only.

## 8. What would settle the open questions

1. m(n_e) with an error budget at several D across both superconducting boundaries (I-1, E-02).
2. Simultaneous resistance and δB in the zero-resistance region (I-2).
3. The model along the measured trajectory, with exchange (I-3).
4. Contact-resolved transport with images, or matched devices (I-4).
5. Square-wave transport test at the largest swing; differential maps of 6L-2; deposition of data.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: magnetization mapped in 3-15 layers | established |
| B-02: peak at finite density | established |
| B-03: consistent with ring of fire | established in part |
| C-01: finite orbital moment in superconductor | established in part |
| C-02: orbital time-reversal-symmetry breaking | established |
| D-02: switching from gate-driven reversal, metal and superconductor | established in part |
| D-03: control across the device | established |
| E-02: condensation magnetization below 0.1 µB | established |
| F-01: inhomogeneity specific to superconducting-state magnetism | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fringe field proportional to magnetization | 1 | Supported | none | High |
| A-02 | Spin moments pinned out of plane | 2 | Supported | none | Medium |
| A-03 | Superconductivity unaffected by the square wave | 2 | Partially Supported | Minor | Medium |
| A-04 | Number of devices | 1 | Contradicted | Cosmetic | High |
| A-05 | Density of the 6L fit in Fig. E2a | 1 | Contradicted | Minor | Medium |
| A-06 | Preparation of the Fig. 3f state | 1 | Partially Supported | Minor | Medium |
| B-01 | Magnetization mapped in 3-15 layers | 2 | Supported | none | High |
| B-02 | Magnetization peaks at finite density | 2 | Supported | none | High |
| B-03 | Peak consistent with the ring of fire | 2 | Partially Supported | Major | Medium |
| B-04 | Bulk magnetization of order 10 µB in all layers | 2 | Partially Supported | Minor | High |
| B-05 | Drop at low density | 1 | Supported | none | High |
| B-06 | Model contributions rise at high density | 1 | Supported | none | High |
| B-07 | Fall after the peak from leaving the quarter metal | 1 | Supported | none | Medium |
| C-01 | Finite orbital moment in the superconducting state | 3 | Partially Supported | Major | Medium |
| C-02 | Orbital time-reversal-symmetry breaking | 3 | Supported | none | Medium |
| C-03 | Fringe field above and below Tc | 2 | Supported | none | High |
| C-04 | Out-of-plane fit in the quarter metal | 2 | Supported | none | Medium |
| C-05 | Chiral superconductivity under an inclusive definition | 3 | Partially Supported | Major | Medium |
| D-01 | Resistance classes follow local magnetization | 2 | Supported | none | High |
| D-02 | Switching in metal and superconductor comes from gate-driven reversal | 2 | Partially Supported | Major | High |
| D-03 | Gate control of magnetization across the device | 2 | Supported | none | High |
| D-04 | Reversed states are equal and opposite | 1 | Supported | none | High |
| D-05 | Double-well mechanism | 2 | Supported | none | Medium |
| D-06 | Generic across layer numbers | 2 | Supported | none | Medium |
| D-07 | First real-space imaging of the phenomenon | 2 | Supported | none | Low |
| D-08 | Switching is ubiquitous in published data | 1 | Supported | none | Medium |
| E-01 | No magnetic signature at superconducting onset in the maps | 2 | Supported | none | Medium |
| E-02 | Bound of 0.1 µB per carrier | 3 | Supported | none | Medium |
| E-03 | m equals 1 µB across the superconducting regime | 2 | Partially Supported | Minor | Medium |
| E-04 | Vanishing orbital part with spin locked to valley | 2 | Supported | none | Medium |
| E-05 | Bound on superfluid stiffness | 2 | Supported | none | Medium |
| E-06 | Bistability indicates two degenerate magnetic states | 2 | Supported | none | Medium |
| F-01 | Inhomogeneity specific to the superconducting-state magnetism | 2 | Supported | none | Medium |
| F-02 | Strain as the origin | 2 | Unsupported | Minor | High |
| F-03 | Device variation from competing ground states | 2 | Partially Supported | Major | Medium |
| F-04 | 4L fully magnetized where superconducting | 2 | Partially Supported | Minor | Medium |
| F-05 | Reduced extent not from conventional domains | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Han et al., Signatures of chiral superconductivity in rhombohedral graphene, Nature (2025) | full_text | confirmed |
| C-002 | S. Dutta et al., Reconfigurable chiral superconductivity (2026) | full_text | confirmed |
| C-003 | H. Zhou et al., Half- and quarter-metals in rhombohedral trilayer graphene, Nature 598, 429 (2021) | abstract | confirmed |
| C-004 | F. Zhang et al., Spontaneous quantum Hall states in chirally stacked few-layer graphene systems, Phys. Rev. Lett. 106, 156801 (2011) | abstract | confirmed |
| C-005 | A. S. Patri and M. Franz, Family of multilayer graphene superconductors with tunable chirality, Phys. Rev. B 112, 214505 (2025) | abstract | confirmed |
| C-006 | H. Polshyn et al., Electrical switching of magnetic order in an orbital Chern insulator, Nature 588, 66 (2020) | abstract | confirmed |
| C-007 | J. Zhu, J.-J. Su, A. H. MacDonald, Voltage-controlled magnetic reversal in orbital Chern insulators, Phys. Rev. Lett. 125, 227702 (2020) | abstract | confirmed |
| C-008 | C. Kallin and J. Berlinsky, Chiral superconductors, Rep. Prog. Phys. 79, 054502 (2016) | abstract | confirmed |
| C-009 | R. Zhang et al., Imaging the Meissner effect and local superfluid stiffness in a graphene superconductor (2026) | full_text | confirmed |
| C-010 | M. Bocarsly et al., Electrically controllable valence-conduction band reversals in helical trilayer graphene (2026) | full_text | confirmed |
| C-011 | M. Geier, M. Davydova, L. Fu, Chiral and topological superconductivity in isospin polarized multilayer graphene, Nature Communications (2025) | abstract | confirmed |
| C-012 | M. Das and C. Huang, Unconventional metallic ferromagnetism in rhombohedral trilayer graphene (2023) | abstract | confirmed |
| C-013 | J. Zhu and C. Huang, Microscopic origin of orbital magnetization in chiral superconductors (2026) | full_text | confirmed |
| C-014 | T. Arp et al., Intervalley coherence and intrinsic spin-orbit coupling in rhombohedral trilayer graphene, Nature Physics 20, 1413 (2024) | full_text | confirmed |
| C-015 | H. Zhou, T. Xie, T. Taniguchi, K. Watanabe, A. F. Young, Superconductivity in rhombohedral trilayer graphene, Nature 598, 434 (2021) | full_text | confirmed |
| C-017 | D. Xiao, M.-C. Chang, Q. Niu, Berry phase effects on electronic properties, Rev. Mod. Phys. 82, 1959 (2010) | abstract | confirmed |
| C-018 | C. L. Patterson et al., Superconductivity and spin canting in spin-orbit-coupled trilayer graphene, Nature 641, 632 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data and code were not available; values were read or digitized from figures.
- References read as preprints: [2], [13], [29], [31] and others; published versions not opened.
- Several sources were read at abstract level only (Appendix B).
- Background references of the paper were not checked. Refs. [27] and [36]-[38] were not opened; F-03 leaves the contact dependence of [27] unassessed.
- The priority claim D-07 was checked by a limited search.
