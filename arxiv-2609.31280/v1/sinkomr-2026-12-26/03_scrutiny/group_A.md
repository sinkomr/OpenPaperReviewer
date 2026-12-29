# Group A: Excitation spectrum and noise decomposition

### A-01: Full PSD reconstruction

**Claim (verbatim).** "Combined with postselection, this technique enables full reconstruction of the noise power spectral density (PSD)" (Abstract, p. 1)

**Internal evidence.** Fig. 2c gives Γ↑ and Γ↓ for 2.5–5.5 GHz from fits of Eq. 1. No spectral density S(f) or coupling factor g_i(f) is plotted or tabulated, although the panel writes Γ = Σ S^i g_i. The fits carry no uncertainties and Γ↑ scatters by about a factor of two. Readout fidelity and the postselection rule are not stated, while the populations are 0.001–0.04.

**Literature.** Obtaining the two-sided spectrum from excitation and relaxation rates is the standard method the paper cites [23, 24].

**Alternatives.** A readout false-positive floor adds to P1(∞) and so to Γ↑ = ΓΣ P1(∞); Fig. 2b shows P1 ≈ 0.001 at 1 µs, about a tenth of P1(∞) at the higher frequencies. Nothing in the paper says it was removed.

**Standard practice.** Uncertainties on the rates, the readout error budget and the conversion to S(f) (P-7, P-11).

**Strongest reading.** Excitation and relaxation rates of one transmon are measured over 2.5–5.5 GHz, from which a spectrum in that band could be derived.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Sec. IV–V
- **Would settle it:** Publish S(±f) with uncertainties, the readout confusion matrix and the postselection criterion.
- **Summary:** Rates over 2.5–5.5 GHz are measured; no full PSD with uncertainties is shown.

### A-02: Quantum–classical separation

**Claim (verbatim).** "and separates quantum from classical noise." (Abstract, p. 1)

**Internal evidence.** The split in Fig. 2c is: "classical" = instrument and attenuator noise computed from a room-temperature spectrum-analyser measurement and the line design; "quantum" = a one-temperature intrinsic bath fitted to the rest (Secs. IV–V). Neither is measured at the qubit. (i) 30 of 39 Γ↓ points lie above "Total", by a median factor of about 1.4 (marker matching on Fig. 2c at 300 dpi). (ii) The "Quantum" Γ↓ line corresponds to ω/Q with Q ≈ 2.7×10⁶, not the stated 1.6×10⁶, while the data follow ω/1.6×10⁶ (median ratio 1.02). (iii) The instrument term depends on a cable loss that is mentioned (p. 9) but not given. At 5.5 GHz, −146 dBm/Hz less 56 dB is 1.7 photons, times the line rate ≈2.6×10³ s⁻¹ gives ≈4.5×10³ s⁻¹, against ≈95 s⁻¹ plotted: about 17 dB. That is plausible for coaxial cable, so it is not evidence of an error, but the curve cannot be checked.

**Literature.** No outside source is needed.

**Alternatives.** The part labelled quantum could contain quasiparticle excitation, unmodelled noise on flux or readout lines, or readout offset; none is excluded.

**Standard practice.** Vary the source noise, or state and measure each loss (P-9, P-10).

**Strongest reading.** With an assumed noise budget, Γ↑ can be described as a modelled line-noise part plus a fitted thermal part.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S3, Secs. IV–V
- **Would settle it:** Repeat Γ↑(f) with the XY source disconnected or with added attenuation, and publish the measured line loss.
- **Summary:** The split is a model with an unstated cable loss, and its Γ↓ curves sit below the data.

### A-03: Structured spectrum

**Check.** Fig. 2a shows frequency-dependent stripes and darker columns well above the pixel noise; the 2b slices differ by a factor of five in P1(∞).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Structure and cold regions are visible in the data.

### A-04: Cold spots as TLSs

**Claim (verbatim).** "a structured background that is interspersed with cold spots, signatures of strongly coupled TLSs." (p. 2)

