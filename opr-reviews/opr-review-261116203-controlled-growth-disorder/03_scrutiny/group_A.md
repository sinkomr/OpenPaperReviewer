# Group A: Samples, growth and structural characterisation

Re-read before this group: pp. 4–11, Figs. 1–3, SI pp. 2–11 (Figs. S1–S8), rendered at 100 dpi (Fig. 3 also at 250 dpi).

### A-01: Sb contents by EDS

**Claim (verbatim).** "Subsequent EDS measurements determined the Sb contents x of the three samples to be 0.15, 0.30, and 0.35, respectively." (p. 7)

**Internal evidence.** No EDS spectrum, Sb map, quantification method (k-factors, standards) or uncertainty is shown; Fig. 3 shows only Ga and In maps. The order of the three values follows the order of Sb BEP (4.0, 8.0, 11×10⁻⁷ mbar, p. 5), and the FFT spot splitting shrinks from Fig. 2e (x = 0.15) to Fig. 2m (x = 0.35), so the ranking is supported. The step from x = 0.30 to 0.35 for a 38% higher Sb flux is small and has no uncertainty attached.

**Literature.** Ref. 23 [C-002] shows that x can be tuned by flux in this growth system; it does not calibrate these samples.

**Alternatives.** Standardless EDS of III-V alloys often has errors of several at.%; an error of ±0.03–0.05 in x would blur the distinction between 0.30 and 0.35.

**Standard practice.** Composition quoted with a method and uncertainty, ideally cross-checked by lattice spacing (P-5, P-26). Not done.

**Strongest reading.** Three cores with increasing Sb content in the order stated, with nominal x of about 0.15, 0.30 and 0.35.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5 (BEPs), p. 7, Fig. 2e, 2m, Fig. 3e–g
- **Would settle it:** EDS spectra with the quantification method and an uncertainty in x, or lattice parameters of the cores from diffraction.

### A-02: SEM morphology

**Check.** Fig. 1b–g show vertically aligned wires with smooth sidewalls and slight tapering at the tips, as described. SEM conditions (10 kV) are given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Continuous shells

**Claim (verbatim).** "The SEM observations therefore show that continuous InAs shells were epitaxially grown … Across the Sb-content range x = 0.15-0.35, the InAs shells remained continuous and smooth." (p. 8)

**Internal evidence.** SEM alone shows smooth surfaces, not a shell, but cross-sectional TEM shows a continuous shell around the core for x = 0.35 (Fig. 3a, 3f), x = 0.15 (Fig. S7b) and x = 0.30 (Fig. S8b), and low-magnification TEM shows uniform encapsulation (Fig. 2a, 2b).

**Literature.** Ref. 24 [C-003] reached only as a record; the verdict does not rest on it.

**Alternatives.** Island growth would appear as roughness in SEM and gaps in the In map; neither is seen.

**Standard practice.** Cross-sections at each composition, provided (P-24).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1, Fig. 3a, 3f, Figs. S7b, S8b

### A-04: Core quality precludes core-derived shell defects

**Claim (verbatim).** "It is well established that the quality of ternary GaAs1-xSbx nanowires directly dictates the crystalline quality of the subsequently grown InAs shell. Consequently … high-quality GaAs1-xSbx nanowires were employed as core templates for InAs shell growth23, thereby effectively precluding any degradation of the shell quality that could otherwise originate from defects in the core." (p. 7)

**Internal evidence.** No core defect density is reported for any composition, and no core-only wires were examined. The first sentence states that core quality sets shell quality; this means that any composition dependence of core defects would be transferred to the shell, which is the opposite of "precluding" it. In side-view HRTEM a {111} stacking fault normal to the ⟨111⟩ axis crosses the whole wire (core and shell), so the counts in Figs. 2, S5 and S6 do not separate shell-nucleated from core-inherited faults.

**Literature.** Ref. 23 [C-002] (abstract) reports zinc-blende GaAs1-xSbx wires; zinc blende does not exclude twins and stacking faults, and the cited work concerns other growth runs.

