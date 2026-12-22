# Review of "Observation of Magnetic-Anisotropy Crossover and High-Temperature Skyrmions in the Dirac Magnet Fe3Ge with a Distorted Kagome Lattice"

| | |
|---|---|
| Paper | arXiv:2609.10081v1 (journal version Advanced Science 2026, doi:10.1002/advs.77344); supporting information and movie taken from the journal version |
| Notices on the paper | none found on arXiv or in Crossref (publisher page not reachable) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports characterization, transport, magnetometry, band calculations and Lorentz TEM on Fe3Ge. The easy-plane to easy-axis reorientation (D-03) and Bloch-type skyrmion bubbles in a lamella at 420 K (F-05) are supported. The topological Hall effect attributed to noncoplanar spins (E-02) is not established: the signal is the difference between a Hall curve and a magnetization curve that saturate at very different fields, and the paper does not show they share a specimen geometry. The 375-650 K skyrmion window (F-10) is shown only in part, and the conductivity of 380 Ω-1 cm-1 (B-03) does not recompute from the plotted resistivities.

**In plain language.** The authors looked at tiny magnetic whirls in an iron-germanium crystal. Such whirls are seen clearly at one elevated temperature; the claim that they exist from 375 to 650 K is much less firmly shown. An electrical signature that the paper reads as a sign of twisted magnetism could largely come from comparing two measurements that do not match in sample shape.

## 2. What the paper establishes

- Well-characterized flux-grown single crystals of hexagonal Fe3Ge (A-01 to A-03), metallic with a resistivity ratio near 18 (B-02).
- Soft ferromagnetism, in-plane isotropy and a plane-to-axis reorientation near 375 K in agreement with earlier work (D-01 to D-03); T_C near 650 K (F-04).
- A negative transverse magnetoresistance and a longitudinal peak that tracks saturation, explained by AMR, with magnetoresistance and magnetization compared on matched geometries (B-06 to B-08).
- Calculated bands whose spin-direction dependence agrees with published photoemission (C-01, C-02).
- Zero-field vortices below T_SR, stripe domains above it, and, at 420 K under about 1 T, skyrmion bubbles of both helicities next to trivial bubbles (F-01 to F-03, F-05, F-07, F-08). The full 420 K field series is shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The topological Hall effect is not shown to be topological (E-01, E-02, E-03, E-04)

At 300 K (Fig. S3a) rho_xz rises to a knee near 1.5 T while the M(H) used to model the anomalous term is about 90 % saturated by 0.6 T. The residual, 1.0 µΩ cm of a 1.9 µΩ cm total, is that difference. μ0 Ms is about 1.38 T, so an in-plane field saturates a soft easy-plane specimen near 0.58 T for N = 0.42 and near 1.4 T for N close to 1. The residual is also 0.45-0.53 of the anomalous signal from 150 to 300 K although the anisotropy changes severalfold. A mismatch of demagnetizing field between the two measurements would produce both features and much of the signal. It may not produce all of it: the Hall curve extrapolates to saturation near 1.55 T, somewhat above the 1.34 T that even a factor of 1 allows, and whatever remains (about 0.3 µΩ cm at most on this estimate) is not shown to come from noncoplanar spins. The supporting information's statement that transport and magnetization used identically shaped samples appears in the magnetoresistance discussion and gives no dimensions for the Hall specimen. A related study of Fe3Ge (C-001) reports a similar signal and states that both measurements used the exact same crystal; the reviewed paper does not say so for Fig. S3, and if it is so, the large saturation difference needs a shown explanation. Incomplete saturation at 0.6 T does not indicate noncoplanar spins (E-01), and the temperature trend and the account of the Nernst effect rest on the same signal (E-03, E-04). This is a finding of "not established", with Medium confidence, not a demonstration that no such effect exists.

### 3.2 Major

#### I-2: The skyrmion temperature window and its ranking (F-10, G-02, G-01)

Field series and induction maps exist only at 420 K. Markers at 470-570 K in Fig. 5a have no field series shown, the 700 mT heating frames carry no temperature, and nothing shows skyrmions near 375 or 650 K (at 650 K no magnetic contrast remains). The claimed 275 K would exceed most listed hosts, though the paper lists 540 K for Fe3Sn2 (Table S4); the comparison stands only as far as the window does. The in-field vortex region below T_SR in the phase diagram is not imaged.

#### I-3: Anomalous Hall conductivity value and mechanism (B-03, B-05)

From Fig. S2a and S2d, 1.90e-6 Ω cm / (96e-6 x 43e-6 Ω² cm²) = 460 Ω-1 cm-1 at 300 K, not 385; Fig. S2e uses rho_zz rho_xx = 4.95e3 µΩ² cm² where the curves give 4.13e3. The intrinsic mechanism is plausible, but sigma_A changes from 230 to 390 with temperature, and a cited study reports a skew-scattering part (C-002).

## 4. Minor and cosmetic points

