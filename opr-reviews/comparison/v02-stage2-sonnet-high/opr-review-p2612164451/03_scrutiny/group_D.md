# Group D: Weak-antilocalization analysis and the Rashba parameter

### D-01: The prefactor α ∼ 10^6

**Claim (verbatim).** "We estimated α (∼ 106 ) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (p. 8; Eq. 2)

**Internal evidence.** In the HLN expression the prefactor α multiplies e²/πh ≈ 1.2×10^-5 S, so α ∼ 10^6 means a conductance change scale of ≈ 12 S per square, which is the size of the measured Δσ × t (11.6 S per square for the 22.3 nm film at 5 T, 2 K; C-05). The fit amplitude is the classical magnetoconductance. Meaning of α: it counts independent coherent two-dimensional layers, of order one for a film thinner than or comparable to lφ. Here lφ ≈ 29-35 nm at 2-10 K (Fig. 5e) and the films are 11.4-41.2 nm thick, so the number of coherent layers is at most about 1-2, not 10^6. Counting bands or valleys instead of layers (an answer the authors could give) gives a few channels, not 10^6 (judgement, no source opened). The paper offers no evidence for "numerous parallel conduction channels" and the HLN theory is not extended to 3D by a larger α. The same equation adds a free −DB² term; with α, D, Bφ and Bso all free, a smooth monotonic Δσ(B) constrains the parameters poorly, and no parameter uncertainty or fit window is given (P-2, P-3, P-11).

**Literature.** [30], [59] and [55] fit with a fixed prefactor (σ0 = e²/πh), the amplitude set by the sheet conductance [C-002, C-003, C-010]. [59] reports that the HLN form gave momentum lengths two orders of magnitude off, so ILP was used [C-003]. The original theory [45] is two-dimensional (record only) [C-004].

**Alternatives.** The fit absorbs classical MR (C-05); a prefactor of 10^6 is a signature of that.

**Strongest reading.** The curves in Fig. 5a and S8 are described by a four-parameter function with an amplitude 10^6 times a WAL amplitude; they do not measure a quantum-interference correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 8 with Fig. 5e and Fig. 5a; arithmetic above
- **Would settle it:** the fit with α fixed near 1 for the relevant layer, on data after removing the classical MR (for example by fitting a sheet conductance for a film on an insulating substrate).
- **Summary:** α ∼ 10^6 equals the classical Δσ in e²/πh units; at most 1-2 coherent layers exist.

### D-02: The model fits the data accurately

**Check.** In Fig. 5a and S8 the red lines lie on the data over 0-5 T at all temperatures. This is an observation of fit quality. With four free parameters (α, D, Bφ, Bso) and a smooth monotonic curve, a good fit does not test the model, and no residuals, χ² or parameter errors are shown (P-23). The text says "all temperatures below 50 K"; Fig. S8 omits the 8.3 and 56.8 nm films. The statement is true as read, and carries no weight for the physics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The curves coincide with the data; fit quality does not validate the model (see D-01).

### D-03: Bso and Bφ comparable with LAO/STO

**Check.** The paper's values at 2 K are Bφ ≈ 0.2 T and Bso ≈ 1.2 T (Fig. 5b, 5c), with Bso up to ≈ 10 T in one film near 10 K. The comparison ranges quoted for LAO/STO (0.1-10 T and 0.05-2 T at 1.5 K) come from [55-57]; of these I read [55] only (arXiv version) and could not match the range to it (its Bso axes reach about 1 T on the extracted text) [C-010]; [56], [57] were not read. The paper's values would lie inside the stated ranges if the ranges are right.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8; C-010
- **Would settle it:** the tabulated Bso and Bφ values in [55-57].
- **Summary:** The quoted LAO/STO ranges could not be checked.

### D-04: Bso exceeds Bφ below 50 K

