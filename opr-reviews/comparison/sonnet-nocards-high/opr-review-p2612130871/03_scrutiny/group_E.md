# Group E: Azimuthal dependence

### E-01: Sinusoidal 360-degree variation in both channels at 0 T (observation)

**Check.** Fig. 3a: Ex and Ey follow sinusoids with period 360 degrees and are phase shifted. Read from the figure: Ex peaks at about 115 degrees and Ey at about 215 degrees (about 100 degrees apart); extrema about 30 degrees away from the 0, 90, 180 and 270 degree positions that the 7 T data in Fig. 3b mark (V-minima at about 93 and 270 degrees). The amplitudes differ (Ex 1.1 and -1.5, Ey 1.6 and -1.7). No fit parameters or uncertainties are given. The observation, with "about 90 degrees" read loosely, stands; the 30 degree offset of the 0 T extrema relative to the 7 T axis positions is not discussed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: 180-degree periodicity at 7 T

**Check.** Fig. 3b: Ey follows |cos phi| with V-shaped minima near 90 and 270 degrees; Ex is 180 degree periodic. The two minima of Ey are both near -1 in the plotted data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: The octupole flips by 180 degrees across the hard axis

**Claim (verbatim).** "once the kagome plane passes φ = 90° and 270°, perpendicular to the x-axis magnetic field, the field projection onto the easy plane points opposite to the octupole and forces it to flip by 180°, keeping its x component positive" (p.3)

**Internal evidence.** Fig. 3b: Ey follows |cos phi| (consistent with keeping a positive x component). No quantitative model of both channels is fitted.

**Literature.** C-019 (abstract): the in-plane order parameter has Z6 anisotropy (six easy directions). Ref. [9] (C-025) not opened.

**Alternatives.** The kagome plane contains the film normal, so only the in-plane trace direction carries a radiating component. A constant-magnitude 180 degree flip would keep the total in-plane field magnitude (Ex squared plus Ey squared) constant and make |Ex| largest at 90 degrees. In Fig. 3b, both channels fall close to zero near 90 and 270 degrees (Ey about -1, Ex about 0, against about 5 and 4 at maximum), and |Ex| peaks near 45 and 135 degrees. That is consistent with the order parameter rotating through a state with no in-plane component (for example along the film normal), or with domain averaging, as well as with a clean flip.

**Standard practice.** A quantitative fit with the allowed easy axes and their projections (P-30).

**Strongest reading.** The emitting in-plane projection keeps a positive x component and follows the field projection onto the kagome plane; a clean 180 degree flip is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-019
- **Would settle it:** a joint fit of Ex and Ey at 7 T with the six-fold easy-axis model, and the sum of squares of the two channels.

### E-04: Skewed Ex variation from flips near maximum magnitude

**Check.** Fig. 3b: Ex crosses zero steeply near 90 and 270 degrees, steeper than the plotted cos 2phi reference (which is not a fit). That observation is visible. The explanation "reverses the y component near its maximum magnitude" predicts large |Ex| of opposite sign on the two sides of 90 degrees, whereas the data go to about zero there (see E-03).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** the same joint model fit as E-03.

### E-05: Controlled by the octupole rather than net magnetization (headline)

**Claim (verbatim).** "confirming that the radiation is controlled by the easy-plane magnetic octupole rather than net magnetization" (Abstract; pp.3-4)

**Internal evidence.** Fig. 3a, 3b show angular patterns that follow the crystal at 0 T and the field projection at 7 T, and Ex has a large component parallel to B at 7 T.

**Literature.** C-001 and C-015 (and E-06): ferromagnetic emitters radiate perpendicular to M; with M aligned with B the sample angle makes no difference. C-006 (full text): in Mn2.4Ga the weak in-plane moment (0.002 to 0.05 muB per formula unit) is part of the same coplanar triangular structure, "weak in-plane ferromagnetism occurs due to the geometrical frustration" of the noncollinear arrangement, so it moves with the order parameter and is not an independent magnetization; its coercive field is below 0.05 T. Ref. [9] (C-025) is cited for this point in dc transport and was not opened.

