# Phase 3: Group B, Spectroscopy and flux dependence

### B-01: No periodicity in measured resonance

**Check.** Both maps in Fig. 4 show lobes of different depth and width out to |φ| of about 1.5 and 1.2, and symmetry about an offset axis, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** Successive lobes differ in height and width in both maps.

### B-02: Parameters from spectroscopy fit

**Check.** The dotted curves follow the absorption features in Fig. 4a and 4b closely, with small visible offsets at some lobes. CJPA was also tuned (Sec. III A); CJPA and L are not reported and no parameter has an uncertainty (P-14), which limits reuse but not the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The fitted curves follow both measured maps; uncertainties are not given.

### B-03: Gain-flux agreement without further fitting

**Claim (verbatim).** "There is good qualitative agreement between measurements and calculations despite these calculations being performed using circuit parameters extracted from the frequency modulation of the JPA (Fig. 4) with no additional fit parameters." (Sec. III B, Fig. 5)

**Internal evidence.** In Fig. 5b the theory peaks fall within about 0.03 Φ0 of the data. In Fig. 5d the experimental outer peaks are at |φ| ≈ 0.46 and 0.53, the theory peaks at ≈0.49 and 0.51, so the measured splitting is about 4 times the calculated one. Theory is |g3 αp,eff|² in arbitrary units drawn against gain in dB, so heights are not compared quantitatively and one overall scale is free.

**Literature.** No outside source needed.

**Alternatives.** Agreement in the flux regions follows from the fitted frequency curve alone (features sit near 0.5/R), so it tests Eq. 8 weakly.

**Standard practice.** Computing gain in dB from Eqs. 8 and 10 and overlaying it would test the model (P-5).

**Strongest reading.** The flux windows where three-wave gain appears are predicted for both devices; fine structure is predicted for (1,1,1) only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,d
- **Would settle it:** Calculated gain in dB versus flux at the experimental pump power, overlaid on Gmax.
- **Summary:** Gain regions agree; the outer doublets of device (3,1,1) do not, and the vertical scale is arbitrary.

### B-04: Model captures flux dependence

**Claim (verbatim).** "Our analytical model captures flux dependence" (Abstract)

**Internal evidence.** Fig. 4 shows the fitted resonance following both devices' data; Fig. 5 shows gain appearing in the predicted flux windows. The Fig. 4 agreement is a fit with four parameters; the Fig. 5 windows are the part that was not fitted. Discrepancies in fine structure are judged in B-03.

**Literature.** No outside source needed.

**Alternatives.** A fit can follow data with wrong element values, but the non-periodic lobe pattern over several Φ0 is a demanding shape.

**Standard practice.** P-4, P-5.

**Strongest reading.** The flux dependence is captured qualitatively, which is how the text elsewhere puts it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5
- **Summary:** Resonance versus flux is fitted well and gain windows appear where predicted.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