- A-04: refined coordinates give Fe-Fe distances of 2.541 and 2.640 Å, not 2.497 and 2.672 Å.
- C-03: the Hall component compared for two moment directions vanishes by symmetry for one of them.
- D-04, D-05: the M(T) feature is weak, and only one temperature above T_SR was measured by M-H.
- D-06: the Keff integral as written has the opposite sign to the stated convention.
- D-07: a 2 K value is quoted; the data start at 50 K.
- D-08: Keff at 400 K (0.36e5 J/m3) is a small residue of a 2.1e5 demagnetization correction and has no uncertainty.
- D-09: Fig. 3 caption swaps panels b and c. D-10: a bar in Fig. 3h reads Mn5Si3 for Mn5Ge3.
- F-06: equal helicity population is asserted without counts. F-09: "0.1 T" should evidently be about 1.1 T.
- F-11: robustness after nucleation is not tested. F-12: the lamella is several micrometres wide, not a 2 µm square.
- G-05: "promising platform" has no testable criterion.

## 6. References

[26], [28], [25], [29], [15], [49] support their use. [27], [30], [36], [37] support it in part; [30] reports its largest Hall residual above the reorientation temperature, in polycrystalline ribbon. The temperature range attributed to [16] could not be checked from its abstract. A correction notice exists for [29] (content not read), and for [17] and [20], which support background only. One year differs from the record ([44]).

## 7. Methods

Sample characterization is thorough and the 420 K imaging series is well documented. The gaps are: magnetometry and Hall data not tied to one specimen geometry; demagnetizing factors estimated without sensitivity; LTEM identification at a single temperature; no uncertainties, specimen counts or deposited data.

## 8. What would settle the open questions

