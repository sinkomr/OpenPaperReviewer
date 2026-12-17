# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, v1 (submitted 11 Sep 2026) |
| Notices on the paper | none found (arXiv landing page opened in this run: no correction, withdrawal or retraction; no journal version) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 verification was done by a separate agent (see 07_verification.md); it changed four verdicts (B-06, D-02, B-11, E-07). Sources still unverified are marked as such below.

## 1. Summary

The paper reports 200 nm ZrN films made by ion-beam-assisted reactive sputtering, with nitrogen flow, power and substrate temperature varied. It claims that the films can be tuned from superconducting to insulating, that their low-temperature transport is 3D Mott variable-range hopping with a characteristic temperature T0 that rises with sheet resistance, that Tc does not depend on T0 ("decoupling" of localisation and superconductivity), that Hc2(T) is not described by the WHH or BCS forms but by a power law with n = 3.47 giving mu0 Hc2(0) = 6.4 T and a coherence length of 7 nm, and that IBAS ZrN is a tunable platform for disorder-driven transport. What holds: the nitrogen-flow series of Fig. 1 shows Tc falling from about 3 K to below 0.2 K and then to none while the resistive upturn grows, the grain width falls as R rises, T0 as fitted rises with R, and the Hc2(T) points are clean data. What does not: the Hc2 forms are compared only over 2.0 to 3.05 K, where they cannot be told apart, so the abstract's claim of model failure is shown only as a better fit of the free-exponent form, and the extrapolated 6.4 T and 7 nm are not established (the paper's own text calls WHH consistent); and the fitted T0 values (at most 0.65 K) lie far below the 5 to 50 K fit window, so they are not hopping scales and do not show localisation or its decoupling from Tc. The single most important reason is that disorder, localisation and composition are never measured independently of the sheet resistance and the same R(T) curves from which T0 is taken.

**In plain language.** The authors grow zirconium nitride films with a beam of nitrogen atoms and find that changing the nitrogen supply moves the films from superconducting to resistive. They then argue that the resistance behaves like electrons hopping between trapped states and that the superconductivity is unrelated to this hopping. The data do show the move from superconducting to resistive. The hopping analysis, however, returns numbers too small to describe hopping, and the argument that superconductivity is independent of it rests on a narrow range of films that leaves out the ones where superconductivity disappears. The measurement of the critical magnetic field also covers too small a range to choose between models or to give a firm zero-temperature value.

## 2. What the paper establishes

- Tuning with nitrogen flow (B-01, E-01). In one series of six films, increasing N2 flow lowers Tc from about 3 K to below 0.2 K, then to no transition, and makes R(T) progressively more resistive; the last film rises to about six times R(90 K) and saturates below about 0.1 K. This is clearly shown, and it is the same direction reported for ZrNx grown by other routes (C-003).
- Structure (A-08, A-12). Cross-section SEM of nine films shows the columnar width falling from about 34 nm to 21 nm as R_s rises (correlation about -0.94), and theta-2theta XRD shows (111) dominating (200) in four films spanning a factor 25 in R_s.
- Field dependence (B-04). Fig. 4a shows about 20 clean transition curves from 0.25 to 5 T; Hc2 is at least about 5 T at 2.0 K, so the lower bound on Hc2(0) is established.
- The empirical fit result (C-03, C-04). For the film shown, ln R against T^-1/4 is the straightest of three plots over about 5 to 48 K, and the fitted T0 rises with R_s across 25 films with a factor 5 scatter. These are observations about a fit parameter.
- Cited statements (E-04). Both cited IBAS papers report a higher Tc with the beam than with conventional reactive sputtering (C-001, C-002).
- Practices that are sound: the deposition tool and geometry are described in detail; the transport data are densely sampled and low-noise; the paper states that its Hc2 extrapolation is not anchored near T = 0 and that the free-exponent form is only empirical.

## 3. Main problems

### 3.1 Critical

None after Phase 7. I-1 and I-2 were drafted as Critical; the defence pass lowered both to Major because a narrower form of each headline claim stands (07_verification.md, section 5).

### 3.2 Major

#### I-1: Hc2(T): model failure and the extrapolated values are not established (B-06, B-08, B-09, B-10)

