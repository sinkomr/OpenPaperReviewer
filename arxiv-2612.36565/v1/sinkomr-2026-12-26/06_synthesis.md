# Review of "Distributed coupling of two-level systems to phonons governs glassy low-temperature behavior"

| | |
|---|---|
| Paper | arXiv:2612.36565v1 |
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

The paper measures specific heat and mechanical loss on evaporated amorphous silicon films of varying density, combines them within the standard tunneling model (STM) to get an effective TLS-phonon coupling gamma, simulates deformation potentials in one atomistic model, and concludes that a broad distribution of couplings reconciles thermal and acoustic TLS densities and explains the glassy range. The measurements show something worth reporting: across these films the linear specific heat changes by about three decades while the loss plateau changes by less, and in the low-density films the plateau stays near 1e-4 to 3e-4. The explanation is not established. The coupling is solved for each pairing of two different films from the two quantities being reconciled; the simulated log-normal distribution, put through the paper's own equations, would give an effective coupling near 1 eV, about 6 to 50 times the inferred 21 to 173 meV; and the fitted gamma ~ P^-1/3 gives a loss that still rises as P^1/3.

**In plain language.** Glasses lose energy at very low temperature through tiny two-state defects. The authors show that in silicon films, counting these defects by heat capacity and by vibration damping gives trends that do not match. Their proposed reason, that defects couple to sound with widely varying strengths, is not tested by their data, and their computer model of it gives numbers far from what the measurements imply.

## 2. What the paper establishes

