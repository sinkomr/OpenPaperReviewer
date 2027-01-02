# Group E: Dynamics

### E-01: Exceptional temporal resolution

**Claim (verbatim).** "Since the Cs-TEM is exceptional in temporal resolution, we took time-dependent snapshots" (p. 12)

**Internal evidence.** Frames are 0.6 s exposures; analysed times are spaced 12 s apart. Table 1's "0.001 ~ 10 s" is not demonstrated here.

**Alternatives.** Not applicable.

**Standard practice.** Show consecutive frames.

**Strongest reading.** Single frames are shorter than the STEM frames used here (5-8 s).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 12-13, 19; Table 1
- **Would settle it:** A consecutive-frame series with stated frame rate and H detectability per frame.
- **Summary:** Sub-second exposure, shorter than the STEM frames, is shown; the dynamics are sampled every 12 s.

### E-02: Migration and rotation of hydrogen

**Claim (verbatim).** "we find a series of interesting behavior about local hydrogen migration. This includes a dimer-to-trimer transformation via adding a proton column, ... inter-site migration, rotational displacement and reorganization" (p. 13)

**Internal evidence.** Fig. 5a-c circles change between frames, with arrows linking a spot that disappears to one that appears. H atoms are indistinguishable, so identity across 12 s cannot be followed. Calculation (static-nucleus McKinley-Feshbach, formula as in [C-006]): at 300 keV the maximum transfer to H is 845 eV; for an assumed displacement threshold of 5 eV the cross-section is 45 barn, and 8.8×10^4 e Å^-2 s^-1 gives 0.48 displacements per H atom per 12 s (2.4 at 1 eV, 0.11 at 20 eV), if the beam stayed on. Beam-on time is not stated. Zero-point motion and ionization are ignored.

**Literature.** [C-006] gives the knock-on formula and notes that radiolysis also breaks bonds.

**Alternatives.** Frame-to-frame noise; beam-driven knock-on or radiolysis; H loss and supply from surfaces. None excluded.

**Standard practice.** Dose-rate dependence, and comparison of two frames under conditions with no expected change (P-3, P-10).

**Strongest reading.** The pattern of weak maxima differs between frames.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06, D-07
- **Basis:** paper: Fig. 5a-c; C-006
- **Would settle it:** A dose-rate series with consecutive frames and a measured frame-to-frame false-change rate.
- **Summary:** Changes between noisy frames 12 s apart are read as trajectories without a noise or damage control.

### E-03: Tunneling over four unit cells

**Claim (verbatim).** "hydrogen tunneling by up to ~1.54 nm of 4 unit cells (36 → 48 s)" (p. 13)

**Internal evidence.** An arrow joins positions in two frames 12 s apart. Nothing identifies the atom, the path or the mechanism: no temperature or isotope dependence and no rate calculation. Tunneling is exponentially suppressed with distance and mass; a single coherent 1.54 nm proton tunneling event in an oxide would need strong evidence.

**Alternatives.** Loss at one site and gain at another; knock-on (maximum recoil 845 eV, see E-02); sequential hops; noise.

**Standard practice.** P-5, P-10.

**Strongest reading.** A spot is absent at one place and present at another in a later frame.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 5b,c
- **Would settle it:** H/D isotope and temperature dependence of a measured jump rate, extrapolated to zero dose.
- **Summary:** No observation distinguishes tunneling from beam-driven or thermal motion or from noise.

### E-04: Charge states H-, H+, H0

**Claim (verbatim).** "the hydrogen atoms closely adjacent to La3+ and O2- ions can be roughly assigned as H- (green) and H+ (pink), while the H0 (white) species can act as charge-transfer intermediates" (p. 13)

**Internal evidence.** Assigned from projected position alone. No spectroscopy. Projected neighbours may be at different depths.

**Alternatives.** All protonic.

**Standard practice.** P-5.

**Strongest reading.** A labelling convention.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: p. 13
- **Would settle it:** A charge-sensitive measurement.
- **Summary:** Charge states are assigned from position without any charge-sensitive data.

### E-05: Abrupt shift of H occupancy at 24 s