The abstract says "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." The data cover 2.0 to 3.05 K (T/Tc 0.65 to 1; Fig. 4b), where the WHH curve lies within a few kOe of the points (about 52 against 50 kOe at 2.0 K); the three forms differ only below about 1.5 K, where nothing is measured. The text on p3-4 itself says WHH "performs better" and is "consistent with dirty-limit orbital pair breaking", which contradicts the abstract. R^2 (0.968, 0.983, 0.999) compares fits with one, one and two shape parameters, with no uncertainties. The curve labelled "BCS" is not Eq. 1: Eq. 1 through the plotted points gives about 8.3 to 8.8 T, while the plotted curve gives 13.0 T and matches (1-t^2)/(1+t^2), a form the paper does not state. The comparison curves use Tc of about 3.15 to 3.18 K against about 3.03 K for the free-exponent fit and about 3.05 K for the data end. Eq. 2 is the orbital-only form although ref 26 covers spin and spin-orbit effects, and Pauli limiting (1.84 Tc = 5.6 T) is not discussed. Consequently the three extrapolations (6.4, 10.9 and 13.0 T, or about 8.5 T for Eq. 1) differ by a factor of two, only mu0 Hc2(0) above about 5 T is measured, and xi(0) is 5 to 7 nm, not 7 nm (B-10; formula recomputed here: 7.2, 6.1, 5.5, 5.0 nm). The paper's own Sec. III also says the resistive transition marks global phase coherence, not pairing (D-04), which bears on what xi from the midpoint means. What does stand (Phase 7): the free-exponent form describes the 2.0 to 3.05 K points better than the WHH form and the parabolic form (R^2 0.999, 0.983, 0.968 as stated on p4), so B-06 is Partially Supported. What would resolve it: Hc2(T) down to 0.1 K (the group has a dilution refrigerator), the WHH form with spin terms and a common Tc, parameter uncertainties.

#### I-2: The decoupling of Tc from localisation is not shown (D-02, D-01, D-03)

The abstract's central interpretation needs T0 to measure localisation (C-02, C-05 below), Tc to be tested over the range where localisation changes, and Tc to be the superconducting energy scale. Fig. 8 has 16 films spanning T0 of 0.017 to 0.125 K, a factor of 7 (the text says nearly two orders), and only films with a Tc are plotted; Fig. 7 has films with T0 up to 0.65 K, and Fig. 1 shows that the films with the largest resistive upturn have Tc below 0.2 K or none. Tc in Fig. 8 groups by sputtering power (2.1 to 2.2 K at 4.39 W/cm^2, 3.2 to 3.8 K at 2.41 W/cm^2), the film populations of Figs. 7 and 8 differ (5, 5, 15 against 3, 11, 2 per power density, with a 4.39 W/cm^2 value found nowhere else), and Tc is not defined. A resistive Tc is a global coherence temperature, and in the granular-film theory this paper's own picture invokes, that temperature depends on the intergrain coupling that also sets the transport between grains (C-011), which is the opposite of independence. The mechanism offered (xi of 7 nm against columns of 25 nm, pairing inside columns and hopping through boundaries, D-03) shows only that a pair fits inside a column; no measurement of boundary or interior properties is shown. What does stand (Phase 7): among 16 superconducting films with T0 of 0.02 to 0.13 K, Tc shows no clear trend with the fitted T0, so D-02 is Partially Supported. What would resolve it: Tc against an independent localisation measure for all films, including those of Fig. 1 with suppressed Tc, with a stated Tc criterion and a single film population.

#### I-3: The Hc2 points do not match the transition curves (B-05)

The caption of Fig. 4 says Hc2 is taken from the midpoint of the resistive transition. In Fig. 4a the 50 % crossing is at 2.69 +- 0.03 K at 0.25 T and 1.85 +- 0.03 K at 5 T. Fig. 4b plots about 3.0 K at low field, about 24 kOe at 2.69 K and 50 kOe at 2.0 K, so the points lie 0.15 to 0.3 K above the crossings, 5 to 10 times the reading uncertainty. If the criterion is not the stated one, every Hc2 value, Hc2(0) and xi shifts; which film is shown is also not stated. What would resolve it: a table of (H, T) points with the criterion and the curves as data.

#### I-4: T0 is not a hopping scale and VRH is not established (C-02, C-05)

