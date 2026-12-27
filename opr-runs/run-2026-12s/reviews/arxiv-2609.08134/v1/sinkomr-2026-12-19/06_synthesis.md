# Review of "Observation of multipartite spin entanglement in a cuprate chain"

| | |
|---|---|
| Paper | arXiv:2609.08134, version v1 (8 Sep 2026), with its Supplemental Material in the same file |
| Notices on the paper | none found (arXiv listing fetched 2026-12-19; no correction, expression of concern or retraction; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: ten outside sources were read in full as arXiv preprints, and fourteen were not opened beyond their bibliographic record or not at all (Appendix B); the published versions and the correction notices of refs. [40] and [41] could not be reached.

## 1. Summary

The paper uses Cu L3-edge RIXS on Sr2CuO3 to estimate the quantum Fisher information (QFI) of the spin-1/2 chain and reports a normalised QFI (nQFI) above 6 at the zone boundary at 35 K, which would certify at least 7-partite entanglement, and above 4 at 220 K. The witness framework is correct and the data are good. What holds: the sum rule and threshold are applied correctly (B-01, B-02), the two-spinon continuum is measured cleanly (A-03), nQFI near the zone boundary is about 6 and certifies at least 6-partite entanglement at about 2.7 standard errors on the best point (D-01, D-02), and a depth of at least 4 survives at 220 K (E-04). What does not: the headline value is one point at 6.07 with a counting-statistics error of 0.39, which is 1.2% above the 7-partite threshold; the opposite zone boundary and a second figure give 4.1 and 6.5; the error bars omit calibration, fit and model uncertainty, which the paper's own SM figures put at 10 to 25% at that momentum; and the conversion from RIXS to S(q, omega) and the absolute scale come from the extended Hubbard model and a sum rule described in one sentence, so the extraction is model-assisted, not direct. The main reason is that the depth of 7 is not established by the evidence and that "establish RIXS as a probe" outruns one material, one geometry and one model-defined projection.

**In plain language.** The authors measured how the magnetic excitations of a one-dimensional copper-oxide chain scatter X-rays and used a formula to turn that into a number that bounds how many spins must be entangled together. Their best point lands almost exactly on the line between "at least 6 spins" and "at least 7 spins", and the measurement uncertainty they quote is larger than that gap. The conversion from X-ray intensity to spin response depends on a computer model of the material, and some sources of error are not included. The data do support strong entanglement among at least six spins.

## 2. What the paper establishes

- The witness. The criterion f_Q > m for (m+1)-partite entanglement, with spin-1/2 generator widths, and the tanh-squared sum rule are the published ones and are correctly applied, including the single-component normalisation of the total moment (B-01, B-02, B-03). Finite resolution lowers the integral for symmetric broadening, so the bias of the resolution is conservative (C-001).
- The spectra. A two-spinon continuum with J = 250 meV and 35 meV resolution is clearly measured; its broadening at 220 K near the zone boundary is visible (A-03, E-01, E-02). The sample was checked by XAS (A-02).
- The physics. The QFI grows toward the zone boundary where the staggered correlations are strongest (B-05, D-05). The thermodynamic-limit expectation for an ideal chain at 35 K is about 5.6 to 5.7, close to the measured scale (calculation from C-005).
- The depth. nQFI near q = 0.5 is about 6 and exceeds 5 at 2.7 standard errors on the best point, certifying at least 6-partite entanglement (D-01, D-02); at 220 K it is about 4.6, certifying at least 4-partite entanglement at about 4 standard errors above 3 (E-03, E-04).
- The context. The statement that this is among the larger depths reported in a solid stands on the paper's own list (F-01, F-03); the idea that this particular spin entanglement has not been probed by RIXS is not contradicted by the nearest earlier RIXS work, which concerns orbitals (F-06).
- Practices done well: complete SM derivations of the sum rule at arbitrary q; a localised d-d standard candle for the angular intensity; ED with explicit Gamma variation and DMRG with L = 128; sensitivity checks of the theoretical curve to U and V (SM Figs. 7, 8); temperature scans at four momenta.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline depth sits at the threshold (C-08, D-01, D-02)

The 7-partite claim rests on the point at q = +0.497 in Fig. 3c: nQFI = 6.07 +/- 0.05 (reading) with an error bar of +/-0.39. The threshold for 7 is 6, so the point is 0.07 above it (1.2% of the value, 0.18 standard errors, about 57% probability of exceeding it on statistics alone). The point at q = -0.50 reads 4.13 +/- 0.33, 3.8 standard errors lower on counting statistics; Fig. 4c gives 6.5 +/- 0.45 at q = -0.48 for the same temperature, while Fig. 3c gives 2.6 at q = -0.475. For an ideal Heisenberg chain at 35 K the expectation from Menon et al. (extrapolated, 5.6 to 5.7 +/-0.3) is below 6. The statement that the depth is "robust against modest uncertainties in the projection factor" fails at the 7-partite level: a 1.2% change moves it, while the Delta S = 1 projection at q = 0.5 differs by 10 to 14% over the range of Gamma in Fig. A2 before the sum-rule rescaling, whose net effect the paper does not let one compute. What stands is at least 6-partite (18% margin, 2.7 standard errors). What would resolve it: an uncertainty including systematics and a zone-boundary nQFI whose lower limit exceeds 6, shown for both signs of q.

#### I-2: Error bars leave out the calibration and subtraction uncertainties at the zone boundary (A-04, A-05)

The error bars contain Poisson counting only (captions of Figs. 3 and 4). SM Fig. 2 shows the d-d normalisation standard candle disagreeing with its own model by 10 to 15% scatter and by up to about 20 to 25% near |q| = 0.4 to 0.52 (above the model line at negative q, below it beyond q = +0.5), where the correction factors differ between +q and -q (about 1.4 against 1.0). The elastic and phonon fit is stated to separate the features only for 0.12 < |q| < 0.4; at q = 0.48 the continuum lower edge is 49 meV and at 0.497 it is 7 meV, inside the 13 meV elastic line and the 26 and 61 meV phonons. nQFI is proportional to the normalisation. What would resolve it: the d-d residual and an alternative fit carried into the nQFI uncertainty, and a cumulative f_Q versus energy cutoff at |q| >= 0.45.

#### I-3: The extraction is model-assisted and its two key steps are not validated or described (C-04, C-07, C-10, F-07)

The abstract says the QFI is "extracted directly"; the paper says the extraction needs "an additional, theory-assisted cross-section projection" (C-10). The projection N(q, Gamma) comes from ED on rings of at most 16 sites (grid 1/16, N from 0.65 to 1.00 between q = 7/16 and 1/2, with no interpolation rule), without size convergence or tests at other U, V (Fig. 2c, App. C). The model dependence of N is not quantified; the SM's argument that N does not depend on U and V is a separate, Minor point (C-06 below). The absolute scale is set by one sentence on the S(S+1)/3 sum rule with no ranges or treatment of the unmeasured zone, and nQFI is proportional to it. The method is not checked against an independent S(q, omega), so agreement with the same model is not a test. "Establish RIXS as a probe" is therefore a demonstration in one case. What would resolve it: the scale and projection procedures with ranges and sensitivities, ED at other L, U, V, Gamma, and one independent comparison.

#### I-4: Agreement with the Hubbard model is neither independent nor temperature-matched (D-04)

The theory curve in Fig. 3c is a T = 0, L = 128 DMRG calculation (App. C.2) compared with 35 K data; no theory is drawn at 220 K. The data are scaled with the same model's projection and sum rule, so agreement of shape is partly built in. The data follow the line within 15 to 25% over the zone, with a one-sided offset below it at 0.4 < |q| < 0.47 and equality of the zone-boundary value on one side only. What would resolve it: theory at the measured temperatures with the instrument resolution, and the +q and -q data separately.

## 4. Minor and cosmetic points

- C-05: the model parameters come from earlier spectroscopy with alternatives the SM lists (U about 5 t_h; V = 0, 2 t_h); the SM tests the theoretical nQFI against them but not the projection. Minor.
- C-06: SM S8 says N(q, Gamma) is "determined solely by experimental parameters" and argues it with an ultrashort-lifetime replacement that is outside its range for the paper's own numbers (J/Gamma about 0.9, SM S3B; the source [85] voices the caution for doped, itinerant systems, C-006); no ED at other U, V tests it. The main text already says the factor is benchmarked with a specific Hamiltonian, so no conclusion rests on the statement. Minor (lowered from Major in Phase 7).
- C-09: the method is asserted to extend across cuprates and edges; untested, and the paper itself says the projection must be recomputed for each case. Minor.
- D-03: "quantitatively follows the EHM result at every measured momentum" holds within 15 to 25% and not on every point. Minor.
- E-03: at 220 K the nQFI of 4.6 +/- 0.4 is 1.6 standard errors above 4; at least 4-partite is better supported than 5-partite. The projection is for the ground state. Minor.
- E-05: the purity argument in SM S9 (intensive purity near 1) implies a purity near 0 for a macroscopic chain, and the witness does not need purity. Minor.
- F-02: the depths quoted for KCuF3 (four-partite) and Cs2CoCl4 (tripartite) differ from the preprints of the cited papers (at least bipartite); both have correction notices whose content could not be read. Cannot Evaluate; Minor.
- F-04: the plotted values in the cited work support "at most bipartite", but the source also gives a larger bilayer value and calls its values lower bounds. Minor.
- F-05: that 1D criticality is "essential" is a causal claim from a comparison of different methods and materials. Minor.
- F-08: the outlook on charge, orbital and nonequilibrium sectors is not tested here. Minor.
- Cosmetic: kBT/J at 35 K is 0.0121 for J = 250 meV (the paper writes 0.013), and 0.076 at 220 K appears as "0.08" in the main text; the four momenta of SM Fig. 6 (-0.46 to -0.39) are called "near 0.45"; the "+/- 0.9" on f_Q = 8.2 was not found in the preprint of [45]; the cosine/sine construction in SM S6C is attributed to [48] and was not found there.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given (the intake question was not asked because the run was automated).

## 6. References

Ten references were read in full as arXiv preprints (Appendix B).

- Support their use: [38] Hauke (sum rule; resolution gives a lower bound), [36] Hyllus (bound), [98] Menon (divergence; supplies the 35 K expectation), [88] Bisogni (spin-conserving channel).
- Support in part: [85] Jia (the short-lifetime limit holds as stated; the paper's regime is J/Gamma of about 0.9), [45] Mazza (8.2 matches; the error bar was not found; the source's depth is larger than "comparable"), [11] Bippus (bipartite supported by the plotted values; a larger bilayer value in the text), [48] Ren (an orbital RIXS witness; one attribution not found), [40] Scheie and [41] Laurell (the preprints say at least bipartite; corrections exist and were not read).
- Not opened: [61], [84], [97], [73], [70], [96], [43], [99], [66]-[69] and [95]. The records of all of them (C-012 to C-024) matched on the lookup in Phase 7.

## 7. Methods

Eight topics (05_methods.md). Sound: the witness and sum rule (Topic 8); the sample, geometry and resolution description (Topic 7, in part); a localised d-d standard candle (Topic 1, in design); a full ED cross section, not only the short-lifetime expansion (Topic 3, in design). Gaps: calibration uncertainty (Topic 1), the elastic and phonon subtraction at |q| >= 0.4 (Topic 2), convergence and independence of the projection (Topic 3), the undescribed scale (Topic 4), statistics and internal consistency of the zone-boundary values (Topic 5), the ground-state projection at 220 K (Topic 6), and data and code availability (Topic 7).

## 8. What would settle the open questions

1. nQFI at |q| = 0.45 to 0.5 for both signs of q, with an uncertainty including calibration, fit and projection, tabulated with counts and momentum resolution (I-1, I-2).
2. The cumulative f_Q versus energy cutoff at |q| >= 0.45 for several elastic and phonon fit models (I-2).
3. The absolute-scale procedure with ranges and alternatives, and the projection N(q) on a fine q grid with other L, U, V and Gamma (I-3).
4. The theory curve at 35 K and 220 K with the experimental resolution, and the projection at temperature (I-4, E-03).
5. One independent check of the method: polarisation-resolved Delta S = 1 data or the neutron S(q, omega) for the same crystals (I-3).
6. The corrected published versions of refs. [40] and [41], for the quoted depths (F-02).

There are no Critical findings; the smallest set that would remove the Major findings on the headline depth is items 1 and 2 together with item 3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-08: "the observed entanglement depth is robust against modest uncertainties in the projection factor" | established in part (at least 6-partite is robust, 7 is not) |
| C-10: QFI "extracted directly from the measured spin fluctuation spectrum" | established in part (a model-assisted estimate) |
| D-02: "at least 7-partite spin entanglement" in Sr2CuO3 | established in part (at least 6-partite) |
| D-04: depth "agrees with Hubbard-model expectations" | established in part |
| E-04: depth "persists to elevated temperatures" | established |
| F-01: "one of the largest entanglement depths yet reported in a solid" | established |
| F-07: "establish RIXS as an experimental probe of many-body spin entanglement" | established in part (a demonstration in one case) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the interchain coupling is extremely weak, rendering the chains effec… | 1 | Supported | none | Medium |
| A-02 | We verified that the cleaved surfaces remained unoxidized by monitori… | 1 | Supported | none | Medium |
| A-03 | These features are directly visible in our high-resolution (∼ 35 meV)… | 1 | Supported | none | High |
| A-04 | we first correct for self-absorption [95] and normalize each spectrum… | 2 | Partially Supported | Major | Medium |
| A-05 | After fitting and subtracting the elastic and phonon contributions, t… | 2 | Partially Supported | Major | Medium |
| A-06 | Weak intensity near qchain = 0 at ∼ 0.5 eV, above the upper edge of t… | 2 | Supported | none | Medium |
| B-01 | For spins with local moment S = 1/2, these become hmax = 1/2 and hmin… | 1 | Supported | none | High |
| B-02 | Crucially, the QFI density is experimentally accessible through a sum… | 1 | Supported | none | High |
| B-03 | Total moment sum rules require that ∫dq d(ℏω)S(q, ℏω) = S(S + 1)/3 fo… | 1 | Supported | none | High |
| B-04 | The same criticality also implies that the QFI at the antiferromagnet… | 1 | Supported | none | High |
| B-05 | Away from QAF, the residual phase winds with distance, causing longer… | 1 | Supported | none | Medium |
| C-01 | In the ultrashort core-hole lifetime limit, the direct spin-flip (∆S… | 2 | Supported | none | Medium |
| C-02 | At /qchain/ = 0.5 r.l.u., the spectral weight arises entirely from ∆S… | 2 | Supported | none | Medium |
| C-03 | assuming an inverse core-hole lifetime of Γ ∼ 0.5th (th being the hop… | 1 | Supported | none | Medium |
| C-04 | The full projection factor for Sr2CuO3, which accounts for both magne… | 2 | Partially Supported | Major | Medium |
| C-05 | All model parameters used are fixed by independent spectroscopic expe… | 1 | Partially Supported | Minor | Medium |
| C-06 | Hence, N (q, Γ) is determined solely by experimental parameters such… | 2 | Unsupported | Minor | Medium |
| C-07 | to place the spin QFI on an absolute scale, we normalize the projecte… | 2 | Unsupported | Major | Medium |
| C-08 | We emphasize that the observed entanglement depth is robust against m… | 2 | Partially Supported | Major | High |
| C-09 | making the procedure extendable across cuprates at the Cu L3 edge and… | 2 | Unsupported | Minor | Medium |
| C-10 | By projecting the RIXS cross section onto the appropriate spin excita… | 2 | Partially Supported | Major | High |
| D-01 | The resulting momentum-dependent QFI, shown in Fig. 3(c), peaks sharp… | 3 | Partially Supported | Major | Medium |
| D-02 | We detect at least 7-partite spin entanglement in the model one-dimen… | 3 | Partially Supported | Major | Medium |
| D-03 | After accounting for experimental resolution broadening, the extracte… | 2 | Partially Supported | Minor | Medium |
| D-04 | The observed entanglement depth agrees with Hubbard-model expectations | 2 | Partially Supported | Major | Medium |
| D-05 | Because the superexchange in Sr2CuO3 is exceptionally large, the chai… | 1 | Supported | none | Medium |
| E-01 | At 220 K, the two-spinon continuum broadens and loses spectral weight… | 1 | Supported | none | High |
| E-02 | Spectra at intermediate temperatures near /qchain/ = 0.45 r.l.u. evol… | 1 | Supported | none | Medium |
| E-03 | Near the zone boundary, by contrast, the loss and broadening of two-s… | 2 | Partially Supported | Minor | Medium |
| E-04 | persists to elevated temperatures. | 2 | Supported | none | Medium |
| E-05 | we expect that the thermal (Gibbs) state that describes the state of… | 1 | Unsupported | Minor | High |
| F-01 | revealing one of the largest entanglement depths yet reported in a so… | 2 | Supported | none | Medium |
| F-02 | Inelastic neutron scattering has witnessed at least four-partite enta… | 1 | Cannot Evaluate | Minor | Low |
| F-03 | high-resolution neutron measurements at millikelvin temperatures find… | 1 | Supported | none | Medium |
| F-04 | in two-dimensional cuprates, sum-rule integrations of uncalibrated in… | 1 | Partially Supported | Minor | Medium |
| F-05 | The comparison with two-dimensional cuprates shows that, even for com… | 2 | Unsupported | Minor | Medium |
| F-06 | despite the widespread use of RIXS as a probe of magnetic excitations… | 2 | Supported | none | Low |
| F-07 | Our results establish RIXS as an experimental probe of many-body spin… | 2 | Partially Supported | Major | Medium |
| F-08 | provide a platform for extensions to charge and orbital sectors and n… | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Hauke, M. Heyl, L. Tagliacozzo, P. Zoller, Measuring multipartite entanglement through dynamic susceptibil… | full_text | confirmed |
| C-002 | P. Hyllus et al., Fisher information and multiparticle entanglement, Phys. Rev. A 85, 022321 (2012) | full_text | confirmed |
| C-003 | A. Scheie et al., Witnessing entanglement in quantum magnets using neutron scattering, Phys. Rev. B 103, 2244… | full_text | confirmed |
| C-004 | P. Laurell et al., Quantifying and Controlling Entanglement in the Quantum Magnet Cs2CoCl4, Phys. Rev. Lett.… | full_text | confirmed |
| C-005 | V. Menon et al., Multipartite entanglement in the one-dimensional spin-1/2 Heisenberg antiferromagnet, Phys.… | full_text | confirmed |
| C-006 | C. Jia, K. Wohlfeld, Y. Wang, B. Moritz, T. P. Devereaux, Using RIXS to uncover elementary charge and spin ex… | full_text | confirmed |
| C-007 | V. Bisogni et al., Femtosecond dynamics of momentum-dependent magnetic excitations from resonant inelastic x-ray scattering in C… | full_text | confirmed |
| C-008 | F. Mazza et al., Quantum Fisher information in a strange metal, arXiv:2403.12779 (2024); journal reference Nature Physics 2026 | full_text | confirmed |
| C-009 | F. Bippus et al., Entanglement in the pseudogap regime of cuprate superconductors, Phys. Rev. B 112, L081110… | full_text | confirmed |
| C-010 | T. Ren et al., Witnessing Quantum Entanglement Using Resonant Inelastic X-ray Scattering (2024) | full_text | confirmed |
| C-011 | L. J. P. Ament, M. van Veenendaal, T. P. Devereaux, J. P. Hill, J. van den Brink, Resonant inelastic x-ray sc… | metadata | unverified |
| C-012 | L. J. P. Ament, G. Ghiringhelli, M. Moretti Sala, L. Braicovich, J. van den Brink, Theoretical demonstration… | metadata | unverified |
| C-013 | J. Lorenzana, G. Seibold, R. Coldea, Sum rules and missing spectral weight in magnetic neutron scattering in the cuprates, Phys. Rev. B 72, 224511 (2005) | metadata | unverified |
| C-014 | R.-P. Wang et al., Saturation and self-absorption effects in the angle-dependent 2p3d resonant inelastic X-ray scattering spectra of Co3+, J. Synchrotron Rad. 27, 979 (2020) | metadata | unverified |
| C-015 | J.-S. Caux, R. Hagemans, The four-spinon dynamical structure factor of the Heisenberg chain, J. Stat. Mech. 2006, P12013 | metadata | unverified |
| C-016 | J. Schlappa et al., Probing multispinon excitations outside of the two-spinon continuum in Sr2CuO3, Nat. Commun. 9, 5394 (2018) | metadata | unverified |
| C-017 | J. Schlappa et al., Spin-orbital separation in the quasi-one-dimensional Mott insulator Sr2CuO3, Nature 485, 82 (2012) | metadata | unverified |
| C-018 | Y. L. Wang, G. Fabbris, M. P. M. Dean, G. Kotliar, EDRIXS, Comput. Phys. Commun. 243, 151 (2019) | metadata | unverified |
| C-019 | A. O. Scheie et al., Proximate spin liquid and fractionalization in the triangular antiferromagnet KYbSe2, Nat. Phys. 20, 74 (2024) | metadata | unverified |
| C-020 | W. Simeth, P. Laurell, A. Scheie, Quantum Fisher information in semiclassical magnon systems, arXiv:2607.20424 (2026) | metadata | unverified |
| C-021 | T. Ami et al., Magnetic susceptibility and low-temperature structure of the linear chain cuprate Sr2CuO3, Phys. Rev. B 51, 5994 (1995) | metadata | unverified |
| C-022 | K. Maiti, D. D. Sarma, T. Mizokawa, A. Fujimori, Electronic structure of one-dimensional cuprates, Phys. Rev. B 57, 1572 (1998) | metadata | unverified |
| C-023 | A. C. Walters et al., Effect of covalent bonding on magnetism and the missing neutron intensity in copper oxide compounds, Nat. Phys. 5, 867 (2009) | metadata | unverified |
| C-024 | E. G. Sergeicheva et al., Unusual magnetic excitations in the weakly ordered spin-1/2 chain antiferromagnet Sr2CuO3, Phys. Rev. B 95, 020411 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Read as preprints only: the ten sources C-001 to C-010 were read as arXiv versions; the published versions were not read. Refs. [40] and [41] carry correction notices (Crossref) whose content could not be reached (journals.aps.org returned HTTP 403), so claim F-02 is Cannot Evaluate.
- Not opened (C-011 to C-024; only their bibliographic records were confirmed): refs. [61], [84], [97], [73], [70], [96], [43], [99], [66]-[69], [95] and [50]; claims that rest on them (A-01, A-06, B-03, B-05, C-01, F-06) carry Medium or Low confidence and no negative verdict depends on them.
- The published version of the paper itself (Phys. Rev. X 16, 041064, per the arXiv record) was not read; the review is of arXiv v1.
- Raw spectra, the ED and DMRG code and the numbers behind Figs. 3c and 4c are not available; all nQFI values, N(q) values and the SM Fig. 2 residuals are read off figures (reading uncertainties are stated where used).
- The literature on RIXS entanglement was not searched beyond the paper's references and ref. [48] (F-06).
- The ideal-chain value of about 5.6 to 5.7 at 35 K is this review's extrapolation of two numbers in [98] under a stated scaling form, with an uncertainty of about 0.3 that is the reviewer's estimate; it is an expectation, not a measured quantity.
- Momentum resolution, counting times, photon numbers and the number of crystals are not stated in the paper, so statistics could not be recomputed.
