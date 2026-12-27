# Group D: Model and quantitative analysis

Re-read before this group: Sec. V, App. D, App. E; Figs. 3, 4(b), 8, 9 at 220 dpi; references [29], [33], [34] (04_references) and C-007.

**Reviewer's evaluation of Eq. (3).** To check the model claims, Eq. (3) was evaluated numerically as printed: BCS density of states n(ε) = |ε|/sqrt(ε² − Δ²), Fermi functions, coherence factor 1 + Δ²/[ε(ε+δμ)], both quasiparticle branches; Δ0(T) = 1.76 kB Tc tanh(1.74 sqrt(1 − T/Tc)) with Tc = 6.5 K; temperature T + ΔT with the heating of App. E; Eq. (2) for Δ(Is) with Ic read from Fig. 9 with the ac current on (about 2.0, 1.85, 1.58 and 1.1 mA at 2, 3, 4 and 5 K). Results for M at the largest currents shown: 2 K, Is = 1.5 mA: 1.51, 1.53, 1.56, 1.65 for δμ = 0.1, 1, 10, 100 µeV; 3 K, 1.5 mA: 1.22, 1.24, 1.28, 1.39; 4 K, 1.3 mA: 0.95, 0.97, 1.01, 1.10; 5 K, 0.9 mA: 0.77, 0.79, 0.83, 0.91. These match the curves of Fig. 4(b) as read from the plot, so the calculation reproduces the paper's model. Using Ic without the ac current (Fig. 9 red) gives visibly smaller values at 2 K (1.45 at 1 µeV), so the paper's curves correspond to Ic with the ac current on.

### D-01: Dissipated signal proportional to B − A(Is)

**Claim (verbatim).** "We obtained JsQ(Is) ∝ B − A(Is), assuming that all of the conversion efficiency between magnons and quasiparticle spin current density in the superconductor, the magnon attenuation in YIG, and the conversion from magnons to voltage at the Pt detector interface are constant." (Sec. V, p. 4)

**Internal evidence.** The assumptions are stated. Within one device, the change A(0) − A(Is) can reasonably be attributed to a change in the Nb channel, since the control shows nothing else changes with Is (C-04). The absolute normalization B − A(Is) requires comparing two separate devices. In Fig. 3(a) the uncorrected control signal at 2 K (about 97 nV) is smaller than the YIG/Nb signal (about 126 nV), so without correction B − A(0) would be negative; the whole normalization rests on the correction of App. D (D-02). From Fig. 3 and Fig. 4(b), the value of B the paper must have used can be estimated: at 2 K, A(0) − A(1.5 mA) ≈ 17 nV and M(1.5 mA) ≈ 1.55 give B − A(0) ≈ 31 nV, B ≈ 156 nV; at 3 K, ≈ 11 nV and M ≈ 1.4 give B − A(0) ≈ 27 nV, B ≈ 124 nV. Since B − A(0) is a difference of two numbers about five times larger, a 10% change in B changes M − 1 by a factor of about two.

**Literature.** Not needed.

**Alternatives.** The two devices may differ in magnon conductivity, YIG thickness or detector efficiency; any such difference enters B − A(0) directly.

**Standard practice.** Comparing absolute nonlocal signals between separate devices needs a calibration of injector and detector efficiency (P-32, unverified judgement), or a design in which the same device is measured with and without the dissipation channel.

**Strongest reading.** The relative change of A with Is within the YIG/Nb device measures a change in an Nb-related loss channel; the proportionality to B − A(Is) with B from another device is an assumption whose normalization is not validated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Fig. 3; Fig. 4(b); App. D
- **Would settle it:** B measured on the same device (for example by driving the Nb normal or comparing the same detector with the Nb removed), or B − A(0) given with an uncertainty that includes device-to-device variation.

### D-02: Correction of B by local spin Seebeck amplitudes

**Claim (verbatim).** "the correction factor for the applied current value is given as √(40.584/32.186). Accordingly, when determining B, a current of 1.347 mA (4.49 × 10¹⁰ A/m²), obtained by multiplying the current value by this factor, was applied." (App. D, p. 7)

