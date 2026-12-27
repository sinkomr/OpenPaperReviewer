# Review of "Field-induced shift and broadening of the superconducting transition in strained epitaxial V/Pd bilayers"

| | |
|---|---|
| Paper | arXiv:2612.17190, v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19; no correction, concern, retraction or ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6). Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed (its context stated no effort setting and none was set) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the resistive transition of two Pd-capped epitaxial V films on MgO(001) (122 and 90 Å) in perpendicular field and claims that the two films, with the same extrapolated resistive Hc2 and coherence length (ξ(0) ≈ 22 nm), respond differently: the field mainly shifts the 122 Å transition, while the 90 Å film's low-resistance tail also broadens, in a way that is roughly Arrhenius and "consistent with thermally activated vortex motion"; it then argues that the Pd proximity effect can account for the Tc of the thicker film and that the thinner film has an additional suppression of Tc and a c-axis expansion beyond the elastic prediction. Every headline claim stands as worded. The measurements and the derived numbers recompute (they were recomputed in Phases 3–5 and again independently in Phase 7, 07_verification.md section 2; all agree to rounding, and a few intermediate figures quoted in the blocks were corrected), and the paper discloses most of its limits in the body and supplement. The main reason for caution is that the central interpretive link, from the field-induced tail broadening to vortex creep, is supported only as consistency: the response at 1 mA is outside the stated range of the Arrhenius (TAFF) description, a straight line in ln R against 1/T cannot be told from other exponentials over the narrow fitted windows, and a correlated spread of local Tc and local slope is not excluded. The Tc analysis rests on one fitted coupling parameter and an assumed Tc0, and the lattice evidence comes from a thesis that could not be read.

**In plain language.** The authors cooled two thin vanadium films covered with palladium and measured their resistance in a magnetic field. In the thicker film the field simply moves the point where resistance appears to lower temperatures. In the thinner film the field also smears out the lowest part of the transition, which the authors link to magnetic vortices hopping across the film. They also show that the lower transition temperature of the thinner film is larger than a simple model of the palladium cap predicts. The measurements are reported in enough detail for the derived numbers to be checked, and they check out, but the explanation of the smearing is one plausible reading among a few, and the structural evidence comes from a source this review could not see.

## 2. What the paper establishes

- **Samples and Tc.** Of the five films, only 122 and 90 Å superconduct above 1.9 K, with Tc = 3.189 and 2.125 K, 41% and 61% below bulk V (A-01, A-02).
- **Upper critical field and normal-state parameters.** The two films have the same S·Tc (0.657 and 0.665 T) and ξ(0) ≈ 22 nm to within the 10–20% criterion dependence the paper reports; the 122 Å data follow the linear GL form to t = 0.6; D, ρ lower bounds and the geometric factors recompute (B-01 to B-05).
- **Field-induced shift and broadening.** In the 122 Å film the lower half of the transition shifts with S and broadens by at most about 15–20 mK up to 0.27 T, at a sampling the paper discloses; in the 90 Å film it widens from 27 to about 109 mK over 0.01–0.07 T, resolved with 16 mK sampling. The contrast between the films is larger than the sampling difference (C-01, C-02, C-04, C-05).
- **The 90 Å tail.** ln R is approximately linear in 1/T; apparent U0 falls from 319 to 140 K while the shift-only reference falls by 9% against the measured 41%, robust to reference field, fit window and a 7% change in S (D-01, D-02). "Consistent with thermally activated vortex motion" holds as a consistency statement (D-03); a 2D lattice is expected (a0 ≪ Λ, D-04); the estimated lattice energy of the 122 Å film is 4–11 times that of the 90 Å film (D-08), and the weak broadening of the 122 Å tail agrees with it qualitatively, as worded (D-09); the zero-field response at 1 mA is nonlinear (D-07).
- **Above Tc.** AL fluctuations matter only within 15 and 32 mK of Tc and BKT within about 1 mK; the measured rounding is a factor of about 40 and 7 above the AL term (E-01 to E-03).
- **Tc and lattice.** The Eq. (7) values and the η values recompute; with η = 0.32 and bulk Tc0 the proximity model reproduces the 122 Å Tc; two films (90 and 75 Å) fall below a constant-η extrapolation by 0.3–0.6 K; c of the 122 Å film is at the coherent-elastic value and that of the 90 Å film is 0.021 Å above it, which relaxation cannot explain (c has no stated uncertainty, and the paper notes scatter of up to 0.055 Å in c between similar films); the RRR ordering with excess expansion is exact for the five films (F-01, F-02, F-03, F-04, F-06, A-03, A-04). The V resistivity of the 90 Å film is 2.4–5.4 times that of the 122 Å film, and no excess effective thickness points to extra Pd participation (F-08, F-09).
- **Methods done well.** Window, interpolation and reference-field dependences are quantified (S3–S5); the shift-only comparison removes the part of the apparent U0 that arises from a shifted steep transition; two contact rows give a systematic uncertainty on R□; the paper states several of its own limits (log form not established, in-plane lattice not measured, MT not included, attribution tentative). The geometric factors reproduce from the contact positions (Topic 4).
- **Introductory citations.** The cited abstracts match the statements about Au/V junctions, Tc under pressure, Tc in V-based multilayers and studies of vortices in bulk V (G-01 to G-04).

