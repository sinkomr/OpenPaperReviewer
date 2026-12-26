# Group F: model

### F-01: equations and parameters in the supplement

**Claim (verbatim).** "The full equations, noise terms and parameters are given in the Supplemental Material." (p. 4)

**Internal evidence.** No supplement is in the arXiv v1 record: five pages, no ancillary files.

**Literature.** Not applicable.

**Alternatives.** It may exist with a journal submission; not found.

**Standard practice.** Equations and a parameter table available with the paper (P-2).

**Strongest reading.** Only Eq. (1) and a verbal description are available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; arXiv abstract page
- **Would settle it:** posting the Supplemental Material
- **Summary:** model cannot be reproduced or checked

### F-02: the model reproduces the maps

**Claim (verbatim).** "A stochastic two-mode model with a spin dependent reservoir reproduces these maps" (p. 2)

**Internal evidence.** Qualitatively yes: a narrow bimodal region that moves with field in the right direction and ends at high power. Quantitatively no. Balance points (±0.005 up to 0.5 T, about ±0.015 at 0.75 T, where they move with power), experiment against simulation: −0.087/−0.091, −0.036/−0.059, +0.017/+0.060, +0.042/+0.089 at B = +0.75, +0.5, −0.5, −0.75 T: the simulation is larger by factors of about 1.0, 1.6, 3.5 and 2 (the last uncertain) and is symmetric where the data are not. The simulated bimodal region starts near P/Pth ≈ 1.1 at every field; the measured one at 0 T lies at about 1.0–1.1. The window is 200 ns against 1 ms shots, a ratio of 5000: a flip rate of 10⁴ s⁻¹ would be invisible in the simulation and would remove bimodality in the experiment (P-25).

**Literature.** Flip rates in such condensates range from GHz to below 1 Hz with pump power [C-002], so the averaging window matters.

**Alternatives.** Agreement of the general pattern is expected from any model with an opposed field bias and pump bias.

**Standard practice.** Fixed, listed parameters and a quantitative comparison (P-2, P-28).

**Strongest reading.** The model reproduces the qualitative pattern.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 4; C-002
- **Would settle it:** overlaid balance point and window against field and power, with the parameter table
- **Summary:** qualitative match; balance points differ by up to a factor of 3.5

### F-03: the model reproduces the (ρc, ρ0) behaviour

**Claim (verbatim).** "Our simulations reproduce this behavior reasonably well." (p. 4)

**Internal evidence.** Both panels of Fig. 4 show ρ0 falling at high power. Otherwise they differ: simulated low-power points reach ρ0 ≈ 0.95 at ρc ≈ 0, measured ones stay below about 0.35; simulated high-power points lie on ρc = ±ρ0, measured ones do not; the simulation is symmetric, the data are weighted to the negative branch.

**Literature.** Not applicable.

**Alternatives.** Noise terms and intensity weighting could account for low-power differences; not discussed.

**Standard practice.** Same power range and detection noise in both (P-28).

**Strongest reading.** Both show loss of total polarization at high power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** a simulation including detection noise, compared point for point
- **Summary:** only the overall fall of ρ0 agrees

### F-04: noise-induced switching lowers ρ0 to near zero

**Claim (verbatim).** "Ones the cycles approach the equator, noise-induced switching between the hemispheres sets in [Fig. 4(e)], reducing ρ0 to near-zero values." (p. 4)

**Internal evidence.** Fig. 4b,e show it as simulation output; it depends on noise strength and parameters that are not available.

**Literature.** Switching is observed in [C-002].

**Alternatives.** Not applicable to a statement about the model's output.

**Standard practice.** Parameters listed (P-2).

**Strongest reading.** As illustrated in Fig. 4e.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** the supplement
- **Summary:** depends on unavailable parameters

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
