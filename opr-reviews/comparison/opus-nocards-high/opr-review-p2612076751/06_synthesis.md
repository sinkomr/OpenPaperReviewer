# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675v1 (also published as Phys. Rev. B 114, 154412, doi:10.1103/lqnh-7d73) |
| Notices on the paper | none found |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da; modified: technique and claim checklist cards removed for an ablation test) |
| Model | Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | all: all 14 sources the review relies on were opened and their quotations checked (one, C-008, at abstract level) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, heat capacity, magnetotransport (resistivity, Hall, angle-dependent MR), infrared optics and DFT calculations on single-crystalline DyPtSb, and concludes that it is a multiband, low-carrier antiferromagnet (TN = 2.2 K) whose transport is tied to a field-induced change of the electronic structure near 4 T, and a narrow-gap semiconductor near the trivial/inverted boundary rather than a Dirac semimetal. The measurements themselves are extensive and mostly clean: the AFM transition, the carrier density of order 10^18 cm^-3, the Drude response consistent with dc transport, and a common field near 4 T at 2 K where the transverse MR turns up and the four-fold AMR component changes sign all hold. What does not hold is the abstract's statement that both AMR components change sign (the two-fold component stays negative in the paper's own Fig. S4(c)), and the step from "something changes at 4 T" to "the electronic structure is modified": that field is where the AFM state is suppressed, magnetic-scattering and anomalous-Hall alternatives are not tested, the two-fold AMR term is symmetry-forbidden in the stated geometry above TN, the multiband Hall fits do not reproduce the measured conductivity, and the calculations are not connected to transport and depend on a lattice parameter that is not given. The single most important reason: the evidence for an electronic-structure change is a coincidence with the magnetic phase boundary, with no measurement that tells band changes apart from scattering changes.

**In plain language.** The authors measured how electricity, magnetism and light behave in a crystal of DyPtSb, a magnetic compound related to known "topological" materials. Their data show it is a poor metal with few carriers that orders magnetically just above absolute zero, and that its resistance changes behaviour at about 4 tesla. They interpret that change as a change in the electrons' energy bands, but the same field is where the magnetic order is destroyed, which could explain the change on its own. One statement in the abstract, that two angular signals both reverse sign, is not what their own figure shows.

## 2. What the paper establishes

- **Magnetic order and its field suppression.** A cusp in chi(T) and a lambda anomaly in C(T) place a bulk AFM transition at about 2.2 K (A-02, A-07); the anomaly broadens above 3 T and is absent at 5 T (A-09); M(B) shows a metamagnetic step near 0.8 T at 2 K (A-05).
- **A low-carrier conductor.** rho(T) is weakly temperature dependent (B-01); the Hall resistivity changes sign with field at low temperature (C-01), and single-band slopes alone give about 1.3-1.5 x 10^18 cm^-3 and mobilities of 700-1100 cm^2 V^-1 s^-1, matching the stated orders of magnitude (C-04). The negative MR in both transverse and longitudinal geometries rules out a chiral-anomaly origin, a sound and conservative inference (B-08); the MR evolution with temperature is as described (B-05, B-06).
- **AMR data.** The angle-dependent resistivity at 2 and 4 K contains two-fold and four-fold components (D-02, D-03); the four-fold component at 2 K changes sign near 4 T (part of D-05) and at 4 K stays positive (D-06); the transverse-MR minimum near 4.5 T and the C4 zero crossing near 4.1 T coincide within the field resolution (D-07). The geometry is stated consistently in the text and schematic (D-01).
- **Optics.** The plasma edge and its blue shift on cooling (E-01), the phonons (E-02), the rise of omega_p^scr on cooling, opposite to GdPtBi (E-03), and the absence of a linear-in-frequency sigma_1 (E-07) are all as described. The optical sigma_dc, which recomputes correctly from the plotted omega_p and gamma with Eq. 3, agrees with transport within about 10% below 50 K and shows the same minimum near 35 K (E-04). The in situ gold-overcoating reference is good practice (Topic 6).
- **Calculations as calculations.** The MBJ, GGA, NM and FM band structures are reported as computed (F-01, F-03, F-04, F-05), and they show valence bands that depend on the magnetization direction (F-07). Showing several functionals and lattice parameters, and saying that "the comparison should not be overinterpreted", sets out the sensitivity openly (Topic 8).