In Fig. 5 ln R changes by about 0.14 (15 % in R) over about 5 to 48 K and the Mott line has a slope of about 0.48 K^(1/4), that is T0 of about 0.05 K. Fig. 7 gives T0 of 6e-5 to 0.65 K. Mott's law applies for temperatures well below T0, so that hops are longer than the localisation length; here (T0/T)^(1/4) is 0.05 to 0.6. With an assumed density of states of 1e22 per eV per cm^3, T0 of 0.05 K implies a localisation length of about 75 nm and 1e-4 K about 600 nm, longer than the 25 nm columns, so these films are not localised on that scale. The T^-1/4, T^-1/2 and 1/T lines differ by 0.01 to 0.03 in ln R, only one film is shown with no residuals, and the films analysed (R_s at most 740 Ohm/sq) are metallic or superconducting, not the "insulating regime" of the abstract; the most resistive film of Fig. 1 is not analysed. Weak localisation, interaction corrections and granular tunnelling (T^-1/2, C-011) are neither fitted nor excluded. T0 is the slope of ln R against T^-1/4, the relative size of the low-T upturn, which grows with R_s in several mechanisms, so its rise with R_s (C-04, Supported as an observation) does not confirm "disorder-driven localisation as the governing mechanism". What would resolve it: local-exponent plots for several films including the most resistive, and tests of the alternative forms against the same data.

#### I-5: Disorder is never measured independently; the role of the ion beam is not shown (A-04, E-02)

Sheet resistance of 200 nm films (about 300 to 15000 microOhm cm from the Fig. 7 range, computed) is taken as the measure of disorder (p2). Composition (N/Zr, oxygen), Hall density, residual resistivity ratio and strain are not measured, although the ZrNx literature opened here (C-003) finds that nitrogen content, through interstitial N and carrier loss, sets both Tc and resistivity. The N2 flow is the control knob, which also changes stoichiometry (E-03). No non-IBAS films are shown, although the group's earlier IBAS papers compared IBAS with conventional sputtering (C-001), so the abstract's "IBAS-grown ZrN as a broadly tunable platform" cannot be assigned to the beam; the tunability itself is shown (E-01). What would resolve it: composition and Hall data for the films of Figs. 7 and 8, and matched conventional-sputtering films.

## 4. Minor and cosmetic points

- Growth parameters are inconsistent: power 3.18 to 4.82 W/cm^2 (text) against 2.41 to 4.82 (Table I) against 2.41, 3.29, 4.82 (Fig. 7) and 2.41, 3.29, 4.39 (Fig. 8); deposition temperature 300 to 500 C (Table I) against room temperature and 250 C (A-01, A-02).
- The stated measurement floor of 3 K disagrees with data to 1.7 to 1.9 K and 0.05 K; Al pads (superconducting below about 1.2 K) on the contacts are not discussed (A-03).
- Abstract says XRD shows "no measurable change" while the text describes a (111) shift and a changing (200) peak; peak positions and widths are not tabulated; the lattice-spacing interpretation is untested (A-05, A-06, A-07). The narrow feature near 56.3 degrees in Fig. 2 sits below the dashed (220) position and is narrower than (111).
- A factor of 1.6 in grain width cannot give a factor of 25 in R_s through boundary scattering alone (A-09); the structure-zone labels have no stated criterion and reference 23 carries an erratum that was not read (A-10); the claim that ZrN has its highest Tc with a (111) phase is uncited and the opened ZrNx preprint places the highest Tc in (00l) films (A-11).
- R_s against N2 flow is never shown; the 3 sccm curve of Fig. 1 shows no visible onset (B-02, B-03).
- The parabolic form is a type-I critical-field form; its failure does not show non-type-I scaling (B-07); the 9.8 T repeat has no data (B-12). The 7 nm of ref 8 is confirmed at abstract level (B-11); that abstract also gives Tc up to 7.32 K and a critical field of 6.40 T, numerically equal to the 6.4 T extrapolated here for films with a Tc of about 3 K, which an expert should check against the full text (B-09).
- The 150 to 250 K regime is not shown or fitted (C-01); the Fig. 6 temperature limits read opposite to the plotted agreement and its panels are unlabelled (C-06); superconducting films are not marked in Fig. 7 (C-07).
- The field-induced broadening is generic to type-II superconductors (D-04).
- Citations: "without chemical substitution" holds only for added elements (E-03); IBAS texture enhancement is not reported in the cited TiN paper (E-05); the full texts of refs 19 to 22 and 28 could not be opened; ref 28 (abstract) supports the direction of E-07, refs 19 and 21 (abstracts) do not address Tc or insulating transport (E-06).
- Reference list: refs 30 to 36 are never cited in the text; ref 20 duplicates ref 19 and ref 22 repeats ref 1; "Anders, 2009" is the 2010 paper. Text slips: "is observe", "R□ or various films", "l1 ocalization", "150 K 50 K".
- The 4 and 6 sccm curves in Fig. 1 coincide to about 0.03 between 1.4 and 5 K; they should be confirmed as separate films.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Read in full (arXiv versions): ref 4 (Draher et al.) supports the Tc increase and does not report a texture enhancement at the same ion settings; ref 18 (Polakovic et al.) supports the Tc increase and shows no texture comparison (its introduction states from earlier literature that ion bombardment promotes texture); ref 29 (Chen et al., preprint) is the closest prior work on tuning ZrNx and does not address deposition temperature, so it does not support the statement it is cited for. Abstract only (read in Phase 7): refs 8 (reports a ZrN coherence length of 7 nm, so the number quoted in the paper is what the source gives; B-11), 28 (reports lower Tc and a metallic-to-dielectric change at lower deposition temperature, supporting E-07 in part), 26 (spin and spin-orbit extension of WHH), 24, 19 and 21 (ref 19 and 21 abstracts do not address Tc or insulating transport; E-06). Records only: refs 23 (an erratum is attached to its record; content not read), 25, 27 and 22. Refs 30 to 36 are not cited in the text.