**Alternatives.** If Sb content itself changes the twin and stacking-fault density of the cores (a possibility often discussed for antimonide nanowires; not verified from a source in this run), the shell trend would follow from the core independently of mismatch. Nothing in the paper rules this out.

**Standard practice.** Defect counts on bare cores grown under the same conditions, or plan-view analysis separating core and shell (P-8, P-28).

**Strongest reading.** High-quality, zinc-blende GaAs1-xSbx cores can be grown in this system; whether the present cores have equal defect density at all x is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, Figs. 2, S5, S6; C-002
- **Would settle it:** stacking-fault density of bare GaAs1-xSbx cores (no shell) for x = 0.15 and 0.35, grown under the same conditions.

### A-05: Zinc-blende shells

**Check.** FFTs along [011] in Fig. 2e, 2i, 2m, 2o, 2q, 2s and Fig. S4 show zinc-blende patterns; for x = 0.15 twins and stacking faults appear as streaks (Fig. 2g, 2k), which the text acknowledges. "Pure zinc-blende" in the sense of no wurtzite segments is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Stacking-fault density halves from x = 0.15 to 0.35

**Claim (verbatim).** "Increasing 𝑥 from 0.15 to 0.35, the density of crystalline defects, such as stacking faults in the InAs shell, decreases by half." (Abstract; p. 9; Fig. 2c; SI p. 6)

**Internal evidence.** Fig. 2c plots ~10, ~6 and ~5 µm⁻¹ for x = 0.15, 0.30, 0.35, with no error bars. SI p. 6 says >30 wires per composition were counted from bottom to top in HRTEM and "Since the defects can be counted directly … we did not provide an uncertainty value". The two example wires (Figs. S5, S6) have 16 and 8 defects in ~1.6 µm, exactly the quoted averages. Counting does carry uncertainty: Poisson error alone is ±4 on 16 and ±2.8 on 8 for one wire, and the wire-to-wire spread over 30 wires, which would decide whether the halving is resolved, is not reported. The ratio 10/5 = 0.5 is arithmetic on the stated means. The quantity is called both "density of crystalline defects" and "stacking-fault density"; it is not stated whether twins are counted separately. Counting rules (minimum separation, how faults visible only in FFT were counted) are not given.

**Literature.** No outside source is cited for the counts.

**Alternatives.** (1) Selection of wires and regions: rules not stated (P-25, P-35). (2) Visibility: a 130–160 nm thick wire in HRTEM is near the limit for resolving closely spaced faults; thicker x = 0.35 wires (Fig. S3 cores 102–123 nm against 75–86 nm at x = 0.15) could hide faults differently. (3) Core-inherited faults (A-04). None is addressed.

**Standard practice.** Per-wire densities with mean, spread and number of wires; counting rules; blind counting (P-3, P-7, P-19, P-20, P-25). The number of wires is stated; the spread and rules are not.

**Strongest reading.** Over more than 30 wires per composition, the mean number of stacking faults per micrometre counted in side-view HRTEM fell from about 10 at x = 0.15 to about 5 at x = 0.35, with no reported uncertainty and with faults not assigned to shell or core.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, SI p. 6, Figs. S3, S5, S6
- **Would settle it:** the per-wire distribution of defect densities (all >30 wires per composition) with counting rules, and core-versus-shell assignment from cross-sectional or plan-view imaging.

### A-07: Crystal quality improves with Sb content

**Claim (verbatim).** "These observations demonstrate that increasing the Sb content improves the crystalline quality of the InAs shells." (p. 9)

**Internal evidence.** The trend 10 → 6 → 5 µm⁻¹ in Fig. 2c is monotonic across three compositions; twin streaks are visible in x = 0.15 FFTs (Fig. 2g, 2k) and absent in x = 0.35 FFTs (Fig. 2m–s). As a descriptive statement about these samples, it follows from A-06 within that claim's limits (no spread reported).

**Literature.** None needed.