**Internal evidence.** Recomputed: 40.584/32.186 = 1.261; sqrt = 1.123; 1.2 mA × 1.123 = 1.347 mA. The arithmetic agrees. The logic does not cover what App. D itself says must be corrected. The local spin Seebeck voltage of the injector depends on the injector's heating, resistance, spin Hall angle and interface conductance together; raising the current until the local signals match corrects the injector side only. The detector Pt, whose spin Hall angle, resistance and interface also vary from device to device by App. D's own account, is not corrected. Raising the current also raises the injector temperature (App. E shows ~1 K heating at 1.2 mA), which changes magnon generation and propagation non-linearly at 2 K. The measurement of B at 1.347 mA is not shown, and B's value is not given at any temperature (Q-3). It is not stated whether "the device without Nb" in Fig. 8 is the YIG/AlOx/Nb device (Q-4). The estimate in D-01 suggests B is about 27-35% above an I² scaling of the control data plotted in Fig. 3 (97.5 nV × 1.26 ≈ 123 nV against ≈ 156 nV at 2 K; 73 nV × 1.26 ≈ 92 nV against ≈ 124 nV at 3 K); this may reflect non-quadratic scaling, but it cannot be checked.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A correction that sets the normalization of the headline comparison should be shown with its raw data and its uncertainty (P-2, P-3, P-10).