**Claim (verbatim).** "At t0 = 24 s, the H occupancy shifts abruptly from between the lower-side La-Oe bonds to the upper-side La-Oe bonds and between the La-Al/O bonds in Q3" (p. 13)

**Internal evidence.** Fig. 5d-f show scatter plots; the 24 s distribution differs from 0 s and partly returns by 60 s. No counts per sector or test.

**Alternatives.** A change of focus, tilt or drift at that frame changes where faint maxima appear around La; La itself shifts then (S12b).

**Standard practice.** P-3, P-7.

**Strongest reading.** The distribution of picked maxima around La differs in that frame.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Figs. 5d-f, S12
- **Would settle it:** Repetition in further series and a check against imaging-condition changes.
- **Summary:** The distributions differ, but the maxima are not shown to be hydrogen and imaging changes are not excluded.

### E-06: Polarization roughly doubles

**Claim (verbatim).** "This surges the unit-cell polarization to Px ≈ 64.3 and Py ≈ 26.5 μC cm-2, about twice of its initial state" (p. 13)

**Internal evidence.** Recomputed from S12 means with the paper's charges (cell 3.85 × 3.89 × 3.85 Å): at 24 s Px = 64, |Py| = 27 µC cm^-2; at 0 s Px = 36, |Py| = 9. So the numbers follow from the fitted positions. Error bars on La and Oa x-offsets are about 5-8 pm; whether they are cell-to-cell spread or standard errors is not said. Born charges are sourced to ref. 43, a VASP paper. H is omitted. Fig. 5g labels the 17.2 pm shift as Oe, while the text and S12 give Oa.

**Alternatives.** A small beam-induced tilt or aberration change shifts O and La apparent positions.

A reply from S12d: the Oe x-offset stays near -15 pm while Oa moves by about 12 pm, which a uniform O shift from tilt would not give; this weakens, but does not remove, that alternative.

**Standard practice.** Tilt monitoring and repeat series (P-2, P-3).

**Strongest reading.** Apparent La and apical-O offsets change at 24 s and relax; a point-charge estimate from them about doubles.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5g, S12
- **Would settle it:** Diffractograms showing unchanged tilt and focus across the series, and repetition.
- **Summary:** The estimate follows from the fitted positions, but it is apparent, partial and not protected against imaging artefacts.

### E-07: Tunneling-induced polarization surge

**Claim (verbatim).** "collective hydrogen tunneling-induced large heavy-atom displacements and polarization surge" (p. 16)

**Internal evidence.** Coincidence in one series of an offset change and a change in picked maxima; tunneling itself is not shown.

**Alternatives.** As E-03 and E-06.

**Standard practice.** P-5.

**Strongest reading.** Apparent heavy-atom offsets changed once during irradiation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Figs. 5, S12
- **Would settle it:** As E-03, with repeated events.
- **Summary:** Neither the tunneling nor its causal link to the offsets is shown.

### E-08: La-H and O-H bond lengths change

**Claim (verbatim).** "the La-H and O-H bonds jointly increase from ~76 pm at t0 = 0 s to ~ 95 pm at t0 = 24 s" (p. 13)

**Internal evidence.** These are distances in projection. An La-H bond of 76 pm would be far shorter than the La-O distance of this lattice (about 270 pm from a = 385 pm), so it cannot be a bond length. Error bars (±10-15 pm) nearly cover the change.

**Alternatives.** Depth separation; different maxima picked.

**Standard practice.** P-2.

**Strongest reading.** The mean projected distance from picked maxima to columns grew.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5h,i, S12a
- **Would settle it:** Three-dimensional positions.
- **Summary:** Projected separations are presented as bond lengths.

### E-09: La contrast change from LaHx stripping

**Claim (verbatim).** "Our image simulations indicate that such a change can be attributed to stripping of LaHx species from the specimen" (p. 13)

**Internal evidence.** S13f: removing La atoms raises the simulated column peak. The experimental rise is modest and no H or LaHx loss is measured.

**Alternatives.** Focus, tilt or thickness change; noise.

**Standard practice.** P-3.

**Strongest reading.** La loss is one change that would brighten the column in simulation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S13
- **Would settle it:** Thickness mapping before and after, with focus control.
- **Summary:** One compatible simulation does not identify LaHx removal.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-06
- Registry changes made in this phase: none
