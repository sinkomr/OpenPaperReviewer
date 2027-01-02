# Phase 3: Group E: Comparison and feasibility

### E-01: Optics robust to sigma_L

**Claim (verbatim).** "The optical signal is robust against finite σL , decaying by less than 0.3% even when σL ∼ σT" (Fig. 1d caption; p.5)

**Internal evidence.** Eq. 39 gives 0.9971 at sigma_L = sigma_T = e^2/h and 0.0034 at ratio 1e5 (figure: 0.997, 0.004). For the axion case my solver gives 0.997, 0.971 and 0.251 at ratios 1, 10, 1000 (figure: 0.996, 0.977, 0.238).

**Literature.** Standard sheet optics.

**Alternatives.** Bulk carriers; the SM Drude check addresses loss.

**Standard practice.** Model claim; no experimental test (C-06). (P-12)

**Strongest reading.** As written, for the sheet model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. 1d
- **Summary:** Recomputed.

### E-02: More robust than compensated transport

**Claim (verbatim).** "even with α = 0.999 active capacitive compensation—corresponding to nearly complete compensation—the transport-based signal remains more sensitive to finite longitudinal conductivity than the optical signal [14]" (p.1; Figs. 1d, 4d)

**Internal evidence.** A lumped disk-relaxation estimate with the caption's values (9 eps0/200 nm, a = 1 mm, 1 kHz) gives Re response about 0.44 at sigma_L/sigma_T = 0.01 with sigma_T = e^2/h, close to the red curve; compensation shifts it by 1000, to about 10, against about 300 for optics.

**Literature.** The compensation scheme is set out in Li et al. [C-007].

**Alternatives.** Noise and instability of compensation are not compared; sensitivity to sigma_L is not overall sensitivity.

**Standard practice.** — (P-7)

**Strongest reading.** As written, for sigma_L attenuation only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-007
- **Summary:** Order-of-magnitude check agrees.

### E-03: Viable pathway to verification

**Claim (verbatim).** "With further improvements in sample thickness and measurement precision, this approach offers a viable pathway toward direct verification of the TME and the 4D-QHE." (Abstract)

**Internal evidence.** Present imaginary-part sensitivity is about 150 urad (Fig. S5); the 100 nm target is about 12 urad and needs a few urad. Beyond precision, the 100 nm ideal real part is 0.5 urad, and residual dispersive Hall response of net 1e-3 e^2/h would bias the slope by 21-62% (D-02, D-04). The supplement names this residual (SM p.11) and plans delay calibration (SM p.14), but gives no limit or correction for the residual.

**Literature.** Demonstrated polarimetry reaches 20 urad with modelled 2.3 urad systematics [C-006].

**Alternatives.** As in D-02.

**Standard practice.** An error budget including dispersive residuals. (P-7, P-15)

**Strongest reading.** A pathway exists if precision improves some 50-fold and the surfaces are balanced with negligible dispersive residual Hall response.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, SM feasibility; C-006
- **Would settle it:** An error budget with a dispersive residual and a demonstration of microradian Im precision in this setup.
- **Summary:** Depends on conditions the paper does not address.

### E-04: Route to few-microradian sensitivity

**Claim (verbatim).** "implementing the dual-PCA polarimetry scheme demonstrated by Tagay et al. [7] with the higher-dynamic-range TeraFlash pro HP provides a realistic route toward achieving the few-µrad sensitivity" (SM feasibility)

**Internal evidence.** 20 urad divided by 10 assumes a purely SNR-limited floor and that 20 dB of power dynamic range arrives at 1 THz in the cryostat. The paper says so as a condition.

**Literature.** Tagay et al. report 20 urad and model 2.3 urad systematics [C-006].

**Alternatives.** Systematics or drift limiting first.

**Standard practice.** A demonstration. (P-15)

**Strongest reading.** A target, conditional on SNR scaling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: Eq. 65
- **Would settle it:** Measure precision against averaging time and power on the planned instrument.
- **Summary:** An extrapolation, stated with conditions.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