**Internal evidence.** The cold columns in Fig. 2a are about one frequency step wide on a coarse grid (39 T_eff points over 2.9 GHz). The teal slice shows low P1(∞). No measurement in the paper identifies a defect at those frequencies.

**Literature.** Strongly coupled TLSs do appear as enhanced relaxation in frequency sweeps [C-010].

**Alternatives.** A spurious package or chip mode, Purcell loss through a line resonance, or a cold lossy channel would also raise Γ↓ and lower P1(∞).

**Standard practice.** Fine-resolution sweeps showing avoided crossings or strain or field tuning (P-12).

**Strongest reading.** Some frequencies have lower excited population, plausibly from strongly coupled defects.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Resolve one cold region finely and tune it with strain or electric field.
- **Summary:** TLS origin of the cold spots is plausible but not tested.

### A-05: Temperature above mixing chamber

**Check.** Fig. 2d gives 33–60 mK against a 10 mK stage. A readout offset of the size seen at short Δt would lower this somewhat but not to 10 mK for the low-frequency points, where P1(∞) ≈ 0.02 or more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** T_eff from the data is several times the stage temperature.

### A-06: 38 mK single bath

**Claim (verbatim).** "we extract an effective temperature of 38 mK, consistent with quantum noise." (p. 3)

**Internal evidence.** Sec. V fits Γ↓ = ω/Q (Q = 1.6 M) and then detailed balance to get 38 mK. No uncertainty, fit range or residuals are shown. The Quantum curve of Fig. 2c does imply about 40 mK from its ratio of up to down rates, but its Γ↓ corresponds to a different Q (see A-02).

**Literature.** Detailed balance is standard [23].

**Alternatives.** Nonequilibrium quasiparticles need not follow one temperature; T_eff rises with frequency in Fig. 2d, only partly accounted for by the classical term.

**Standard practice.** Value with uncertainty and residuals (P-7).

**Strongest reading.** A thermal-bath description with a temperature of order 40 mK is compatible with Γ↑ below about 4 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 2c
- **Would settle it:** Show the fit, its residuals and the uncertainty.
- **Summary:** The number is plausible but carries no uncertainty and rests on an inconsistent Q.

### A-07: Classical model validated

**Claim (verbatim).** "We validate the classical noise model by comparing the modeled curve with the data." (p. 3)

**Internal evidence.** The comparison in Fig. 2c is the only validation. In its favour: near −5 to −5.5 GHz the fitted thermal curve is far below the points, and the classical curve, built from the measured instrument noise, supplies most of the Γ↑ seen there. But the cable loss that sets its size is not given, so a reader cannot tell whether it was fixed independently. Below 4.6 GHz the instrument term is ≈2 s⁻¹ and cannot be seen, and there the intrinsic bath is fitted so that the total matches. The Γ↓ model lies below the data.

**Literature.** No outside source.

**Alternatives.** A different loss value with a different fitted temperature could describe the same Γ↑ within its factor-two scatter.

**Standard practice.** An independent test: change the noise and see Γ↑ follow (P-9).

**Strongest reading.** The classical model is consistent with the size of Γ↑ near 5–5.5 GHz and compatible with it elsewhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S3, p. 9
- **Would settle it:** Inject calibrated noise on the XY line and compare the measured change in Γ↑ with the model.
- **Summary:** The model is consistent with Γ↑ at high frequency; with the cable loss unstated this is not an independent validation.

### A-08: Explains excess excitation elsewhere

**Claim (verbatim).** "our result shows that quantum noise or microwave-component-induced classical noise may account for the observed excitation in other experiments [17–19, 25, 26]." (p. 3)

**Internal evidence.** The sentence is hedged ("may"). The paper's data show that in this set-up thermal-like and line noise can give Γ↑ of the measured size under its model.

**Literature.** The cited experiments [17–19, 25, 26] were not reread; nothing here depends on their content.

