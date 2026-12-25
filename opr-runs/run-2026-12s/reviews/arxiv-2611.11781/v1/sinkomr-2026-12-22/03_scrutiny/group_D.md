# Group D: Model and quantitative comparison

### D-01: B is the signal without coupling, taken from YIG/AlOx/Nb

**Claim (verbatim).** "The quantities 𝐴(𝐼s ) and 𝐵 , obtained experimentally, correspond to the Pt-detector voltage measured when the coupling of YIG to the superconductor is present" (Sec. V; the sentence goes on to define B as measured in YIG/AlOx/Nb)

**Internal evidence.** The paper's own data rule this out. At 2 K the AlOx signal is about 97 nV and A(0) in YIG/Nb is 123.5 nV (Fig. 3a), so B − A(0) would be negative and the dissipated signal B − A would have the wrong sign. App. D instead takes B from a device without Nb, at an injector current raised to 1.347 mA. Scaling the AlOx data by 40.584/32.186 = 1.261 gives 122.6 nV, still not above A(0). Fig. 4b's points are exact linear functions of the Fig. 3a–d points (residual about 1e-4; calculation), and inverting that relation gives B = 152.7, 125.6, 86.6 and 62.7 nV at 2, 3, 4 and 5 K. None of these values is given in the paper or follows from Fig. 3.

**Strongest reading.** B was some separately measured or scaled reference that the paper does not show.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V, Fig. 3a, Fig. 4b, App. D
- **Would settle it:** publication of the B data at each temperature, with device, current and scaling.
- **Summary:** B as defined would be below A(0); the B implied by Fig. 4b appears nowhere.

### D-02: Device-to-device correction of B

**Claim (verbatim).** "we account for device-to-device variations and compare the local amplitude of the α dependence derived from the local spin Seebeck effect between the two devices." (App. D)

**Internal evidence.** One ratio, 40.584/32.186 = 1.261, measured at 2 K, is used to set an injector current. No uncertainty, no repeat, and no 30 mT nonlocal data for the reference device are shown. The local amplitude tracks injector heating and the local interface, but does not test the other factors that differ between devices for a nonlocal signal (detector interface, YIG transport between the contacts).

**Alternatives.** M − 1 = (A(0) − A(Is))/(B − A(0)) is very sensitive to B. With the 2 K values, B = 145, 152.7 and 160.3 nV (−5%, 0, +5%) give M = 1.72, 1.53 and 1.42 for a representative A(Is) = 108 nV (calculation). The plotted error bars on M (about ±0.08) match the A errors alone.

**Standard practice.** The uncertainty of B should be propagated as a common scale uncertainty on M (P-2).

**Strongest reading.** A rough one-point normalization was applied.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. D, Fig. 8, Fig. 4b
- **Would settle it:** a reference device measured nonlocally, several device pairs to size the spread, and B with its uncertainty.
- **Summary:** The correction is not shown to work and its uncertainty is left out of M.

### D-03: Eq. (2) for the gap under supercurrent

**Claim (verbatim).** "The reduction of the superconducting gap under a finite 𝐼s may be estimated as follows" (Sec. V, Eq. (2): Δ = Δ0 sqrt(1 − Is²/Ic²))

**Internal evidence.** Eq. (2) sends Δ to zero at Ic. The paper's own Ic(T) follows [1 − (T/Tc)²]^0.504 (App. E), whereas a depairing current falls as (1 − t)^{3/2} near Tc [C-002]: between 5.5 and 6 K that law gives a ratio of 0.35, the fitted law 0.72 (calculation from App. E). The measured Ic is therefore not behaving as a pair-breaking current over this range.