**Alternatives.** The weak moment is locked to the octupole in the crystal, so any emission proportional to it (dipole radiation, conventional ANE) shows the same crystal-locked angular dependence and the same hysteresis, and its direction need not follow B. The comparison with a ferromagnet (M parallel to B) therefore excludes only a free, field-aligned magnetization. In addition, at 0 T the signal includes the crystal-locked field-even emission (E-08). No quantitative comparison of the amplitude with what the moment alone or the octupole would give is made.

**Standard practice.** A tier-3 conclusion needs evidence that excludes the ordinary alternatives (P-11, P-26): a magnitude comparison with the dc anomalous Nernst response of the film and a separation of M and K.

**Strongest reading.** The emission does not behave like that of a ferromagnet with magnetization parallel to the applied field; it follows the crystal-locked in-plane order. That the carrier of the emission is the octupole and not the weak moment locked to it is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3, no magnitude comparison; C-006
- **Would settle it:** the dc anomalous Nernst and Hall coefficients and magnetization of this film compared with the THz amplitude per unit of net moment.

### E-06: Ferromagnetic emitters radiate perpendicular to M and show no angular dependence

**Check.** C-001 (full text) shows ANE, ISHE and demagnetization emission from ferromagnetic films polarized perpendicular to M; C-015 (abstract) gives the dipole picture (E proportional to d2M/dt2, so perpendicular to M for a transverse far field); C-021 (abstract of [44]) concerns demagnetization and spin transport. For a saturated, in-plane-isotropic film, rotating the sample with M along B leaves the output unchanged. Standard symmetry.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: Zero-field contact-free readout of the octupole orientation (headline)

**Claim (verbatim).** "The THz electric-field vector thus tracks the in-plane octupole orientation, providing contact-free readout even at zero field." (p.4)

**Internal evidence.** Fig. 3a at 0 T, 10 K, one film; Fig. 2c shows the remanent sign follows the last saturating field at one orientation.

**Literature.** None specific.

**Alternatives.** (1) Crystal-locked field-even emission rotating with the film (E-08, D-10); (2) the weak moment locked to the octupole (E-05). A readout needs the signal to be a calibrated function of the octupole direction independent of other sources, which is not shown. Temperature: zero-field emission is shown only at 10 K (Fig. 4 is at 7 T).

**Standard practice.** Prepare remanent states of opposite sign at each angle and use the half-difference (which removes field-even emission), and show it at a practical temperature (P-12, P-19).

**Strongest reading.** At 10 K in one film, the zero-field emission rotates with the crystal and, at one orientation, its sign follows the last saturating field. Readout of the octupole orientation is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: Fig. 3a, Fig. 2c, Fig. 4 (7 T only)
- **Would settle it:** the half-difference of the angular scans after +B and -B preparation, at 10 K and at higher temperature.

### E-08: The remanent octupole rotates with the crystal and produces the 0 T pattern

**Claim (verbatim).** "At 0 T, the octupole in the remanent state rotates with the crystal" (p.3)

**Internal evidence.** At 0 T the field-odd and field-even parts cannot be separated by the paper's own decomposition (it needs two field signs). Fig. 2d gives a field-even emission of about 1.8 (arbitrary units) when the kagome plane lies along y, against 0 T angular amplitudes of about 1.1 to 1.7 in Fig. 3a; field-even emission is stated to be fixed to the crystal and to change sign under a 180 degree rotation, so it would add a crystal-locked 360 degree component of similar size. The 30 degree offset of the 0 T extrema from the 7 T axis positions (E-01) is what such an addition would produce. How the remanent state was prepared at each angle is not stated (Q-8). At 0 degrees (easy-plane configuration, Eeven about 0.3) the remanent field-odd part dominates (about 1.5).

**Strongest reading.** The 0 T emission rotates with the crystal; at the orientation of Fig. 2c it is dominated by the remanent field-odd part; at other angles a crystal-locked field-even part of comparable size is likely present and is not separated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d, 3a
- **Would settle it:** angular scans after opposite remanent preparations, half-differenced.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-08
- Registry changes made in this phase: E-08 added by splitting E-01 (the registry was updated)
