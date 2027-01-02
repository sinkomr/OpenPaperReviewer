# Phase 3: Group D, Model

### D-01: Model reproduces maps

**Claim (verbatim).** "A three-state model reproduces the measured transfer maps" (Abstract)

**Internal evidence.** The V shape and oscillation periods follow from geff and Delta. The peak height in every column, however, is set by choosing gamma_phi to match the measured maximum (SM S3), so the height pattern, including the asymmetry and the gain, is input rather than output. The fitted values are not listed or plotted. The reviewer finds they must vary by about a factor of seven (see C-06). The Fig. 3b cuts agree reasonably.

**Literature.** Not needed.

**Alternatives.** Any detuning-dependent effect (readout, pulse, coherence) would be absorbed by the free rate.

**Standard practice.** Fix rates from independent measurements, or report the fitted ones and residuals (P-10).

**Strongest reading.** As written: with the per-detuning dephasing fit that the paper states (p.4, SM S3), the model reproduces the main features of the maps (Fig. 3a-c). Peak heights are fitted inputs and the fitted rates should be reported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM S3; Fig. 3a-d
- **Summary:** The stated model, with a dephasing rate fitted at each detuning, reproduces the main features of the maps; the fitted rates are not reported.

### D-02: Model explains the competition

**Claim (verbatim).** "explains the competition between reduced bus-induced loss and the additional qubit relaxation accumulated during the longer gate." (Abstract)

**Internal evidence.** Qubit relaxation (8.9 us) is a small term: removing it changes the maximum PR by less than 0.01 at resonance and about 0.03 at +24 MHz. Fitted dephasing costs 0.14 and 0.11 respectively (reviewer's integration of Eq. (2)). With only bus loss and relaxation the ceiling on the gain is 1.03, below the measured 1.07. The trade-off the abstract names is correct mathematics for an idealised device (D-04) but is not what governs the measured maps.

**Literature.** Not needed.

**Alternatives.** Detuning-dependent qubit dephasing (C-06).

**Standard practice.** Include the dominant measured rates in the explanatory model (P-10).

**Strongest reading.** The model shows how bus loss and relaxation compete in the relaxation-only case (Fig. 4); in the measured maps the fitted dephasing is the larger qubit-side cost.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM S3, S4; Table S1
- **Would settle it:** Measured T2 against frequency, and the gain analysis redone with it.
- **Summary:** The competition named is shown for the relaxation-only case; in the fit to the data, qubit dephasing rather than relaxation is the main qubit-side cost.

### D-03: Lorentzian in the unrecovered population

**Claim (verbatim).** "The time-averaged P ′ is also well described by a Lorentzian consistent with the detuning de2 2 pendence of ⟨Pb ⟩ = geff /(∆2 + 4geff ) [Fig. 3(h)]" (p.5, Fig. 3h)

**Internal evidence.** The fit is shown; HWHM 10.9 MHz against 2geff = 11.8 MHz. P' = Pb + Ploss, and Ploss dominates at long times (Fig. 3f), includes dephasing-independent and T1 losses, and saturates; its width need not equal that of <Pb>.

**Literature.** Not needed.

**Alternatives.** Detuning-dependent dephasing and readout offset also shape P'; P' falls near zero at +36 to +40 MHz but about 0.15 at -40 MHz.

**Standard practice.** Compare with the model's own time-averaged P' (P-6).

**Strongest reading.** Unrecovered population peaks at resonance with a width comparable to the bus-population width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f,h; SM S3
- **Would settle it:** Fit the simulated time-averaged P' with the same Lorentzian.
- **Summary:** P' is mostly dissipated population (peak 0.65 against a maximum <Pb> of 0.25), so its width is only a loose check on bus occupation.

### D-04: Phase-matched gate and odd r

**Check.** Ω τ = π(1+r) and Δτ = π(r-1) give unit transfer only for odd integer r; even r gives (r/(1+r))².

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Eqs. (S1)-(S2)
- **Summary:** The derivation is correct.

### D-05: Relaxation-only gain boundary and onset

**Check.** The reviewer's integration gives r_on = 12.9 at kappa/geff = 0.19, gamma1/kappa = 0.0158, a best gain of 1.0006 at 0.025 and no gain at 0.028, matching the paper. The claim is worded for the relaxation-only limit. The predicted gain at the device point is small (1.03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; SM S4
- **Summary:** Reproduced independently: boundary near gamma1/kappa = 0.025 and onset r = 12.9.

### D-06: Device lies in the gain region

**Claim (verbatim).** "The exact relaxation-only model gives a gain boundary at γ1 /κ = 0.025, placing this parameter set within the gain region" (p.5)

**Internal evidence.** The arithmetic holds (gamma1/kappa = 140/8900 = 0.016). The device also has T2* of 0.37 and 0.90 us. Reviewer's integration with constant Tphi of 0.38, 0.95 or 3 us: no detuning beats resonance. The paper states the relaxation-only restriction, but places the measured device in the region without saying that dephasing removes the gain.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Include measured dephasing before locating a device on a phase diagram (P-10).

**Strongest reading.** A dephasing-free device with these T1 values would gain about 3% at large detuning.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; SM S3; SM S4
- **Would settle it:** The gain boundary recomputed with measured Tphi.
- **Summary:** True of the two relaxation rates alone; with the device's measured dephasing the model predicts no gain.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
