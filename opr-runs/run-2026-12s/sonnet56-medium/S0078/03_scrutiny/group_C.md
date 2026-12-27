# Group C: reconstructed defect states

### C-01: Cu and vacancy densities correlate

**Claim (verbatim).** "Figure 6 a) reveals a correlation between Cu density nCu and oxygen vacancy density nVO across the seven regimes, indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory." (II B, p. 9)

**Internal evidence.** Fig. 6a plots seven round-number pairs; four have n_Cu exactly 0.50 nm^-3.

**Literature.** [C-001] lists them as parameter sets (Table 2) and states that n_Cu rises to 5×10^26 m^-3 at gradual switching "and is then kept constant", as an assumption about Cu particle formation.

**Alternatives.** The relation is the authors' parameter choice, not an outcome of data. The paper calls the densities those "required by" the simulations (Fig. 6a caption) and effective latent descriptors (V B). Nothing shows the two are in fact independent, so the claim is not established rather than contradicted.

**Standard practice.** Identifiability and independence of inferred parameters (P-16, P-17).

**Strongest reading.** The chosen parameter sets have Cu and vacancy densities that rise together and then Cu is held fixed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-001
- **Would settle it:** An inversion in which n_Cu and n_VO are fitted independently with uncertainties, or a Cu measurement.
- **Summary:** The values are chosen model inputs, with Cu set equal for four classes by assumption, so their correlation is no evidence of a shared trajectory.

### C-02: exponential fit coefficients

**Claim (verbatim).** "With a relative error of 2.53 %, the coefficients were determined to equal nmax Cu = 0.50 nm−3 , k = 32.7 nm3 and nmin VO = 0.02 nm−3 ." (II B, p. 9, Eq. (1))

**Internal evidence.** With the printed values, Eq. (1) gives 0.14 nm^-3 at n_VO=0.03 against 0.08 plotted, and a mean relative error over the seven points of about 12 %. With n_min=0.025 it gives 0.075 and 2.4 %, matching the quoted 2.53 %. The plotted line also reaches zero near 0.025.

**Literature.** Not needed.

**Alternatives.** A rounding of n_min.

**Standard practice.** Coefficients quoted to enough digits.

**Strongest reading.** The fit holds with n_min about 0.025 nm^-3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. 6a
- **Would settle it:** Print n_min with a third digit (about 0.025 nm^-3).
- **Summary:** Printed n_min does not reproduce the points or the quoted error.

### C-03: self-limiting redistribution

**Claim (verbatim).** "The observed saturated exponential coupling between this effective defect state and copper density suggests a defect-enabled but self-limiting redistribution process" (III, p. 17)

**Internal evidence.** No Cu measurement or transport simulation is presented.

**Literature.** [C-006] supports a dependence of Cu energetics on local silica structure in general, not saturation; [C-001] shows the plateau was set.

**Alternatives.** The saturation is entirely explained by holding n_Cu constant.

**Standard practice.** An independent observable.

**Strongest reading.** Cu behavior in these devices plausibly depends on local structure; saturation is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 6a; C-001
- **Would settle it:** Measure dissolved Cu against defect density (for example depth profiling on devices from different radii).
- **Summary:** The plateau is the fixed-Cu assumption of the model inputs.

### C-04: vacancy density as latent descriptor

**Claim (verbatim).** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology." (Abstract; III)

**Internal evidence.** Section V B says the model works "without explicitly incorporating detailed chemical composition, atomistic network topology, or mechanical and structural descriptors". No inversion procedure, uniqueness test or sensitivity is given; permittivity, conductivity, barriers and prefactor also change between classes.

**Literature.** [C-001] gives the parameter table with several quantities varied together; it does not test which one carries the class change. [C-009] cautions on the meaning of vacancy models in amorphous oxides.

**Alternatives.** Barrier height or PF prefactor, which also vary monotonically across classes, could serve equally as the "descriptor".

**Standard practice.** Identifiability analysis (P-16).

