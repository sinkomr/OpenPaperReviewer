# Phase 3: Group C: Spectroscopy

### C-01: frequency falls, line vanishes, then revives

**Claim (verbatim).** "First, the frequency decreases with increasing power, while simultaneously its linewidth broadens. Next, around 12.3×103 photons, the signal vanishes completely. Finally, we observe its revival" (Results, p. 4; Fig. 3)

**Internal evidence.** Fig. 3 shows it. The reviewer re-extracted the released raw spectra [C-011] with an independent fit: dips above 6σ at 109 of 125 powers, none for 2.24 < θac < 2.71, then a revival. The released sweep runs to θac = 4.61, beyond Fig. 3, where the frequency peaks at 1.21 GHz near θac = 3.8 and falls again, following |J0|.

**Literature.** A comparable collapse and revival of a drive-renormalised gap was seen in a charge qubit [C-006].

**Alternatives.** Power broadening or heating would not produce a revival. A separate readout follows the drive (released file metadata), so the loss of signal is not a loss of readout contrast.

**Standard practice.** The paper does not describe the spectroscopy pulse sequence (P-9) or give extracted frequencies with uncertainties (P-25).

**Strongest reading.** The behaviour is as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-011
- **Summary:** Reproduced from raw data, with a further fall past the plotted range.

### C-02: fit captures the frequency evolution

**Claim (verbatim).** "The fit excellently captures the evolution of the qubit frequency" (Results, p. 4)

**Internal evidence.** Fig. 3 overlays the two Ng curves; no residuals or uncertainties. The reviewer's one-parameter refit gives an rms residual of 15 MHz with a 0.14 MHz resonator-frequency offset chosen to match the paper's correction, and 27 MHz without it, on frequencies of 0.6 to 2 GHz. Residuals are structured: up to +25 MHz below the collapse and −60 MHz just above.

**Literature.** No outside source bears on it.

**Alternatives.** A flexible power rescaling could absorb model error; without it the refit rms is 66 to 77 MHz.

**Standard practice.** Residuals would normally be shown (P-20, P-25).

**Strongest reading.** The averaged model describes the measured frequencies to a few per cent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, App. E 2; C-011
- **Summary:** Agreement holds at the few-per-cent level in an independent refit.

### C-03: a single fit parameter

**Claim (verbatim).** "The model contains a single fit parameter used for converting the resonator input power to photon number." (Results, p. 4)

**Internal evidence.** The released notebook does one-parameter fits for Ng = 0.5 and 0, excluding powers of 0.49 to 0.61 mW [C-011]. The input has first been rescaled for resonator frequency shift and electronics compression (App. E 2), which the paper states in the next sentence. E_J and E_C are fixed. A two-parameter refit by the reviewer returns an E_J scale of 1.007 ± 0.006.

**Literature.** None needed.

**Alternatives.** Corrections determined independently of the qubit data do not add fit freedom; they are measured from resonator spectroscopy.

**Standard practice.** The excluded window is not stated in the text (P-22).

**Strongest reading.** One free scale in the qubit fit, after independent corrections.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. E 2; C-011
- **Summary:** One scale factor is free; upstream corrections are disclosed.

### C-04: photon number calibrated from the fit

**Claim (verbatim).** "The resonator occupation is calibrated from the fit." (Fig. 3 caption)

**Internal evidence.** The fit fixes the drive power at which a given θac is reached, so θac. Converting to photon number uses n = (θac/pφzpf)^2, with pφzpf from χz [C-011], which the paper does not show being measured (A-04). A 10% error in pφzpf is a 20% error in n. Fig. 4 uses a separate AC-Stark data set, which the released notebook fits with the same Bessel model and χz [C-011], so it is not an independent check of the scale.

**Literature.** An AC-Stark measurement calibrates photon number through a measured dispersive shift [C-010].

**Alternatives.** The design coupling in App. C would give a different axis (A-03).

**Standard practice.** An independent calibration with uncertainty is normal (P-5, P-26).

**Strongest reading.** θac is calibrated by the fit; n is calibrated only given χz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption, App. E 2; C-010; C-011
- **Would settle it:** The measured χz with uncertainty, propagated to the n axis.
- **Summary:** The fit alone gives drive amplitude, not photon number.

### C-05: signal loss due to reduced coherence

**Claim (verbatim).** "Coinciding with the separation of the fitted lines, we attribute it to a reduction of the system coherence as charge sensitivity is restored." (Results, p. 4)

**Internal evidence.** The signal vanishes between θac of about 2.24 and 2.71 in the refit. No coherence time or linewidth against charge is measured there.

**Literature.** Charge dispersion grows as E_J/E_C falls [C-009].

**Alternatives.** Near the collapse the frequency depends steeply on drive amplitude, so photon-number noise also dephases the qubit; the two offset-charge branches separate by several hundred MHz, which spreads the line over random charge. Neither is separated from the other.

