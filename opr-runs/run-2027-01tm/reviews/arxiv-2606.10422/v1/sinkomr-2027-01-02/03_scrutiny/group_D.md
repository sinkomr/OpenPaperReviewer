# Group D: The ν = −1 and ν = −2 states

### D-01: Insulator robust against field

**Claim (verbatim).** "we observe a ferromagnetic insulating state that is robust against magnetic field" (Abstract, p.1; p.6)

**Internal evidence.** Fig. 3b and 3d show Rxx rising with field; Fig. 4a shows the ν = −1 maximum up to 18 T. The finite-D state under the same protocol collapses (Fig. 3e), which is a useful internal contrast.

**Alternatives.** Orbital or Zeeman stabilization of a non-magnetic gap would also survive; the claim as worded does not depend on the origin.

**Standard practice.** P-11: Rxx maps and T sweeps agree.

**Strongest reading.** The ν = −1, D = 0 resistive state persists in field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,d; Fig. 4a
- **Summary:** The resistance maximum persists and grows to 18 T.

### D-02: Gap rises 1 to 4 meV

**Claim (verbatim).** "with the activation gap increasing from ~1 meV at B = 0 T to ~4 meV at 6 T" (p.5)

**Internal evidence.** ED Fig. 6a: at 6 T the fit uses three points between about 17 and 24 K over Rxx ≈ 24–40 kΩ (a factor 1.7), with kBT ≈ 1.5–2 meV against a gap of 4 meV. At 0 T the window is about 4–11 K over a factor 2.6. Below each window the data bend strongly away. The inset is non-monotonic (4.2 meV at 5 T, 3.8 at 6 T); no uncertainties.

**Alternatives.** Variable-range or nearest-neighbour hopping, or parallel edge or wall conduction, would give a T-dependent local slope.

**Standard practice.** P-26: under a decade in resistance.

**Strongest reading.** The activation slope increases with field; the meV values are effective slopes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 6a
- **Would settle it:** Fits with stated windows and errors, and a local d ln R / d(1/T) plot.
- **Summary:** Gap grows with field, but values come from narrow, moving windows.

### D-03: Curie temperature about 9 K

**Claim (verbatim).** "The Curie temperature, Tc ~9 K (see more discussion in Methods and Extended Data Fig. 7), marks the onset of the nonlinearity in Rxy(B) and coincides with the resistance upturn of Rxx(T) at B = 0." (p.5; p.11)

**Internal evidence.** Rxy(B) becomes visibly curved at 8–9 K and the B = 0 upturn starts near 9–10 K. The Arrott-like extrapolation from curved data gives a positive intercept of about 17 kΩ² at 7 K, implying a spontaneous ≈4 kΩ, but the 7 K loop in Fig. 3c shows no resolvable hysteresis or remanence.

**Alternatives.** Field-aligned paramagnetic or superparamagnetic domains give S-shaped curves with this kind of intercept after long linear extrapolation; multidomain averaging could also hide remanence.

**Standard practice.** P-27.

**Strongest reading.** A magnetic onset scale of order 7–9 K, with hysteresis shown only at 3 K and below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; ED Fig. 7
- **Would settle it:** Loops at 4–9 K to locate where remanence and coercivity vanish.
- **Summary:** Nonlinearity sets in near 9 K, but 7 K shows no visible remanence.

### D-04: Finite-D insulator suppressed

**Check.** Fig. 3e shows Rxx at base falling from ≈58 kΩ to ≈1–2 kΩ by 6–7 T; the gap values fall from 1.4 to 0.1 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both maps and line cuts show it.

### D-05: Observation of a supermoiré Chern mosaic

**Claim (verbatim).** "Most prominently, we observe a time-reversal-symmetry-breaking supermoiré Chern mosaic at ν = −1, where interaction-driven ferromagnetism acts on a real-space array of inequivalent Chern domains and gives rise to a non-quantized anomalous Hall response." (p.2)