**Alternatives.** Those set-ups have different lines and filtering; quasiparticles remain possible there and here.

**Standard practice.** None needed beyond a stated caveat.

**Strongest reading.** In other set-ups line noise or a warm bath is a candidate explanation to be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** State that the transfer to other set-ups is a hypothesis.
- **Summary:** Holds only as a candidate explanation; nothing about other set-ups is measured.

### A-09: First observation of classical excitation

**Claim (verbatim).** "However, we present the first direct quantitative observation of its impact on excitation." (p. 3)

**Internal evidence.** No classical noise source is switched, varied or injected anywhere in the paper. The "observation" is the difference between Γ↑ and a fitted thermal part, compared with a calculation (Sec. IV). SM IV repeats that it "has not been quantified before".

**Literature.** Priority itself was not established either way by my search; the objection does not depend on it.

**Alternatives.** The modelled classical curve does account for Γ↑ near 5–5.5 GHz, but the excess above the fitted thermal part could be quasiparticles, other lines or readout offset.

**Standard practice.** A direct observation changes the classical noise and measures the response (P-9).

**Strongest reading.** The paper estimates, by modelling, the classical-noise contribution to excitation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Sec. IV
- **Would settle it:** Γ↑(f) with and without the source noise.
- **Summary:** The contribution is modelled, not directly observed.

### A-10: In-situ spectrometer

**Claim (verbatim).** "We also show that the qubit can act as a sensitive in-situ spectrometer of noise originating from the control electronics" (p. 3)

**Internal evidence.** Only above about 5 GHz does the instrument term (≈95 s⁻¹) reach about half of Γ↑; below 4.6 GHz it is ≈2 s⁻¹ against ≈200 s⁻¹ measured (Figs. 2c, S3b). The data points near −5 to −5.5 GHz show no step clearly above their factor-two scatter.

**Literature.** No outside source.

**Alternatives.** The high-frequency behaviour could also be quasiparticle or readout related.

**Standard practice.** A demonstration with a deliberately changed source and a stated sensitivity (P-9).

**Strongest reading.** A qubit could sense line noise of order 100 s⁻¹ in Γ↑; this device has not demonstrated it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S3
- **Would settle it:** Show Γ↑ following a controlled change of the source noise and quote the detection floor.
- **Summary:** Sensitivity is asserted from a model; no step or response is shown.

### A-11: Frequency dependence of T_eff

**Check.** Fig. 2d spans 33–60 mK: the spread is 45 % of the maximum and 60 % of the mean, consistent with "up to 50 %" within the definition left open; T_eff is not constant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Variation with frequency is visible.

### A-12: Model reproduces Γ↑

**Claim (verbatim).** "The modeled excitation rate Γ↑ reproduces the experimental trend within measurement uncertainty." (SM Sec. IV, p. 10)

**Internal evidence.** No measurement uncertainty is shown on Fig. 2c, so "within measurement uncertainty" cannot be checked. On the excitation side the Total curve follows the general level of the points, which scatter by about a factor of two; Total includes the fitted thermal part, and the sentence sits in a section about drive-line noise.

**Literature.** No outside source.

**Alternatives.** Any smooth two-parameter curve would pass through this scatter.

**Standard practice.** Error bars and a goodness-of-fit value (P-7).

**Strongest reading.** The fitted total follows the average level of Γ↑.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, SM Sec. IV
- **Would settle it:** Error bars on Γ↑ and residuals.
- **Summary:** Level agrees; no uncertainty is given to support the wording.

### A-13: Postselection removes reset

**Check.** Postselecting on a measured ground state removes the need to wait for thermal reset; the criterion and kept fraction are not given (noted under methods).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the sequence.

### A-14: Excitation underexplored

**Check.** A statement of motivation; relaxation spectroscopy is far more common in the cited literature [1–15].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fair background statement.

## Group A summary

- Verdicts: 5 Supported, 8 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