- The linear specific-heat coefficient, and with Eq. 1 n0, spans about three decades across the films (B-04; recomputed 3.1 decades), consistent with earlier reports [C-001]. The new 19-35 nm films extend the data to lower density.
- Specific heat depends strongly on growth conditions below about 50 K, and the thinner film can hold more heat at low temperature than a thicker one (B-01, B-02).
- The excess cubic term follows n0 ~ c_ex^2 (free exponent 1.97 +- 0.23) (B-05).
- The loss plateau and the sound-velocity slope fall with thickness and growth temperature, and beta = alpha Q0^-1 with ratios 0.20-0.30 K^-1 over about two decades (C-01, C-03, C-04, C-06). This is a clean, internally consistent data set.
- The Tersoff model gives broadly distributed deformation potentials, roughly log-normal (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The distributed-coupling explanation is not tested and its simulated form disagrees with the data (E-03, E-05, E-04, E-06, E-16)

The experiments give one effective gamma per film pairing; this cannot show the width of a distribution (E-04). Under Eqs. 2 and 4, with gamma independent of asymmetry and tunneling parameters, n0 = (P/2)<ln(4t/tau_min(gamma_i))> and Q0^-1 = pi P <gamma_i^2>/(2 rho v^2). The logarithm is 10-18, so Eq. 6 returns a gamma close to the rms of the distribution whatever its width; a numerical average over the simulated transverse log-normal (rms 1.08 eV) returns 1.11 eV. The paper itself says inferred values correspond to the square root of the second moment (p. 17-18). The measured values are 0.021-0.17 eV (Fig. 4b, Table SM2). So the simulated distribution does not describe both measurements, and no other log-normal is tested (E-03; the paper's caveat on p. 14 that the model may not match quantitatively leaves the claim unshown). The techniques do weight a distribution differently, but this does not move the inferred coupling much (E-05), and the statement that longer measurement windows lower it (E-06) is not derived. The title claim goes with these (E-16). The escape would be a correlation between gamma and the tunneling parameters (as in [C-003]) or a film-dependent distribution with rms of tens of meV; the paper calculates neither. Resolution: propagate a stated distribution to n0 and Q0^-1 for each film and compare.

#### I-2: The "reconciliation" is a per-film fit, and the STM alternative is not excluded (E-14, E-13, E-15, D-01)

No sample in Tables SM1 and SM2 has both a specific-heat and a loss measurement, although p. 11 says both are measured "on the same materials". The films differ in thickness and sometimes in growth rate or temperature, v_t is missing for five calorimetry films, and the pairing is not stated; plausible pairings reproduce the tabulated gamma_t only to within about 7-25% (D-01, a minor gap, since the trend in gamma survives any of them). Solving for one gamma per pairing absorbs any n0/Q0^-1 ratio, so it cannot show that the discrepancy comes from distributed couplings and not a breakdown (E-14). Weakly coupled additional excitations, proposed by Black [C-009], fit the same numbers; field independence and a shared void association do not discriminate (E-15). The non-proportionality itself holds in narrowed form (E-13): ref. [49] [C-001], which shares authors and five of the calorimetry films, reported n0 and P proportional with a fixed gamma, and the paper does not discuss this. It assumed gamma, and its loss films stopped at 4.32e22 (about 4.5e22 on the Fig. 4 density scale), so the new low-density films are the likely difference, but the paper should say so. Ref. [25] [C-005] had already raised a distributed gamma as a speculation.

### 3.2 Major

#### I-3: The loss plateau varies 79-fold and gamma ~ P^-1/3 does not saturate it (E-12, E-10)

Q0^-1 runs from 4.2e-6 to 3.3e-4 (Table SM1). It is level, within a factor 2.4, only up to about 4.5e22 cm^-3, not across the density range as the abstract and conclusions suggest (E-12). With Eq. 4, gamma ~ P^-1/3 gives Q0^-1 ~ P^1/3, a tenfold rise over three decades of P. A weighted refit (-0.35 +- 0.04) supports the exponent itself; the problem is what it implies for Q0^-1. The two axes share n0 (E-10).

#### I-4: One full-density simulation is taken as representative (E-02)

The model has 4.98e22 cm^-3, the density of crystalline Si and above all films, where measured TLS densities are smallest; its 1,989 double wells are not selected by asymmetry or tunneling splitting. Ref. [49] [C-001] notes such excitations are absent in full-density simulations. Resolution: void-containing cells spanning the measured densities with thermally active TLSs selected.

## 4. Minor and cosmetic points

- Fig. 4c equals Eq. 4 with the polarization-averaged gamma and transverse v_t; it is low by a factor of about 1.5 relative to Eqs. 2 and 6 (D-03, D-04).
- p. 11 calls gamma transverse; the quoted 26-211 meV are polarization averages (transverse 21-173 meV) (D-02).
- Proportionality of n0 and Q0^-1 above 4.7e22 rests on one n0 point (D-05).
- gamma and P anti-correlation is partly algebraic (D-06).
- "Proportionality" of n0 and c_ex contradicts the fitted square law (B-06); the prefactor a has wrong units (B-05).
- The supplement says both that the fit used c1 T + c3 T^3 and that tabulated values came from a fit with c5 T^5; c5 errors do not exclude a T^5 term (B-03).
- The densest point's n0 error bar in Figs. 2 and 4a, and its gamma of 182 +- 362 meV, are far larger than the tabulated 10% on c1 suggests.
- Fig. 4 puts samples 4-8 a uniform 0.20e22 above their densities in [C-001] (not pointed out); Table SM1 gives 4.4 for sample 5 where Fig. 4 has 4.53. Density is monotonic in thickness only at fixed rate (A-02); uniform densification is not what [C-002] reports (A-03); its TLS-void link is qualitative (A-04, B-07).
- p. 7 gives oxygen below 0.1 at.%; [C-001] reported about 4-5 at.% in its 45 C films and up to 1 at.% in its higher-temperature films, which include samples 4-8. The paper should reconcile the two (methods).
- 23 nm (table) versus 24 nm (text) for the loss film, grown at different rates (C-02).
- The 11% correction recomputes to 12-16% and borrows a simulated gamma_max ratio (E-08).
- The "largest dataset" priority claim is unsupported (C-05).
- The interaction theory cited implies universal P gamma^2, hence -1/2 (E-11).
- Fig. 5 labels arithmetic means as effective couplings, though the text argues for the rms (E-07).

## 6. References

Refs. [49] [C-001], [46] [C-002], [39] [C-003], [58] [C-004], [25] [C-005] and [35] [C-006] were read as preprints. [46] and [39] support their use only in part; [49] supports the data points it is cited for but reached a contrary conclusion on proportionality. [10] [C-007] was read as abstract only. [20] [C-013] and [26] [C-014] could not be read.

## 7. Methods

Sound: nanocalorimetry with large signals in the low-density films, clear loss plateaus and velocity slopes, tabulated fitted values. Gaps: film pairing unstated, mixed gamma conventions, incomplete fit reporting, a single unmatched simulation, no forward test of the distributed model, no data or code statement.

## 8. What would settle the open questions

1. (Critical) Compute n0, Q0^-1 and the inferred gamma from an explicit gamma distribution (including any correlation with tunneling splitting) for each film.
2. (Critical) Calorimetry and loss on co-deposited films, or a stated pairing with propagated error.
3. (Critical) An independent coupling or relaxation-time measurement (echo, time-resolved specific heat) on a low-density and a high-density film.
4. A discussion of why the result differs from ref. [49].
5. Simulations of void-containing cells with selection of thermally active TLSs.
6. Corrected Fig. 4c and labels.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: TLS density spans three decades | established |
| C-06: correlations and a deeper connection | established |
| E-01: log-normal fits to the simulation | established |
| E-03: log-normal describes both measurements | not established |
| E-04: broad distribution shown by the results | established in part |
| E-05: techniques probe different moments | established in part |
| E-10: P^-1/3 and the glassy range | established in part |
| E-12: modest variation and saturation of Q0 | established in part |
| E-13: single coupling constant cannot explain | established in part |
| E-14: discrepancy resolved; STM intact | not established |
| E-16: title claim | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | growth conditions | 1 | Supported | none | High |
| A-02 | density versus thickness | 1 | Partially Supported | Minor | High |
| A-03 | uniform densification | 2 | Partially Supported | Minor | Medium |
| A-04 | nanovoid correlation | 2 | Partially Supported | Minor | High |
| B-01 | temperature range of the dependence | 1 | Supported | none | High |
| B-02 | heat capacity of thin versus thick film | 1 | Supported | none | Medium |
| B-03 | soft-potential and T^5 fits | 2 | Partially Supported | Minor | Medium |
| B-04 | TLS density spans three decades | 2 | Supported | none | High |
| B-05 | quadratic n0-c_ex relation | 2 | Supported | none | High |
| B-06 | proportionality versus square law | 2 | Contradicted | Minor | High |
| B-07 | common defect | 2 | Partially Supported | Minor | Medium |
| B-08 | field independence | 1 | Supported | none | Medium |
| C-01 | loss trend | 1 | Supported | none | High |
| C-02 | maximum at 24 nm | 1 | Partially Supported | Minor | High |
| C-03 | sound-velocity slope | 1 | Supported | none | High |
| C-04 | beta proportional to Q0 | 2 | Supported | none | High |
| C-05 | largest single-material dataset | 2 | Unsupported | Minor | Medium |
| C-06 | correlations and a deeper connection | 2 | Supported | none | High |
| D-01 | pairing of thermal and acoustic films | 2 | Partially Supported | Minor | High |
| D-02 | range of gamma | 2 | Partially Supported | Minor | High |
| D-03 | P values in Fig. 4c | 2 | Partially Supported | Minor | High |
| D-04 | self-consistency | 2 | Contradicted | Minor | High |
| D-05 | proportionality at high density | 2 | Unsupported | Minor | High |
| D-06 | anti-correlation not an artifact | 2 | Partially Supported | Minor | High |
| E-01 | log-normal fits to the simulation | 2 | Supported | none | Medium |
| E-02 | simulation represents amorphous materials | 3 | Unsupported | Major | Medium |
| E-03 | log-normal describes both measurements | 3 | Unsupported | Critical | High |
| E-04 | broad distribution shown by the results | 3 | Partially Supported | Major | High |
| E-05 | techniques probe different moments | 3 | Partially Supported | Major | High |
| E-06 | longer times lower the inferred gamma | 3 | Unsupported | Major | High |
| E-07 | second moment | 1 | Supported | none | Medium |
| E-08 | underestimate from tau_min | 2 | Partially Supported | Minor | High |
| E-09 | distribution must change | 2 | Supported | none | Medium |
| E-10 | P^-1/3 and the glassy range | 3 | Partially Supported | Major | High |
| E-11 | interaction interpretation | 3 | Unsupported | Minor | Medium |
| E-12 | modest variation and saturation of Q0 | 2 | Partially Supported | Major | High |
| E-13 | single coupling constant cannot explain | 3 | Partially Supported | Major | Medium |
| E-14 | discrepancy resolved; STM intact | 3 | Unsupported | Critical | High |
| E-15 | no additional non-TLS excitations | 3 | Unsupported | Major | High |
| E-16 | title claim | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. R. Queen, X. Liu, J. Karel, H. C. Jacks, T. H. Metcalf, F. Hellman, Two-level systems in evaporated amorphous silicon, J. Non-Cryst. Solids 426, 19 (2015) | full_text | confirmed |
| C-002 | H. C. Jacks et al., Structural tunability and origin of two-level systems in amorphous silicon, Phys. Rev. Mater. 6, 045604 (2022) | full_text | confirmed |
| C-003 | H. M. Carruzzo and C. C. Yu, Why phonon scattering in glasses is universally small at low temperatures, Phys. Rev. Lett. 124, 075902 (2020) | full_text | confirmed |
| C-004 | A. Fefferman et al., Elastic measurements of amorphous silicon films at mK temperatures, J. Low Temp. Phys. 187, 654 (2017) | full_text | confirmed |
| C-005 | M. Molina-Ruiz et al., Decoupling between propagating acoustic waves and two-level systems in hydrogenated amorphous silicon, Phys. Rev. B 104, 024204 (2021) | full_text | confirmed |
| C-006 | M. Molina-Ruiz et al., Origin of mechanical and dielectric losses from two-level systems in amorphous silicon, Phys. Rev. Mater. 5, 035601 (2021) | full_text | confirmed |
| C-007 | D. R. Queen, X. Liu, J. Karel, T. H. Metcalf, F. Hellman, Excess specific heat in evaporated amorphous silicon, Phys. Rev. Lett. 110, 135901 (2013) | abstract | confirmed |
| C-008 | H. M. Carruzzo et al., Distribution of two-level system couplings to strain and electric fields in glasses at low temperatures, Phys. Rev. B 104, 134203 (2021) | abstract | confirmed |
| C-009 | J. L. Black, Relationship between the time-dependent specific heat and the ultrasonic properties of glasses at low temperatures, Phys. Rev. B 17, 2740 (1978) | abstract | confirmed |
| C-010 | X. Liu, B. E. White Jr., R. O. Pohl et al., Amorphous solid without low energy excitations, Phys. Rev. Lett. 78, 4418 (1997) | abstract | confirmed |
| C-012 | X. Liu, D. R. Queen, T. H. Metcalf, J. E. Karel, F. Hellman, Hydrogen-free amorphous silicon with no tunneling states, Phys. Rev. Lett. 113, 025503 (2014) | abstract | confirmed |
| C-013 | J. F. Berret and M. Meissner, How universal are the low temperature acoustic properties of glasses?, Z. Phys. B 70, 65 (1988) | metadata | unverified |
| C-014 | B. E. White Jr. and R. O. Pohl, Elastic properties of amorphous solids below 100 K, Z. Phys. B 100, 401 (1996) | metadata | unverified |

## Appendix C: Limits of this review

- Preprints were read in place of published versions for six sources; refs. [10], [16], [34], [41], [45] as abstracts; [20] and [26] not at all (eScholarship was refused by the network proxy; no other copy found). Refs. [38], [40], [57] were not used for any verdict.
- No raw curves, simulation inputs or pairing table are available, so gamma values could only be reconstructed approximately.
- The statement that a broad distribution returns a gamma near its rms assumes the STM with gamma independent of asymmetry and tunneling parameters; a correlated model was not tested.
- Values read from figures carry about 10% uncertainty unless stated.
