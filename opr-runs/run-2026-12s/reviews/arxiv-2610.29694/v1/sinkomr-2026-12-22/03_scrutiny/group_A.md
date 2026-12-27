# Phase 3: Group A, Structure and the Bi2Se3 epilayer

### A-01: Epilayer deteriorates

**Claim (verbatim).** "even as the Bi2Se3 epilayer structurally deteriorates." (Abstract, p. 1)

**Internal evidence.** Fig. S2(b) is normalised to the substrate peak: (003) falls from about 145 to 45 counts and splits into a broad band, (006) Laue shoulders vanish, and all Bi2Se3 reflections weaken. Fig. 2(a) agrees.

**Literature.** Consistent with the general instability of Bi2Se3 on heating that the paper cites; that literature was not needed for the verdict.

**Alternatives.** Alignment or footprint differences between scans could change absolute intensity; the substrate normalisation in Fig. S2(b) addresses this, and the broadening is not an alignment effect.

**Standard practice.** Before/after normalised XRD on an identical piece is adequate (P-9).

**Strongest reading.** The epilayer is structurally degraded after the 350 °C schedule.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2(b)
- **Summary:** XRD peak loss, broadened (003) and changed AFM texture show deterioration at 350 °C.

### A-02: Loss of (003) at 350 °C

**Check.** Both the main and supplementary figures show the loss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both the main and supplementary figures show the loss.

### A-03: Site of Se loss

**Claim (verbatim).** "signs both of site-specific Se loss in the van der Waals gap" (Sec. 3.1, p. 3; Sec. S3, Fig. S2(c,d))

**Internal evidence.** Review calculation (kinematic, hexagonal cell c = 28.64 Å, F(00l) = 3[f_Se,3a + 2 f_Se,6c cos(2πl·0.2117) + 2 f_Bi cos(2πl·0.4008)], Cromer-Mann form factors), change in |F|² for (003)/(006)/(009)/(0012): 10 % vacancies on the central 3a site gives about -17/+6/+15/-19 %; 10 % on the outer 6c site (the one that borders the van der Waals gap) gives +25/-2/+26/+44 %. The paper plots about -15/+10/+13/-54 % for "10 % Se1 loss". The sign of (003) stayed negative for 3a and positive for 6c over z_Se 0.206-0.22 and z_Bi 0.398-0.402, with anomalous terms included. (0012) is very sensitive to the coordinates. Fig. S3(a) draws as Se1 the non-corner atoms of the rhombohedral cell, which are the 6c atoms. So the figure and the calculation do not appear to refer to the same site.

**Literature.** The supplement cites a first-principles study for low vacancy energy at the van der Waals gap; it was not opened and does not bear on which site the plotted numbers belong to.

**Alternatives.** Peak intensity changes can also come from stacking disorder, secondary Bi-rich phases, texture or height misalignment; the two-parameter match in Fig. S2(d) (30-40 % site loss plus a uniform 50 % loss chosen by hand) to four points does not exclude them.

**Standard practice.** A site assignment normally rests on a refinement with stated parameters and uncertainties (P-10).

**Strongest reading.** Se-related disorder or Se loss is plausible; the site is not determined. No statement in the abstract or Sec. 4 depends on the site (Sec. 4 says only "driven by Se loss"), so the finding is Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(c); Fig. S3; Sec. S3
- **Would settle it:** Either publish the occupancy, coordinates and code used, or a Rietveld-type refinement of the 00l intensities with site occupancies free.
- **Summary:** In this review's recomputation, removing Se next to the van der Waals gap raises (003); the paper's plotted signs match removal of the central Se instead.

### A-04: Loss of crystallinity

**Check.** All Bi2Se3 reflections weaken and Laue fringes disappear in the substrate-normalised overlay.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All Bi2Se3 reflections weaken and Laue fringes disappear in the substrate-normalised overlay.

### A-05: Origin of the (006) shift

**Claim (verbatim).** "The (006) peak is the only peak to shift rightwards. Given its particular sensitivity to the Bi-Bi spacing, we attribute this to the Bi spacing decreasing whilst the Se spacings relax." (Sec. S3, p. 11)

**Internal evidence.** Bragg's law with Cu Kα (review calculation): c = l·λ/(2 sin θ). As grown, (003) 9.3°, (006) 18.55°, (009) 28.0° give c = 28.5, 28.7, 28.7 Å, one lattice. After 350 °C, (006) at 19.0° gives 28.0 Å, (009) at 27.8° gives 28.9 Å, and the broad (003) band at 8.5-9.4° gives 28.2-31.2 Å (reading uncertainty about 0.1°, or 0.15 Å on c). Also, (006) is not the only peak to move to higher angle: in Fig. S2(a), pixel positions put (0015) at 47.5° as grown and 47.8° after 350 °C, and (0021) at 68.7° and 69.4° (c from 28.7 to about 28.4-28.5 Å).

**Literature.** Elementary diffraction theory; no outside source is needed.