**Internal evidence.** Observed: a hysteretic resistive state with Rxy ≈ 3.5 kΩ. The domains, their Chern numbers, their areas and the wall modes are not measured; Fig. 3f is a drawing. The abstract says only "consistent with"; this sentence and the title say observed.

**Literature.** Later work on helical trilayer graphene [C-013] describes earlier observations of unquantized AHE there as consistent with such a network (its own new result is a quantized field-induced state). Network transport is analysed for network models in [C-002], which finds outcomes that depend on geometry and scattering.

**Alternatives.** (i) A uniform valley-polarized state with overlapping bands (Rxy from Berry curvature, no quantization). (ii) A Chern gap of one sign with disorder or twist inhomogeneity and parallel bulk conduction. (iii) Partial valley polarization of a C = ±1 band. Nothing measured separates these from the mosaic.

**Standard practice.** P-7, P-10: no control without a mosaic, no nonlocal or geometry-dependent test, no imaging, one device.

**Strongest reading.** A ferromagnetic, non-quantized anomalous Hall state at ν = −1 that a supermoiré Chern mosaic could explain.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; p.6; C-002
- **Would settle it:** Local imaging of the Hall or magnetization texture on the 70 nm scale, or nonlocal transport plus a quantitative network model that predicts Rxy and Rxx.
- **Summary:** Ferromagnetism and non-quantized AHE are shown; the mosaic is an untested model.

### D-06: Area imbalance gives the Hall value

**Claim (verbatim).** "Because lattice relaxation substantially enlarges the αβ regions relative to the βα regions, the Hall contributions from the two types of domains do not fully cancel and produce a net anomalous Hall response of a few kW." (p.6)

**Internal evidence.** No area fraction, transport model or number is given. An area-weighted sum is not in general how Hall response combines in a two-dimensional two-phase network: for ideal chiral walls the result is set by connectivity, and with one phase percolating and no bulk dissipation a quantized value of that phase would be expected (reviewer's estimate, assuming ideal, fully equilibrated walls). Here the domains meet at αα corners, so the outcome turns on junction scattering, which is not modelled.

**Literature.** [C-002] computes mosaic networks and finds values that depend on geometry, mode equilibration and probe placement; it does not give an area-fraction rule.

**Alternatives.** Scattering at the αα junctions can give any intermediate value; that is possible but unmodelled here.

**Standard practice.** P-10.

**Strongest reading.** A net Hall signal of either sign is allowed when the two domain types are inequivalent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, Fig. 3f; C-002
- **Would settle it:** A network calculation for the relaxed geometry that yields Rxy and Rxx at the measured values.
- **Summary:** No model or calculation links area fraction to a few kΩ.

### D-07: No TRS breaking at ν = −2

**Check.** Fig. 2e shows no Hall signal at ν = −2 at 0.1 T; ED Fig. 9d has only a ≈0.1 kΩ bump. No field sweep at exactly ν = −2 is shown, so this is absence of evidence, as worded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No hysteretic Hall signal is shown there.

### D-08: Helical topological mosaic at ν = −2

**Claim (verbatim).** "The ν = −2 state therefore represents a time-reversal-preserved topological mosaic of the relaxed supermoiré landscape, analogous to the proposal in TMDC heterobilayers" (p.6–7)

**Internal evidence.** The ν = −2 resistance stripe in Fig. 2a (pink in Fig. 2b) runs over the whole D range, |D| up to about 0.45 V/nm, all within region III as drawn. ED Fig. 1d-f gives C = 0 above Δ ≈ 31 meV, but no Δ–D conversion says whether the data reach that. No nonlocal, edge or wall measurement is made. The paper hedges the edge modes ("may support", p.6; "may host", p.2).

**Alternatives.** A single-particle band filling or small gap or DOS minimum with two holes per moiré cell gives the same peak with no mosaic.

**Standard practice.** P-7: no control separates a mosaic gap from an ordinary one.

**Strongest reading.** A time-reversal-symmetric resistance peak at ν = −2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Nonlocal transport and a comparison of the peak's temperature and field dependence between D = 0 and large D.
- **Summary:** A resistance peak alone is offered; no edge-mode or wall test.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