**Alternatives.** That the trend is a property of Sb content and not of three different growth runs cannot be separated with one run per composition (P-36), but the claim is phrased as a correlation with x.

**Standard practice.** Replicate growths per composition would show batch scatter; optional for this descriptive claim.

**Strongest reading.** In these three samples, higher x goes with fewer counted stacking faults and fewer twin features in the FFTs.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2g, 2k, 2m–s; Fig. S4

### A-08: Faults at low x "likely" due to mismatch

**Claim (verbatim).** "The stacking-fault density is approximately 10 μm⁻¹, likely because of the relatively large lattice mismatch at low Sb content." (p. 9)

**Internal evidence.** The attribution is asserted. Stacking faults normal to the growth axis form during axial (core) growth; a radially grown shell on {110} sidewalls usually relieves mismatch by misfit dislocations at the sidewall interface, not by new axial stacking faults, so the mechanism linking radial mismatch to the counted faults is not given. No strain or dislocation measurement (geometric phase analysis, cross-sectional dislocation count) is reported (P-29). Even at x = 0.35 the stated 4.2% mismatch implies a critical thickness of a few nanometres, well below the 15–26 nm shells, so all shells are expected to be relaxed.

**Literature.** None cited.

**Alternatives.** Core-inherited faults whose density falls with Sb (A-04); changes in core diameter with x (A-13); growth-run variation. None tested.

**Standard practice.** A causal attribution needs a measurement that varies mismatch at fixed core quality, or a direct link between faults and the interface (P-8).

**Strongest reading.** Stacking-fault density is higher at lower x, where mismatch is larger; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9, Figs. 2, S5, S6, S1–S3
- **Would settle it:** fault counts on bare cores of each composition compared with core-shell wires from the same growth.

### A-09: FFT spot splitting

**Check.** Fig. 2e shows separated core (red) and shell (yellow) spots for x = 0.15; Fig. 2m shows them closer for x = 0.35, as the smaller mismatch predicts; both share the [011] orientation. "Nearly overlapping" is a fair qualitative description; no spot spacings are quantified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-10: Cross-section geometry and quality

**Check.** Fig. 3a shows a hexagonal cross-section with a uniform shell; Fig. 3b–d show lattice fringes without visible faults in the regions imaged. One wire, one lamella; the absence of defects applies to the regions shown (FIB damage not discussed, P-23).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-11: Sharp heterointerface from EDS

**Claim (verbatim).** "EDS elemental mapping (Figs. 3e-g) and line scans (Fig. 3h) reveal a sharp heterointerface between the GaAs0.65Sb0.35 core and the InAs shell, confirming high-quality epitaxy." (p. 10)

**Internal evidence.** The Ga and In maps separate cleanly at the resolution of the map. Measured against the 50 nm scale bar, the Ga region in Fig. 3e is about 83 nm flat-to-flat, matching the stated 82 nm core. The line scan in Fig. 3h, however, shows a Ga plateau of roughly 130 nm and an In extent of about 220 nm on its distance axis, which does not match the 82 nm core and 22 nm shell; its path is not marked. The In signal inside the core in Fig. 3h is not zero, which may be projection through the hexagonal shell. Interface width is not quantified, and EDS chemical sharpness does not establish "high-quality epitaxy" (structural quality is A-10).

**Literature.** None.

**Alternatives.** Projection through the inclined hexagon facets broadens or narrows apparent interfaces (P-27).

**Standard practice.** Interface width from a line profile with the probe size and the scan path stated.

**Strongest reading.** Ga is confined to the core and In to the shell, with no intermixing visible at the resolution of the map.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e–h, p. 11 (82 nm, 22 nm)
- **Would settle it:** the line-scan path on the map with a calibrated distance axis and a fitted interface width.

### A-12: No Sb segregation or intermixing

**Claim (verbatim).** "From the growth perspective, we can additionally argue that Sb segregation, interface intermixing, and Sb depletion from the core are unlikely." (pp. 10–11)