**Alternatives.** Opposite shifts of harmonics point to more than one phase or a stacking-disordered or interstratified Bi-rich structure, each with its own reflections near these angles.

**Standard practice.** Peak positions are normally fitted to a lattice parameter before any spacing is inferred.

**Strongest reading.** The peaks move in ways one c parameter cannot produce, which itself indicates mixed or disordered phases.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2(a); Fig. S2(b); Sec. S3
- **Would settle it:** Fit the positions of all 00l reflections after annealing with one or several phases.
- **Summary:** In a periodic crystal 00l positions depend only on c, not on internal spacings; and Fig. S2(a) shows (0015) and (0021) also shifting rightwards.

### A-06: AFM features

**Claim (verbatim).** "small features – likely to be of other mixed Bi-Se phases – can be seen to have formed during the anneal process." (Sec. 3.1, p. 3, Fig. 2(b,c))

**Internal evidence.** Fig. 2(c) shows finer-grained contrast than Fig. 2(b). No height scale, roughness or line profile is given, and each state is one 2 µm image.

**Literature.** The reading through the metal stack relies on the authors’ earlier report that terraces imprint through it (abstract of [24] [C-002] mentions terraced interfaces).

**Alternatives.** Oxidation or grain growth of the Ru/Co/Pt top layers, particularly since PNR indicates a changed top layer, could give the same texture.

**Standard practice.** Height scales and statistics are expected for a morphology comparison.

**Strongest reading.** The surface texture changed on annealing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c)
- **Would settle it:** Phase-sensitive analysis (XRD search for Bi-rich phases, or cross-section STEM-EDS) and roughness values with a common height scale.
- **Summary:** Finer surface texture is visible after annealing; topography cannot identify its phase.

### A-07: Pressure against Se vapour pressure

**Claim (verbatim).** "the pressure chosen for the annealing experiment (∼ 10−3 mBar) lies above the Se vapour pressure until ∼ 250 ◦ C." (Sec. S2, p. 10, Fig. S1, Table S1)

**Internal evidence.** Review calculation, log10 P = A - B/(T + C) with A = 6.33714, B = 6588.125, C = 356.633: T in °C gives 3.2e-6 at 200 °C, 2.0e-4 at 300 °C, 4.3e-3 at 400 °C (units as tabulated); T in K gives 2.5e-2, 0.18, 0.87. Fig. S1 shows about 2e-5, 6e-3 and 0.3 mbar. With T in °C and mbar as printed, the curve would reach 1e-3 mbar only near 350 °C. If the coefficients were for bar (an inference from recalled handbook values, not verified in this run), Se would exceed 1e-3 mbar from about 180 °C. Either way the ∼250 °C figure does not follow from the table, although it does agree with the curve plotted in Fig. S1 (crossing near 265 °C). The Bi2Se3 row, with T in °C and mbar, also fails to give the plotted Bi2Se3 curve (about 1e-3 against 1e-5 mbar at 200 °C).

**Literature.** The Stull and Cafaro sources were not opened.

**Alternatives.** Independently, the total pressure of residual air does not stop Se leaving a surface; with continuous rough pumping the Se partial pressure is near zero.

**Standard practice.** Vapour-pressure estimates should reproduce from the stated constants (P-10).

**Strongest reading.** A rough vacuum was used; whether it suppresses Se loss to any given temperature is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Eq. (S1); Fig. S1
- **Would settle it:** State units for T and P with the coefficients and replot; give partial pressure of Se in the furnace if it is meant to matter.
- **Summary:** The ∼250 °C figure agrees with Fig. S1, but the tabulated Antoine coefficients do not reproduce that curve with temperature in either °C or K.

### A-08: Damage beyond about 200 °C (cited)

**Claim (verbatim).** "risks damage to the Bi2 Se3 and its electrical transport properties through various mechanisms such as crystal decomposition, surface oxidation and Se loss arising beyond ∼ 200 ◦ C" (Introduction, p. 2)

**Internal evidence.** No data of its own; it motivates the temperature range.

**Literature.** The abstract of [31] [C-007] concerns thermoelectric properties of co-doped pellets and does not mention post-growth damage. Only the record of [32] was confirmed; its abstract was not obtained.

**Alternatives.** Onset temperature depends on film, capping and atmosphere, so a number from bulk pellets or uncapped sputtered films need not transfer.

**Standard practice.** Cited onset temperatures should match material form and atmosphere.

**Strongest reading.** Heating can damage Bi2Se3; the onset for this capped film is what the paper’s own data must show.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** Full text of refs. [31] and [32].
- **Summary:** The two cited sources could not be read in full; the one abstract obtained does not mention annealing damage.

### A-09: Earlier terracing and torque results

**Check.** The abstract of the cited preprint reports about five times larger torques with Bi2Se3, at 15 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The abstract of the cited preprint reports about five times larger torques with Bi2Se3, at 15 K.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
