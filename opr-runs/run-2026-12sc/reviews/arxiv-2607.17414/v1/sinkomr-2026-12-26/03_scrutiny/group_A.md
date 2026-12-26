# Group A: Simulation method and PSF definition

### A-01: Amperian-loop reciprocity

**Check.** Representing the dipole as a small loop and using mutual-inductance reciprocity is standard. The arXiv version of [39] states exactly this and derives coupling factors from the supercurrent field [C-001]. The priority statement for [37, 38] was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Method is standard and [39] uses it.

### A-02: London matches Ginzburg-Landau

**Check.** The arXiv v1 of [39] reports that 3D-MLSI and GL coupling factors coincide for trapped-flux currents in a narrow loop, with differences up to about 30 % for wide lines when the current is induced differently [C-001]. It was not found to state a simulation-time saving; the published version was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The agreement is in [39]; the time saving was not found in its preprint.

### A-03: Sheet-number convergence

**Check.** No convergence run with varying sheet number is shown for this geometry. [39] uses 11 sheets for other loops [C-001]. The appendix uses two sheets and says this changes the signal maximum but not the width.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Flux maximum and FWHM against the number of sheets.
- **Summary:** Convergence in sheet number is asserted, not shown.

### A-04: Absolute flux per Bohr magneton

**Claim (verbatim).** "Data is normalized to the maximum magnetic flux of 17.4 nΦ0" (Fig. 2 caption)

**Internal evidence.** The same scale appears in Fig. 3 (≈ 16.8 nΦ0, h = 30 nm, α = 0) and Fig. 4. Recomputed from reciprocity, Φ = µ_B ẑ·B_J/I, with the 50 nm film lying between h and h + t above the dipole (the reading that the 5 nm tip clearance in the Fig. 2 caption requires, C-10). For an annulus a < r < R with current density ∝ 1/r, on the axis at height z:

B_J/I = µ0/(2 ln(R/a)) × [1/√(a²+z²) − 1/√(R²+z²)].

With a = 25 nm and R = 75, 100, 125 nm, the average over z = 30-80 nm is 16.7, 17.4, 17.5 nΦ0. The review's London solution of the drawn outline, averaged over the thickness in the same way, gives 17.0 nΦ0 at h = 30 nm and 34, 22.5, 10.1, 3.6 nΦ0 at h = 5, 20, 50, 100 nm, against about 36, 23, 9.5, 3.1 read from Fig. 4.

**Alternatives.** A zero-thickness sheet at distance h, or a film centred on h, gives about twice the value (31-37 nΦ0). Those readings do not match the paper's geometry.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption, Figs. 3, 4
- **Summary:** Reproduced by the review's annulus and London calculations when the film occupies h to h + t.

### A-05: PSF independent of sample distance

**Check.** For a thin superconducting film the response to a source is a linear functional of B_z in the film plane, with the circulating-current stream function as kernel [C-004]. So the kernel does not depend on the source distance. For a film of finite thickness the same holds for any source below the film, with the kernel averaged over the thickness (A-09); the average involves only the probe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from linearity and reciprocity.

### A-06: PSF integral is the effective area

**Check.** Setting B_z uniform in Eq. 2 gives Φ = B_z ∫PSF, as footnote [45] says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct by construction.

### A-07: Landweber update rule

**Claim (verbatim).** "F[PSF]j+1 = F[PSF]j − ω F[Φ]∗ F[PSF]j · F [Φ] − F[Bz ]" (Eq. 4)

**Internal evidence.** Read as F[PSF]_{j+1} = F[PSF]_j − ω F[Φ]*(F[PSF]_j F[Φ] − F[B_z]), the fixed point is F[PSF] = F[B_z]/F[Φ]. Eq. 3 requires F[PSF] = F[Φ]/F[B_z]. The text before it says the iteration approximates (F[B_z])^-1, which the printed rule does not. Φ and B_z are exchanged, in the rule and in the bound ω < 2 max(F[Φ])^-2.