**Check.** Fig. 5b, 5c: at 2-10 K Bso (1.2-10 T) is 5-50 times Bφ (0.2 T); at 30 K Bφ ≈ 0.7 T against Bso ≈ 1.5-2.5 T. At 50 K Bφ ≈ 1.8-3.7 T and Bso ≈ 1.7-2.7 T: equal within the reading, and for the 22.3 nm film (Bφ 3.7 T, Bso 1.5 T) reversed. The statement that Bso significantly exceeds Bφ below 50 K holds up to about 30 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 5b, 5c
- **Summary:** True up to ≈ 30 K; at 50 K the two fields are comparable.

### D-05: Exponent p = 1/2

**Claim (verbatim).** "Above 10 K, the phase coherence length (lϕ ) exhibits a powerlaw temperature dependence, lϕ ∝ T −p , with an extracted exponent of p = 1/2" (p. 8; Fig. 5e)

**Internal evidence.** The text gives lφ ≈ 35 nm at 10 K and ≈ 10 nm at 50 K, which gives p = ln 3.5/ln 5 = 0.78. Fig. 5e (read ±1 nm): 35 nm at 10 K, ≈ 16.5 nm at 30 K, 6.5-9.5 nm at 50 K: p = 0.68 (10 to 30 K) and 0.8-1.0 (10 to 50 K). The drawn "fit" curves run from ≈ 37 nm at 10 K to ≈ 11 nm at 50 K, an exponent of ≈ 0.75, not 0.5; a true T^-1/2 law from 35 nm at 10 K would give 15.7 nm at 50 K. Fig. 5b: Bφ rises from ≈ 0.2 T (10 K) to 1.8-3.7 T (50 K), a factor 9 to 18, i.e. Bφ ∝ T^1.4-1.8, so lφ ∝ T^-0.7 to -0.9. Below 10 K lφ is flat at ≈ 29-35 nm; a saturation or a fit-quality limit that the paper does not discuss.

**Literature.** [55] finds Bφ linear in T (p = 1, lφ ∝ T^-1/2) for LAO/STO [C-010]; the present data are steeper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: p. 8 against Fig. 5b, 5e
- **Would settle it:** a log-log fit of lφ(T) with uncertainties.
- **Summary:** The paper's lφ values fall as T^-0.7 to -0.9, not T^-0.5.

### D-06: Electron-electron dephasing

**Check.** The conclusion is drawn from p = 1/2 (D-05). A steeper exponent of ≈ 0.75 is what is expected for electron-electron dephasing in three dimensions, and p = 1/2 for two dimensions; the paper's analysis assumes the 2D case while the data are closer to the 3D exponent, so the dimensionality it uses (2D HLN, lφ > thickness) and its exponent do not agree. Electron-electron dephasing is plausible in a metal at 10-50 K; electron-phonon is not excluded by a single exponent. The cited review [58] was not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: p. 8, Fig. 5e
- **Summary:** e-e dephasing is plausible; the exponent given for it does not match the data.

### D-07: lφ greater than the thickness "confirms the exceptional quality"

**Check.** lφ ≈ 29-35 nm at 2-10 K exceeds the 11.4 and 22.3 nm films, is about equal to the 32.5 nm film and is below the 41.2 nm film. So it does not exceed the thickness for the thickest film. More important, lφ is a dephasing length set by inelastic processes; a long lφ is not a measure of crystallinity. [30] and [59] report lφ-type lengths larger than the thickness in films that are close to a metal-insulator transition [C-002, C-003]. The inference does not follow.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 5e against p. 8; C-002, C-003
- **Summary:** lφ vs thickness is not a measure of structural quality.

### D-08: Rashba parameter αR ≈ 1.2×10^-12 eV m

**Claim (verbatim).** "a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract; p. 8; Conclusions)