1. (Resolves the Critical finding) M(H) and rho_xz(H) on the same Hall specimen and orientation, with dimensions, and a repeat on a specimen of different aspect ratio.
2. Field series with identified skyrmions and TIE maps from just above T_SR to near T_C.
3. A table of rho_xx, rho_zz, rho_A and sigma_A for the specimens used.
4. Demagnetization factors from measured dimensions, Keff uncertainties and M-H at more temperatures above T_SR.
5. Helicity and object counts; corrected numbers and labels.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-05: skyrmions observed in Fe3Ge | established |
| F-04: T_C about 650 K | established |
| D-03: reorientation near 375 K | established |
| B-03: AHC about 380 Ω-1 cm-1 | established in part |
| B-05: intrinsic origin | established in part |
| E-02: large THE from noncoplanar spins | not established |
| F-10: window 375-650 K | established in part |
| G-02: window far exceeds most hosts | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stoichiometry | 1 | Supported | none | Medium |
| A-02 | Homogeneity | 1 | Supported | none | Medium |
| A-03 | Structure and crystal quality | 1 | Supported | none | High |
| A-04 | Fe-Fe distances | 1 | Contradicted | Minor | High |
| B-01 | Low-T resistivity | 1 | Supported | none | Medium |
| B-02 | Residual resistivity ratio | 1 | Supported | none | High |
| B-03 | Value of the anomalous Hall conductivity | 1 | Partially Supported | Major | Medium |
| B-04 | Comparison with kagome magnets | 1 | Supported | none | Low |
| B-05 | Intrinsic mechanism | 1 | Partially Supported | Major | Medium |
| B-06 | Transverse magnetoresistance | 1 | Supported | none | High |
| B-07 | MR peak and saturation field | 1 | Supported | none | Medium |
| B-08 | AMR origin of the MR peak | 1 | Supported | none | Medium |
| C-01 | In-plane band structures | 1 | Supported | none | Medium |
| C-02 | Spin-direction dependence of Dirac gaps | 2 | Supported | none | Medium |
| C-03 | Calculated Hall component for two spin directions | 1 | Partially Supported | Minor | Medium |
| D-01 | Soft ferromagnetism | 1 | Supported | none | High |
| D-02 | In-plane isotropy | 1 | Supported | none | High |
| D-03 | Spin reorientation and crossover | 1 | Supported | none | Medium |
| D-04 | Downturn in M(T) | 1 | Partially Supported | Minor | Medium |
| D-05 | Demonstration of the reorientation from M-H | 1 | Partially Supported | Minor | High |
| D-06 | Sign convention of Keff | 1 | Contradicted | Minor | High |
| D-07 | Keff at 2 K | 1 | Unsupported | Minor | High |
| D-08 | Keff at 400 K | 1 | Partially Supported | Minor | Medium |
| D-09 | Panel order in the Fig. 3 caption | 1 | Contradicted | Cosmetic | High |
| D-10 | Anisotropy tunability compared with other magnets | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Residual non-collinearity from the 90 % saturation | 2 | Unsupported | Major | Medium |
| E-02 | Large topological Hall effect from noncoplanar spins | 2 | Unsupported | Critical | Medium |
| E-03 | Temperature dependence of the THE explained by anisotropy | 2 | Unsupported | Major | Medium |
| E-04 | Accounting for THE and Nernst effect | 2 | Unsupported | Major | Medium |
| F-01 | Vortices below T_SR | 1 | Supported | none | Medium |
| F-02 | Stripe domains and easy axis above T_SR | 1 | Supported | none | High |
| F-03 | Bloch character | 1 | Supported | none | Medium |
| F-04 | Curie temperature | 1 | Supported | none | Medium |
| F-05 | Observation of skyrmions | 2 | Supported | none | Medium |
| F-06 | Equal helicity population | 2 | Unsupported | Minor | High |
| F-07 | Skyrmion diameter | 1 | Supported | none | Medium |
| F-08 | Dipolar stabilization | 2 | Supported | none | Medium |
| F-09 | Field above which only skyrmions remain | 1 | Contradicted | Minor | High |
| F-10 | Skyrmion window 375-650 K | 2 | Partially Supported | Major | Medium |
| F-11 | Robustness after nucleation | 2 | Unsupported | Minor | Medium |
| F-12 | Lamella geometry | 1 | Contradicted | Minor | High |
| G-01 | Magnetic phase diagram | 2 | Partially Supported | Major | Medium |
| G-02 | Window exceeds most hosts | 2 | Partially Supported | Major | Medium |
| G-03 | High Curie temperature among hosts | 1 | Supported | none | Low |
| G-04 | Effect of substitution | 1 | Supported | none | Medium |
| G-05 | Platform for applications | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., Large Anomalous and Topological Hall Effect and Nernst Effect in a Dirac Kagome Magnet Fe3Ge, Advanced Functional Materials (2025); preprint arXiv:2509.18590 | full_text | confirmed |
| C-002 | Ghosh et al., Spin-reorientation-driven temperature-dependent intrinsic anomalous Hall conductivity observed in Fe3Ge, Phys. Rev. Materials 9, 084201 (2025); preprint arXiv:2507.12777 | full_text | confirmed |
| C-003 | Zhang et al., Large topological Hall effect arising from spin reorientation in kagome magnet Fe3Ge, arXiv:2403.17354 (2024) | full_text | confirmed |
| C-004 | Li et al., Giant Anomalous Hall Effect in Kagome Nodal Surface Semimetal Fe3Ge, arXiv:2501.15424 (2025) | full_text | confirmed |
| C-005 | Albertini et al., Magnetocrystalline anisotropy of Fe3Ge single crystal: effect of pressure and Mn substitution for Fe, J. Appl. Phys. 96, 2110 (2004) | abstract | confirmed |
| C-006 | Drijver, Sinnema and van der Woude, Magnetic properties of hexagonal and cubic Fe3Ge, J. Phys. F 6, 2165 (1976) | abstract | confirmed |
| C-007 | Lou et al., Orbital-selective effect of spin reorientation on the Dirac fermions in a non-charge-ordered kagome ferromagnet Fe3Ge, Nat. Commun. 15, 9823 (2024) | full_text | confirmed |
| C-008 | Li et al., Anomalous Hall effect dominated by intrinsic mechanism in Fe3Ge with hexagonal DO19 Kagome lattice and cubic DO3 structure, Appl. Phys. Lett. 122 (2023) | abstract | confirmed |
| C-009 | Kimbell et al., Challenges in identifying chiral spin textures via the topological Hall effect, Communications Materials 3, 19 (2022) | abstract | corrected |
| C-010 | Hou et al., Observation of various and spontaneous magnetic skyrmionic bubbles at room temperature in a frustrated kagome magnet with uniaxial magnetic anisotropy, Adv. Mater. 29, 1701144 (2017) | abstract | corrected |
| C-011 | Wang et al., A centrosymmetric hexagonal magnet with superstable biskyrmion magnetic nanodomains in a wide temperature range of 100-340 K, Adv. Mater. 28, 6887 (2016) | abstract | confirmed |
| C-012 | McGuire et al., Tuning magnetocrystalline anisotropy by cobalt alloying in hexagonal Fe3Ge, Sci. Rep. 8, 14206 (2018) | full_text | confirmed |
| C-013 | Nakatsuji, Kiyohara and Higo, Large anomalous Hall effect in a non-collinear antiferromagnet at room temperature, Nature 527, 212 (2015) | metadata | unverified |
| C-014 | Kiyohara, Tomita and Nakatsuji, Giant anomalous Hall effect in the chiral antiferromagnet Mn3Ge, Phys. Rev. Applied 5, 064009 (2016) | metadata | unverified |
| C-015 | Wang et al., Anomalous Hall effect in a ferromagnetic Fe3Sn2 single crystal with a geometrically frustrated Fe bilayer kagome lattice, Phys. Rev. B 94, 075135 (2016) | metadata | unverified |

## Appendix C: Limits of this review

- Publisher pages were not reachable. Supporting information and movie came from Europe PMC (journal version), reviewed with the arXiv v1 text.
- Several sources were read at abstract level or in relevant sections only. Every source the findings rest on was opened; the paper's other references were checked by record only and nothing here rests on their content. The comparison values for Mn3Sn, Mn3Ge and Fe3Sn2 in B-04 rest on recollection.
- Raw data are not available; values read from figures carry reading uncertainty. The movie was sampled frame by frame at a few times, with no temperature stamps to use.
- The Hall-specimen geometry is unknown, so the demagnetization explanation in I-1 could not be tested directly.