**Strongest reading.** Vacancy density is one of several tuned inputs that rise monotonically across the seven classes.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. V B device-level simulations; C-001
- **Would settle it:** Show that vacancy density from an identifiable inversion tracks an independent measure of disorder or topology.
- **Summary:** Nothing relates the chosen parameter to disorder or topology, which the model leaves out.

### C-05: coupling to Cu and electrical response

**Claim (verbatim).** "This latent descriptor is strongly coupled to both Cu redistribution and electrical response, linking otherwise hidden material properties to observable device characteristics." (Abstract)

**Internal evidence.** No Cu redistribution is simulated (Cu particles are immobile in [C-001]) or measured here. The electrical link is the parameter choice that reproduces each class.

**Literature.** [C-001] states Cu values are assumed; [C-007] reports Cu pancake particles but not this coupling.

**Alternatives.** Circular construction.

**Standard practice.** Independent data for each side of a claimed coupling (P-17).

**Strongest reading.** Within the chosen simulation inputs the densities and classes are ordered together; that states the inputs, not a physical link.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 6a; Sec. V B; C-001
- **Would settle it:** A measurement of Cu distribution and a defect proxy on devices of known class.
- **Summary:** Both couplings are built into the parameter sets; Cu redistribution is neither measured nor simulated.

### C-06: expectation value landscape

**Claim (verbatim).** "an ensemble averaged defect state expectation value is obtained for each process condition. The resulting defect state landscapes, shown in Figure 6 b)" (II B, p. 10; Fig. 6 caption)

**Internal evidence.** Weighting the Fig. 6a densities by yields read from Fig. 5: at 125 W, 50 s the arithmetic mean is about 0.8 (center) and 2.6 nm^-3 (r=50), the geometric mean 0.12 and 1.1; Fig. 6b reads 0.13 and 1.0. At 200 W, 50 s: arithmetic 0.9 and 1.8, geometric 0.11 and 0.57, plotted 0.11 and 0.55. All six panels conditions agree with the geometric mean, within color-bin width.

**Literature.** Not needed.

**Alternatives.** An average of log10 n_VO is a legitimate summary and may be what was done, but the text says the densities are weighted by the yields (II B), and a log average is not stated. With the arithmetic mean the 50 s center-to-edge rise is about 3.2 times (125 W) and 2.0 times (200 W), not about 8 and 5, so the direction and power ordering survive. It changes the radial contrast and the comparison with MD.

**Standard practice.** Define the estimator (P-12).

**Strongest reading.** Fig. 6b maps the geometric-mean vacancy density implied by the class yields.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6a, 6b
- **Would settle it:** State the averaging formula; replot the arithmetic mean if that is what is meant.
- **Summary:** Fig. 6b reproduces a log-space (geometric) mean, up to about eight times below the arithmetic expectation.

### C-07: radial increase, stronger at 125 W

**Check.** Fig. 6b reads about 1.0 against 0.55 nm^-3 at r=50 mm (50 s), with the rise starting closer to the center at 125 W. This describes the constructed quantity; no uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 6b as a property of the constructed map.

### C-08: intermediate density window

**Claim (verbatim).** "The predominance of memristive-family curves near the 200 W wafer edge therefore suggests an intermediate defect-density window that is favorable for memristive switching." (II B, p. 11)

**Internal evidence.** <n_VO> is a weighted sum of the class yields with densities assigned per class, so low density goes with capacitive yield and intermediate density with switching classes by construction.

**Literature.** The window is the ordering of the assigned values in [C-001].

**Alternatives.** Definition alone produces the correlation.

**Standard practice.** Independent variables (P-17).

**Strongest reading.** The assigned densities for the switching classes are intermediate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6a, 6b; C-001
- **Would settle it:** A defect measurement independent of the class yields, compared with yields.
- **Summary:** Circular: the density map is computed from the yields it is then said to explain.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-06
- Registry changes made in this phase: none