## 3. Main problems

No claim received a Critical or Major severity. The points that matter most are in section 4.

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

1. **Mechanism of the tail broadening (D-03, D-05, D-09, C-06).** The abstract and conclusions say "consistent with thermally activated vortex motion". That is true, but the evidence does not discriminate it from two other readings. (a) Eq. (4) is the ohmic limit, valid when the energy gained in a hop is small compared with kBT; at 1 mA the paper finds 8–23 K at T ≈ 2 K and a nonlinear zero-field response, and calls the U0 apparent. (b) Over the fitted windows (ΔT/T of 3–7%, 3–6 points) an exact Arrhenius law with U/kB = 200 K departs from the best exponential in T by only 0.01–0.08 in ln R (1–9%), so the straight line is not diagnostic; the shift-only curves are straight too (calculation). (c) With the paper's own U0(1 − t) form the barrier at the fitted temperatures is roughly 7–16 K, about the drive energy at 10 mT (calculation, D-03). (d) A spread of local slope correlated with local Tc is not excluded (S4), and the shift-only baseline assumes a single slope. (e) No current dependence in field was measured; S5 says persistence at low current "cannot be established" (from the zero-field data). (f) The "same order" comparison of the estimated 70–200 K barrier with the measured 140–320 K rests on a numerical prefactor ("of the order of") whose cited sources were not verified (D-05), and the agreement of the weak 122 Å broadening with the larger ε0d is qualitative (D-09): an inhomogeneity-dominated, coarsely sampled transition also predicts it. The paper states most of this in Secs. III B, III C and S4–S5; the abstract does not carry it, and the conclusion carries only "apparent activation energies of 140–320 K at 1 mA".
2. **Resolution of the 122 Å test (C-01, C-02, C-06).** The 122 Å lower half is sampled in 49 mK steps against a width of about 83 mK, and the widening of 20 mK or less depends on the interpolation (S4). The contrast with the 90 Å film survives (an 80 mK widening would have been seen), but "no correlation is found" (C-06) holds only for linear interpolation; with ln R interpolation g = 0.045 ± 0.006 T/K², small but nonzero.
3. **Fitted η and the baseline for "additional suppression" (F-03, F-04, F-11).** η = 0.32 is fitted to one film; the 90 Å and 75 Å films lie below the constant-η extrapolation by a model-dependent 0.3–0.6 K, but the paper expects η to rise as d_V falls (Sec. IV), which is ordinary proximity physics. The conclusion "decreases faster than predicted for the proximity effect of the cap alone" should read "faster than a constant-coupling proximity model" (F-11); the paper's own Sec. IV wording is "decreases faster with thickness than predicted for a constant coupling with the bulk Tc0". Pd is treated as an ordinary normal metal.
4. **Lattice data (A-03, A-05, F-07).** c has no stated uncertainty; the in-plane lattice and the XRD/XRR scans are not shown; Laue oscillations show out-of-plane order, not in-plane locking; the series and the NRA result are in a thesis that could not be reached. The NRA was done on a "73 Å film", which is not in Table I and is not one of the two measured films, so hydrogen is untested in the 90 Å film.
5. **Hydrostatic pressure estimate (F-05).** The 0.1 K estimate uses the average coefficient over 0–120 GPa for a 1 GPa change and a hydrostatic response; the paper says biaxial strain may differ.
6. **Geometry (B-04; Topic 4).** R□ and the quantities derived from it (ρ, d*, ε0d, AL ratio) carry an 18–30% uncertainty between the two contact rows; the geometric model is for a linear response while the tail is nonlinear at 1 mA. d* of the 90 Å film is 0.70 d_V (1.00 with the diagonal row), below the V layer's own thickness.
7. **Flux-flow attribution (C-03).** "As expected for flux flow" is qualitative: the measured H90/H50 = 1.17 and H99/H50 = 1.7 at 1.9 K are steeper than R/Rn = H/Hc2 would give (1.8, 2).
8. **Rounding above Tc (E-04, G-05).** The attribution to higher-Tc regions is by elimination, with the Maki–Thompson term unquantified (the paper says tentative); Ref. [49] could not be read.
9. **Citation scope (G-03).** The V-multilayer references [13], [14] are superconductor/ferromagnet systems, where the Tc decrease is due to pair breaking.
10. **Single films (C-05, G-06).** One film per thickness is described and no repeat cooldown is mentioned; the two films differ in several variables, so the comparison does not isolate the cause (D-08, D-09 are estimates). The extension to junction electrodes is by implication, from two unpatterned Pd-capped bilayers at 1 mA.
11. **Availability.** Data and code (written with AI assistance, disclosed) are "upon reasonable request"; Ref. [29] has a placeholder URL (the supplement is in the arXiv PDF).
12. **Cosmetic.** Ref. [6] is cited for θ_D, γ and NPd/NV, with γ_V = 9.26 mJ/mol K² against 9.82 in Ref. [50] (a 6% difference with small effect); the Al Tc (1.2 K) in F-12 is not cited (and was not opened here: a recalled standard value).

