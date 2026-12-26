# Group C: temperature dependence

### C-01: quasiparticle term negligible over whole span

**Claim (verbatim).** "Assuming reasonable values of Tc > 8.5 K and α < 0.1, the thermal QP contribution is negligible over the entirety of the measured temperature span" (Sec. III.B, p. 5)

**Internal evidence.** A Mattis-Bardeen estimate with Tc = 8.5 K and α = 0.1 gives about 1e-7 at 1.1 K, consistent with the bound. But at 1.1 K the data do not follow TLS plus that term: Eq. (1) with the fitted Fδ predicts about +3e-6 for hBN R1 against about +0.6e-6 seen, and +1.6e-6 for a control resonator such as R3 against about −1.2e-5 for the lowest control curve.

**Literature.** Eq. (1) is the standard TLS expression [C-001].

**Alternatives.** A lower effective Tc (the paper's fit gives about 2 K), magnetic or other contamination, or a package effect. None is established; the 8.9 K Tc was measured on a different film.

**Standard practice.** Measure Tc of the device films, or fit the whole range (P-7, P-8).

**Strongest reading.** The assumed quasiparticle model is negligible; something not in the model dominates near 1 K. Below 0.3 K the extra shift appears small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-001
- **Would settle it:** Tc and kinetic inductance measured on the two device chips.
- **Summary:** The arithmetic holds, but the data near 1 K show a shift many times larger that the assumed films would not give.

### C-02: TLS hook shape observed

**Claim (verbatim).** "In the range 15–300 mK, the characteristic hook shape known to arise from TLS and described by Equation (1) [52, 53] is observed" (Sec. III.B, p. 4)

**Internal evidence.** Both chips show the minimum near 0.1 K. A re-fit of points digitized from Fig. 4b reproduces Fδ (3.44e-6 and 5.85e-6). Residual rms is 1.3e-8 for control R1 and 9.4e-8 for hBN R2, whose points below 50 mK lie 1e-7 to 2e-7 under the curve. hBN R7 has its minimum near 0.16 K.

**Literature.** The shape follows Eq. (1) [C-001].

**Alternatives.** A temperature-independent offset in f0, frequency jumps (E-06) or thermalization lag could cause the hBN residuals.

**Standard practice.** Show residuals or goodness of fit for all resonators (P-14).

**Strongest reading.** The control data follow Eq. (1) closely; the hBN data follow its general shape with larger structured residuals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** Residual plots and a repeat hBN temperature sweep.
- **Summary:** The hook is clear but the shown hBN fit has systematic residuals.

### C-03: median temperature-sweep loss

**Check.** Values read from Fig. 4c reproduce the medians and population standard deviations for the six hBN and seven control resonators plotted. Three resonators are absent without explanation. For hBN R2, changing fit range or adding an offset moves Fδ between about 4.8e-6 and 6.6e-6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Fig. 4c and in agreement.

### C-04: hBN raises FδTLS by about 1.6

**Claim (verbatim).** "The presence of hBN increases F δTLS by a factor of ∼ 1.6." (Sec. III.B, p. 5)

**Internal evidence.** The chip medians give 5.54/3.43 = 1.62, and every hBN value (5.2 to 6.35e-6) is above every control value (2.05 to 3.9e-6).

**Literature.** None needed.

**Alternatives.** Differences other than the film: the hBN wafer saw 1300 °C and nitrogen plasma, Nb may grow differently on the two surfaces, and the control chip has an unexplained frequency pattern (A-05).

**Standard practice.** Attribution to a layer needs more than one chip per condition or a control given the same pre-growth treatment (P-6, P-12).

**Strongest reading.** The measured hBN chip has 1.6 times the FδTLS of the measured control chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Sec. II
- **Would settle it:** Replicate chip pairs, with an annealed bare-sapphire control.
- **Summary:** The chip difference is solid; assigning it to the hBN layer rests on one chip of each.

### C-05: control Fδ close to published Nb CPW values

**Claim (verbatim).** "F δTLS of the control is close to that of state-of-the-art Nb CPW resonators reported in the literature, for example, F δTLS of Nb-on-Si resonators also extracted from (δf (T )/f0 ) falls within the range 1.8 × 10−6 to 2.5 × 10−6" (Sec. III.B, p. 5)

**Internal evidence.** The control median 3.43e-6 is 1.4 to 1.9 times the quoted range.

**Literature.** In the version read, the 1.8e-6 to 2.5e-6 values of Ref. [67] are Table I results for lumped-element Nb resonators at about 1.6 to 1.8 GHz on silicon, obtained from fits to drive-power data, not CPW resonators and not from δf(T) [C-007]. The journal version could not be opened and may differ.

**Alternatives.** Different geometry and frequency change the filling factor, so closeness of Fδ does not rank processes.

**Standard practice.** Compare like geometry and like method (P-9).

**Strongest reading.** The control Fδ is within a factor of two of one set of lumped-element Nb values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** A CPW temperature-sweep benchmark, or corrected wording.
- **Summary:** The cited values, in the preprint, are neither CPW results nor temperature-sweep results.

### C-06: power and temperature sweeps consistent

**Claim (verbatim).** "Power and temperature sweep data yield a consistent picture of dielectric loss in the hBN and control resonators." (Sec. III.B, p. 5)

**Internal evidence.** Both put the hBN chip higher. They differ in size (2.7 against 1.6), in which chip has the larger spread, and for hBN R3 the low-power δi exceeds the temperature-sweep Fδ.

**Literature.** The two methods probe TLS differently; δi also contains non-TLS loss [C-001].

**Alternatives.** Non-TLS loss on the hBN chip would account for the difference (B-04).

**Standard practice.** Compare per resonator (P-10, P-11).

**Strongest reading.** The two sweeps agree on sign and order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 4c
- **Would settle it:** A per-resonator plot of δi at low power against FδTLS.
- **Summary:** Qualitative agreement; the ratios differ and one resonator is inconsistent.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