**Internal evidence.** The argument is from growth temperature and thermal budget only. The text justifies showing only Ga and In maps because Ga and In are confined to core and shell; this does not address Sb or As. No Sb map, Sb line profile or shell composition is shown, although Sb is the element the argument concerns. Sb is known to segregate at surfaces during III-V growth, and the shell is grown under As flux on an Sb-containing surface.

**Literature.** None cited.

**Alternatives.** Sb carried into the shell (InAsSb) would change the shell lattice constant and mobility; not excluded.

**Standard practice.** Sb maps and profiles across the interface (P-28).

**Strongest reading.** The thermal budget of shell growth is modest; whether Sb stays in the core is not measured.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 10–11, Fig. 3e–h
- **Would settle it:** an Sb EDS map and radial Sb profile on the same cross-section.

### A-13: Dimension statistics

**Claim (verbatim).** "Across the three samples, no systematic dependence of the nanowire length on the Sb content is evident, whereas both the core diameter and the shell thickness increase slightly with increasing Sb content" (SI p. 2)

**Internal evidence.** From the bar values in Figs. S1–S3 (ten wires each): mean core diameter ≈ 81 nm (x = 0.15), ≈ 83 nm (0.30), ≈ 114 nm (0.35); mean shell thickness ≈ 17.5 nm, ≈ 24.6 nm, ≈ 19.0 nm. The core diameter is flat between x = 0.15 and 0.30 and then rises by about 40% at x = 0.35, which is not "slightly", and shell thickness is not monotonic in x (x = 0.30 is thickest). Lengths show no trend, as stated. The single wires characterised elsewhere do not fall in these x = 0.35 ranges: the Fig. 3 wire has an 82 nm core and device A a 79 nm core (2 × 39.5 nm) against 101.9–122.8 nm in Fig. S3, and device A's implied shell (65.2 − 39.5 = 25.7 nm) exceeds the 15.6–22.8 nm range.

**Literature.** None.

**Alternatives.** The ten "representative" wires may not represent the 30 measured; this is not stated.

**Standard practice.** Mean and spread for all measured wires (P-15, P-36).

**Strongest reading.** Lengths show no trend with x; core diameter is larger at x = 0.35; shell thickness varies between samples without a monotonic trend.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S1–S3, Fig. 3, Fig. 4a, p. 11
- **Would settle it:** the full 30-wire distributions, and a statement of where the transport and cross-section wires sit in them.

### A-14: Post-transport cross-sections confirm the trend

**Claim (verbatim).** "cross-sectional TEM imaging has been carried out on all nanowires after completion of the transport experiments, which further confirms that increasing the Sb content improves the crystalline quality of the InAs shell" (p. 11)

**Internal evidence.** Figs. S7 (x = 0.15) and S8 (x = 0.30) each show one device cross-section with HRTEM of four interface regions; dark strain or defect contrast is visible in several panels of both, and there is no x = 0.35 device cross-section in the SI (Fig. 3 is not identified as a device wire). The SI itself states that the defects seen in cross-sections depend on cutting position and that cross-sections are not used for quantification. No x = 0.30 device appears in the transport data (Fig. 4, Table S1 list only x = 0.15 and 0.35), so the x = 0.30 device in Fig. S8 had transport measured that is not reported, or the statement "all nanowires after … transport" is inaccurate. Cross-sections of devices A–D, which would give the core and shell dimensions used for the capacitance, are not shown.

**Literature.** None.

**Alternatives.** Qualitative contrast in one lamella per composition cannot separate composition from cutting position, which the SI acknowledges.

**Standard practice.** Cross-sections of each transport device, with dimensions, and the transport data for every device cross-sectioned (P-21, P-36).

**Strongest reading.** One cross-section each at x = 0.15 and x = 0.30 shows interface contrast; the images do not add a quantitative comparison with x = 0.35.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; SI p. 9; Figs. S7, S8; Table S1
- **Would settle it:** cross-sections of devices A–D with core and shell dimensions, and the transport data of the x = 0.30 device.

## Group A summary

- Verdicts: 6 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06, A-07, A-08, A-13
- Registry changes made in this phase: none
