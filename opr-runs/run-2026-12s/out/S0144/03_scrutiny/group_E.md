# Group E: Thermal boundary conductance and the DMM

Values read from Fig. 5 at 300 dpi (± 1 MW m⁻² K⁻¹): experiment 78 (Al/Ga2O3, x = 0), 57 (0.011), 48 (0.035), 39 (0.137), 27 (0.206); DMM line 72, 69, 63, 46, 38 (± 2; re-read in Phase 7 from the 300 dpi page).

### E-01: Monotonic decline of G with x

**Check.** The five plotted values fall monotonically, by a factor 2.9 from x = 0 to 0.206; the Monte Carlo spread of G is narrow (Fig. S4c: 26-29 MW m⁻² K⁻¹ at x = 0.206, about ± 5%) even where κ ranges from 4 to 16, so G is well constrained by the fit. Limits: one film per composition with no repeat spots stated (P-19); the x = 0 point is an Al/bulk-substrate interface, a different sample type from the four films. The statement is an observation of Fig. 5 and holds as plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** G falls from 78 to 27 MW m⁻² K⁻¹ across five points, well constrained by the fit.

### E-02: G falls with x, posited to result from acoustic-mode stiffening (DMM)

**Claim (verbatim).** "We also show that the thermal boundary conductance across the Al/(AlxGa1-x)2O3 interface is reduced with increasing x, which we posit is due to the stiffening of the (AlxGa1-x)2O3 acoustic modes with increasing x by comparing experimental results with a diffuse mismatch model (DMM)." (Abstract, p. 1)

**Internal evidence.** The decline is shown (E-01). For the mechanism: the DMM line also declines, by 44% from x = 0.011 to 0.206 (69 → 38) against 52% measured (57 → 27). The DMM lies 18-40% above the data at every x (21%, 29%, 18%, 40%). Two features argue against reading the x-dependence as composition alone: (i) between x = 0 (78) and x = 0.011 (57) G drops by 27% while the DMM drops by about 4% (72 → 69, ± 3); a change of 1.1% in Al cannot alter the phonon spectra, so the difference is a sample-type or interface-preparation effect (the x = 0 point is a bulk crystal, the others are MBE films) of order 20 MW m⁻² K⁻¹, comparable to the 30 MW m⁻² K⁻¹ decline from x = 0.011 to 0.206 that is attributed to composition. This shows how much G can depend on something other than x; it does not show scatter between the four films, whose G falls smoothly and monotonically with x (57, 49, 39, 27), which is some evidence for a composition effect (a confound would have to vary with x as well); (ii) G and κ(film) are fitted together from one 8.4 MHz data set with similar sensitivity curves (Figs. S2, S3) and a positive correlation in Fig. S4a, so a bias in one carries into the other.
**Literature.** DMM basis [31] was not opened. The key input is the stiffening, taken from [45] (C-007, C-03: unchecked, large). Ref [48] (C-009) shows optical modes can matter (E-04).
**Alternatives.** Interface roughness, intermixing or an AlOx layer at the transducer interface varying between samples; surface preparation; Al deposition run differences; a bias in κ(film); other changes of the oxide's phonon spectrum with x (mass, bonding) not only transverse stiffening.
**Standard practice.** Repeat samples at one composition to show the sample-to-sample spread; DMM inputs listed (Al dispersion, cutoff, film Debye cutoff versus x) (P-7, P-30).
**Hedging in the abstract.** The abstract words the mechanism as a hypothesis ("we posit", p. 1) and the Fig. 5 caption as "Our results suggest" (p. 9), but the conclusion (E-05, p. 10) states it as a finding ("found ... due to"), so the paper's conclusions go on to ignore the hedge and the rubric's cap for a limitation the paper itself states does not apply.
**Strongest reading.** G falls by about half across x = 0.011-0.206; a DMM with the stated stiffening gives a decline of similar relative size but 18-40% higher values; the DMM's input and the interface-preparation variability, indicated by the x = 0 to 0.011 step, are not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Figs. S2-S4, pp. 9-10; C-007; C-009
- **Would settle it:** G on repeat samples at x = 0, 0.011 and 0.2, and a DMM with listed inputs run with and without stiffening.
- **Summary:** G falls and the DMM trend is similar; the mechanism is not isolated from interface variability; the abstract hedges it, the conclusion does not.

### E-03: "Acceptable quantitative agreement" of the DMM

**Check.** DMM minus data: +21%, +29%, +18%, +40% at x = 0.011, 0.035, 0.137, 0.206 (reading uncertainty ± 4 percentage points). The DMM is an upper-bound-type model and an overestimate is expected; a 20-40% overestimate may be called acceptable for a DMM, and the paper adds the Debye-only caveat. The statement is a judgement; the numbers are not given in the text.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 10
- **Would settle it:** Stating the ratios, or a model with fitted overall scaling.
- **Summary:** The DMM exceeds the data by 18-40%; "acceptable" is a judgement the text does not quantify.

### E-04: Optical modes do not change the DMM trend because their group velocities are small

**Claim (verbatim).** "Thus, even if optical phonon modes in the (AlxGa1-x)2O3 are stiffening, the small group velocities of these modes will not lead to appreciable changes in the DMM-predicted trends of conductance versus x." (p. 10)

**Internal evidence.** No calculation is shown. The paper cites [48] for optical modes contributing to the interface conductance.
**Literature.** C-009 (abstract read): theoretical approaches "often account for only the acoustic phonons as optical modes are assumed to contribute negligibly due to their low group velocities"; "the diffuse mismatch model is reformulated to account for more realistic dispersions containing optical modes ... optical phonons contribute to TBC by as much as 80%". The cited source tests and rejects the assumption the paper uses to dismiss optical modes. It concerns the magnitude of G, not the trend, so it does not show that the trend changes.
**Strongest reading.** The paper states a limitation (Debye acoustic modes only) and asserts that it does not affect the trend; neither the paper nor the cited source shows that.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-009
- **Would settle it:** A DMM with realistic dispersions (including optical branches) for x = 0 and 0.2.
- **Summary:** The group-velocity argument is the assumption ref [48] tests and finds to fail for magnitudes; trend unchecked.

### E-05: Conclusion that G falls "due to a mismatch in acoustic phonon density of states"

**Claim (verbatim).** "We further examined the thermal boundary conductance across Al/(AlxGa1-x)2O3 interface which was found to reduce with increase in x due to a mismatch in acoustic phonon density of states that changes with x." (Conclusion, p. 10)

**Internal evidence.** The abstract says "we posit"; the discussion says "Our results suggest"; the conclusion says "found ... due to". The evidence is the same as E-02: a DMM trend with an unchecked stiffening input, 18-40% above the data, and an interface-preparation sensitivity of G that no repeat sample tests (E-02 (i)). The conclusion states as a finding what the paper elsewhere calls a hypothesis.
**Strongest reading.** G falls with x, consistently with a DMM that assumes transverse-mode stiffening. That narrower statement stands, so the verdict is Partially Supported; "due to" as a finding is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 9-10, Fig. 5; C-007; C-009
- **Would settle it:** As E-02.
- **Summary:** The conclusion states the DMM mechanism as a finding; it is a hypothesis in the abstract and the text.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
