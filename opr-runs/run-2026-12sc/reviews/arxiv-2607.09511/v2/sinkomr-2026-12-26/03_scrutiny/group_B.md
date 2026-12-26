# Group B: Coherent oscillations, even manifold

Refits below use the authors' figure datasets [C-006] with an independent script: A·exp(−t/T)·cos(2πft+φ)+C, multistart least squares, unweighted, inverse-variance mean over the four conditional probabilities.

### B-01: Parity oscillations controlled by the coupler pulse

**Claim (verbatim).** "The chain parities oscillate between |ee⟩ and |oo⟩, with a frequency that increases for larger VC pulse amplitude" (p. 5)

**Internal evidence.** Fig. 2a shows fringes in all four conditional probabilities; p(ee|ee) and p(oo|ee) are in antiphase (refitted phases differ by about π). The frequency rises from about 50 MHz to about 480 MHz. Energy scale: h × 107 MHz = 4.14 µeV·GHz⁻¹ × 0.107 GHz = 0.44 µeV, which matches the second-order coupling through the coupler for the paper's Table 1, t_LC·t_CR/µ_C = 7.5×7.5/130 = 0.43 µeV.

**Literature.** Coupled minimal chains are proposed to rotate between these states [C-002].

**Alternatives.** Coupling to a parity-external level or ringing of the pulse would not give a frequency that scales with coupler detuning and vanishes with flux (Fig. 2e). Leakage stays flat (Fig. 2b).

**Standard practice.** Chevron-type maps, flux dependence and hybrid-gate dependence are all shown (P-6, P-7).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2e; C-006
- **Summary:** Antiphase oscillations whose frequency follows coupler amplitude and flux.

### B-02: T2Rabi and frequency at 9.8 mV

**Check.** A refit of the Fig. 2b dataset gives f = 106.9 ± 0.2 MHz and T2 = 26.2 ± 0.9 ns, agreeing with the quoted values. Other datasets at the nominally same setting (the Fig. 3h–j captions do not restate V_C; 9.8 mV is assumed from the surrounding text) give f from about 105 to 116 MHz (Fig. 2a line 104.6, Fig. 3h 113.9, Fig. 3i 115.6 MHz in this refit), so the ± 0.4 MHz is a fit precision and not a run-to-run reproducibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-006
- **Summary:** An independent refit reproduces both numbers for that trace.

### B-03: Frequency inversely proportional to detuning

**Claim (verbatim).** "the frequency is inversely proportional to the detuning of QDC from resonance" (p. 5)

**Internal evidence.** The refit reproduces K = 156.6 MHz·mV and V0 = 11.285 mV for V_C < 10.8 mV. With these, K/(V0−V_C) gives 156.6/(11.285−11.2) = 1.84 GHz at 11.2 mV against a measured 0.48 GHz, and 549 MHz at 11.0 mV against 375 MHz. The reduced χ² of the fit below 10.8 mV is about 89, so the quoted ± 0.3 MHz·mV and ± 0.002 mV (absolute-sigma errors of a fit that does not describe the scatter) are far too small; scaled by √89 they are about ± 3 MHz·mV and ± 0.02 mV (P-16). The main text (p. 5) says "each line … where oscillations are resolved", which includes points up to 11.2 mV.

**Literature.** None needed: inverse detuning is the second-order perturbative result for a far-detuned coupler and is not expected to hold near resonance.

**Alternatives.** Saturation near resonance is the ordinary reason for the departure.

**Standard practice.** The fit range is given in the ED7 caption but not in the main text.

**Strongest reading.** f follows about 1/(V0−V_C), with residuals of mostly a few percent, for V_C below about 10.8 mV and departs strongly closer to resonance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, ED7m; C-006
- **Would settle it:** Quote the range of validity and χ²-scaled errors, or fit the full two-level expression.
- **Summary:** The law holds only below about 10.8 mV; quoted fit errors are too small.

### B-04: Non-monotonic decay time

**Claim (verbatim).** "The Rabi decay time is non-monotonic in VC" (p. 5)

**Internal evidence.** The long values at low V_C in Fig. 2d (about 79, 100 and 55 ns at 8.5, 8.8 and 9.0 mV) come from even-manifold traces whose fitted oscillation amplitude is only 0.07–0.11, against 0.22–0.39 for neighbouring voltages; the four individual T2 fits there span 52 to 160 ns with errors up to 170 ns. The odd-manifold traces at the same voltages have amplitudes of about 0.3–0.4 and give 10, 16 and 25 ns (refit; Fig. ED8h). The fall of T2 from about 30–40 ns near 9.5 mV to 3 ns at 11.2 mV is clear in both manifolds, and the odd data still rise from about 10 ns at 8.5 mV to about 43 ns at 9.7 mV.

**Literature.** None needed.

**Alternatives.** A low-contrast trace (drift or mistuning during that line) gives an ill-constrained decay constant.

**Standard practice.** A fit-quality or amplitude cut should be stated (P-16).

**Strongest reading.** T2Rabi has a broad maximum of roughly 30–40 ns near 9.5–9.8 mV; the values of 55–100 ns are not reliable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, ED8h; C-006
- **Would settle it:** Repeat the low-V_C lines and plot only fits with resolved amplitude.
- **Summary:** A maximum survives, but the largest values come from nearly flat traces.

### B-05: Two dephasing regimes

**Claim (verbatim).** "We interpret this as a crossover between two dephasing regimes. For strong coupling, i.e. fast oscillations, charge noise on the coupler QD dominates dephasing" (p. 5–6)

**Internal evidence.** No noise measurement, no decay-time calculation against V_C and no fit is shown. ED10 and ED11 show return probabilities with noise amplitudes chosen by hand. The strong-coupling half is plausible: T2 falls as the coupler approaches resonance, where its dispersion is steep. The weak-coupling half rests partly on the unreliable points of B-04.

**Literature.** Later theory by several of the same authors states that the existing data do not yet determine the dominant noise channel [C-005]. The cited simulation [C-003] treats charge noise but does not test these data.

**Alternatives.** Drift between lines, readout-induced decay, or noise on the hybrid gates. The paper itself names the readout circuit as a possible addition.

**Standard practice.** A decay-time prediction for each noise source compared with Fig. 2d (P-21).

**Strongest reading.** Coupler noise is a plausible cause of the fall at strong coupling; the assignment at weak coupling is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5–6; C-005
- **Would settle it:** Compute T2 versus V_C from the Table 1 noise model and from each source separately, and compare with Fig. 2d.
- **Summary:** The two-source assignment is offered without a quantitative test.

### B-06: Flux periodicity

**Check.** Φ0/A = (h/2e)/A = 2.07×10⁻¹⁵ Wb / 0.4×10⁻¹² m² = 5.2 mT, matching the ≈ 5 mT period. Methods III states a phase jump and retuning at nine fields.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** The period matches one h/2e through the stated loop area.

### B-07: Coupling vanishes at φ = π

**Check.** The frequency falls toward zero from both sides near 11 and 16 mT, as the cos(φ/2) factor of Eq. (1) requires. The wording is "consistent with". Fig. ED9b shows decoherence at π in another tuning, which the caption assigns to imperfect tuning.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The frequency suppression once per flux period is as predicted.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