**Internal evidence.** The number is computed from lSO with αR = ħ²/(2 m lSO) (p. 8). (1) The Bso, lSO inputs come from the fit of D-01, whose amplitude is classical MR; they have no stated uncertainty. (2) The effective mass is not given. I recomputed: for lSO = 10-12 nm, αR = 3.2-3.8×10^-12 eV m with m = m0 and 1.1-1.4×10^-12 eV m with m = 2.8 m0, about the value used in [30] (2.8 m0) and [59] (2.76 m0) [C-002, C-003]; the paper's value needs m ≈ 2.6-3.2 m0 for lSO = 10-12 nm, which it does not state. (3) lSO in Fig. 5f is 4 nm (11.4 nm film, near 12 K) to 12 nm (2 K), so αR from the paper's own points spans 1.1×10^-12 to 3.4×10^-12 eV m (with m = 2.8 m0), a factor of 3, and the temperature, thickness and field window behind the single number are not given. (4) The band model is not described; αR = ħ²/(2 m lSO) assumes a single parabolic band and the Dyakonov-Perel mechanism, which is not tested (in [59] τSO ∝ 1/τp was tested). The word "giant" is not defined.

**Literature.** [30]: αR = 8.8×10^-13 to 1.7×10^-12 eV m for STA on LSAT with ILP, m = 2.8 m0, Lso = 9-17 nm [C-002]; the paper's lSO of 11-12 nm at 2 K is of the same order as that measured Lso, so an αR of order 10^-12 eV m is plausible for STA, which is agreement in order of magnitude and not a validation of a fit whose amplitude is not a quantum correction; [59]: ≈ 10^-12 eV m for SrNbO3 [C-003]; [55] states its mass, 0.7 m0 [C-010].

**Alternatives.** The WAL term is not isolated (C-05, D-01); the lSO of a parallel substrate or interface channel would produce the same fit.

**Standard practice.** ILP or a justified HLN, fixed prefactor, sheet conductance, stated mass, uncertainties (P-24 to P-27). Few of these are met.

**Strongest reading.** A number of order 10^-12 eV m results if the fitted lSO is taken at face value with m = 2.8 m0; it is not shown to be a measured Rashba parameter.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05, D-01
- **Basis:** paper: p. 8 (formula without mass), Fig. 5a, 5f; C-002; C-003
- **Would settle it:** a fixed-prefactor ILP fit to magnetoconductance of a film on an insulating substrate, with the mass, uncertainties and a τSO-against-τp test.
- **Summary:** The input fit is classical MR, the mass is not stated and the value varies threefold within the paper's data.

### D-09: SrNbO3 value of 1.0×10^-12 eV m

**Check.** [59] reports "values of the Rashba parameter on the order of 1×10^-12 eVm" for SrNbO3 [C-003]; [30] discusses SrNbO3 as a comparison [C-002]. The comparison value is of the right order. Note: [59] used SrNbO3 on LSAT, not on STO, while Fig. 5d labels the point "SrNbO3/STO".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An order-of-magnitude match to [59]; the substrate label in Fig. 5d is wrong.

### D-10: "Ranking among the highest reported for oxide heterointerfaces"

**Claim (verbatim).** "ranking among the highest reported for oxide heterointerfaces" (Abstract; p. 8: "one of the largest αR values observed among oxide interfaces to date")

**Internal evidence.** Fig. 5d, read on the log axis (±30%): STA/STO ≈ 1×10^-3 and 1.2×10^-3 eV nm; AlOx/KTO ≈ 7×10^-3; EuO/KTO ≈ 8×10^-3; CaZrO3/STO ≈ 1.2×10^-2 and another oxide point ≈ 7×10^-3; LaAlO3/STO ≈ 2×10^-3; SrNbO3 ≈ 0.9×10^-3; SrIrO3 ≈ 5×10^-5. So four oxide interface points are 6 to 10 times higher than STA/STO and LAO/STO is higher too. The paper's own figure places STA/STO in the lower part of the oxide interfaces, comparable to SrNbO3 and below LAO/STO.

**Literature.** [59] states its value of ≈ 10^-12 eV m is "comparable to or smaller than the values reported for oxide heterointerfaces, which are on the order of 10^-12-10^-11 eV m" [C-003]; [30] calls its (overlapping) value "comparable to" LAO/STO [C-002].

