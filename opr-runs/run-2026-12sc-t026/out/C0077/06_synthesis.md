# Review of "Nernst Collapse and Finite Thermopower in the Bose Metal"

| | |
|---|---|
| Paper | arXiv:2612.02162v2 |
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

The paper measures resistance, Hall, Seebeck and Nernst signals in nanopatterned YBCO films and finds a temperature range where the film is resistive and has a finite thermopower, while the Nernst signal is below a 10 nV/K floor. That observation stands, within the floor and down to about 10 K. The conclusions drawn from it do not follow as written. Instanton phase slips are argued for only by eliminating other carriers, and no instanton prediction is tested. The eliminations are incomplete: the floor bounds only vortices that carry appreciable entropy, an ordinary low-mobility quasiparticle channel would also give no resolvable Nernst signal, and the current-voltage and activated-model analyses cited against vortices are not shown. The single most important reason is that no signal expected from any excluded carrier is compared with the floor.

**In plain language.** The authors heat one end of a patterned superconducting film and look for a sideways voltage, which moving magnetic whirlpools usually produce. At low temperature they see none although the film still resists current. That is a real and interesting observation. It does not yet show that a particular exotic process is responsible, because more ordinary possibilities would also give a signal too small to see.

## 2. What the paper establishes

- The nanopatterned films show h/2e magnetoresistance oscillations with the period expected for the hole array (A-05), and R_N tunes them from superconducting to insulating behaviour (A-04).
- R_xy is zero within noise below about 40 K in sample AM (A-07).
- On cooling, N falls below about 10 nV/K while the sheet resistance stays finite, in several samples and fields (C-01, C-04); the peak N falls with R_N (C-07), and the collapse lies below the oscillation onset (C-10).
- The thermopower stays finite to 10 K (E-01), so at lower T sample AM shows finite R and S with unresolved R_xy and N (E-02), and exact particle-hole symmetry is excluded (E-03).
- A second method and device reproduce the null (B-04), and the thermal gradient is measured on the film.
- Nernst depends on alpha_xy, so a zero Hall signal alone would not force N = 0 (D-11).
- At higher T the positive Nernst signal changes from a peaked to a linear field profile (C-05), and the field-induced change of S follows the resistance, as vortex flow would give (E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The instanton mechanism is inferred by elimination and not tested (F-01, F-02, F-03, F-07)

No resistance, thermopower or Nernst value is calculated for instantons in the paper, no quantity specific to phase slips is measured, and the Discussion says a complete theory should still explain the residual resistance. The statement that an instanton sheds entropy into a bath is drawn in Fig. 1a but not derived. Fig. 3e shows that two onset temperatures vary with R_Q/R_N, which is R_N rescaled; it contains no instanton quantity, and its boundaries and some T_N0 values do not match Figs. 1 and 3b. The companion theory the paper cites [C-007] does make predictions, among them S/T proportional to ln(omega_c/T) and a pair-channel Lorenz ratio of one quarter. The paper tests neither. At 10-25 K, where it places the Bose metal, its S/T is about 0.07-0.09 uV/K^2 at four temperatures (Fig. 2f), too few and too flat to show a logarithm. The data are compatible with a warp picture [C-007, C-010] but do not select it. **Resolution:** test a quantitative prediction that the alternatives do not share.

### 3.2 Major

#### I-2: A Nernst signal below the floor does not exclude vortex motion (D-04, D-05, D-06)

For flux flow, N = (S_v/k_B) x 6.68 nV/(K Ohm) x rho, where S_v is the vortex transport entropy.

- **SC sample.** Read from Fig. 1d, rho(3 T) is about 390 Ohm at 60 K, 190 at 55 K, 85 at 50 K, 36 at 45 K and 2 at 30 K (reading uncertainty about a factor 1.3). With the AM sample's S_v (Fig. 2f) this predicts about 110, 41, 14, 5 and 0.1 nV/K; the measured values are about 110, 53, 17 and below 10. So the window of "resistance without Nernst signal" below 45 K is what vortex flow would give with this floor (D-06).
- **AM sample.** At 20 K and 9 T, dR is about 1 kOhm, so N < 10 nV/K means S_v < 0.0015 k_B. That is a useful bound. It does not exclude vortex motion with smaller entropy, such as creep at T far below Tc or motion through weak links. In the two-fluid relations [C-005] such motion still gives finite R and S with negligible N and, for a small Hall angle, small R_xy.
- **The "breakdown".** S_v falls smoothly from 0.069 k_B at 70 K to 0.0063 at 30 K and about 0.001 at 25 K (Fig. 2f); the last step is at the noise floor, so no break is resolved at T_N0. No expectation for S_v(T) is stated against which this is anomalous.

**Resolution:** an independent estimate of S_v for this array at 10-25 K and a floor below the signal it predicts.

#### I-3: Two arguments against vortices rest on data that are not shown (D-07, D-08)

The nonlinear I-V exponent staying below 3, and the failure of a thermally activated vortex model for the oscillation amplitude, are described in the Discussion. Neither the curves nor the fit is in the main text or in Figs. S1-S7, and the preprint listing has no ancillary files. These claims cannot be judged. **Resolution:** supply the data and fits.

#### I-4: Fermionic and pair-broken channels are not excluded (A-06, D-09, D-10)

The h/2e oscillations show that pairs take part [C-002]. Their modulation is of order 10% of R or less, so they do not show that no fermions conduct. For quasiparticles N is of order S tan(theta_H): with S of 2 uV/K or less at and below 25 K and tan(theta_H) below 1e-4 (noise of Fig. 2a, which stops at 40 K) this is about 0.2 nV/K, fifty times under the floor. A low-mobility metallic channel therefore reproduces finite R and S with no resolvable R_xy or N. This is an order-of-magnitude estimate, not a calculation of alpha_xy. In my judgement amplitude fluctuations far below Tc would give little Nernst signal anyway (the cited Gaussian theory [C-008] treats only T above Tc), so the null says little about them. **Resolution:** bound the fermionic conductance, for example by the Lorenz ratio.

## 4. Minor and cosmetic points

- A-08: Fig. S4a gives N(30 K, 9 T) = 9 nV/K; Figs. 2c and 2f give about 55-60 nV/K.
- A-09: the vortex-viscosity explanation of the Hall/Nernst temperature gap has no support.
- B-01: a linear gradient does not show negligible heat leak.
- B-02 (cosmetic): the heating power is 0.5 I0^2 R (1 - cos 2wt), not 1 + sin 2wt.
- B-03: the 10 nV/K floor and the processing of the 1500 uW trace are not specified.
- B-05: the "nine distinct samples" are not identified among the eleven patterned curves of Fig. S2c.
- C-02: the Nernst data shown stop near 10 K, above the low-temperature resistance plateau of AM.
- C-03: the SC window is 30 K in Fig. 1d, not 20 K.
- C-06: the sign of a quasiparticle Nernst signal is not set by holes versus electrons.
- C-08: Fig. 3b shows the Nernst temperature window widening with R_N, not shrinking.
- C-09: Fig. S7 does not show the SC/AM/insulator boundaries at several fields.
- D-02: per unit-cell layer the vortex entropy is about 100 times below the reported peak [C-006].
- D-03: the high-field proportionality has a strongly T-dependent coefficient.
- F-05: the instanton origin of the Seebeck signal is a suggestion without calculation.
- F-08: the outlook on qubits and detectors has no supporting result.
- The data statement gives no repository or link.

## 6. References

Refs. 6, 4, 37 and 38 support the uses checked. Refs. 2, 3, 15, 18 and 41 support part of the use: ref. 2 defines warps but no passage on entropy loss to a bath was found; ref. 41 is a theory preprint that takes these data as input, so it is not independent evidence. Refs. 21, 25, 34 and 36 had no open copy found; they and ref. 35 (C-012 to C-016) were not opened, and no verdict rests on them. The sources that were opened were read as arXiv versions. Ref. 37 treats fluctuations above Tc only.

## 7. Methods

Sound: gradient measured on the film with power and frequency checks; antisymmetrized Nernst and Hall data; two methods and two gradients for the null; agreement among Figs. 2b, 2c and 2f. Gaps: the noise floor and processing are not characterized; no expected signal is compared with it; the sample list and ground-state boundaries are inconsistent; one supplementary figure disagrees with the main figure; no data repository.

## 8. What would settle the open questions

The first two are the smallest set for the Critical finding and its main support.

1. Test a discriminating prediction: S(T) from 2 to 25 K on samples with different resistance plateaus, and a Lorenz-ratio measurement.
2. Bound the fermionic conductance in parallel with the pair channel.
3. Estimate S_v for vortices in this array and lower the Nernst floor below the predicted signal, down to 2 K.
4. Show the I-V curves and the activated-vortex fits.
5. Publish the N(B,T) data with fitted uncertainties and a sample table, and reconcile Fig. S4a with Fig. 2c.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: the decoherence channel is isolated | not established |
| C-01: Nernst signal collapses on cooling | established |
| D-04: this breaks vortex scaling | established in part |
| E-02: finite R and S, vanishing Hall and Nernst | established |
| E-03: exact particle-hole symmetry excluded | established |
| D-05: mobile vortices ruled out | established in part |
| D-09: amplitude fluctuations and pair breaking ruled out | established in part |
| F-02: instantons drive the Bose metal | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Channel unresolved | 1 | Supported |  | Medium |
| A-02 | Bose metal defined | 1 | Supported |  | Medium |
| A-03 | Prior reports of 2e, zero-Hall metals | 1 | Supported |  | Medium |
| A-04 | Etch dose tunes R_N, onset unchanged | 1 | Supported |  | Medium |
| A-05 | Oscillation period is h/2e per cell | 1 | Supported |  | High |
| A-06 | Oscillations rule out fermion carriers | 2 | Partially Supported | Major | Medium |
| A-07 | Hall vanishes above T_N0 | 2 | Supported |  | Medium |
| A-08 | Hall vanishes 10 K above Nernst | 2 | Partially Supported | Minor | High |
| A-09 | Vortex viscosity explains Hall/Nernst gap | 2 | Unsupported | Minor | Medium |
| B-01 | Linear gradient means no leak | 1 | Unsupported | Minor | High |
| B-02 | Heater power formula | 1 | Contradicted | Cosmetic | High |
| B-03 | Collapse not a sensitivity limit | 2 | Partially Supported | Minor | Medium |
| B-04 | DC reproduces AC | 1 | Supported |  | Medium |
| B-05 | Nine samples in Fig. S2c | 1 | Cannot Evaluate | Minor | High |
| C-01 | Nernst falls below floor on cooling | 2 | Supported |  | High |
| C-02 | Persists to lowest temperature | 2 | Partially Supported | Minor | High |
| C-03 | SC sample: 20 K window | 1 | Contradicted | Minor | High |
| C-04 | AM sample collapses at 25 K | 1 | Supported |  | Medium |
| C-05 | Field profile evolves from tilted hill | 1 | Supported |  | Medium |
| C-06 | Negative signal from holes | 2 | Unsupported | Minor | Medium |
| C-07 | R_N suppresses Nernst magnitude | 1 | Supported |  | High |
| C-08 | R_N suppresses temperature range | 1 | Contradicted | Minor | High |
| C-09 | Ground-state boundaries weakly field dependent | 2 | Unsupported | Minor | High |
| C-10 | T_N0 below T_osc | 2 | Supported |  | Medium |
| D-01 | Ratio saturates at 0.001-0.1 k_B | 1 | Supported |  | Medium |
| D-02 | Comparable to reported vortex entropy | 2 | Partially Supported | Minor | Medium |
| D-03 | High-T vortex regime | 2 | Partially Supported | Minor | Medium |
| D-04 | Scaling breaks on cooling | 2 | Partially Supported | Major | Medium |
| D-05 | Mobile vortices ruled out | 3 | Partially Supported | Major | Medium |
| D-06 | Nanopatterned films respond differently | 2 | Partially Supported | Major | Medium |
| D-07 | No BKT transition | 2 | Cannot Evaluate | Major | High |
| D-08 | Activated-vortex model fails | 2 | Cannot Evaluate | Major | High |
| D-09 | Amplitude fluctuations and pair breaking ruled out | 2 | Partially Supported | Major | Medium |
| D-10 | Distinct from quasiparticle conduction | 2 | Partially Supported | Major | Medium |
| D-11 | Zero Hall need not mean zero Nernst | 1 | Supported |  | Medium |
| E-01 | Seebeck finite below T_N0 | 2 | Supported |  | High |
| E-02 | Fingerprint: finite R, S; null R_xy, N | 2 | Supported |  | Medium |
| E-03 | Finite S excludes exact particle-hole symmetry | 2 | Supported |  | Medium |
| E-04 | Magneto-Seebeck from vortex motion | 2 | Supported |  | Medium |
| F-01 | Decoherence channel isolated | 3 | Unsupported | Critical | Medium |
| F-02 | Instanton phase slips drive the metal | 3 | Unsupported | Critical | Medium |
| F-03 | Instantons shed entropy locally | 3 | Unsupported | Major | Medium |
| F-04 | No vorticity, no transverse response | 2 | Supported |  | Medium |
| F-05 | Unequal slip weights give Seebeck | 2 | Unsupported | Minor | Medium |
| F-06 | Disorder yields finite resistance | 2 | Supported |  | Low |
| F-07 | Dissipation strength controls instantons | 3 | Unsupported | Major | Medium |
| F-08 | Route to better qubits and detectors | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kapitulnik, Kivelson, Spivak, Colloquium: Anomalous metals: Failed superconductors, Rev. Mod. Phys. 91, 011002 (2019) | full_text | confirmed |
| C-002 | Yang et al., Intermediate bosonic metallic state in the superconductor-insulator transition, Science 366, 1505 (2019) | full_text | confirmed |
| C-003 | Breznay and Kapitulnik, Particle-hole symmetry reveals failed superconductivity in the metallic phase of two-dimensional superconducting films, Sci. Adv. 3, e1700612 (2017) | full_text | confirmed |
| C-004 | Behnia and Aubin, Nernst effect in metals and superconductors: a review of concepts and experiments, Rep. Prog. Phys. 79, 046502 (2016) | full_text | corrected |
| C-005 | P. Ao, Nernst Effect, Seebeck Effect, and Vortex Dynamics in the Mixed State of Superconductors | full_text | corrected |
| C-006 | Rischau et al., Universal bound to the amplitude of the vortex Nernst signal in superconductors, Phys. Rev. Lett. 126, 077001 (2021) | full_text | confirmed |
| C-007 | Levchenko, Liu, Varma, The Bose Metal - A Quantum Critical Phase, arXiv:2612.02163 (2026) | full_text | confirmed |
| C-008 | Ussishkin, Sondhi, Huse, Gaussian superconducting fluctuations, thermal transport, and the Nernst effect, Phys. Rev. Lett. 89, 287001 (2002) | full_text | corrected |
| C-009 | Song et al., Unconventional superconducting quantum criticality in monolayer WTe2, Nat. Phys. 20, 269 (2024) | abstract | confirmed |
| C-010 | Aji and Varma, Topological excitations near the local critical point in the dissipative two-dimensional XY model, Phys. Rev. B 82, 174501 (2010) | full_text | confirmed |
| C-011 | Varma, Quantum-critical fluctuations in 2D metals: strange metals and superconductivity in antiferromagnets and in cuprates, Rep. Prog. Phys. 79, 082501 (2016) | full_text | confirmed |
| C-012 | Ri et al., Nernst, Seebeck, and Hall effects in the mixed state of YBa2Cu3O7-delta and Bi2Sr2CaCu2O8+x thin films: A comparative study, Phys. Rev. B 50, 3312 (1994) | metadata | unverified |
| C-013 | Ienaga et al., Quantum criticality inside the anomalous metallic state of a disordered superconducting thin film, Phys. Rev. Lett. 125, 257001 (2020) | metadata | unverified |
| C-014 | Lin, Nelson and Goldman, Suppression of the Berezinskii-Kosterlitz-Thouless transition in 2D superconductors by macroscopic quantum tunneling, Phys. Rev. Lett. 109, 017002 (2012) | metadata | unverified |
| C-015 | Bøttcher et al., Berezinskii-Kosterlitz-Thouless transition and anomalous metallic phase in a hybrid Josephson junction array, Phys. Rev. B 110, L180502 (2024) | metadata | unverified |
| C-016 | Sochnikov et al., Large oscillations of the magnetoresistance in nanopatterned high-temperature superconducting films, Nat. Nanotech. 5, 516 (2010) | metadata | unverified |

## Appendix C: Limits of this review

- All outside sources that were opened were read as arXiv versions (C-009 only in its abstract and opening), by searching for and reading the passages used, not cover to cover.
- Refs. 21, 25, 34, 35 and 36 were not opened (no open copy found for the first three and ref. 36; one is listed for ref. 35); citation verification is therefore partial.
- Refs. without an identifier in the paper and marked background were not checked.
- I-V data and the activated-model analysis are not supplied.
- Values read from plots carry the uncertainties stated; raw data were not available.
- The vortex and quasiparticle signal estimates are order-of-magnitude calculations by the reviewer.
- No person has checked this review.
