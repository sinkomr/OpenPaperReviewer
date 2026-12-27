# Group G: Overall decomposition, mechanism and significance

### G-01: Decomposition into electron, hole, gap and phonon contributions (headline)

**Claim (verbatim).** "enabling decomposition of excited-state dynamics into the contributions of electron, hole, band gap, and phonon dynamics occurring around Re and Se atoms" (Abstract)

**Internal evidence.** (i) SVD is applied only to the Re O2 edge; three components are used, chosen "to minimize the total number of singular values" without singular values or residuals (SI Note 3). (ii) Component 1 has a fixed spectrum, so it cannot encode the thermalization it is said to describe (C-07), and it also holds the electron-blocking dip at 47.97 eV (−2.4 × 10^-4 at 0.07 ps, Fig. S2a), so holes and electrons are not separated by component. (iii) Components 2 and 3 are shown only as a weighted average (weights not stated) at ≈5–8% of component 1 (Fig. S2b) and are said to represent electrons and band-gap renormalisation; the BGR label is unsupported (C-08), and the electron part is at the noise level (C-05). (iv) The phonon contribution is taken from a separate single-window trace (F-08). (v) At the Se edge there is no SVD, and the hole and electron traces are single-wavelength averages with conflicting hole replicas (D-01). SVD components are mathematically orthogonal, not physically unique species.

**Literature.** [39] shows an SVD/Fourier decomposition with a stated model, resolved phase and uncertainties in Te [C-002]; [34], [35] describe the physics of state filling, renormalisation and screening that overlap in one spectrum [C-003, C-004].

**Alternatives.** Contributions that are not separable by SVD (shift and amplitude of one band; screening-driven blue shift).

**Standard practice.** Justify the component count, show residuals, verify with a model (P-8, P-12, P-25).

**Strongest reading.** At the Re edge a rank-3 SVD describes the data, with a dominant hole-state-filling component and weak additional components; assignment of these to electrons, band-gap renormalisation and phonons is partly hypothetical.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5–10, SI Note 3, Fig. S2; C-002, C-003
- **Would settle it:** a kinetic model fitted globally with the components' time dependences, uncertainties and a rotation analysis.
- **Summary:** Only the hole-dominated component is solid; electron, BGR and phonon parts are not separated rigorously.

### G-02: Dominated by charge transfer between metallic sites, driving phonon coupling (headline)

**Claim (verbatim).** "The measurements highlight that the photodynamics are dominated by charge transfer between metallic sites which drives phonon coupling in the nonequilibrium state." (Abstract)

**Internal evidence.** No analysis partitions the signal among processes. The observed signal is mostly the decay of hole state filling (component 1, 11 × 10^-4 against ≈0.6–0.8 × 10^-4 for the others); that decay (τ ≈ 0.8 ps to a plateau of ≈30% of the peak in Fig. 2d) is attributed to hole thermalization, but loss of carriers by recombination is not excluded at ≈1 pair/cell. "Charge transfer between metallic sites" is not defined, the semiconductor has a gap, and a transfer between sites is not measured (E-03). The phonon amplitude is a ≈15% modulation of the step (F-08), and the driving mechanism rests on F-04 and F-05. "Dominated by" requires a quantitative comparison with competing contributions.

**Literature.** As E-03 and F-08 [C-001, C-002, C-007].

**Alternatives.** Hole cooling and recombination (state filling decay) dominating the signal; polarons.

**Standard practice.** Quantify the fraction of signal attributable to each process (P-11, P-13).

**Strongest reading.** The signal at both edges is dominated by hole state-filling dynamics on a ≈1 ps time scale, with a weak modulation on top; "charge transfer between metallic sites" as the dominant process, and its driving of phonons, are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Figs. 2d, 4; C-002, C-007
- **Would settle it:** a quantitative kinetic model that separates loss, cooling and transfer, with fluence dependence.
- **Summary:** "Dominated by charge transfer between metallic sites" has no quantitative support.

### G-03: Significance statement

**Claim (verbatim).** "This work provides insights into the optoelectronic applications of superatomic crystals for future tuning of emergent material properties." (Abstract)

**Check.** A hedged statement of significance with no testable content; the paper makes no device or tuning measurement. By the rubric it is too vague to test and is Unsupported; its severity is Minor because it does not enter any conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a specific statement of which property can be tuned by what, tested by experiment.
- **Summary:** Generic statement of impact; no testable content.

## Group G summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01
- Registry changes made in this phase: none