**Strongest reading.** B was measured with an injector current scaled so that the injector's local spin Seebeck amplitude matches; whether this makes B the signal the YIG/Nb device would show without its Nb channel is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. D; Fig. 8; Fig. 3
- **Would settle it:** The B data at each temperature, with a detector-side calibration (for example, the detector's own local spin Seebeck signal) and an uncertainty on B − A(0).

### D-03: Gap suppression by supercurrent, Eq. (2)

**Claim (verbatim).** "The reduction of the superconducting gap under a finite Is may be estimated as follows [29]: Δ(T, Is) = Δ0(T)√(1 − Is²/Ic²)." (Sec. V, p. 5; Eq. (2))

**Internal evidence.** Eq. (2) makes the gap vanish at Is = Ic and reduces it to 0.66 Δ0 at Is/Ic = 0.75, the condition at 2 K and 1.5 mA. It is applied with the measured critical current of a 10 µm wide, 20 nm thick strip. The paper's own fit of Ic(T) (App. E) gives β = 0.504 ± 0.012 in Ic ∝ [1 − (T/Tc)²]^β, far from the exponent 3/2 of the depairing current, which indicates that the measured Ic is not the depairing current (likely limited by vortex entry at the edges of a strip much wider than its Pearl length).

**Literature.** Clem and Kogan (C-007, full text) give the depairing physics of thin dirty films: in Ginzburg-Landau theory the reduced order parameter at a dc current satisfies "f0 (√(2/3) ≤ f0 ≤ 1)" up to the depairing current, so the gap stays at or above sqrt(2/3) ≈ 0.82 Δ0 and does not vanish; they also give "the approximation jd(T)/jd(0) ≈ (1 − t²)^3/2". In that theory the current at f0 = 0.9 is j/jd = (3√3/2)(0.9)(0.1)^½ ≈ 0.74, so at j/jd = 0.75 the gap is only reduced to about 0.95 Δ0, against 0.66 Δ0 from Eq. (2). Clem and Kogan's results, and Anthore et al. (C-004), also assume a uniform current, which they say requires a width below the penetration length (C-004) or below the Pearl length (C-007); the 10 µm strip is wider. The abstract of [29] (C-001; full text not reachable) restricts Bardeen's treatment to "small specimens of dimensions less than the coherence distance", which the strip is not. Whether Eq. (2) appears in [29] could not be checked.

**Alternatives.** The authors may intend Eq. (2) as a phenomenological interpolation. Even so, used with the measured Ic, it overstates the gap suppression compared with the standard theory, by a factor of about six in 1 − Δ/Δ0 at 2 K and 1.5 mA (0.34 against 0.05).

**Standard practice.** The gap suppression in a wide strip should be computed from depairing theory with the actual current distribution, or measured (for example by tunnelling spectroscopy as in C-004, or through the kinetic inductance) (P-14, P-26, P-33).

**Strongest reading.** A supercurrent reduces the gap (C-004). The specific form of Eq. (2), with the measured Ic, is inconsistent with depairing theory and overstates the suppression.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (2); App. E, Eq. (E1), β = 0.504; C-007; C-004
- **Would settle it:** A measurement of Δ(Is) in this strip (tunnel junction or kinetic inductance), or a depairing calculation for the strip's geometry and current distribution, used in place of Eq. (2).

### D-04: Injector heating

**Check.** Recomputed from Fig. 9 and Eq. (E1): with Ic(2 K) ≈ 2.22 mA on the fit line, Ic(0) = 2.22/[1 − (2/6.5)²]^0.504 ≈ 2.33 mA. Inverting the fit for the ac-on values (about 2.0, 1.84, 1.58 and 1.1 mA at 2-5 K) gives T ≈ 3.34, 3.99, 4.77 and 5.72 K, i.e. rises of about 1.34, 0.99, 0.77 and 0.72 K, matching the stated 1.35, 0.96, 0.75 and 0.71 K within reading accuracy. The method gives the temperature of the part of the Nb that limits Ic (likely the part nearest the injector), not necessarily of the YIG under the strip; no uncertainty is given (P-3, P-31). As an estimate it is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: Tc and exponent of the Ic(T) fit

**Check.** Fig. 9 shows the fit following the ac-off data from 2 to 6 K; Tc = 6.5 K agrees with Fig. 2(a). The value β = 0.504 ± 0.012 is reported as a fit result and is plausible from the figure. Its implication for Eq. (2) is taken up in D-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Eq. (3) as an extension of earlier models

**Claim (verbatim).** "we extend the model of the previous studies [19, 20, 32, 33] and obtain JsQ(Is)/JsQ(0) as follows by taking the gap suppression into account" (Sec. V, p. 5)

**Internal evidence.** Eq. (3) is the ratio of two integrals of the Kato-type kernel with δμ in place of the magnon energy, and Δ from Eq. (2). The ratio is well defined and the reviewer's evaluation reproduces Fig. 4(b) (see the note at the top of this file).

**Literature.** Kato et al. [33] (C-003, full text) give the kernel with "the factor [1 + Δ²/E(E + ħω)] … the so-called coherence factor", for spin pumping at frequency ω. For the spin Seebeck effect, their Eqs. (46)-(48) integrate that kernel over the magnon density of states with the thermal weight (E/2kBT)²/sinh²(E/2kBT), i.e. over thermal magnon energies of order kBT ≈ 0.3-0.5 meV here, comparable with Δ. Eq. (3) instead uses a single energy δμ of 0.1-100 µeV. [19] and [32] were not opened; [20] (C-002) is experimental with a model of its own.

**Alternatives.** Not applicable.

**Standard practice.** The δμ = 100 µeV curve (the largest energy tried) already moves M by about 0.1 at 2 K, so using thermal magnon energies might change the curves further; this is untested (P-34).

**Strongest reading.** Eq. (3) uses the coherence factor and density-of-states structure of [33]; replacing the thermal magnon energy distribution of the spin Seebeck case by a single δμ is the paper's own simplification.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); C-003
- **Would settle it:** Eq. (3) evaluated with the spin Seebeck weighting of [33] (integral over magnon energies), compared with the single-δμ curves.

### D-07: Calculated curves agree with the data

**Claim (verbatim).** "The calculated results show good agreement with the experiments." (Sec. V, p. 5)

**Internal evidence.** In Fig. 4(b) the curves follow the data at 2 K over the whole range (data reach about 1.5-1.6 at ±1.5 mA; curves 1.51-1.65). At 3 K the data at the largest currents (about 1.35-1.5) lie at or above the upper curves (1.22-1.39). At 4 K the curves stay within 0.95-1.10 while the end points of the data reach about 1.2. At 5 K both the data (0.6-1.1) and curves (0.8-1.0) are spread. Given the scatter, "good agreement" describes 2 K well, 3 K fairly, and 4-5 K within large noise. The curves were reproduced by the reviewer from Eq. (3) with the stated inputs.

**Literature.** Not needed.

**Alternatives.** The agreement is with the model as specified, including Eq. (2) and the B normalization; what it means is taken up in D-08.

**Standard practice.** Residuals or a goodness-of-fit measure would make the statement quantitative (P-29). No parameter appears to be fitted: δμ is varied, and Tc, heating and Ic are measured.

**Strongest reading.** As written, for the curves as computed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); reviewer's evaluation of Eq. (3)