## 3. Main problems

### 3.1 Critical

#### Only the four-fold AMR component changes sign (D-05)

**Claims involved.** D-05 (headline); it feeds D-08, G-01, G-02.

**What is wrong.** The abstract says the two-fold and four-fold components "both ... change sign near magnetic field of 4 T at 2 K", and Sec. III.C repeats it. In Fig. S4(c), the only place where the components are quantified, C2 is negative at every field from 2 to 9 T (-0.085 to -0.143 mOhm cm), while C4 crosses zero between 3 and 5 T. Sec. IV itself mentions only "the sign reversal of the four-fold contribution around 4 T". The phases in Eq. 2 are free and not reported, so the sign of an amplitude is not defined unless the phases are fixed (Topic 5).

**Evidence.** Fig. S4(c); Fig. 3(n), where the 90/270-degree maxima persist at all fields; Sec. IV, p. 9.

**What would resolve it.** C2, C4, phi2 and phi4 at each field, with uncertainties, from fits with fixed phases, and a corrected abstract.

### 3.2 Major

#### The "field-induced modification of the electronic structure" is not distinguished from a change of magnetic scattering (D-08, G-01, G-02, B-09)

**Claims involved.** D-08 (headline), G-01 (headline), G-02, B-09.

**What is wrong.** The common field of about 4 T (D-07) is the field where the heat capacity shows the AFM state being suppressed (A-09). Both the TMR upturn and the C4 sign change are what a change of spin-dependent scattering at that boundary would produce. The high-field TMR upturn is explained by ordinary orbital MR, since the fitted mobilities give mu B of about 4 at 9 T (B-09). No probe of the electronic structure itself (quantum oscillations, a constrained Hall analysis, a field-dependent calculation) is offered. The citations for "previously discussed" Fermi-surface modification present it as an untested possibility [C-005] or as one contribution alongside magnetic scattering [C-006]. G-02 calls the TMR and AMR "two independent transport measurements", but they are the same resistivity measured against field magnitude and field angle.

**What would resolve it.** Quantum oscillations, or a joint sigma_xx/sigma_xy fit with uncertainties, below and above 4 T at 2 K; AMR at several temperatures below TN.

#### The two-fold AMR term is not symmetry-allowed in the stated geometry (D-03, D-08, F-08)

**Claims involved.** D-03 (Supported as an observation), D-08, F-08.

**What is wrong.** With I along [010] and B rotating in the (010) plane of a cubic Td crystal, B along [001] and along [100] are equivalent, and no second-order (two-fold) term is allowed in the paramagnetic state [C-011]. A two-fold term of 3-4% is present at 4 K, above TN. It must therefore come from misalignment, sample shape (demagnetization), strain, or similar, and the paper does not discuss any of these. For the same reason, the band anisotropy between M along [001], [011] and [111] cannot account for the two-fold term, and no transport quantity is calculated from the bands (F-08).

**What would resolve it.** A symmetry analysis of the allowed harmonics; AMR on a second bar of different shape, or a demagnetization estimate using the bar dimensions; a calculated rho(theta) for the actual geometry.

#### The multiband Hall analysis is internally inconsistent and leaves out an anomalous term (C-03, C-07)

**Claims involved.** C-03 (headline), C-05, C-06, C-07.

**What is wrong.** The fitted carriers give a zero-field conductivity sigma_xx(0) = e sum(n_i mu_i) that is 1.7-2.2 times the measured value at 4-50 K and 6.7 times at 2 K (C-05). The sigma_xy curves at 30 and 50 K in Fig. S3 are a factor of 3.5 and 13 below those computed from the paper's Fig. 2 (C-06). No uncertainties are given. The change from two to three bands at 2 K is justified by fit quality alone and then read as Fermi-surface reconstruction (C-07). In a Dy compound with large, nonlinear M(B), rho_xy = R0 B + Rs M [C-012] can produce the same low-field sign change; anomalous Hall effects are large in the sister compounds DyPtBi [C-013] and DyPdBi [C-014]; the analysis neither includes nor excludes such a term (C-03). The qualitative conclusion that more than one contribution is present survives; the pocket parameters do not.

