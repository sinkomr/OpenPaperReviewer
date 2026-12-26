# Group D: Field inhomogeneity

### D-01: Δ0 = 0.15 from a phase fit

**Claim (verbatim).** "A corresponding theory fit of the experimental data provides us with the inhomogeneity parameter ∆0 = 0.15" (Sect. IV)

**Internal evidence.** Fig. 3c: the decay of the phase oscillations with flux is direct evidence that different SNAILs see different fluxes. The fit follows the data to about 4.5 Φ0; above that it differs by up to about 5 rad and shows structure the data do not, which includes the fluxes where the 12 GHz onset and the 3WM working point lie. No uncertainty, goodness of fit, fit parameters (Ic, Cg, CJ, θ0, flux calibration) or alternative profiles are given. The profile shape is assumed, and (x0, y0) = (0, 3) mm is fixed by choice. Whether Φ on the axes is the peak flux Φmax or a mean is not stated. Eq. 4 sums i = 0 to Ncells (913 terms) for 912 cells, a labelling slip.

**Literature.** The dispersion relation is that of the cited SNAIL line [C-002].

**Alternatives.** Other spatial distributions with a similar spread of local flux would give a similar decay envelope; a single-frequency phase trace constrains mainly the spread. Disorder in SNAIL areas would also damp the oscillations; its expected size is not discussed.

**Standard practice.** Fit at several frequencies, report uncertainty and correlations, test another profile (P-2, P-16).

**Strongest reading.** There is a spread of local flux of order 20 % along the chain; the Gaussian with Δ0 = 0.15 is one description that fits below about 4.5 Φ0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Sect. IV
- **Would settle it:** joint fits of phase against flux at several frequencies with uncertainties and at least one other profile shape.
- **Summary:** A spread of flux is shown; the specific profile is not tested and the fit departs above 4.5 Φ0.

### D-02: Flux focusing in the film is the dominant source

**Claim (verbatim).** "which is substantially larger than the inhomogeneity value of around 0.001 expected purely from the magnetic coil geometry, thus, confirming flux focusing in the superconducting film as the dominant contribution." (Sect. IV)

**Internal evidence.** The coil estimate is not shown. The same section lists finite winding layers and coil mounting angle as further contributions, and Sect. VI says the inhomogeneity "arises from the finite size of the superconducting coil … as well as from flux-focusing", which does not match a 0.001 coil share. No film simulation is made (the text calls it challenging).

**Literature.** [38] images vortex trapping and expulsion in Nb films and does not address field enhancement across a CPW chip [C-003]. [39] shows a strongly non-uniform field inside an etched window near a resonator neck, and that the window average there is suppressed [C-004]. Neither gives a centre-peaked profile across a chip.

**Alternatives.** Coil placement or tilt at millimetre stand-off; holder or shield geometry; a film effect. Speculation by this review: screening currents in a film in a perpendicular field are usually largest toward its edges, so focusing into gaps would not obviously produce a profile that peaks at the chip centre; this depends on the layout and the reviewer has not simulated it.

**Standard practice.** Elimination needs every other source quantified (P-5, P-16).

**Effect on conclusions.** Sect. VI p.8 names both the coil and flux focusing without ranking them, and the profile used by the models is probed in situ (Sect. IV p.4), so dropping "dominant" leaves the mechanism argument where it was.

**Strongest reading.** If the coil estimate is right, something besides an ideal coil contributes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. IV p.5, Sect. VI p.8; C-003; C-004
- **Would settle it:** a measurement with the same coil and a second chip layout, or field simulation of coil plus film.
- **Summary:** The film origin is inferred by elimination against an estimate that is not shown.

### D-03: Film-determined inhomogeneity of tens of percent, reproducible

**Check.** Neither cited source reports a "few tens of percent" across a chip or reproducibility between devices of one design [C-003], [C-004]; [39] does support that a Nb layout shapes the local field strongly. One device is studied here (P-12).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** Δ0 from several chips and cool-downs of the same layout.
- **Summary:** Layout dependence is supported; magnitude and reproducibility are not.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
