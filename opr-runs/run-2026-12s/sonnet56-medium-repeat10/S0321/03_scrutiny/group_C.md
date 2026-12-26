# Scrutiny, group C: Longitudinal scans

### C-01: LA phonon at 3.7 meV

**Check.** The paper's DFT longitudinal branch at q = 0.1 is about 6.9 meV (Fig. 4a), nearly twice 3.7. The step is (0.1,0,0.2), |dq| ≈ 0.20 Å^-1 (assumed a ≈ 5.3, c ≈ 7.6 Å), so 3.7 meV implies v ≈ E/(ħ|dq|) = 2.8 km/s; the measured transverse 3.3 meV at |dq| ≈ 0.145 Å^-1 implies 3.5 km/s. A longitudinal acoustic wave slower than the transverse one is unexpected. A contaminating transverse signal or another excitation is not excluded. At 650–750 K the peak sits near 3 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4a, 2a
- **Would settle it:** Constant-energy or constant-Q scans tracing this mode from q = 0.02 to 0.2, with an elastic-constant check.
- **Summary:** The assignment disagrees with the paper's DFT by about 3 meV and implies an LA slower than the TA.

### C-02: no LA coupling at 300 K

**Check.** Fig. 4a energies are flat (about 5.3 and 12.5–12.9 meV). High-CF intensity and width in Fig. 4b,c drift upward within large bars. First-CF intensity and width are not plotted, but Fig. 3a shows nothing irregular.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Energies are flat and the plotted intensity and width show nothing beyond the bars.

### C-03: second CF absent at q = 0.1

**Check.** Figs. 3b,c show at most a very weak bump near 11.5 meV on a steep tail, and Fig. 4a has no point there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No resolved peak at q = 0.1 at high temperature.

### C-04: 10 meV peak is the LA phonon

**Check.** The feature (9.75–10.15 meV) lies within 0.8 meV of the DFT value (10.5) at q = 0.2. The same DFT curve is off by about 3 meV at q = 0.1 (C-01) and along the transverse line (D-01), so agreement at one point does not identify the mode. It would also require the LA branch to jump from 3.7 to about 10 meV between q = 0.1 and 0.2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Follow the branch at intermediate q.
- **Summary:** One-point agreement with a poorly matching calculation, inconsistent with the q = 0.1 assignment.

### C-05: first CF shifts to 7 meV

**Check.** A broad feature near 7 meV is fitted at q = 0.3. Fig. 3a already shows a shoulder near 7 meV beside the 5 meV peak at 300 K, so this can be weight that remains when the 5 meV peak weakens. The authors' earlier work assigns a 7.5 meV peak in ErFeO3, which appears on heating from base temperature, to the excited transition from 5.79 to 13.43 meV [C-002]; 13.43 to 20.47 gives 7.0 meV. Neither is considered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-002
- **Would settle it:** A calculated finite-temperature CF spectrum, and the |Q| dependence of the 7 meV feature.
- **Summary:** An excited-state CF transition near 7 meV could account for the feature without any shift.

### C-06: 12 meV peak is second CF

**Check.** Fig. 5b shows weak longitudinal intensity near q = 0.3, and the feature lies near the 12.5 meV CF energy. Excited transitions near 12.2 meV [C-002] may contribute, which does not change its CF origin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A CF origin is the simplest reading of the 12 meV feature.

### C-07: second CF follows LA dispersion

**Check.** Fig. 4a: data fall from 12.05–12.3 (q = 0.3) to 10.9–11.05 meV (0.5), about 1.2 meV; the DFT curve falls from 11.0 to 9.0, about 2 meV, and sits 1–2 meV below the data at q = 0.5. Both decrease, but the resemblance is loose and the calculation is unvalidated (C-01, D-01). The text also says 11.4 meV at 750 K where the figure reads 10.9–11.1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Validate DFT on measured branches, then compare.
- **Summary:** Both fall with q; magnitudes differ and the calculation is not validated.

### C-08: first CF merges with LA

**Check.** The word 'plausible' marks this as a suggestion. There are fitted points only at q = 0.2 and 0.3 at high temperature; the text's statement that the peak is still identified at q = 0.4 (650 K) has no point in Fig. 4a. Merging at q = 0.1 is not fitted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Two-mode fits from q = 0.05 to 0.4.
- **Summary:** No data trace the proposed merging and separation.

### C-09: second CF coupled at zone boundary

**Check.** The second CF peak persists at all q at 300 K too, where the paper finds coupling weak (C-02). Persistence is expected of a CF transition (B-05) and its roughly 1 meV shift is the only further sign, shared with a general softening on heating.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 4a
- **Would settle it:** |Q| dependence and a coupled-mode model.
- **Summary:** Persistence of a CF peak is expected without coupling.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05, C-07
- Registry changes made in this phase: none