**What would resolve it.** A joint fit of sigma_xx(B) and sigma_xy(B) including an Rs M term with the measured M(B), constrained by sigma_xx(0), with uncertainties.

#### "Narrow-gap semiconductor" depends on functional and on a lattice parameter that is not stated (F-06, G-03)

**Claims involved.** F-06 (headline), G-03 (headline), G-04.

**What is wrong.** Only the MBJ calculations give a gap; GGA gives an inverted zero-gap state (F-04). Within MBJ, a 1% change of lattice parameter takes the gap from 27 meV to 0.25 eV (F-03). The calculations use a DFT-optimized lattice parameter whose value is not given, and the paper reports no measured lattice parameter (Topics 1, 8). The cited MBJ study of the family uses experimental lattice constants [C-007]. "Close to the boundary" is a fair description of the calculations (G-03), but which side DyPtSb is on is not settled, and "small changes in magnetic polarization" is not tested: only zero and full FM polarization are calculated. The optical arguments do not decide it either (see next point).

**What would resolve it.** The measured lattice parameter, and MBJ or hybrid-functional calculations at that value.

## 4. Minor and cosmetic points

- Curie-Weiss parameters: the plotted fit line gives about 9.7 muB and -12 K, not 10.41 muB and -14 K (A-03); the Dy3+ free-ion moment is 10.65 muB, not 10.48 muB (A-04, cosmetic) [C-010]; the 7 T moment should be compared with gJ J = 10 muB, and M is not saturated (A-06).
- The Schottky attribution has no phonon background or CEF fit (A-08) [C-003].
- "Semiconductor-like" in the abstract omits the metallic regime below 35 K (B-02).
- rho(T) in field and the MR isotherms disagree at 50 and 100 K (B-03); the MR minimum is near 4.5 T in TMR but near 2.5-3 T in LMR (B-04).
- WAL from a 2D HLN fit to five low-field points in a magnetic bulk crystal is not established; magnetic and classical alternatives are not excluded (B-07) [C-003], [C-004].
- The temperature above which the Hall response is linear is given as 50, 100 and 120 K in different places (C-02).
- The two-harmonic AMR fits miss sharp features at 2 K and 5-9 T (D-04); the Fig. 3 caption names the (001) plane instead of (010) (D-01).
- Eq. 3 reproduces the trend but not the size of the transport temperature dependence; HoPdBi [6] has no optical data (E-05).
- The plasma frequencies are about 5 (unscreened) and 8-9 (screened) times those of GdPtBi, not "slightly larger" (E-06) [C-001].
- The absence of a linear sigma_1 does not show that three-fold crossings are absent, since a large Drude term and a chemical potential away from the nodes would both hide them (E-08) [C-001]. The T^3/T^2 Dirac scaling applies only for T > T_F, which is unlikely at 10^18 cm^-3, and the TaAs paper cited for it reports T^2 for the scattering rate, not the spectral weight (E-09) [C-002], [C-009].
- The 2.4 eV "energy gap" in Fig. S6 lies beyond the 2.23 eV upper limit of the measurement and conflicts with the 27 meV band gap (E-10).
- The LuPtSb comparison could not be checked from the abstract of ref. [16], and another MBJ study lists LuPtSb as nontrivial (F-02) [C-007], [C-008].
- The statement about smaller Ueff is not backed by any calculation shown (F-09); the DOS argument does not distinguish a narrow-gap state from Dirac-like bands away from EF (F-10); G-04 generalizes from one compound.
- Reference list: [32] is in Communications Physics, not J. Phys. Commun.; [11] is in Z. Phys. B; leading zeros are dropped from APS article numbers; diacritics are lost in several author names; [35] (the SI) is a placeholder (Phase 1).
- The announced SI Sec. S6 "Fermi surfaces" is missing.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Nine references were read in depth, plus five other sources (two not cited by the paper, three cited by it).
- Support their use: [62] Feng et al. for the dependence on functional [C-007]; [29] Dan et al. for HLN fits with alpha about 10^6 m^-1 [C-004]; [43] and [44] for "previously discussed" Fermi-surface changes, although both present them as possibilities [C-005], [C-006].
- Support in part: [46] Hütt et al. supports the phonon, trend and linear-sigma_1 statements but contradicts "slightly larger" plasma frequencies [C-001]; [56] Liu et al. gives the T^3 law only for T > T_F [C-002]; [52] Xu et al. reports T^2 for the Drude width, not the Drude weight [C-009]; [6] Pavlosiuk et al. supports the Schottky analogy and the shape of rho(T), but has no optics and gives alpha of order 10^4 [C-003].
- Could not access in full: [16] Al-Sawai et al., read only as an abstract, which does not settle the LuPtSb point [C-008].
- Outside benchmarks: Limmer et al. on AMR symmetry in cubic crystals [C-011]; Nagaosa et al. on the anomalous Hall effect [C-012]; and the paper's [25] (DyPtBi) [C-013], [26] (DyPdBi) [C-014] and [31] (DyNiSb, free-ion values) [C-010].
- Record check: 61 of 62 checkable references match their records; one apparent mismatch was a diacritic; [55] is a book and was not checked.