**Strongest reading.** If the αR value (D-08) were accepted, it would be comparable to LAO/STO and SrNbO3 films, larger than SrIrO3 films, and below KTO-based and CaZrO3/STO interfaces.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Fig. 5d; C-002; C-003
- **Would settle it:** the αR value of each point with the same mass convention.
- **Summary:** Fig. 5d shows several oxide interfaces above STA/STO; "among the highest" does not hold.

### D-11: αR exceeds other metallic oxide thin films

**Check.** [30] reports 8.8×10^-13 to 1.7×10^-12 eV m for SrTaO3 on LSAT in the arXiv preprint (the abstract of the published version, read in this run, says "up to 9.9 × 10−13 eVm"), and [59] ≈ 10^-12 eV m for SrNbO3 [C-002, C-003]. The present 1.2×10^-12 lies inside the preprint range of [30], is about 20% above the published maximum and within 20% of [59]'s, with no uncertainty and without a stated mass, so it does not clearly exceed them. It does exceed SrIrO3 and La2/3Sr1/3MnO3 films (Fig. 5d; [30]).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Fig. 5d; C-002; C-003
- **Summary:** Larger than SrIrO3 and LSMO; not larger than STA on LSAT or SrNbO3.

### D-12: "Observation of giant Rashba spin splitting"

**Claim (verbatim).** "we report the observation of giant Rashba spin splitting" (Abstract)

**Internal evidence.** The paper measures a spin-relaxation length from a magnetoconductance fit (D-08). A spin splitting Δso = 2 kF αR is never computed, no kF is given, and no spin-resolved or momentum-resolved measurement (ARPES, spin-pumping, gate or angle dependence, Shubnikov-de Haas) is made. A WAL analysis infers spin-orbit scattering; it cannot by itself identify a Rashba splitting (Elliott-Yafet or bulk SOC scattering gives similar fields; [59] tested the mechanism, this paper did not) [C-003]. "Giant" has no stated reference. Ta in a perovskite has strong SOC and a large splitting is plausible, which is not evidence.

**Alternatives.** Bulk spin-orbit scattering in the 5d film; Elliott-Yafet relaxation; substrate-channel effects.

**Strongest reading.** A fit parameter lSO of ≈ 4-12 nm is obtained.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Abstract, Fig. 5; no splitting computed or measured
- **Would settle it:** a gate-voltage or angle-resolved WAL series, or spin-resolved ARPES.
- **Summary:** No spin splitting is measured or computed; it rests on D-08.

### D-13: The Rashba parameter belongs to the interface

**Claim (verbatim).** "we report the experimental determination of the Rashba spin-orbit coupling parameter (αR ) at the STA/STO interface via comprehensive magnetotransport measurements" (p. 2; Abstract: "giant interfacial Rashba")

**Internal evidence.** The measured stack is a metallic STA film of 11-41 nm on STO with parallel conduction in the substrate and interface (B-04). lSO is nearly the same (11-12 nm) for all thicknesses at 2 K (Fig. 5f); that is expected equally for a film property and for an interface property, so thickness does not separate them. lφ is below the thickness for the 41.2 nm film. No film on an insulating substrate, no gate and no angle dependence is shown. In [30] and [59] the insulating substrate was used so the film property could be isolated [C-002, C-003]; the paper does not do that and then assigns the result to the interface. The authors could reply that a cubic perovskite film is centrosymmetric in the bulk, so any Rashba term must come from the interface or the surface; that is the expectation (F-04), not a measurement, the film also has a free surface and a strained, oxygen-deficient layer, and the WAL fit is not shown to measure spin-orbit scattering at all (D-01).

**Strongest reading.** A fitted spin-orbit field for the whole conducting stack.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-08, E-12
- **Basis:** paper: Fig. 5f, p. 8; C-002; C-003
- **Would settle it:** the same analysis for STA on LSAT and for the bare annealed STO substrate.
- **Summary:** Nothing separates the interface from the film and substrate.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 4 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-08 (F-05)
- Registry changes made in this phase: none