## 7. Methods

Sound: the deposition tool and geometry; the density and cleanliness of the R(T) and R(T, H) data; SEM and XRD displays. Gaps: per-film growth conditions and a non-IBAS reference; composition and independent disorder measures; Tc and R_s definitions; Hc2 criterion, uncertainties and low-temperature coverage; the self-consistency of the VRH fits; statistics, replication and the identity of the film sets in Figs. 7 and 8; smoothing; data availability. See 05_methods.md.

## 8. What would settle the open questions

1. Hc2(T) down to 0.1 K on the film of Fig. 4, with the (H, T) table, the criterion, common Tc and parameter uncertainties (I-1, I-3). Smallest set for the Critical findings, together with items 2 and 3.
2. Tc against an independent localisation measure for all films including the non-superconducting ones, with a stated Tc criterion and one film population for Figs. 7 and 8 (I-2).
3. Local-exponent analysis of R(T) for several films including the 6 sccm film, with T0 and fit windows, and tests of T^-1/2 and weak-localisation forms (I-4, I-2).
4. Composition including oxygen, Hall density and residual resistivity ratio for the films of Figs. 7 and 8 (I-5, I-2).
5. Matched conventional-sputtering films (I-5).
6. A per-film growth table and R_s against N2 flow; repeat growths.
7. XRD method and a table of positions and widths; a rocking curve.
8. Reading refs 8 and 28 for the cited statements; the erratum to ref 23.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: "increasing nitrogen flow leads towards more resistive behavior and lower Tc of the films" | established |
| B-06: Hc2 data "not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model" | established in part |
| B-08: free-exponent form "gives the closest description of the data (R2 = 0.999) with n = 3.47" | established in part |
| B-09: "extrapolates to µ0 Hc2 (0) ≈ 6.4 T" | established in part |
| B-10: "The films have an extracted coherence length of 7 nm." | established in part |
| C-02: low-temperature transport "well described by 3D Mott variable-range hopping (VRH)" | established in part |
| C-04: "T0 increasing monotonically with sheet resistance over four orders of magnitude" | established |
| C-05: T0 scaling "confirms disorder-driven localization as the governing mechanism" | established in part |
| D-01: "No clear dependence of Tc on T0" | established in part |
| D-02: "decoupling between localization physics and the superconducting energy scale" | established in part |
| D-03: pairing in columns, hopping through boundaries | established in part |
| E-01: "controlled tuning from disordered metallic and superconducting behavior to insulating transport" | established |
| E-02: IBAS-grown ZrN as a "versatile and controllable" platform for engineered disorder | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Power density range | 1 | Contradicted | Minor | High |
| A-02 | Deposition temperature range | 1 | Contradicted | Minor | High |
| A-03 | Measurement temperature range | 1 | Partially Supported | Minor | Medium |
| A-04 | Sheet resistance as the measure of disorder | 2 | Unsupported | Major | Medium |
| A-05 | XRD shows no change in crystallinity | 2 | Partially Supported | Minor | Medium |
| A-06 | Peak shift and (200) intensity | 1 | Partially Supported | Minor | Medium |
| A-07 | Lattice spacing and structural disorder | 2 | Unsupported | Minor | Medium |
| A-08 | Columnar width decreases with R_s | 1 | Supported | none | Medium |
| A-09 | Grain-boundary-limited scattering | 2 | Partially Supported | Minor | Medium |
| A-10 | Structure-zone assignments | 1 | Unsupported | Minor | Medium |
| A-11 | Highest Tc with (111) texture | 2 | Unsupported | Minor | Medium |
| A-12 | Strong (111) texture | 1 | Supported | none | Medium |
| B-01 | Tc and R(T) change with nitrogen flow | 1 | Supported | none | High |
| B-02 | Sheet resistance rises with nitrogen flow | 1 | Partially Supported | Minor | Medium |
| B-03 | Onset of a transition in the 3 sccm film | 1 | Unsupported | Minor | Medium |
| B-04 | Field suppresses the transition | 1 | Supported | none | High |
| B-05 | Hc2 from the midpoint of the transition | 1 | Contradicted | Major | Medium |
| B-06 | Hc2(T) not described by BCS or WHH forms | 2 | Partially Supported | Major | Medium |
| B-07 | The parabolic form and type-I scaling | 1 | Unsupported | Minor | Medium |
| B-08 | The free-exponent form and n = 3.47 | 2 | Partially Supported | Major | Medium |
| B-09 | Hc2(0) of about 6.4 T | 2 | Partially Supported | Major | Medium |
| B-10 | Coherence length of 7 nm | 1 | Partially Supported | Major | Medium |
| B-11 | Agreement with the 7 nm of reference 8 | 1 | Supported | none | Medium |
| B-12 | Repeat to 9.8 T | 2 | Unsupported | Minor | High |
| C-01 | Weak metallic dependence at 150 to 250 K | 1 | Unsupported | Minor | Medium |
| C-02 | Low-temperature transport is 3D Mott VRH | 2 | Partially Supported | Major | Medium |
| C-03 | The most extended linear regime is ln R against T^-1/4 | 1 | Supported | none | Medium |
| C-04 | T0 increases with sheet resistance | 2 | Supported | none | Medium |
| C-05 | The T0 scaling confirms disorder-driven localisation | 2 | Partially Supported | Major | Medium |
| C-06 | VRH range against deposition temperature | 1 | Partially Supported | Minor | Medium |
| C-07 | Superconducting films on the same trend | 1 | Unsupported | Minor | High |
| D-01 | No systematic dependence of Tc on T0 | 2 | Partially Supported | Major | Medium |
| D-02 | Decoupling of localisation from the superconducting energy scale | 3 | Partially Supported | Major | Medium |
| D-03 | Pairing in the columns, hopping through the boundaries | 2 | Partially Supported | Major | Medium |
| D-04 | Resistive transition marks phase coherence | 2 | Partially Supported | Minor | Medium |
| E-01 | Controlled tuning from metallic and superconducting to insulating | 2 | Supported | none | Medium |
| E-02 | IBAS-grown ZrN as a platform for disorder-driven transport | 2 | Partially Supported | Major | Medium |
| E-03 | Without chemical substitution or post-growth processing | 2 | Partially Supported | Minor | Medium |
| E-04 | IBAS raises Tc of NbN and TiN | 1 | Supported | none | High |
| E-05 | IBAS enhances texture in NbN and TiN | 1 | Unsupported | Minor | Medium |
| E-06 | Established reports of disorder-driven transport in nitride films | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Lower deposition temperatures lead to more insulating behaviour | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