## 7. Methods

- Samples (Topic 1): growth and Laue orientation are described; no lattice parameter, no EDS uncertainty, no bar dimensions, no count of crystals.
- Magnetization and heat capacity (Topic 2): a clean transition; the Curie-Weiss numbers do not match the plotted fit, and the free-ion values are wrong.
- Transport processing (Topic 3): symmetrization and antisymmetrization are stated (sound); rho(T) in field and the MR isotherms disagree, and so do the sigma_xy values in Fig. S3 and Fig. 2.
- Hall analysis (Topic 4): not constrained by sigma_xx(0), no uncertainties, no anomalous term.
- AMR (Topic 5): plentiful data; the harmonics are not related to symmetry, the phases are free, and the higher harmonics are not fitted.
- Optics (Topic 6): good reference technique and an internally consistent Drude analysis; the KK extrapolations are not described, and an out-of-window peak is reported as a gap.
- Optics interpretation (Topic 7): the Dirac/Weyl signatures are invoked without checking the regime they apply in.
- DFT (Topic 8): the sensitivity is shown openly, but the lattice parameter is not stated, the Ueff claim is not shown, the calculation is FM rather than AFM, and there is no transport calculation.
- Uncertainty and availability (Topic 9): almost no uncertainties, no data or code statement, sample count unstated.

## 8. What would settle the open questions