### D-08: Behaviour quantitatively explained by gap suppression

**Claim (verbatim).** "This behavior is quantitatively explained by the supercurrent-induced suppression of the superconducting energy gap, which enhances magnon dissipation into the superconductor." (Sec. VI, p. 5; Sec. I: "we quantitatively reproduce the experimental results")

**Internal evidence.** The quantitative agreement (D-07) depends on two inputs that do not hold up. (1) Eq. (2) overstates the gap suppression (D-03). Replacing it with the Ginzburg-Landau relation between current and order parameter, and assuming generously that the measured Ic equals the depairing current, the reviewer's evaluation of Eq. (3) gives M(1.5 mA) ≈ 1.09 at 2 K and 1.06 at 3 K (δμ = 1 µeV), against about 1.55 and 1.4 measured, so M − 1 would be about six times too small. If Ic is below the depairing current, as the exponent β = 0.504 suggests, the predicted change is smaller still. (2) The amplitude of M is set by B − A(0), which rests on an unvalidated cross-device correction and is not reported (D-01, D-02); M − 1 changes by a factor of about two for a 10% change in B. With a realistic gap suppression, agreement could be recovered only with a much smaller B − A(0), i.e. a B that the paper does not justify. What remains is the shape: M grows roughly as Is², which any even-in-current effect would also give.

**Literature.** C-007 for the depairing relation; C-004 for the uniform-current condition.

**Alternatives.** Other mechanisms that require the superconducting state and direct contact and are even in current, for example changes in the quasiparticle population at the interface from the current-carrying state other than through a uniform gap reduction, edge-concentrated Meissner currents, or thermal effects at the interface, are not excluded by a quantitative test, because the quantitative test is not decisive.

**Standard practice.** A quantitative explanation needs an independently determined gap suppression and a normalization with an uncertainty (P-4, P-10, P-14, P-33).

**Strongest reading.** A BCS model with a strong, assumed gap suppression and an empirically corrected normalization reproduces the normalized data; a model with the standard depairing relation would not, with the B used.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, D-02
- **Basis:** paper: Eq. (2); App. D; App. E; Fig. 4(b); C-007; reviewer's evaluation of Eq. (3)
- **Would settle it:** The Eq. (3) comparison redone with a measured or properly calculated Δ(Is) for this strip and with B (and its uncertainty) reported.

### D-09: Insensitivity to δμ

**Claim (verbatim).** "The δμ values reported in previous studies are approximately 1–10 µeV, and the calculation results showed little variation within this realistic range of δμ values [34, 35]." (Sec. V, p. 5)

**Internal evidence.** The reviewer's evaluation of Eq. (3) gives, at 2 K and 1.5 mA, M = 1.53 for 1 µeV and 1.56 for 10 µeV; at 3 K, 1.24 and 1.28. The variation is indeed small.

**Literature.** Cornelissen et al. [34] (C-006, full text) compute magnon chemical potentials of order 1-8 µV (µeV per electron charge) near an electrical injector at room temperature (Fig. 6 of that work). This supports the order of magnitude, for different conditions. [35] was not opened.

**Alternatives.** At 2 K with thermal injection the chemical potential at the Nb could differ, but the insensitivity holds over 0.1-100 µeV in any case.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); reviewer's evaluation of Eq. (3); C-006