Statuses are final (Phase 7). Full details, quotations and URLs are in `citations.json`.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Draher, T. Polakovic et al., Ion-beam assisted sputtering of titanium nitride thin films, Scientific Reports 13, 6315 (2023) (doi:10.1038/s41598-023-31549-0) | full_text | confirmed |
| C-002 | T. Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted sputtering, APL Materials 6, 076107 (2018) (doi:10.1063/1.5031904) | full_text | confirmed |
| C-003 | F. Chen et al., Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration, Science Bulletin 68, 674 (2023) (doi:10.1016/j.scib.2023.03.018) | full_text | confirmed |
| C-004 | R. Potjan et al., 300 mm CMOS-compatible superconducting HfN and ZrN thin films for quantum applications, Applied Physics Letters 123, 172602 (2023) (doi:10.1063/5.0176060) | abstract | confirmed |
| C-005 | B. J. May et al., Molecular beam epitaxy of superconducting zirconium nitride on GaN substrates, AIP Advances 14, 125327 (2024) (doi:10.1063/5.0242982) | abstract | confirmed |
| C-006 | A. Anders, A structure zone diagram including plasma-based deposition and ion etching, Thin Solid Films 518, 4087 (2010) (doi:10.1016/j.tsf.2009.10.145) | metadata | unverified |
| C-007 | N. R. Werthamer, E. Helfand, P. C. Hohenberg, Temperature and Purity Dependence of the Superconducting Critical Field, Hc2. III. Electron Spin and Spin-Orbit Effects, Physical Review 147, 295 (1966) (doi:10.1103/physrev.147.295) | abstract | confirmed |
| C-008 | E. Helfand, N. R. Werthamer, Temperature and Purity Dependence of the Superconducting Critical Field, Hc2. II, Physical Review 147, 288 (1966) (doi:10.1103/physrev.147.288) | metadata | unverified |
| C-009 | J. Bardeen, L. N. Cooper, J. R. Schrieffer, Theory of Superconductivity, Physical Review 108, 1175 (1957) (doi:10.1103/PhysRev.108.1175) | abstract | unverified |
| C-010 | C. J. Gorter, H. B. G. Casimir, On supraconductivity I, Physica 1, 306 (1934) (doi:10.1016/s0031-8914(34)90037-9) | metadata | unverified |
| C-011 | I. S. Beloborodov, A. V. Lopatin, V. M. Vinokur, K. B. Efetov, Granular electronic systems, Reviews of Modern Physics 79, 469 (2007) (doi:10.1103/RevModPhys.79.469) | full_text | confirmed |
| C-012 | A. M. Clogston, Upper limit for the critical field in hard superconductors, Physical Review Letters 9, 266 (1962) (doi:10.1103/PhysRevLett.9.266) | abstract | unverified |
| C-013 | W. Mayadas, M. Shatzkes, Electrical-resistivity model for polycrystalline films: the case of arbitrary reflection at external surfaces, Physical Review B 1, 1382 (1970) (doi:10.1103/PhysRevB.1.1382) | metadata | unverified |
| C-014 | P. A. Lee, T. V. Ramakrishnan, Disordered electronic systems, Reviews of Modern Physics 57, 287 (1985) (doi:10.1103/RevModPhys.57.287) | metadata | unverified |
| C-015 | D. Liang, W. Dai, Effect of nitrogen partial pressure on structure, mechanical property, and corrosion behavior of ZrNx films prepared by reactive DC magnetron sputtering, Scanning 2023, 3604077 (2023) (doi:10.1155/2023/3604077) | abstract | unverified |
| C-016 | P. Patsalas, S. Logothetidis, Optical, electronic, and transport properties of nanocrystalline titanium nitride thin films, Journal of Applied Physics 90, 4725 (2001) (doi:10.1063/1.1403677) | abstract | unverified |
| C-017 | D. Pilloud, A. Dehlinger, J. Pierson, A. Roman, L. Pichon, Reactively sputtered zirconium nitride coatings: structural, mechanical, optical and electrical characteristics, Surface and Coatings Technology 174-175, 338 (2003) (doi:10.1016/s0257-8972(03)00613-3) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; data referred to but not shown (9.8 T measurements, 100 mK data, per-film R_s and growth conditions) are missing.
- The full texts of references 8, 19, 21, 22, 23 (and its erratum), 24, 25, 26, 27 and 28 could not be opened (publisher hosts were not reachable); only records and, for references 8, 19, 21, 24, 26 and 28, publisher abstracts were read. Where this review uses a physical benchmark that rests on an unopened source (the Pauli limit, the grain-boundary scaling, VRH validity), it is marked as unverified judgement in the blocks and is not the sole basis of a verdict.
- Ref 29 was read as the arXiv preprint, whose title and content may differ from the published version.
- Values read from figures carry the reading uncertainties given in the blocks; the comparison of Fig. 4a with Fig. 4b and the identification of the "BCS" curve of Fig. 4b with (1-t^2)/(1+t^2) rest on pixel readings of overlapping curves.
- Phase 7 read the abstracts of refs 8 and 28; B-11 and E-07 rest on those abstracts (confidence Medium), not on full texts.
- Sections 5 to 7 are brief because the sources are the other files; this synthesis adds nothing beyond them.
