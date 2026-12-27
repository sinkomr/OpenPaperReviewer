# Phase 3: Group A: Design, instruments and basic physics inputs

### A-01: Heating measured before shock arrival

**Claim (verbatim).** "Here, we quantify sample heating from x-rays using a unique experimental design in which the sample is heated prior to the arrival of the pressure wave." (Abstract)

**Internal evidence.** Fig. 1(a) shows the gap; §II states VISAR was used to find the arrival time and that all temperatures precede it. No VISAR trace is shown. Estimate: a free surface moving at about 10 km/s needs about 20 ns to cross 200 µm, after 2–6 ns transit through 25–75 µm of Kapton, so arrival is near 20 ns or later, after the 10-ns probe. Liquid and fcc reflections show no compression (all peaks move to lower angle).

**Literature.** No outside source is needed.

**Alternatives.** Shock or release-front heating: excluded by the timing estimate and by the observed expansion. Laser light leaking around or through the target: not discussed for uncoated ablators; the Ti and Fe nulls (C-02) limit any non-x-ray source in that geometry. Fast electrons: not discussed; a polyimide layer of this thickness at this irradiance makes them unlikely to matter, which is judgement, not a measurement.

**Standard practice.** A shot with a filter that blocks x-rays but passes other loads, or a no-ablation control, would be good to have (P-6). Optional for this claim.

**Strongest reading.** The design does heat the sample before the pressure wave reaches it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a); paper: §II
- **Summary:** The 200-µm gap geometrically delays the shock; an estimate puts arrival well after the 10-ns probe.

### A-02: Gap delays the pressure wave

**Check.** Kinematic estimate agrees; the VISAR data themselves are not shown. Basis as listed; the paper's evidence: Fig. 1(a); VISAR mentioned, not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §II
- **Summary:** Kinematic estimate agrees; the VISAR data themselves are not shown.

### A-03: Probe pulse does not expand the lattice

**Check.** Ions cannot expand measurably within the femtosecond pulse, and the target is moved after the ambient shot. Basis as listed; the paper's evidence: ambient shot then 100-µm translation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §II
- **Summary:** Ions cannot expand measurably within the femtosecond pulse, and the target is moved after the ambient shot.

### A-04: Au attenuation length below 1 µm to 6 keV

**Claim (verbatim).** "For a 1-µm-thick Au layer, this length is less than the sample thickness for all photon energies up to 6 keV" (§II, Fig. 1(c))

**Internal evidence.** Read from the vector path of the Au curve in Fig. 1(c): 0.77 µm at 5 keV, 1.01 µm at 5.6 keV, 1.20 µm at 6 keV.

**Literature.** No outside source is needed; the figure settles it.

**Alternatives.** None: this is a reading of the plotted curve.

**Standard practice.** Not applicable.

**Strongest reading.** The length is below 1 µm up to about 5.6 keV. Absorption in 1 µm remains large (57% at 6 keV), so the conclusion of efficient deposition stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** Replace '6 keV' with about 5.5 keV.
- **Summary:** The paper's own Au curve crosses 1 µm near 5.6 keV and reaches 1.2 µm at 6 keV.

### A-05: Thermal diffusion length

**Check.** sqrt(1.27e-4 m2/s × 1e-8 s) = 1.13 µm. Basis as listed; the paper's evidence: asserted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §II
- **Summary:** sqrt(1.27e-4 m2/s × 1e-8 s) = 1.13 µm.

### A-06: MEC laser capability cited to [22]

**Claim (verbatim).** "laser energies of up to 115 J delivered in 10 ns enable irradiances as high as 1.2 × 1013 W/cm2" (§I)

**Internal evidence.** §II reports use of up to 115 J in 10 ns. 0.5 × 115 J / 10 ns over a 240-µm circle is 1.27e13 W/cm2, consistent with the irradiance quoted.

**Literature.** The cited instrument paper [C-002] describes two arms of at most 25 J each and states no irradiance. It predates the capability described.

**Alternatives.** The laser has been upgraded since 2015; this is the likely reason, but the citation does not show it.

**Standard practice.** A current facility reference is normally cited.

**Strongest reading.** The experiment used up to 115 J; the citation does not document it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: §II
- **Would settle it:** Cite a current description of the MEC long-pulse laser.
- **Summary:** The cited 2015 instrument paper gives 25 J per arm and neither 115 J nor the irradiance.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