## 5. Concerns raised at intake

Not applicable: this is a standard review with no concerns from a user.

## 6. References

The review cites 29 outside sources (Appendix B): 13 are confirmed, 2 corrected (statements the abstract did not support, fixed in B-01 and E-02) and 14 unverified. 23 were read at abstract level (in Phases 3–4 and again in Phase 7), 3 at record level only and 3 were not reached; none was read in full text. Supports: [9], [10], [13], [24], [25], [26], [28] (as to what it extends), [45], [50] and [55] (G-01 to G-04, A-02, E-02, P-24, P-28). Supports in part: [14] (critical thickness in S/F multilayers), [17] (qualitative; the regime d_S << d_N differs), [22] (small-drive regime only), [35] (oxide interfaces, not a metal film), [51] (the abstract gives the 4.2 K constants; the prediction is the same to 0.001 Å) and [10] for F-05 (an average coefficient). Abstract read, but it does not contain the statement the review attaches: [15] (the Cooper-limit formula, checked by derivation), [34] (the dirty-limit relation, checked by recomputation), [37], [30], [23] (the linear law R = Rn H/Hc2), [8] (the Ic Rn relation), [40] and [42] (the 1/16π prefactor). Record level only: [18], [41] and [49] (a record exists in OpenAlex; its landing page is on a blocked host). Not reached: [1] (thesis; the lattice series, XRR thicknesses, critical thickness and NRA), [6] and [7] (textbooks). Re-running the record lookup on the paper's reference list in Phase 7 gave 49 matches among the 49 entries that carry a DOI (the paper has 55 entries); a record match shows that the work exists as cited, not that it supports the statement.

## 7. Methods

Eight topics (05_methods.md). Sound: the resistive Hc2 analysis with its criterion and window dependences; the AL, BKT and disorder estimates; the Eq. (7) arithmetic; the shift-only construction. Gaps: resolution and equal sampling of the 122 Å test; the Arrhenius analysis outside its stated regime and over narrow windows; the geometry of unpatterned point-contact films; the unmeasured in-plane lattice and the missing uncertainty on c; one fitted coupling parameter; one film per thickness and no deposited data. No checklist item shows a failure that changes a verdict.

## 8. What would settle the open questions