**Literature.** The paper's reference [46] (arXiv:0912.3522v4), Eq. 27, gives the Landweber step x + γ Lᵀ(y − Lx) with γ < 2/‖L‖², where L is the known operator, here B_z [C-006]. The paper's rule and bound use Φ in that place.

**Alternatives.** A typographical exchange, with correct code: likely, since the figures show a localised kernel and not an inverse filter.

**Standard practice.** The iteration should be written as P ← P + ω F[B_z]*(F[Φ] − F[B_z] P), with initial value, ω and stopping index (P-10).

**Strongest reading.** The computation was probably done correctly and the equation misprinted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3 and 4
- **Would settle it:** The code or a corrected equation.
- **Summary:** Eq. 4 as printed converges to the inverse of the PSF.

### A-08: A full description of sensitivity and resolution

**Claim (verbatim).** "this work provides a mathematical description of the SOL PSF, which contains a full description of the probe’s magnetic sensitivity and spatial resolution." (abstract)

**Internal evidence.** The paper gives a numerical recipe: simulate the dipole response, then deconvolve it from the dipole field. For the measured device, the convolution of this map with the skyrmion field misses the direct simulation of the same model by 22 % in peak (Fig. 7j, D-06), which the paper attributes to low-frequency components lost in the extraction (p. 8). The maximum of the map also varies with h (0.45-0.62, Fig. 6 inset), which an exact kernel would not. No noise is modelled; the conclusion names noise models as a next step.

**Literature.** For a thin film the response kernel is set by the stream function g of the circulating current [C-004, C-005]; averaging it over the film thickness gives the kernel of Eq. 2 directly from the same simulation, with no iteration.

**Review calculation.** That kernel, for the outline of Fig. 2(a), has a maximum of 0.59, as in the paper, and FWHM 123 x 113 nm against 107 x ≈ 99 nm (outline read from a figure). For the measured device it gives 0.35 and 68 x 59 nm against 0.32 and 63 x 58 nm (Topic 1).

**Alternatives.** 'Sensitivity' may mean only flux per unit field, which the map's integral gives (d_eff check, C-07).

**Standard practice.** Validate the deconvolution against the known kernel; sensitivity in the usual sense needs a noise figure.

**Strongest reading.** The paper gives an approximate spatial response of a noise-free model probe, with peak and widths close to an independent estimate. It is not yet a full description: by the paper's own test some weight is missing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7(j), p. 8; C-004; C-005
- **Would settle it:** The thickness-averaged stream function overlaid on the deconvolved map, and convolved with B_sim.
- **Summary:** Peak and widths agree with an independent estimate; the extracted map fails the paper's convolution test and no noise is modelled.

### A-09: PSF maximum of 0.59

**Claim (verbatim).** "PSF calculated by iterative Landweber deconvolution from data depicted in (b) and (c) and normalized to its maximum value of 0.59." (Fig. 2 caption)

**Internal evidence.** Fig. 2(d); Fig. 6 inset gives 0.54-0.62 below h = 90 nm.

**Literature.** For a film of zero thickness the kernel of Eq. 2 is the normalised stream function, 1 in the hole [C-004, C-005].

**Review calculation.** Here the film is 50 nm thick and Eq. 2 takes B_z at distance h, the lower face. For sources below, B_z(k) decays as exp(−kz), so the kernel is g(k) (1 − exp(−kt))/(kt). Its integral equals that of g, so d_eff is unchanged, but its peak is lower. For the Fig. 2(a) outline (λ_L = 100 nm, current uniform over the thickness) the peak is 0.587 (0.591 with w = 50 nm).

**Alternatives.** A peak below 1 could be taken for a deconvolution error; the calculation shows it is expected.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption, Fig. 6 left inset; C-004
- **Summary:** An independent thickness-averaged London kernel also peaks at 0.59.

## Group A summary

- Verdicts: 6 Supported (A-01, A-02, A-04, A-05, A-06, A-09), 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07, A-09
- Registry changes made in this phase: none
