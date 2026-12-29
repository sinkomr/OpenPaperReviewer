# Review of "Collapse and Inversion of the Josephson Potential in a Strongly Driven Superconducting Circuit"

| | |
|---|---|
| Paper | arXiv:2607.14344v3 |
| Notices on the paper | none found on the [version listing](https://arxiv.org/abs/2607.14344v3) |
| Review | standard, 2026-12-29 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | GPT-6.2-sol (gpt-6.2-sol), effort: medium (phases 0–6 and separate phase 7) |
| Tool | Codex CLI 0.180.0 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.


[Evidence map](00_extraction.md) · [Checklist and bibliography](01_checklist_and_references.md) · [Claims registry](02_claims_registry.md) · [Methods](05_methods.md)

## 1. Summary

The paper presents two complementary signatures of a driven Josephson circuit passing through a minimum of its effective coupling. A transition falls out of view and returns at high power. A state-referenced microwave signal changes sign in the same region. The simplest symmetric model explains both observations through a zero and sign change of the leading cosine coefficient. **The largest gap in the argument is the identification of a relative detector signal with a definite phase distribution of the driven transmon.** The spectrometer loses the line in the interval of interest, and the detector measures a reference-dependent difference while state populations are changing. The observations strongly favor the proposed mechanism within the model. They leave room for residual terms at the minimum and for population transfer during the readout.

**In plain language.** A superconducting circuit can trap its electrical phase in a potential well. Strong microwaves appear to flatten the well and bring it back upside down. One measurement shows that a resonance returns, and another shows that the circuit’s microwave response reverses direction. Locating the trapped state precisely would require following the same quantum state through the dimmest part of the measurement.

## 2. What the paper establishes

**The drive reaches a second frequency branch.** The geometry, mode structure and calculated shift give a consistent route to strong modulation (A-07, A-08, A-10, A-17, A-19, A-20). The squared phase participation inferred from the cross-Kerr gives the right scale for the first Bessel zero. The ideal cosine coupling filters odd drive harmonics, and the two small avoided crossings in the insets illustrate why a fast ramp can preserve useful contrast (B-08, C-01–C-03). Fig. 19 resolves a real loss of return probability beyond the crossing (C-06).

**The spectroscopic revival survives independent processing.** In acquisition 1317 the response minimum falls from about 1.955 GHz to about .75 GHz before fading, returns near .86 GHz at .803 mW and rises to about 1.19 GHz at 1.30 mW. This sequence survives changing the background statistic and frequency window on clearly resolved portions (D-04, D-06, D-14, Methods 5). Correcting both microwave compression and the power-dependent cavity detuning before conversion addresses real sources of nonlinearity (D-01, D-03).

**The readout supplies independent information about direction.** A preparation-dependent conditional signal reverses relative to a common ground reference (E-03, E-04, E-06). The same rotation applies to both clouds, removing a common phase. The predicted conditional response remains sensitive around the leading zero because the first-order Bessel function is positive there (E-01, E-02). The calculation reproduces the order of the ridges and the sharp turn (E-08). Spectroscopy alone has an exact sign degeneracy in Eq. 1 (D-15, D-21).

**Several useful results survive independently of the phase interpretation.** The pulse shaping comparison and the 98.9% assignment result at 332 ns concern a lower-power operating point (F-01, F-27, F-28). The leading averaging argument predicts suppression and recovery of the cosine and a sharp return of charge dispersion. The finite-drive calculation reveals a small residual splitting (B-03, B-17, B-20). These results distinguish a large tunable first harmonic from a much smaller pair process (B-28, F-15).

## 3. Main problems

### 3.1 Critical

No headline result loses all experimentally or theoretically meaningful support. The supportable form of each is specified in section 9.

### 3.2 Major

#### I-1: A missing line leaves the minimum unresolved (D-07, D-16)

On p. 4 the authors acknowledge loss of contrast at the proposed zero. The abstract goes further by asserting that the driven potential reaches zero. The archived sweep begins at 100 MHz. Six rows between .504 and .604 mW are excluded from the position fit. Changing the smoothing width at .564 mW moves the selected extremum from 202 to 281 to 1238 MHz (Topic 5). That variability supports an unresolved interval. It provides no measured zero.

![Spectroscopy ridge and charge limits](figures/p4.png)

*The black curves continue through the low-contrast region. The salmon wavefunctions are calculated. From Fig. 3 of Sercan Deve et al., arXiv:2607.14344v3, cropped from the 300 dpi page render. The numerical reanalysis uses [C-054].*

At the first zero of J0 the leading drive average is a charging Hamiltonian. The lowest spacing varies between zero and 412 MHz with charge. The charge-mean transition stays near 206 MHz. In the full driven problem, a higher harmonic survives even when the single-pair term vanishes (C12, Figs. 2 and 13). The 12,300-photon location is quantitatively credible given the low-field coupling. Its calibration already uses the conjectured dependence (Topic 4). A charge sweep with an independently calibrated field and low-frequency detection could set a bound on residual couplings and identify the closing transition.

#### I-2: A reversal of relative contrast leaves phase and stability conditional (D-19, E-13, E-14, E-15)

![Referenced quadrature changes side near the fitted minimum](figures/p5.png)

*The horizontal line is the reference. Compare the relative ordering away from it on either side of the reversal. From Fig. 4 of Sercan Deve et al., arXiv:2607.14344v3, 300 dpi crop.*

Translation through π flips the sign of a cosine moment, and it preserves every energy spacing at matched coupling magnitude. This makes the conditional signal especially valuable. Over the relevant power interval J1 keeps the same sign. A global demodulation reflection also preserves the occurrence of a reversal (D2, Fig. 15). Those facts rule out two simple alternatives.

The measured quantity is a projection relative to the dominant cloud after ground preparation. Its order can change if the occupied branches change. Even a perfectly calibrated first moment would leave the higher moments undetermined. Equation C15 proves a consequence of translation. Inferring translation from the observed difference needs the model of the wells and the correspondence of the occupied states. The conditional-field calculation propagates individual labels, while the data contain mixtures. A steady cavity with a 600 ns integration window also admits a stationary mixture. This limits the evidence for dynamical stabilization of a specified state at the bare unstable point. A state-resolved signed phase probe with a controlled kick and hold would test the localization and restoring motion separately (E-14, E-15).

#### I-3: Usable power range and protection from transitions have different tests (C-13, C-17)

The wide sweep demonstrates useful resilience. Figure 11 shows an allowed two-photon crossing at exact SQUID symmetry and a symmetry-breaking one-photon gap. The small mixing expected for rapid traversal of the examples explains how those crossings can coexist with a visible ridge. Figure 19 shows consequential state loss, including substantial transfer out of the excited preparation after passage. The abstract’s absolute language exceeds what retaining contrast establishes.

![Both preparations and cooldowns under a rectangular pulse](figures/p26.png)

*Follow the decline of the prepared-state probabilities in the shaded band. From Fig. 19 of Sercan Deve et al., arXiv:2607.14344v3, 300 dpi crop.*

Low final-state energy excludes simple direct drive absorption into several endpoints. Cascades and intermediate high levels remain possible. Counting labeled dips assigns no rate budget, and a separate rectangular stimulus with passive depletion differs from the simultaneous long measurement. The scattering analysis [C-016] and the extra-mode calculations [C-029] motivate these alternatives. Repeat the population measurement during the actual pulse with a swept drive frequency, matched depletion and time resolution.

#### I-4: The pulse-dependent loss has several possible causes (C-08, F-07, F-12)

The loss of conditional separation, charge sensitivity and reduced return make a practical limitation credible. Identifying an inevitable Landau–Zener contribution requires the local gap and slew rate for each populated branch. The leading average admits degeneracies at selected ideal charges. At zero offset the finite-frequency calculation gives an excited doublet gap of about 8.12 MHz (Topic 3). Other offsets have finite gaps. Even a nominal exact crossing without coupling can preserve charge identity. Round-trip occupation integrates transfer, heating, charge switching, hold and readout. The parity-lifetime calculation in [C-032] describes a different parameter set and explicitly quotes its short lifetime at the zero. The passage framework [C-045] highlights the missing local dynamics. The practical limitation applies most directly to this driven island and pulse family. A charge-resolved speed/hold scan with independently measured parity and bath rates would distinguish these mechanisms and quantify their scope.

#### I-5: The higher harmonic is a resource with an unresolved protection scale (F-16)

The high-frequency model cancels the leading cosine while retaining a pair-hopping term. The outlook proposes a route to protection. It requires a regime in which localization and low driven leakage coexist [C-031] [C-032]. In C4 the stated 17 MHz is much smaller than 103 MHz charging energy, a limitation explicitly recognized there. Applying the printed C12 formula gives about 8.11 MHz, further reducing that ratio (B-14). The open issue for this proposal is whether the same drive can produce a deep well and preserve the encoded states as parameters change. Show how the desired barrier and suppression of the residual odd term coexist with acceptably low leakage, controllable transitions and improved lifetime under the same operating conditions.

## 4. Minor and cosmetic points

- Specify which gap closes (B-05). Page 3 already gives the charge endpoints. The charge ensemble can span a degeneracy while the integer-charge 01 transition stays finite.
- Describe suppression in terms of the actual ramp (C-18). Appendix C4 already explains why an allowed two-photon gap can have negligible effect on this scan.
- Specify the comparison class for uniqueness (F-14). The p. 6 comparison concerns hardware. The authors cite earlier theoretical mechanisms, including a sign change and second harmonic in [C-032, Eq. 21 and Fig. 4].
- Reconcile the reported 14% SQUID current gain with the 31 and 34 nA entries (9.7%), the participation conventions and the 40% fractional change in participation (A-13, A-14, A-18). The coupling product agrees much better than the separate normalization.
- Check the quadrature for odd harmonics in B3 and B7 and the signs of restoring terms in C3. The static root and algebraic elimination survive those corrections (A-17, B-08, B-09).
- Report the coefficient, sign and gap of the pair term separately. A one-period propagation gives an excited doublet splitting near 8.12 MHz at zero offset (B-14, B-20, Topic 3). A stroboscopic moment requires an averaging check before identification with C14 (B-15, E-17).
- Appendix F defines the frequency difference in the reverse order to the negative anharmonicity in the main text. The weaker line is consistent with the predicted branch where visible (D-10–D-13). Frequency uncertainty and conditional preparation would make the assignment quantitative.
- Heating can coexist with the nonmonotonic frequency shift. The broadening, missing contrast, population transfer and parity times have different diagnostics (C-09, D-08, D-09, E-12).
- Clarify reference [36], which repeats the previous link, and repair the doubled resolver strings on [42,45]. Specify the scope of numerical agreement, first-evidence language, and the distinction between repeatability and preservation (F-02, F-13). Remaining local qualifications are indexed in Appendix A and explained in the corresponding group blocks.

## 5. Concerns raised at intake

None (standard review).

## 6. References

The transition studies support searching for extra modes, symmetry filtering and frequency separation. They leave device-specific rates open [C-016] [C-018] [C-024] [C-028] [C-029]. The readout benchmark separates repeatability from full state preservation [C-026]. Effective-Hamiltonian and protected-state work supports the mechanism and exposes the limits of a priority or protection claim [C-030] [C-031] [C-032]. Charge dispersion and Floquet freezing have direct theoretical precedents [C-033] [C-034]. The passage review supplies the speed dependence [C-045]. The Zenodo record and inspected files substantiate public access for selected material [C-054]. Each of the thirteen priority works was reached at least in part. Details of version and citation fit are in 04_references.

## 7. Methods

The study combines device simulation with spectroscopy, signed conditional readout, power-transfer tests and post-drive state classification. The power correction and common IQ reference are important controls. Two measurements constrain different quantities while sharing the drive model. The independent spectroscopy check confirms the revival before model calibration. Numerical propagation confirms that the residual doublet scale matters near the minimum. One device, two distinct cooldown protocols and missing propagation of power and assignment errors limit quantitative generalization. Figures 3 and 18 use the same data. See Topics 1–9 and the checklist in 05_methods.md.

## 8. What would settle the open questions

1. Track state-specific phase against a weak calibrated Josephson reference across a charge-tuned crossing. Apply a phase kick and monitor return during variable holds. This distinguishes a translated stationary distribution from a mixture with changed contrast.
2. Use independently calibrated microwave occupation and charge-resolved low-frequency spectroscopy. Report upper limits for both harmonics and the gap where the tone disappears.
3. Measure full transfer matrices versus local sweep slope, drive frequency and plateau time with the exact pulse used for Fig. 4. Separate state assignment from final-state disturbance.
4. Converge Floquet moments over the drive period, derive the signed pair coefficient in the same convention, and show whether a high-barrier design survives the measured losses.

There are no Critical findings requiring a minimal control set.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-17: free of any detrimental unwanted transitions | established in part |
| D-06: we observe its revival | established |
| D-16: driven potential goes to zero | established in part |
| E-06: A clear sign reversal of the readout signal is observed | established |
| E-13: inverts as the power increases | established in part |
| E-14: A readout experiment reveals a π-shift of the localization of the transmon states after the collapse | established in part |
| E-15: The inversion corresponds to the stabilization of the transmon at its unstable equilibrium point | established in part |
| F-12: sets a new limitation for strongly driven Josephson circuits | established in part |
| F-16: This paves the way for a fully dynamical implementation of an intrinsically protected qubit | established in part |

## Appendix A: Verdict for every claim

[A – Circuit and context](03_scrutiny/group_A.md) · [B – Averaging and harmonics](03_scrutiny/group_B.md) · [C – Drive resilience and population transfer](03_scrutiny/group_C.md) · [D – Power calibration and spectroscopy](03_scrutiny/group_D.md) · [E – Readout and localization](03_scrutiny/group_E.md) · [F – Performance and implications](03_scrutiny/group_F.md)

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|

| A-01 | leverage microwave drives for control and measurement of quantum | 1 | Supported | none | High |
| A-02 | increasing the drive power is desirable for improving the | 1 | Partially Supported | Minor | Medium |
| A-03 | careful choice of circuit symmetries and parameters can mitigate | 2 | Supported | none | High |
| A-04 | the presence of spurious circuit modes spoils the resilience | 2 | Partially Supported | Minor | Medium |
| A-05 | replacing the conventional linear dipole coupling between qubit and | 2 | Partially Supported | Minor | Medium |
| A-06 | asymptotic suppression by placing the resonator much higher in | 1 | Supported | none | High |
| A-07 | a grounded transmon embedding a symmetric SQUID is read | 1 | Supported | none | High |
| A-08 | pI = 0.49 of the resonator current | 2 | Supported | none | High |
| A-09 | pL = 0.49 of the resonator inductance | 2 | Supported | none | High |
| A-10 | cross-Kerr interaction with amplitude χz /2π = −122 kHz | 2 | Supported | none | High |
| A-11 | the regime ωa /ω01 ≫ 1 | 1 | Partially Supported | Minor | Medium |
| A-12 | The next one is the first excited mode of | 1 | Partially Supported | Minor | Medium |
| A-13 | demonstrating a 40% increase as compared to the Square | 1 | Supported | none | High |
| A-14 | the current running through the SQUID only increases by | 1 | Contradicted | Minor | Medium |
| A-15 | decreases the zero-point current fluctuations of the resonator by | 1 | Supported | none | High |
| A-16 | reduces the dipolar coupling by a factor greater than | 1 | Supported | none | High |
| A-17 | In the steady state, we find ϕ∆ = − | 2 | Supported | none | High |
| A-18 | φzpf = 0.09 are the zero-point phase fluctuations of | 2 | Partially Supported | Minor | Medium |
| A-19 | where p = pI pL is the coupling dilution | 1 | Supported | none | High |
| A-20 | effectively flux-drives the transmon with θac = pφzpf n | 2 | Supported | none | High |
| A-21 | At their heart, Josephson junctions provide the nonlinearity necessary | 1 | Supported | none | High |
| A-22 | The strength of these nonlinear interactions grows with the | 1 | Partially Supported | Minor | Medium |
| A-23 | stronger drives could accelerate qubit control [2, 3] and | 1 | Partially Supported | Minor | Medium |
| A-24 | and improve coupler operation [6, 7], the stabilization of | 1 | Cannot Evaluate | Minor | Low |
| A-25 | strong drives will be needed to prepare nonclassical mechanical | 1 | Cannot Evaluate | Minor | Low |
| A-26 | One of the most prominent mechanisms responsible is the | 2 | Supported | none | High |
| B-01 | zero at θac ≈ 2.405 | 1 | Supported | none | High |
| B-02 | If the drive frequency ωd is higher than the | 2 | Partially Supported | Minor | Medium |
| B-03 | a high-frequency flux drive can lower the height of | 2 | Supported | none | High |
| B-04 | the tunneling of Cooper pairs originally mediated by the | 2 | Partially Supported | Minor | Medium |
| B-05 | the spectrum becomes gapless | 2 | Partially Supported | Minor | High |
| B-06 | finite transition frequencies and charge insensitivity recover | 1 | Supported | none | High |
| B-07 | a similar averaging has been analyzed in the context | 1 | Supported | none | High |
| B-08 | As such, tuning the static flux θdc can select | 2 | Supported | none | High |
| B-09 | a high-frequency drive can average it by a factor | 2 | Supported | none | High |
| B-10 | no more selection rules hold, and the charge-driven transmon | 2 | Partially Supported | Minor | Medium |
| B-11 | every harmonic will collapse at a different drive amplitude | 2 | Supported | none | High |
| B-12 | they line-up almost perfectly | 2 | Supported | none | High |
| B-13 | this feature is entirely captured by the second-order correction | 2 | Partially Supported | Minor | Medium |
| B-14 | we estimate at the collapse EJ2 /h = 17 | 2 | Contradicted | Minor | High |
| B-15 | The static theory reproduces exactly the evolution of the | 2 | Partially Supported | Minor | Medium |
| B-16 | the parity of the wavefunctions is also well-defined for | 1 | Partially Supported | Minor | Medium |
| B-17 | the circuit transition frequencies are reduced and charge sensitivity | 2 | Supported | none | High |
| B-18 | Their sign change at the collapse point is a | 1 | Supported | none | High |
| B-19 | the averaging theorem applies and one can recast the | 2 | Partially Supported | Minor | Medium |
| B-20 | a gap in the Floquet spectrum between the first | 2 | Supported | none | High |
| B-21 | they change sign at the collapse point, and their | 2 | Partially Supported | Minor | Medium |
| B-22 | the dressed levels 0 and 1 are either degenerate | 2 | Supported | none | High |
| B-23 | placing the circuit away from any protected regime | 2 | Supported | none | High |
| B-24 | It is however closed at the collapse | 2 | Supported | none | High |
| B-25 | We will neglect it in the rest of the | 2 | Supported | none | High |
| B-26 | the acceleration averaged over a drive period is zero | 1 | Supported | none | High |
| B-27 | this transmon-parity protection is rather weak as it does | 2 | Supported | none | High |
| B-28 | it can also be understood as mediating the tunneling | 1 | Supported | none | High |
| C-01 | there is a large number of multiexcitation resonances in | 2 | Supported | none | High |
| C-02 | even for 2% asymmetry, the gap is only of | 2 | Supported | none | High |
| C-03 | Yet the gap is only ∼ 15 kHz | 2 | Supported | none | Medium |
| C-04 | gaps smaller than 1 MHz are traversed diabatically | 2 | Partially Supported | Minor | Medium |
| C-05 | the remaining ones are either canceled by the coupling | 2 | Partially Supported | Minor | Medium |
| C-06 | the probability remains close to 1 before decreasing significantly | 2 | Supported | none | High |
| C-07 | the energy spectrum turns gapless at Ng = 0.0 | 2 | Partially Supported | Minor | Medium |
| C-08 | Landau-Zener transitions [42, 45] between the gapless Floquet modes | 2 | Partially Supported | Major | Medium |
| C-09 | the parity lifetime can become on the order of | 2 | Partially Supported | Minor | Medium |
| C-10 | these transitions cannot be mediated by intrinsic multi-excitation resonances | 2 | Supported | none | High |
| C-11 | Transition 3 can most likely be categorized as a | 2 | Partially Supported | Minor | Medium |
| C-12 | the number of drive-induced state transitions in CD2 is | 1 | Supported | none | High |
| C-13 | the majority of the drive-induced state transitions observed in | 2 | Partially Supported | Major | Medium |
| C-14 | Transitions 4 and 7 are the only potential intrinsic | 2 | Partially Supported | Minor | Medium |
| C-15 | a consequence of drive-induced transitions involving spurious extrinsic degrees | 2 | Partially Supported | Minor | Medium |
| C-16 | resilient to multi-excitation resonances | 2 | Supported | none | High |
| C-17 | free of any detrimental unwanted transitions | 3 | Partially Supported | Major | High |
| C-18 | coupling free of activated multi-excitation resonances | 3 | Partially Supported | Minor | Medium |
| C-19 | offset-charge fluctuations are suspected to be the origin of | 2 | Supported | none | Medium |
| C-20 | a smaller range of the charge dispersion is sampled | 2 | Unsupported | Minor | Medium |
| C-21 | the incurred population loss after their diabatic traversal is | 2 | Partially Supported | Minor | Medium |
| C-22 | We believe it has remained inaccessible up to now | 2 | Unsupported | Minor | Medium |
| C-23 | through the combination of a symmetry-protected coupling and large | 2 | Partially Supported | Minor | Medium |
| C-24 | this leaves two other options for these transitions | 2 | Partially Supported | Minor | Medium |
| C-25 | significant population in 2⟩ (3⟩) | 2 | Supported | none | High |
| C-26 | An explanation could be given by successive Landau-Zener transitions | 2 | Supported | none | Medium |
| C-27 | Transitions 1 and 6 occur at similar photon numbers | 2 | Supported | none | High |
| C-28 | a small decrease of the QND fidelity | 2 | Partially Supported | Minor | Medium |
| D-01 | we send an offresonant tone to the resonator and | 1 | Supported | none | High |
| D-02 | we find P0 = 41.2 nW/photon | 2 | Partially Supported | Minor | Medium |
| D-03 | The model contains a single fit parameter used for | 2 | Supported | none | High |
| D-04 | frequency decreases with increasing power, while simultaneously its linewidth | 2 | Supported | none | High |
| D-05 | the signal vanishes completely | 2 | Partially Supported | Minor | Medium |
| D-06 | we observe its revival | 2 | Supported | none | High |
| D-07 | qubit frequency going down to zero | 3 | Unsupported | Major | High |
| D-08 | This nontrivial power dependence excludes typical effects such as | 2 | Partially Supported | Minor | Medium |
| D-09 | we attribute it to a reduction of the system | 2 | Partially Supported | Minor | Medium |
| D-10 | the faint signature at high power is identified to | 2 | Partially Supported | Minor | Medium |
| D-11 | we measure α/2π ≈ −EC /h | 2 | Partially Supported | Minor | Medium |
| D-12 | α = ω01 − ω12 | 2 | Contradicted | Minor | High |
| D-13 | it goes down at first | 2 | Supported | none | High |
| D-14 | a nonlinear qubit frequency shift consistent with the renormalization | 2 | Supported | none | High |
| D-15 | qubit spectroscopy is only sensitive to the absolute value | 1 | Supported | none | High |
| D-16 | driven potential goes to zero | 3 | Partially Supported | Major | Medium |
| D-17 | The fit excellently captures the evolution of the qubit | 2 | Partially Supported | Minor | Medium |
| D-18 | around 12.3×103 photons, the signal vanishes completely | 2 | Supported | none | High |
| D-19 | allows us to unambiguously reveal both the collapse and | 2 | Partially Supported | Major | Medium |
| D-20 | near the collapse α goes down | 2 | Partially Supported | Minor | Medium |
| D-21 | since qubit spectroscopy is only sensitive to the absolute | 1 | Supported | none | High |
| E-01 | the dominant one around the collapse | 2 | Supported | none | High |
| E-02 | the conditional displacement is orthogonal to the unconditional one | 2 | Supported | none | High |
| E-03 | integration is only performed at the end to ensure | 1 | Supported | none | High |
| E-04 | the IQ distributions for preparation in 1⟩ are rotated | 2 | Supported | none | High |
| E-05 | our determination of the dressed-ground-state reference was appropriate | 2 | Partially Supported | Minor | Medium |
| E-06 | A clear sign reversal of the readout signal is | 2 | Supported | none | High |
| E-07 | the readout signal for all observed states suddenly crosses | 2 | Partially Supported | Minor | Medium |
| E-08 | there is a clear agreement between simulation and data | 2 | Supported | none | High |
| E-09 | only a scalar multiplication is required to match the | 2 | Supported | none | High |
| E-10 | a trivial mirroring that occurs during demodulation of the | 2 | Partially Supported | Minor | Medium |
| E-11 | we observe an increase in the population of higher | 2 | Supported | none | High |
| E-12 | a result of thermal excitation as the qubit frequency | 2 | Partially Supported | Minor | Medium |
| E-13 | inverts as the power increases | 3 | Partially Supported | Major | Medium |
| E-14 | A readout experiment reveals a π-shift of the localization | 3 | Partially Supported | Major | Medium |
| E-15 | The inversion corresponds to the stabilization of the transmon | 3 | Partially Supported | Major | Medium |
| E-16 | directly analogous to an inverted pendulum | 2 | Supported | none | High |
| E-17 | these values follow the same trajectory as the averaged | 2 | Partially Supported | Minor | High |
| E-18 | they all collapse around 12.3 × 103 photons and | 2 | Partially Supported | Minor | Medium |
| E-19 | All system parameters that enter the equation are determined | 2 | Partially Supported | Minor | Medium |
| E-20 | it does not change the relative difference between the | 2 | Partially Supported | Minor | Medium |
| E-21 | The separation between the dressed excited and ground states | 1 | Partially Supported | Minor | Medium |
| E-22 | Scaling of the y-axis is the only free parameter | 2 | Supported | none | High |
| E-23 | the resonator nonlinearity alone is not sufficient to explain | 2 | Partially Supported | Minor | Medium |
| E-24 | are affected in the same way | 2 | Partially Supported | Minor | Medium |
| F-01 | We find an optimal fidelity of 98.9% in 332 | 2 | Supported | none | High |
| F-02 | a good approximation of the QND measurement fidelity FQND | 2 | Partially Supported | Minor | Medium |
| F-03 | the remaining error contribution ϵℓ = [P (ℓm 0s | 2 | Partially Supported | Minor | Medium |
| F-04 | This points towards a significant measurement-induced relaxation | 2 | Partially Supported | Minor | Medium |
| F-05 | allowing a fair comparison of the measured drive-induced excitations | 2 | Partially Supported | Minor | Medium |
| F-06 | charge sensitivity is restored, exposing the system to chargeinduced | 2 | Supported | none | High |
| F-07 | triggers unwanted transitions through Landau-Zener processes | 2 | Partially Supported | Major | Medium |
| F-08 | the transmon is expected to suffer from measurement-induced dephasing | 2 | Supported | none | Medium |
| F-09 | Detuning the drive is expected to significantly reduce the | 2 | Partially Supported | Minor | Medium |
| F-10 | Control of the offset charge in combination with pulse | 2 | Partially Supported | Minor | Medium |
| F-11 | This will enable the quantum control of the transmon | 2 | Unsupported | Minor | Medium |
| F-12 | sets a new limitation for strongly driven Josephson circuits | 2 | Partially Supported | Major | Medium |
| F-13 | gives the first evidence of this phenomenon | 3 | Cannot Evaluate | Minor | Low |
| F-14 | our circuit uniquely produces an effective cos 2φ̂ contribution | 2 | Partially Supported | Minor | Medium |
| F-15 | while simultaneously canceling the cos φ̂ contribution at the | 2 | Supported | none | High |
| F-16 | This paves the way for a fully dynamical implementation | 2 | Partially Supported | Major | Medium |
| F-17 | All data, analysis code, and measurement software are publicly | 1 | Partially Supported | Minor | Medium |
| F-18 | collapse and inversion of the Josephson potential is a | 2 | Partially Supported | Minor | Medium |
| F-19 | opens up novel avenues for the control of superconducting | 2 | Partially Supported | Minor | Medium |
| F-20 | This resilience enables us to access drive powers | 2 | Supported | none | High |
| F-21 | Since the strength of drive-activated processes depends on the | 2 | Supported | none | High |
| F-22 | speeding up the decay of M by ∼25% | 1 | Partially Supported | Minor | Medium |
| F-23 | which reduces the excited state thermal population to a | 2 | Partially Supported | Minor | Medium |
| F-24 | Transitions between the ground and excited states contribute ϵt | 1 | Partially Supported | Minor | Medium |
| F-25 | the driven relaxation time is 40% of the undriven | 1 | Supported | none | High |
| F-26 | the overlap of the ground and excited state distributions | 1 | Partially Supported | Minor | Medium |
| F-27 | the measurement rate increases significantly faster for the three-segment | 1 | Supported | none | High |
| F-28 | the assignment infidelity decreases with increasing A1 | 1 | Supported | none | High |
| F-29 | we typically measure a sizable thermal population in 1⟩ | 1 | Supported | none | High |
| F-30 | They typically feature mesoscopic junctions [47–50], or multiple circuit-modes | 2 | Cannot Evaluate | Minor | Low |
| F-31 | fully protected cos 2φ̂ qubit | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|

| C-016 | [W. Dai et al., doi:10.1103/zdpg-mhpc](https://arxiv.org/pdf/2506.24070v3) · [use and quotation](04_references/ref_16.md) | full text | confirmed |
| C-018 | [M. F. Dumas et al., doi:10.1103/PhysRevX.14.041023](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevX.14.041023/fulltext) · [use and quotation](04_references/ref_18.md) | full text | confirmed |
| C-024 | [A. A. Chapple et al., doi:10.1103/mp2x-zj3y](https://arxiv.org/pdf/2412.07734v2) · [use and quotation](04_references/ref_24.md) | full text | confirmed |
| C-026 | [S. Hazra et al., doi:10.1103/PhysRevLett.134.100601](https://arxiv.org/pdf/2407.10934v2) · [use and quotation](04_references/ref_26.md) | full text | confirmed |
| C-028 | [P. D. Kurilovich et al., arxiv:2501.09161](https://arxiv.org/pdf/2501.09161v2) · [use and quotation](04_references/ref_28.md) | full text | corrected (v2 title and author spelling) |
| C-029 | [S. Hazra et al., arxiv:2606.16055](https://arxiv.org/pdf/2606.16055v2) · [use and quotation](04_references/ref_29.md) | full text | confirmed |
| C-030 | [J. Venkatraman et al., doi:10.1103/PhysRevLett.129.100601](https://arxiv.org/pdf/2108.02861v2) · [use and quotation](04_references/ref_30.md) | full text | confirmed |
| C-031 | [Z. Wang and A. H. Safavi-Naeini, doi:10.1103/PhysRevA.109.042607](https://arxiv.org/pdf/2304.05601v1) · [use and quotation](04_references/ref_31.md) | full text | confirmed |
| C-032 | [S. Chowdhury et al., doi:10.1103/xpxb-d9xd](https://arxiv.org/pdf/2505.00773v2) · [use and quotation](04_references/ref_32.md) | full text | confirmed |
| C-033 | [J. Koch et al., doi:10.1103/PhysRevA.76.042319](https://arxiv.org/pdf/cond-mat/0703002v2) · [use and quotation](04_references/ref_33.md) | full text | confirmed |
| C-034 | [K. Lewellen et al., doi:10.1016/j.newton.2026.100434](https://arxiv.org/pdf/2501.10503v2) · [use and quotation](04_references/ref_34.md) | full text | confirmed |
| C-045 | [O. V. Ivakhnenko et al., doi:10.1016/j.physrep.2022.10.002](https://arxiv.org/pdf/2203.16348v4) · [use and quotation](04_references/ref_45.md) | full text | confirmed |
| C-054 | [S. Deve et al., doi:10.5281/zenodo.24761968](https://doi.org/10.5281/zenodo.24761968) · [use and quotation](04_references/ref_54.md) | selected files only | confirmed for the inspected material |

The remaining 58 entries in [Phase 1](01_checklist_and_references.md) inventory the paper’s bibliography. Their contents remain unverified. The [version record](https://arxiv.org/abs/2607.14344v3) was consulted for the abstract and notices. [Phase 7](07_verification.md) records the independent checks. C-054 covers the inspected parts of the public record and archive. Quotes and access paths are in the individual files.

## Appendix C: Limits of this review

Phase 7 ran in a separate context. Human review remains pending. Phase 1 checked registry metadata. A registry hit alone provided no evidence for a claim. Outside the reading list, unchecked textual uses include the general motivation, the full survey of higher harmonics and the independent priority question. External coverage limits A-24, A-25, F-13 and F-30. Their verdicts record that uncertainty. See the reference groups in [the reference triage](01_checklist_and_references.md). All priority articles were reached, with [18] read in the published version, [28,29] as cited manuscripts and [16,24,26,30–34,45] in open manuscript versions. The source notes specify the versions. No later publisher-only addition can be ruled out.

The supplied appendices were readable. I inspected selected deposited software and reprocessed one archived spectroscopy acquisition. The large conditional shot file timed out on direct and split-range requests. The readout check therefore covers the rendered and recorded distributions, processing logic and equations. Full cryogenic transfer, private lab logs, independent charge histories, convergence of every Floquet branch and the complete Fig. 4 raw-shot pipeline were outside what could be checked. The numerical tests isolate an ideal periodic Hamiltonian and the visible sweep. Statements about the physical cause and protected-state prospects require further measurements.



The four claims with insufficient external coverage concern specific drive applications (A-24), a mechanical-state proposal (A-25), first evidence (F-13), and the prevalence of circuit types (F-30). Background references outside the priority list received bibliographic triage. The coverage of the priority list is sufficient for a provisional technical review.
