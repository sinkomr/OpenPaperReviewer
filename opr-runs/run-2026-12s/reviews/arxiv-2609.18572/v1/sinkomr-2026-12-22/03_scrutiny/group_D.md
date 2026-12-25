# Group D: Photoluminescence

### D-01: Direct-to-indirect crossover

**Claim (verbatim).** "PL measurements reveal a crossover from the direct-bandgap 1L to indirect-bandgap multilayers" (Abstract)

**Internal evidence.** 1L shows A and trion lines near 1.65 and 1.625 eV; from 2L a lower band dominates, shifting from 1.458 to 1.214 eV and weakening by orders of magnitude.

**Literature.** Zhang et al. report direct 1L and indirect bilayer Mo1−xWxSe2 [C-007].

**Alternatives.** Defect emission would not track N this way.

**Standard practice.** Met for a known behaviour.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-007
- **Summary:** Intense 1L excitonic PL, strong quenching and a red-shifting low-energy band from 2L.

### D-02: PL falls six orders of magnitude

**Claim (verbatim).** "The emission intensity decreases by approximately six orders of magnitude from 1L to 9L" (p. 5)

**Internal evidence.** Multiplier ×3.6e6 for 9L; excitation 5 µW for 1L and 500 µW for 9L (caption). If the multipliers apply to unnormalised counts, the per-power ratio is near 1e8; if already power-normalised, about 1e6.

**Literature.** Not needed.

**Alternatives.** Saturation or heating at the higher powers; substrate interference.

**Standard practice.** Counts per µW per second (P-6).

**Strongest reading.** PL intensity falls by many orders of magnitude from 1L to 9L.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a caption
- **Would settle it:** State the normalisation.
- **Summary:** The plot multiplier is 3.6e6, but excitation power differs by 100 times and no power or time normalisation is stated.

### D-03: 1L lines are A exciton and trion

**Check.** The splitting of about 30 meV and the coincidence of the upper line with the RC A resonance at 1.654 eV support the assignment. No gate or power dependence is shown to separate trion from localised states; the assignment is the conventional one. Refs [58, 61] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Summary:** Two lines about 30 meV apart, the typical trion binding energy in selenide monolayers.

### D-04: Indirect emission 1.46 to 1.21 eV

**Check.** Read from the inset: 1.458, 1.340, 1.282, 1.250, 1.241, 1.228, 1.218, 1.214 eV. The extraction method of the peak energy is not stated and the 8L and 9L spectra are noisy and cut off above the peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Inset points run monotonically from 1.458 to 1.214 eV.

### D-05: Confinement model quantitatively reproduces data

**Claim (verbatim).** "The thickness evolution of the indirect optical transition is quantitatively reproduced using a quantum-confinement model" (Abstract)

**Internal evidence.** Against E = 1.203 + 1.028/N² the residuals for N = 2..9 are −2, +23, +15, +6, +9, +4, −1, −2 meV. Even a free least-squares fit (E0 = 1.210, α = 1.028) leaves −8, +16, +8, −1, +3, −3, −8, −8 meV. A free exponent of 1.5 cuts the rms from 8 to 3 meV.

**Literature.** The model is cited to Molas et al. on WS2 [60], not opened.

**Alternatives.** Other forms (N^-1.5, (N+1)^-2) fit as well or better, so agreement does not select this model.

**Standard practice.** Uncertainties on the points and residuals shown (P-2, P-15).

**Strongest reading.** An empirical E0 + α/N² curve describes the trend to about 25 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a inset; paper: p. 6, Eq. 3
- **Would settle it:** Residual plot with point uncertainties and alternative forms.
- **Summary:** The N-2 form follows the trend but misses by up to 23 meV, systematically.

### D-06: µ⊥ = 0.75 m0

**Claim (verbatim).** "yielding an out-of-plane reduced effective mass of µ⊥ = 0.75m0" (Abstract)

**Internal evidence.** α = π²ħ²/(2µ a²) with a = 0.7 nm reproduces µ = 0.75. The same data give µ = 0.75 (N = 2-9), 0.61 (N = 3-9), 0.58 (N = 4-9). Using the paper's own layer spacing c/2 = 0.647 nm instead of 0.7 nm gives 0.88. With (N+1)^-2 the fit gives α = 2.4 eV, µ about 0.32.

**Literature.** No independent value is compared.

**Alternatives.** Exciton binding-energy changes with N and the finite-barrier or tight-binding quantisation are folded into α.

**Standard practice.** Uncertainty, sensitivity and comparison with a band-structure mass (P-2, P-15).

**Strongest reading.** An effective confinement parameter α of about 1.0 eV for this data set; µ⊥ of order 0.3-0.9 m0 depending on model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a inset; paper: Eq. 3
- **Would settle it:** DFT out-of-plane masses at Γ and Λ, and the fit range dependence.
- **Summary:** A fit parameter of a crude model: 0.58-0.88 m0 under reasonable choices, quoted without uncertainty.

### D-07: E0 = 1.203 eV

**Claim (verbatim).** "The fit yields E0 = 1.203 eV and α = 1.028 eV" (p. 7; Table I)

**Internal evidence.** Least squares on the eight inset points gives α = 1.028 eV, matching the paper, with E0 = 1.210 eV. The dashed curve at N = 8 reads 1.225 eV (600 dpi), giving E0 = 1.225 − 1.028/64 = 1.209 eV; E0 = 1.203 would put it at 1.219. Reading uncertainty about ±0.002 eV.

**Literature.** Not needed.

**Alternatives.** A transcription slip, or a fit weighted differently from the curve drawn.

**Standard practice.** Fit output with uncertainties (P-2, P-8).

**Strongest reading.** E0 is about 1.21 eV within this model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a inset
- **Would settle it:** The fit output file.
- **Summary:** The plotted points and dashed curve correspond to E0 of about 1.209-1.210 eV with the same α.

### D-08: E0 agrees with bulk value of 1.198 eV

**Claim (verbatim).** "This value is in very good agreement with the indirect band-gap exciton of 1.198 eV reported for bulk Mo0.5 W0.5 Se2 at low temperature[65]." (p. 7)

**Internal evidence.** E0 from this paper is 1.203 stated, about 1.21 from the plot (D-07).

**Literature.** Kam et al. abstract confirms indirect-edge measurements of W1−xMoxSe2 at 15-295 K [C-008]; the value 1.198 eV is not in the abstract.

**Alternatives.** Not applicable.

**Standard practice.** Quote the uncertainty of both.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** The table in Kam et al. 1984.
- **Summary:** Only the abstract of the source was reached; it does not give the number.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