1. I–V curves at several currents (0.01–1 mA) at fixed T and H in the 90 Å tail, and the same analysis at low current: separates ohmic TAFF from a driven response (D-03, D-05).
2. A bound on a correlated spread of local slope and local Tc in the 90 Å film itself, or patterned bridges of both films (C-06, G-06).
3. Finer field steps and temperature spacing in the 122 Å film to match the 90 Å sampling (C-01, C-02).
4. Uncertainties on c, a reciprocal-space map and the XRD/XRR scans; NRA with detection limit on the two measured films (A-03, A-05, F-07).
5. An independent determination of the coupling η (films with the same V thickness and different caps or strains, measured below 1.9 K) (F-03, F-04, F-11).
6. A Maki–Thompson estimate for the measured R□ (E-04).
7. A van der Pauw or patterned geometry for R□ (Topic 4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: 90 Å c exceeds the elastic prediction | established as tabulated (c has no stated uncertainty) |
| B-01: nearly the same extrapolated resistive Hc2 | established |
| C-01: 122 Å field mainly shifts the transition | established |
| C-04: 90 Å field also broadens the low-resistance tail | established |
| C-05: the two films respond differently at the same H50(0) and ξ(0) | established |
| D-01: the tail is approximately Arrhenius | established (not diagnostic of the form) |
| D-03: consistent with thermally activated vortex motion | established as consistency only |
| D-08: softer vortex lattice in the 90 Å film | established |
| F-03: the Pd proximity effect would account for the 122 Å Tc | established (fitted coupling) |
| F-04: additional suppression of Tc in the 90 Å film | established (model-dependent) |
| G-06: onset of dissipation cannot be inferred from the critical field alone | established (two films, 1 mA) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Which films superconduct | 1 | Supported | none | High |
| A-02 | Tc and its distance from bulk | 1 | Supported | none | High |
| A-03 | Out-of-plane lattice parameter of the 90 Å film exceeds the elastic prediction | 2 | Supported | none | Medium |
| A-04 | Coherent-elastic c = 3.078 Å | 1 | Supported | none | High |
| A-05 | Laue oscillations as evidence of coherent growth | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Nearly the same extrapolated Hc2 and ξ(0) | 2 | Supported | none | Medium |
| B-02 | 122 Å data follow the linear GL form to t = 0.6 | 1 | Supported | none | High |
| B-03 | D from the slope | 1 | Supported | none | Medium |
| B-04 | Lower bound on V resistivity | 1 | Supported | none | Medium |
| B-05 | Straight vortices and 2D fluctuations | 1 | Supported | none | Medium |
| C-01 | The 122 Å film's field dependence is mainly a shift | 2 | Supported | none | Medium |
| C-02 | Width changes by about 20 mK or less | 2 | Supported | none | Medium |
| C-03 | Upper half widens as expected for flux flow | 1 | Partially Supported | Minor | Medium |
| C-04 | The 90 Å lower half broadens with field | 2 | Supported | none | High |
| C-05 | The two films respond differently at the same H50(0) and ξ(0) | 2 | Supported | none | Medium |
| C-06 | No S–Tc correlation found in the 122 Å film; cannot be excluded in the 90 Å film | 2 | Partially Supported | Minor | Medium |
| D-01 | ln R approximately linear in 1/T | 2 | Supported | none | Medium |
| D-02 | Apparent activation energies and their field dependence | 2 | Supported | none | Medium |
| D-03 | Consistent with thermally activated vortex motion | 2 | Supported | none | Medium |
| D-04 | Vortices form a 2D lattice | 1 | Supported | none | Medium |
| D-05 | Estimated barrier of the same order as the measured U0 | 2 | Partially Supported | Minor | Medium |
| D-06 | U0(H) described equally well by a power law | 1 | Supported | none | High |
| D-07 | Nonlinear zero-field response of the 90 Å film at 1 mA | 1 | Supported | none | Medium |
| D-08 | A softer vortex lattice in the 90 Å film | 2 | Supported | none | Medium |
| D-09 | The estimate agrees with the weak broadening of the 122 Å tail | 2 | Supported | none | Medium |
| E-01 | AL fluctuations matter only within 15 and 32 mK of Tc | 1 | Supported | none | Medium |
| E-02 | BKT within about 1 mK of Tc | 1 | Supported | none | Medium |
| E-03 | Excess conductance far above the AL value | 1 | Supported | none | Medium |
| E-04 | Rounding attributed to regions of higher local Tc | 2 | Partially Supported | Minor | Medium |
| F-01 | Neither fluctuations nor homogeneous disorder account for the Tc reduction | 2 | Supported | none | Medium |
| F-02 | Eq. (7) values | 1 | Supported | none | High |
| F-03 | The Pd proximity effect would account for the thicker film's Tc | 2 | Supported | none | Medium |
| F-04 | Additional suppression of Tc in the 90 Å film | 2 | Supported | none | Medium |
| F-05 | The lattice-volume change is an order of magnitude too small | 2 | Partially Supported | Minor | Medium |
| F-06 | RRR decreases monotonically with the excess expansion | 1 | Supported | none | High |
| F-07 | No hydrogen by NRA in a 73 Å film | 2 | Cannot Evaluate | Minor | Low |
| F-08 | The higher R□ of the 90 Å film comes mostly from its V layer | 2 | Supported | none | Medium |
| F-09 | No sign of a stronger coupling to Pd in the effective density of states | 2 | Supported | none | Medium |
| F-10 | Stronger coupling and lower Tc0 fit equally well | 1 | Supported | none | High |
| F-11 | Tc of thinner layers falls faster than the cap's proximity effect alone predicts | 2 | Partially Supported | Minor | Medium |
| F-12 | Tc of the 122 Å film is more than twice that of aluminium | 1 | Supported | none | Medium |
| G-01 | Josephson tunneling in epitaxial Au/V | 1 | Supported | none | High |
| G-02 | Tc of V increases under compression | 1 | Supported | none | High |
| G-03 | Tc decreases as V layers in multilayers become thinner | 1 | Supported | none | Medium |
| G-04 | Studies of vortex motion and lattice in bulk V | 1 | Supported | none | High |
| G-05 | Steps in R(H) of thick V films attributed to a surface layer | 1 | Cannot Evaluate | Minor | Low |
| G-06 | Onset of dissipation cannot be inferred from the critical field alone | 2 | Supported | none | Medium |
| G-07 | Vanadium films as candidates for junction electrodes | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. R. Werthamer, E. Helfand, P. C. Hohenberg, Temperature and purity dependence of the superconducting critical field, Hc2. III. Electron spin and spin-orbit effects, Phys. Rev. 147, 295 (1966) | abstract | corrected |
| C-002 | P. H. Kes, J. Aarts, J. van den Berg, C. J. van der Beek, J. A. Mydosh, Thermally assisted flux flow at small driving forces, Supercond. Sci. Technol. 1, 242 (1989) | abstract | confirmed |
| C-003 | S. Caprara, M. Grilli, L. Benfatto, C. Castellani, Effective medium theory for superconducting layers: A systematic analysis including space correlation effects, Phys. Rev. B 84, 014514 (2011) | abstract | confirmed |
| C-004 | Y. V. Fominov, M. V. Feigel'man, Superconductive properties of thin dirty superconductor-normal-metal bilayers, Phys. Rev. B 63, 094518 (2001) | abstract | confirmed |
| C-005 | P. G. de Gennes, Boundary effects in superconductors, Rev. Mod. Phys. 36, 225 (1964) | abstract | unverified |
| C-006 | D. I. Bolef, R. E. Smith, J. G. Miller, Elastic properties of vanadium. I. Temperature dependence of the elastic constants and the thermal expansion, Phys. Rev. B 3, 4100 (1971) | abstract | confirmed |
| C-007 | M. Ishizuka, M. Iketani, S. Endo, Pressure effect on superconductivity of vanadium at megabar pressures, Phys. Rev. B 61, R3823 (2000) | abstract | confirmed |
| C-008 | R. Radebaugh, P. H. Keesom, Low-temperature thermodynamic properties of vanadium. I. Superconducting and normal states, Phys. Rev. 149, 209 (1966) | abstract | confirmed |
| C-009 | R. Toft-Petersen, A. B. Abrahamsen, S. Balog, L. Porcar, M. Laver, Decomposing the Bragg glass and the peak effect in a Type-II superconductor, Nat. Commun. 9, 901 (2018) | abstract | confirmed |
| C-010 | P. Koorevaar, Y. Suzuki, R. Coehoorn, J. Aarts, Decoupling of superconducting V by ultrathin Fe layers in V/Fe multilayers, Phys. Rev. B 49, 441 (1994) | abstract | confirmed |
| C-011 | J. Aarts, J. M. E. Geers, E. Bruck, A. A. Golubov, R. Coehoorn, Interface transparency of superconductor/ferromagnetic multilayers, Phys. Rev. B 56, 2779 (1997) | abstract | confirmed |
| C-012 | T. P. Orlando, E. J. McNiff, S. Foner, M. R. Beasley, Critical fields, Pauli paramagnetic limiting, and material parameters of Nb3Sn and V3Si, Phys. Rev. B 19, 4545 (1979) | abstract | unverified |
| C-013 | P. Wei, F. Katmis, C.-Z. Chang, J. S. Moodera, Induced superconductivity and engineered Josephson tunneling devices in epitaxial (111)-oriented gold/vanadium heterostructures, Nano Lett. 16, 2714 (2016) | abstract | confirmed |
| C-014 | N. Usui, T. Ogasawara, K. Yasukochi, S. Tomoda, Magnetization, flux flow resistance and Hall effect in superconducting vanadium, J. Phys. Soc. Jpn. 27, 574 (1969) | abstract | confirmed |
| C-015 | G. J. Van Gurp, Flux-transport noise in type-II superconductors, Phys. Rev. 166, 436 (1968) | abstract | confirmed |
| C-016 | M. R. Beasley, J. E. Mooij, T. P. Orlando, Possibility of vortex-antivortex pair dissociation in two-dimensional superconductors, Phys. Rev. Lett. 42, 1165 (1979) | abstract | corrected |
| C-017 | A. M. Finkel'stein, Suppression of superconductivity in homogeneously disordered systems, Physica B 197, 636 (1994) | metadata | unverified |
| C-018 | S. Backlund, Growth and study of epitaxial V thin films, Master's thesis, Uppsala University (2025) | none | unverified |
| C-019 | N. Ya. Fogel', A. E. Kolin'ko, L. I. Glazman, Resistive transitions and the critical fields of inhomogeneous superconducting vanadium films, Sov. Phys. JETP 61, 529 (1985) | metadata | unverified |
| C-020 | C. Kittel, Introduction to Solid State Physics, 8th ed. (Wiley, Hoboken, NJ, 2005) | none | unverified |
| C-021 | P. W. Anderson, Y. B. Kim, Hard superconductivity: Theory of the motion of Abrikosov flux lines, Rev. Mod. Phys. 36, 39 (1964) | abstract | unverified |
| C-022 | J. Birch, J.-E. Sundgren, P. F. Fewster, Measurement of the lattice parameters in the individual layers of single-crystal superlattices, J. Appl. Phys. 78, 6562 (1995) | abstract | confirmed |
| C-023 | A. L. Ravensburg, G. K. Palsson, M. Pohlit, B. Hjorvarsson, V. Kapaklis, Influence of misfit strain on the physical properties of Fe thin films, Thin Solid Films 761, 139494 (2022) | abstract | unverified |
| C-024 | J. Bardeen, M. J. Stephen, Theory of the motion of vortices in superconductors, Phys. Rev. 140, A1197 (1965) | abstract | unverified |
| C-025 | V. Ambegaokar, A. Baratoff, Tunneling between superconductors, Phys. Rev. Lett. 10, 486 (1963) | abstract | unverified |
| C-026 | M. Tinkham, Introduction to Superconductivity, 2nd ed. (McGraw-Hill, New York, 1996) | none | unverified |
| C-027 | G. Blatter, M. V. Feigel'man, V. B. Geshkenbein, A. I. Larkin, V. M. Vinokur, Vortices in high-temperature superconductors, Rev. Mod. Phys. 66, 1125 (1994) | abstract | unverified |
| C-028 | D. S. Fisher, Flux-lattice melting in thin-film superconductors, Phys. Rev. B 22, 1190 (1980) | abstract | unverified |
| C-029 | M. V. Feigel'man, V. B. Geshkenbein, A. I. Larkin, Pinning and creep in layered superconductors, Physica C 167, 177 (1990) | metadata | unverified |

## Appendix C: Limits of this review

- Ref. [1] (the thesis) could not be found or opened, so the lattice-parameter series, XRR thicknesses, Laue oscillations and the NRA result are unchecked (A-05, F-07; A-03 rests on Table I only).
- Refs. [6] and [7] (textbooks) and [49] (Soviet journal; a bibliographic record exists in OpenAlex, its landing page is on a blocked host) could not be opened; [15], [34] and all the others in Appendix B were read at abstract or record level only, and no source was read in full text. The Cooper-limit expression and the dirty-limit D relation were checked by derivation or recomputation, not from their sources.
- The Supplemental Material was read as bundled in the arXiv PDF; no ancillary files exist. No raw data or code were available; every value read off a plot is given with its reading uncertainty, and every other value was taken from the paper.
- Figure values (Figs. 2–6) were read from 300 dpi crops; the shift-only curves were not recomputed from data.
- Phases 0 to 6 were done in one context by one model; Phase 7 was done in a fresh sub-agent (see 07_verification.md).
- References cited by the paper were record-checked by DOI (49 of 55 entries carry one; all 49 matched in Phase 1 and again in Phase 7); a Crossref match shows that the record exists as cited, not that the source supports the statement.