1. **(Smallest set for the Critical finding.)** Refit the AMR with fixed phases and report C2, C4, phi2 and phi4 with uncertainties at each field; correct the abstract accordingly (D-05).
2. Quantum oscillations, or a joint sigma_xx/sigma_xy analysis with an anomalous term and uncertainties, below and above 4 T at 2 K (D-08, G-01, G-02, C-03, C-07, B-09).
3. A symmetry analysis of the AMR harmonics with a second bar of different shape, or a demagnetization estimate, to identify the source of the two-fold term (D-03, F-08).
4. The measured lattice parameter, and MBJ or hybrid calculations at it (F-06, G-03).
5. AMR at more temperatures below TN, with finer field steps between 3 and 5 T (D-07, D-08).
6. A calculated interband sigma_1 for the DFT bands at the measured carrier density, and an estimate of T_F (E-08, E-09, F-10).
7. Disclosure: Curie-Weiss fit range and values, KK extrapolations, bar dimensions, number of crystals, data and code, the missing SI section (A-03, E-10, Topic 9).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: AFM order at 2.2 K | established |
| C-03: multiband transport with hole and electron pockets | established in part |
| D-03: two-fold and four-fold AMR components occur | established (the two-fold term is likely extrinsic) |
| D-05: both components change sign near 4 T at 2 K | contradicted |
| D-07: common characteristic field near 4 T | established |
| D-08: field-induced modification of the electronic structure | established in part |
| E-04: plasma edge and Drude response consistent with transport | established |
| E-07: no linear-in-frequency sigma_1 | established |
| F-06: narrow-gap semiconductor from calculations | established in part |
| F-07: valence-band anisotropy and sensitivity to polarization | established |
| G-01: multiband low-carrier AFM with transport tied to electronic structure | established in part |
| G-03: close to the trivial/inverted boundary | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS composition near stoichiometry | 1 | Supported | none | High |
| A-02 | AFM order at 2.2 K | 1 | Supported | none | High |
| A-03 | Curie-Weiss mu_eff 10.41 muB, theta -14 K | 1 | Contradicted | Minor | Medium |
| A-04 | Free-ion value 10.48 muB | 1 | Contradicted | Cosmetic | High |
| A-05 | Metamagnetic transition at 0.8 T | 1 | Supported | none | Medium |
| A-06 | Reduced high-field moment from CEF | 1 | Partially Supported | Minor | High |
| A-07 | Lambda anomaly confirms bulk order | 1 | Supported | none | High |
| A-08 | Schottky hump near 8 K | 1 | Partially Supported | Minor | Medium |
| A-09 | AFM suppressed above about 3 T | 1 | Supported | none | Medium |
| B-01 | Zero-field rho(T) | 1 | Supported | none | High |
| B-02 | Semiconductor-like resistivity | 1 | Partially Supported | Minor | High |
| B-03 | Field effect on rho(T) | 1 | Partially Supported | Minor | Medium |
| B-04 | MR maximum near 1 T, upturn above 4 T | 1 | Partially Supported | Minor | Medium |
| B-05 | Signs of TMR and LMR at 2 K | 1 | Supported | none | High |
| B-06 | Temperature evolution, orbital MR at 300 K | 1 | Supported | none | High |
| B-07 | Weak antilocalization | 2 | Unsupported | Minor | Medium |
| B-08 | Chiral anomaly unlikely | 1 | Supported | none | High |
| B-09 | High-field upturn implies Fermi-surface modification | 2 | Unsupported | Major | Medium |
| C-01 | Nonlinear Hall signal | 1 | Supported | none | High |
| C-02 | Linear Hall above 120 K | 1 | Partially Supported | Minor | High |
| C-03 | Multiband transport, hole and electron pockets | 2 | Partially Supported | Major | Medium |
| C-04 | n of order 10^18, mu of order 10^3 | 1 | Supported | none | Medium |
| C-05 | Three-band parameters at 2 K | 2 | Contradicted | Minor | High |
| C-06 | Two-band fits at 4-50 K | 1 | Partially Supported | Minor | Medium |
| C-07 | Fermi-surface reconstruction from change of model | 2 | Unsupported | Major | Medium |
| D-01 | AMR geometry | 1 | Supported | none | Medium |
| D-02 | Two-fold at low field, higher harmonics at high field | 1 | Supported | none | High |
| D-03 | Two-fold and four-fold components present | 2 | Supported | none | High |
| D-04 | Eq. 2 fits over the entire field range | 1 | Partially Supported | Minor | High |
| D-05 | Both components change sign near 4 T at 2 K | 2 | Contradicted | Critical | High |
| D-06 | C4 at 4 K stays positive | 1 | Supported | none | High |
| D-07 | Common characteristic field near 4 T | 2 | Supported | none | Medium |
| D-08 | Field-induced modification of electronic structure | 2 | Partially Supported | Major | Medium |
| E-01 | Plasma edge and its shift | 1 | Supported | none | High |
| E-02 | Phonons at 130-150 cm^-1 | 1 | Supported | none | High |
| E-03 | omega_p^scr rises on cooling, unlike GdPtBi | 1 | Supported | none | High |
| E-04 | Drude response consistent with transport | 1 | Supported | none | Medium |
| E-05 | omega_p and gamma account for sigma_dc(T), as in HoPdBi | 1 | Partially Supported | Minor | High |
| E-06 | Plasma frequencies slightly larger than GdPtBi | 1 | Contradicted | Minor | Medium |
| E-07 | No linear-in-frequency sigma_1 | 2 | Supported | none | Medium |
| E-08 | No three-fold crossings | 2 | Partially Supported | Minor | Medium |
| E-09 | No Dirac/Weyl T^2 Drude-weight scaling | 2 | Partially Supported | Minor | Medium |
| E-10 | 2.4 eV band as gap estimate | 1 | Contradicted | Minor | High |
| F-01 | MBJ NM gap 27 meV | 1 | Supported | none | High |
| F-02 | Trivial order, as for LuPtSb [16] | 1 | Cannot Evaluate | Minor | Low |
| F-03 | 1% compression gives 0.25 eV gap | 1 | Supported | none | High |
| F-04 | GGA zero gap with inversion | 1 | Supported | none | Medium |
| F-05 | FM MBJ: partial inversion, 15 meV gap | 1 | Supported | none | Medium |
| F-06 | Narrow-gap semiconductor | 2 | Partially Supported | Major | High |
| F-07 | Valence-band anisotropy, polarization sensitivity | 2 | Supported | none | Medium |
| F-08 | Band anisotropy accounts for transport anisotropy | 2 | Unsupported | Major | High |
| F-09 | Smaller Ueff insufficient | 1 | Unsupported | Minor | High |
| F-10 | DOS consistent with optics and transport | 2 | Partially Supported | Minor | Medium |
| G-01 | Multiband low-carrier AFM tied to electronic structure | 2 | Partially Supported | Major | Medium |
| G-02 | Same field implies Fermi-surface reconstruction | 2 | Unsupported | Major | Medium |
| G-03 | Close to trivial/inverted boundary | 2 | Partially Supported | Major | Medium |
| G-04 | Sb half-Heuslers as a polarization-sensitive regime | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hütt et al., PRL 121, 176601 (2018) [46] | full text | confirmed |
| C-002 | Liu et al., PRB 96, 235412 (2017) [56] | full text | confirmed |
| C-003 | Pavlosiuk et al., Sci. Rep. 6, 18797 (2016) [6] | full text | confirmed |
| C-004 | Dan et al., Adv. Funct. Mater. 34, 2402415 (2024) [29] | full text | confirmed |
| C-005 | Dhital et al., PRB 107, 224414 (2023) [43] | full text | confirmed |
| C-006 | Malick et al., PRB 110, 165149 (2024) [44] | full text | confirmed |
| C-007 | Feng et al., PRB 82, 235121 (2010) [62] | full text | confirmed |
| C-008 | Al-Sawai et al., PRB 82, 125208 (2010) [16] | abstract | confirmed |
| C-009 | Xu et al., PRB 93, 121110(R) (2016) [52] | full text | confirmed |
| C-010 | Agarwal et al., PRB 112, 184433 (2025) [31] | full text | confirmed |
| C-011 | Limmer et al., PRB 74, 205205 (2006) | full text | confirmed |
| C-012 | Nagaosa et al., RMP 82, 1539 (2010) | full text | confirmed |
| C-013 | Zhang et al., PRB 102, 094424 (2020) [25] | full text | confirmed |
| C-014 | Pavlosiuk et al., PRB 99, 125142 (2019) [26] | full text | confirmed |

## Appendix C: Limits of this review

- Ref. [16] was read only as an abstract (the APS page refused access and no arXiv version was found); F-02 is Cannot Evaluate for that reason.
- Ref. [51] (Cd3As2 optics) and refs. [57]-[59] were not read; E-09 rests on [56] and [52].
- The announced SI section S6 (Fermi surfaces) is missing; no ancillary files exist; no data are available, so every number here was read from the figures by digitization (resolution about 1-3% of the axis range).
- The whole method ran in one agent with no fresh-context verification (no sub-agent tool), and with the technique checklist cards removed for an ablation test, so technique-specific checks were set up ad hoc (P-23 to P-29).