### D-10: High-current discrepancy blamed on Eq. (2)

**Claim (verbatim).** "The discrepancy between the experimental and calculated results at high current arises because Eq. (2) is valid only within a limited current range." (Sec. V, p. 5)

**Internal evidence.** Asserted without evidence; the range of validity is not stated. Where the data and curves differ at high current (3 K and 4 K), the data lie above the curves, i.e. the measured change is larger than predicted. Eq. (2) already overstates the gap suppression at high current compared with depairing theory (D-03), so a more accurate gap relation would lower the curves and widen the discrepancy, not close it.

**Literature.** C-007.

**Alternatives.** Uncertainty in B (D-02) or a different mechanism at high current.

**Standard practice.** A stated validity range and a calculation beyond it would test the explanation.

**Strongest reading.** The data and model differ at the highest currents at 3-4 K; the cause is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-007
- **Would settle it:** The model recomputed with a gap relation valid up to Ic and compared at high current.

### D-11: Null at 4-5 K from inefficient excitation

**Claim (verbatim).** "The absence of such modulation at 4 K and 5 K in the YIG/Nb sample can be attributed to inefficient magnon-induced quasiparticle excitation at Is = 0 mA, as shown in Fig. 2(b)." (Sec. V, p. 5)

**Internal evidence.** The model, as evaluated by the reviewer, does predict little modulation at 4 K (M between 0.95 and 1.10 at 1.3 mA) and a slight increase of A (M below 1) at 5 K, consistent with the flat, noisy data. But in the model the reason is not inefficient excitation at Is = 0: Eq. (3) gives a larger magnon-induced quasiparticle excitation at 4-5 K than at 2 K (D-12). The small modulation comes from a smaller relative sensitivity to the gap (smaller Δ0, larger kBT, and the coherence factor working against the gap reduction). Fig. 2(b) measures the Nb voltage, a different quantity whose temperature dependence the model does not reproduce (B-04).

**Literature.** Not needed.

**Alternatives.** The lower critical current at 4-5 K limits the current range and hence the suppression; at 5 K only ±0.9 mA was used.

**Standard practice.** Not applicable.

**Strongest reading.** The absence of modulation at 4-5 K is consistent with Eq. (3) as evaluated; the reason stated is not the reason Eq. (3) gives.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Fig. 2(b); Fig. 4(b); reviewer's evaluation of Eq. (3)
- **Would settle it:** The model's J(0) and dJ/dΔ shown as functions of temperature alongside the measured Nb voltage.

### D-12: DOS overlap small at 4-5 K

**Claim (verbatim).** "At 4 K and 5 K, this relevant DOS overlap is already small at Is = 0 mA." (Sec. V, p. 5)

**Internal evidence.** The "relevant DOS overlap" is the thermally weighted product n(ε)n(ε + δμ) of Eq. (3). Evaluating the numerator of Eq. (3) at Is = 0, normalized to its normal-state value δμ, with the paper's inputs (Tc = 6.5 K, heating of App. E, δμ = 1 µeV), gives 1.98 at 2 K, 2.69 at 3 K, 3.31 at 4 K and 3.37 at 5 K. The quantity the sentence calls small is larger at 4-5 K than at 2-3 K, as expected: as T approaches Tc the gap shrinks and more quasiparticle states lie within kBT of it. The following sentence of the paper, that the overlap is "not significantly enhanced" by further gap suppression at 4-5 K, is consistent with the model in relative terms (D-11).

**Literature.** C-003 (the kernel's structure).

**Alternatives.** If "overlap" was meant as the relative change, the sentence would be correct but would not explain the 4-5 K null as "already small at Is = 0".

**Standard practice.** Not applicable.

**Strongest reading.** At 4-5 K the model's relative sensitivity to further gap suppression is small; the absolute overlap is not.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); Sec. V and App. E inputs; reviewer's evaluation of Eq. (3)
- **Would settle it:** A plot of the Eq. (3) numerator at Is = 0 against temperature.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-08
- Registry changes made in this phase: none