**Literature.** In the dirty limit a supercurrent acts as a pair-breaking energy Γ; the gap parameter is only moderately reduced, Δ/Δ0 ≈ 1 − 0.75(Γ/Δ0) − 0.54(Γ/Δ0)² for Γ/Δ0 ≲ 0.3 [C-001], which is about 0.79 at the maximum supercurrent (Γ/Δ0 ≈ 0.24, derived from the paper's ξ0∂φ/∂x ≈ 0.69). It does not vanish. As-deposited Nb films carry critical currents far below the depairing value [C-005]: here 2.2 mA in 10 µm × 20 nm is 1.1e10 A/m² (1.1 MA/cm²), against a Ginzburg–Landau depairing value of about 30 MA/cm² reported for a different Nb film at 5 K (Tc 7.5 K). The ratio, a few percent, is an order-of-magnitude comparison between different films.

**Alternatives.** Ic set by vortex entry or weak spots, where Δ in the bulk of the wire is barely changed.

**Standard practice.** Ic should be compared with the depairing current before it is used in a pair-breaking law (P-8, P-9).

**Sensitivity (calculation).** Feeding Δ/Δ0 = 0.79 (full depairing) into Eq. (3) with the paper's other inputs gives M = 1.36 and 1.19 at 2 and 3 K, against 1.56 and 1.28 from Eq. (2); with the standard Δ0(T) of D-04 the full-depairing values are 1.47 and 1.26, close to much of the data, so the outcome turns on whether this Ic is the depairing current. Ginzburg–Landau at Ic/Idp = 0.1 gives Δ/Δ0 = 0.9993 and M − 1 ≈ 0.001. These use a BCS density of states with a reduced gap; a full Usadel density of states, with rounded peaks and a smaller spectral gap, could shift M and was not computed.

**Strongest reading.** A supercurrent can reduce the gap; Eq. (2) is not the law by which it does, and the measured Ic does not fix the reduction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: App. E, Fig. 9; C-001; C-002
- **Would settle it:** tunneling spectroscopy of Δ in this wire under current, or a Usadel calculation with the depairing current from the film's resistivity and Tc.
- **Summary:** Pair breaking does not close the gap at the critical current, and this Ic is not depairing-like.

### D-04: Zero-current gap formula

**Claim (verbatim).** "Δ0(𝑇) is the superconducting gap at 𝐼s = 0, expressed as Δ0 (𝑇) = 1.76𝑘B 𝑇c tanh(1.74√1 − 𝑇/𝑇c )" (Sec. V)

**Internal evidence.** As T → 0 this gives 1.76 kB Tc × tanh(1.74) = 0.940 × 1.76 kB Tc, not the zero-temperature gap it is built on. The standard interpolation is tanh(1.74 sqrt(Tc/T − 1)) [C-003]; the two agree only near Tc. At T = 3.35 K (t = 0.515) the printed form gives 0.837 of Δ(0), the standard one 0.934 (calculation).

**Literature.** [C-003].

**Effect (calculation).** The published curves of Fig. 4b are reproduced with the printed form (M at maximum current, δμ = 10 µeV: 1.56, 1.28, 1.005, 0.83 at 2–5 K), so it was used. The standard form gives 1.77, 1.43, 1.07, 0.84: closer to the 3 K data (about 1.35–1.49 at ±1.5 mA), further above the 2 K data (about 1.5).

**Strongest reading.** An approximation about 10% low at these temperatures.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V formula; C-003
- **Would settle it:** recomputing Fig. 4b with the correct temperature dependence.
- **Summary:** The printed formula is not the BCS interpolation and changes the model curves.

### D-05: Eq. (3) with δμ as the excitation energy

**Claim (verbatim).** "we extend the model of the previous studies [19, 20, 32, 33] and obtain" (Sec. V, Eq. (3))

**Internal evidence.** The ratio reproduces numerically from the stated inputs (see D-04), so the arithmetic is consistent.

**Literature.** In Kato et al. the same expression, with coherence factor 1 + Δ²/(E(E + ħω)), has ħω as the magnon frequency for spin pumping; for the spin Seebeck effect the response is integrated over the magnon spectrum [C-004]. The paper puts a magnon chemical potential in place of ħω, without derivation, for a thermally driven signal.

**Alternatives.** Evaluating the same ratio with excitation energies of 300 µeV (about kB T) instead of 10 µeV gives M = 1.74, 1.51, 1.20, 0.99 at 2–5 K (calculation), so the choice matters.

**Strongest reading.** A single-energy spin-pumping ratio used as a heuristic for the gap dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-004
- **Would settle it:** the spin Seebeck form of the interface spin current, integrated over magnon energies, with the Bose factors at the magnon and quasiparticle temperatures.
- **Summary:** A spin-pumping formula at one energy is applied to a thermal signal without justification.

### D-06: Weak dependence on δμ from 1 to 10 µeV

**Check.** Reproduced: M at maximum current changes from 1.53 to 1.56 (2 K) and 1.24 to 1.28 (3 K) between 1 and 10 µeV (calculation, matching Fig. 4b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** The dependence is logarithmically weak over that range.

### D-07: δμ values from earlier work

**Claim (verbatim).** "The 𝛿𝜇 values reported in previous studies are approximately 1–10 µeV" (Sec. V)

**Literature.** Cornelissen et al. model magnon chemical potentials of order µV for 100 µA electrical injection at room temperature [C-006]. Those are not values for thermal injection at 2–5 K with 1.2 mA. Ref 35 was not opened.

**Strongest reading.** Order-of-µeV values have been reported for other conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** an estimate of δμ for this device and drive.
- **Summary:** The cited order of magnitude comes from a different temperature and drive.

### D-08: Gap suppression quantitatively explains the data

**Claim (verbatim).** "This behavior is quantitatively explained by the supercurrent-induced suppression of the superconducting energy gap" (Sec. VI)

**Internal evidence.** At 2 K the curves and points agree in shape and size. At 3 K the points at ±1.5 mA are about 1.49 and 1.35 while the curves for the stated realistic δμ (1–10 µeV) reach 1.24–1.28; the standard Δ0(T) would lift these to about 1.39–1.44 but puts 2 K at about 1.75 against data near 1.5. The agreement rests on: data normalized by an unreported B (D-01, D-02); Eq. (2), which is not the pair-breaking law (D-03); a gap formula that is wrong at low T (D-04); and an unjustified energy argument (D-05).

**Alternatives.** Any even-in-current change in A gives a parabola-like M whose height is set by B.

**Standard practice.** A quantitative claim needs a stated normalization with uncertainty and a model with independently fixed inputs (P-2, P-5).

**Strongest reading.** A model of this form can be made to resemble the 2 K data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, D-02, D-03
- **Basis:** paper: Fig. 4b, Sec. V, App. D; C-001
- **Would settle it:** B measured and published with uncertainty, then compared with a Usadel-based spin-current calculation.
- **Summary:** Both the data normalization and the model's gap law are unestablished.

### D-09: High-current discrepancy is due to Eq. (2)

**Claim (verbatim).** "The discrepancy between the experimental and calculated results at high current arises because Eq. (2) is valid only within a limited current range." (Sec. V)

**Check.** No test is offered; uncertainty in B and the other choices in D-03 to D-05 would equally produce a mismatch.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** the comparison with a valid gap law and a measured B.
- **Summary:** The cause of the mismatch is asserted, not tested.

### D-10: Why there is no modulation at 4 and 5 K

**Claim (verbatim).** "At 4 K and 5 K, this relevant DOS overlap is already small at 𝐼s = 0 mA." (Sec. V, leading to "nearly unchanged" A)

**Internal evidence.** The paper's Fig. 4b curves do not show an insensitive model at 5 K: they fall to M ≈ 0.77–0.91, a change comparable in size to the rise at 3 K. Evaluating the zero-current integral with the paper's inputs, it is larger at 4 and 5 K than at 2 K (1 : 1.38 : 1.75 : 1.85 at 2–5 K for δμ = 10 µeV; calculation), not smaller. In signal units the model's 5 K change, (M − 1)(B − A(0)) ≈ −2.9 nV, is small mainly because B − A(0) is smaller, and is comparable with the ±2 nV errors.

**Strongest reading.** The expected changes at 4–5 K are hard to resolve. Weak excitation there is also seen directly (Fig. 2b), and the 4 K curves for δμ = 1–10 µeV are nearly flat; only the stated reason from the model integral, and the absence of a predicted change at 5 K, fail.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Eq. (3)
- **Would settle it:** the model's predicted change in A, in nV, at each temperature against the data.
- **Summary:** The paper's own model gives a sizable change at 5 K and a larger zero-current integral.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-08
- Registry changes made in this phase: none
