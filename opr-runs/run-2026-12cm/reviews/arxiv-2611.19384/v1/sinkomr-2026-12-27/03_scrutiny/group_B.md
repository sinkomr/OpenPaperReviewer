# Group B: Capacitance window and mechanism

### B-01: Nonlinear capacitance window

**Claim (verbatim).** "We identify a nonlinear capacitance-dependent emission window that provides a basis for tunable pressure-to-light conversion." (Abstract)

**Internal evidence.** Fig. 1E, F show sigmoidal intensity against series capacitance at five drive conditions, with images in Fig. 1D. Eqs. 1–3 give the divider.

**Literature.** This is series voltage division combined with a thresholded EL response; no outside source is needed.

**Alternatives.** None that matters: an external capacitor changes only the voltage division.

**Standard practice.** One device and one sweep per condition, no uncertainties (P-2, P-11): optional for a qualitative window.

**Strongest reading.** For the tested device, emission rises nonlinearly with series capacitance and the onset moves with voltage and frequency.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1D–F
- **Summary:** Directly measured with a variable capacitor at five drive conditions.

### B-02: Window limits 60 pF to 100 nF

**Claim (verbatim).** "…the window extends approximately from 60 pF to 100 nF…" (§2.1)

**Internal evidence.** Fig. 1E supports these numbers for this device at 300 V, 400 Hz. No threshold criterion for "appreciable change" is given; the shading of the identical 300 V, 400 Hz curve ends near 90 nF in Fig. 1E and near 180 nF in Fig. 1F. The limits scale with C_EL, hence with emitter area and thickness, which are not stated for this experiment. The porous layers span only 11–235 pF (Fig. 2B), where Fig. 1E gives roughly a tenth or less of the plateau intensity.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-2, P-9.

**Strongest reading.** For one unstated-area device the onset is of order 100 pF and saturation of order 100 nF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1E, F; Fig. 2B
- **Would settle it:** State the emitter area and C_EL and define the window by a fraction of the plateau.
- **Summary:** Holds as an order of magnitude for one device; area, criterion and consistent shading are missing.

### B-03: Capacitance values with and without BaTiO3

**Check.** Read from Fig. 2B: 2:1:3 about 20→235 pF, PDMS/CA about 11→56 pF; 215/45 = 4.8. Electrode area and measurement frequency are not stated, so only ratios transfer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 2B; absolute values are area-specific.

### B-04: Simulation supports impedance modulation as dominant

**Claim (verbatim).** "The simulated electric-field enhancement followed the experimentally observed increase in emission intensity (Fig. 2H), supporting dielectric impedance modulation as the dominant mechanism…" (§2.3)

**Internal evidence.** Fig. 2H overlays field (V/m) and EL intensity (a.u.) on two independently scaled linear axes; zero EL sits near 2×10⁵ V/m. The simulation takes its effective permittivity from the measured capacitance and thickness (§4), so it is not independent of the experiment. A linear overlay implies EL ∝ (E − E0), which is not the law I ∝ exp(−b/√E) the paper itself draws (Figs. 1J, 4C).

**Literature.** No source is cited.

**Alternatives.** Compression also thins or densifies the emissive layer, closes interfacial air gaps and changes optical extraction. None is measured or excluded.

**Standard practice.** P-14: validation should predict EL from the field through a measured EL-voltage law with no free axis scaling.

**Strongest reading.** Capacitance rises with pressure and, through Fig. 1, that is a plausible main cause of brighter emission.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2H, Fig. 1J, §4
- **Would settle it:** Put the measured capacitance–pressure curve into the measured intensity–series-capacitance curve of the same device and compare with measured intensity–pressure, with no free scale.
- **Summary:** Two free axes and inputs taken from the experiment make the overlay a weak test of mechanism.

### B-05: Spectrum against strain

**Check.** Fig. 2E shows the peak near 500 nm with height increasing across the labelled curves. The strain labels themselves (up to 95 %) are implausible for this material (see D-01), so the trend with loading is supported but the strain scale is not. The rise with load is also seen against pressure in Fig. 2D, F, so no conclusion depends on the strain values printed here; their effect on the simulation is judged under B-04 and D-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, E, H; §4 recipe
- **Would settle it:** Report displacement and thickness measurements that define strain.
- **Summary:** Peak position and rise with load shown; the 95 % strain axis conflicts with the recipe and capacitance ratio.

### B-06: Field simulation set-up

**Check.** §4 names the software and boundary conditions but gives no potential, frequency, material constants or mesh. The computation as described cannot be repeated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4
- **Would settle it:** Publish the model file.
- **Summary:** Set-up outlined; applied potential and material constants are not given.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05
- Registry changes made in this phase: none
