# Scrutiny, group C: Valence band and DFT+U

### C-01: Temperature dependence of the XPS valence band

**Check.** Figs. 4(a) and 4(b) overlay closely. The Cu inset shows the 30 K curve about 0.05 units above the 300 K curve from 0 to 0.3 eV; the paper reports this. It rests on area normalisation with an unstated background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B, p. 5, Figs. 4(a), 4(b)
- **Summary:** The 300 K and 30 K spectra overlay apart from a small offset near E_F for Cu.

### C-02: DFT+U reproduces the valence band

**Claim (verbatim).** "The experimental valence band spectra are satisfactorily reproduced using the calculation of U = 5 eV including SOC." (Sec. IV B, p. 5, Figs. 4, 5)

**Internal evidence.** For Ag the U = 5 eV states near −5.4 and −6.2 eV match A4 and A5 (5.5 and 6.2 eV); for Cu the d peak near −3.8 eV matches B3 (3.7 eV). Said of the T = Ag case in context; the comparison is with unbroadened densities of states without photoionisation cross sections.

**Literature.** Shi et al. attribute the intensity near 5 eV to Ag d states [C-003].

**Alternatives.** Agreement in position can be obtained with other corrections for the d level.

**Standard practice.** A broadened, cross-section-weighted spectrum would be the quantitative test (P-13); optional for 'satisfactorily'.

**Strongest reading.** As written, for peak positions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Main d-band positions match at U = 5 eV, qualitatively.

### C-03: U with SOC required

**Claim (verbatim).** "in both samples, an on-site Coulomb interaction (U) for Cu 3d and Ag 4d electrons, in the presence of spin-orbit coupling (SOC) is required to reproduce experimental valence band spectra" (Abstract; Sec. IV B)

**Internal evidence.** For Ag, U = 0 puts the d band about 1 eV too shallow, so a shift is needed. At U = 5 eV, SOC matters for Ag: Fig. 4(d) (with SOC) has two d groups, near −6.2 and −5.4 eV, separated by a deep minimum, which correspond to A5 and A4; Fig. 4(c) (without SOC) has one broad block. For Cu, Figs. 4(e) and 4(f) at U = 5 eV are nearly the same, a single broad d peak, so a need for SOC is not shown; the shift between U = 0 and 5 eV is smaller than for Ag, and 'better' agreement is judged by eye (B1/B2 ratio, B3 position).

**Literature.** No outside source is needed.

**Alternatives.** U = 3 or 4 eV, or another self-interaction correction, may do as well; the best value is not fitted.

**Standard practice.** Quantitative comparison (P-13) and cross sections.

**Strongest reading.** A d-level shift (here U = 5 eV) improves the agreement in both compounds, and SOC is also needed to give the two-peak Ag 4d structure; a need for SOC in LaCuSb2 is not shown. The strongest reply from the paper (Sec. IV B, 'the inclusion of SOC matches better'; Figs. 4(c), 4(d)) holds for Ag and is accepted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(c)-(f)
- **Would settle it:** Broadened, cross-section-weighted spectra for U = 0 and 5 eV, with and without SOC, overlaid on the data with a stated goodness-of-fit.
- **Summary:** U is needed, and SOC visibly so for Ag (Fig. 4(d)); a need for SOC in the Cu compound is not shown.

### C-04: Strong correlations

**Claim (verbatim).** "The necessity of a large U value to reproduce the experimental valence band spectra demonstrates the importance of strong electron-electron correlations" (Sec. IV B, p. 5)

**Internal evidence.** The paper's own results point to nearly filled d shells: Cu is assigned +1 (3d10) from satellite-free Cu 2p lines, and Table II gives 9.2-9.3 d electrons inside the muffin-tin spheres. The Ag 4d and Cu 3d states lie 3.5-6 eV below E_F and contribute little at E_F (Fig. 5).

**Literature.** Recalled, not verified: semilocal functionals place filled semicore-like d bands too shallow through self-interaction error, and adding U corrects the position.

**Alternatives.** Self-interaction error of the functional; final-state relaxation in photoemission. Neither is a strong-correlation effect at E_F.

**Standard practice.** Correlation claims need evidence beyond a level position (P-13).

**Strongest reading.** The GGA calculation places the filled d bands too shallow, and U = 5 eV corrects this.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II; Fig. 10(b); Sec. IV C
- **Would settle it:** Compare a hybrid-functional, self-interaction-corrected or GW calculation; or show correlation signatures (satellites, mass enhancement).
- **Summary:** Shifting a filled d band with U does not by itself show strong correlation.

### C-05: Orbital character of the Ag features

**Check.** Fig. 5(b′) shows Sb 5p states dominant between 0 and 2.5 eV with smaller La 5d and Ag 4d weight. The ordering holds on average; it was not integrated numerically, and muffin-tin projections omit interstitial weight.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B, p. 5, Fig. 5(b′)
- **Summary:** Consistent with the partial densities of states in Fig. 5(b′).

### C-06: He I splitting of A1

**Claim (verbatim).** "these two finely resolved features align well with our DFT + U results" (Sec. IV B, p. 6, Figs. 6(a), 6(a′))

**Internal evidence.** Read from Fig. 6: the experimental components sit near 0.9 and 1.7 eV binding energy; the calculated ones near 0.9 and 1.4 eV (reading uncertainty about 0.1 eV).

**Literature.** Not needed.

**Alternatives.** Any two-peaked calculated structure in this range would be matched qualitatively.

**Standard practice.** Overlay with broadening (P-13).

**Strongest reading.** The calculation also has two structures in the A1 region, one of which matches in energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6(a), 6(a′)
- **Would settle it:** Overlay the broadened DFT+U curve on the He I spectrum.
- **Summary:** The upper component matches; the lower is offset by about 0.3 eV.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