**Standard practice.** A linewidth or coherence measurement against power would test it (P-8).

**Strongest reading.** Charge sensitivity is a likely contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-009
- **Would settle it:** Linewidth against n, compared with calculated charge and drive-noise contributions.
- **Summary:** Plausible, but drive-noise dephasing is not excluded.

### C-06: three regimes read as flattening, collapse, inversion

**Claim (verbatim).** "allowing us to interpret the three regimes in power as the flattening, collapse and inversion of the Josephson potential." (Results, p. 4)

**Internal evidence.** Follows from the fit to Fig. 3. The paper itself says spectroscopy senses only |E_J| and turns to readout for the sign.

**Literature.** Consistent with [C-006] for the magnitude.

**Alternatives.** Another cause of a J0-shaped frequency is hard to construct; the sign is left to D-04.

**Standard practice.** P-12, P-13 met for the magnitude.

**Strongest reading.** The data support a J0-like magnitude; the sign needs Fig. 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3 and accompanying text; C-006
- **Summary:** Stated as an interpretation, with its limit acknowledged.

### C-07: anharmonicity near −E_C, falling near collapse

**Claim (verbatim).** "While in the inverted regime we measure α/2π ≈ −EC /h, near the collapse |α| goes down, as expected when going from the transmon to the Cooper-pair box limit" (Results, p. 4; App. F)

**Internal evidence.** Fig. 3 shows a faint line; App. F (Fig. 18) is offered. No extracted α values or uncertainties are given. The reviewer stacked released spectra relative to the fitted line: a weak satellite 98 to 118 MHz below appears at 2.0 to 3.4σ in three of four drive windows [C-011].

**Literature.** Transmon anharmonicity is about −E_C [C-009].

**Alternatives.** The faint feature could be another transition; no independent identification.

**Standard practice.** Extracted values with uncertainties are expected (P-3, P-24).

**Strongest reading.** A feature near −E_C may be present in the inverted regime; a fall of |α| near collapse is not shown quantitatively.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, App. F; C-009; C-011
- **Would settle it:** Fitted 0-1 and 1-2 frequencies against n with uncertainties.
- **Summary:** No extracted values or uncertainties support the measured statement.

### C-08: robustness to resonances

**Claim (verbatim).** "the ability to resolve the transition over such a wide range of powers demonstrates the robustness of our circuit to multiexcitation resonances." (Results, p. 4)

**Internal evidence.** The line is resolved across the range except near the collapse.

**Literature.** Consistent with [C-004].

**Alternatives.** Weak resonances need not remove a spectroscopic line; Fig. 19 shows population loss that spectroscopy tolerates.

**Standard practice.** P-30.

**Strongest reading.** No resonance is strong enough to destroy the line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 19
- **Summary:** Resolving the line shows no destructive resonance, a modest statement.

### C-09: potential goes to zero and inverts

**Claim (verbatim).** "Through spectroscopy and readout experiments, we confirm that the driven potential goes to zero and inverts as the power increases." (Abstract)

**Internal evidence.** Magnitude: spectroscopy (Fig. 3; reproduced, C-01). Sign: the readout signal crosses zero at 12.3e3 and reverses (Fig. 4b), as Eq. (2) predicts.

**Literature.** Averaging theory predicts it [C-001]; collapse and revival of magnitude was measured before [C-006].

**Alternatives.** A relabelling of dressed states would give a jump, not a continuous crossing for all states. A rotation of the demodulation frame is removed by referencing to |0⟩, and cannot make the separation pass through zero.

**Standard practice.** Two independent observables agree (P-13).

**Strongest reading.** Within the dispersive-readout model, the potential passes through zero and changes sign.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4; App. D; C-001; C-006; C-011
- **Summary:** Two independent observables agree with the J0 sign change.

### C-10: spectroscopy shows the frequency going to zero

**Claim (verbatim).** "spectroscopy experiment, which shows the qubit frequency going down to zero and recovering for increasing drive power." (Introduction, p. 1)

**Internal evidence.** The signal disappears between about θac = 2.24 and 2.71. The lowest frequency detected in the reviewer's refit is 0.60 GHz, against a bare 1.97 GHz [C-011]; the paper says the signal vanishes completely.

**Literature.** None needed.

**Alternatives.** The approach to zero is inferred from the fitted curve.

**Standard practice.** P-19.

**Strongest reading.** The frequency falls to below about a third of its bare value, is lost, and recovers; zero is inferred from the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 and p. 4; C-011
- **Would settle it:** Data resolving the transition closer to the collapse, or 'towards zero' in the text.
- **Summary:** Zero frequency is not observed; it is inferred.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-09
- Registry changes made in this phase: none
