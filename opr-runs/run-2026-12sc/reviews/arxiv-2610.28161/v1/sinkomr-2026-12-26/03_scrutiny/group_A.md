# Group A: Detectors and observations

### A-01: NaIce2 construction

**Claim (verbatim).** "NaIce2 is a (30 × 30 × 20) mm3 pure NaI crystal, produced by the Hilger company and glued to a CdWO4 crystal carrier" (Sec. 2, p.3; Table 1, p.4)

**Internal evidence.** Table 1 gives the interface as EpoTek 301-2. Sec. 2 calls the detectors "equivalent to the one described in [16]", and Sec. 3 says the NaIce2 measurement is the one reported in [16].

**Literature.** [16] states that "The interface between the carrier and the absorber crystal is made from a very thin layer of silicon oil", that is, not EpoTek; dimensions and CdWO4 carrier match [C-001]. A later COSINUS proceedings describes a second prototype with epoxy resin [C-002], so two assemblies may have been merged.

**Alternatives.** NaIce2 may have been re-glued after the run in [16], or the data fitted here may come from the second prototype. The paper says neither.

**Standard practice.** The interface enters the model (G_ac and, through its heat capacity, C_c), so the assembly that produced the fitted data needs to be stated (P-10).

**Strongest reading.** NaI of the stated size on a CdWO4 carrier; the interface and measurement campaign are uncertain.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Table 1, Sec. 3
- **Would settle it:** A statement of which cooldown and assembly produced the fitted NaIce2 events.
- **Summary:** The cited account of this measurement says the interface was silicon oil, not glue or EpoTek 301-2.

### A-02: NaIce6 absorber size

**Check.** Sec. 2 (p.3) gives 30 × 30 × 20 mm3; Table 1 (p.4) gives (20 × 20) mm2, thickness 20 mm. Both cannot hold. Volume differs by a factor 2.25, which matters for any heat-capacity or light-collection comparison (P-10).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 2, p.3; Table 1, p.4
- **Would settle it:** Correct the text or the table.
- **Summary:** Table 1 gives a (20 × 20) mm2 face for NaIce6.

### A-03: Pröbst model misfit

**Check.** [16] fits the 241Am average pulse with two and three exponentials and shows that two components leave structured residuals [C-001]; a second prototype gave the same [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [16] shows residuals for two- and three-component fits of the 60 keV average pulse.

### A-04: No nuclear-recoil band seen

**Claim (verbatim).** "When the COSINUS composite detector was paired with a light detector [...] the expected identification of the nuclear recoil events was not possible, as no quenched bands were observed." (Sec. 3, p.4; Abstract)

**Internal evidence.** No light-yield plot, exposure, source, detector or statistics are given. Sec. 3 says the NTD with the light detector then tagged neutrons, but shows neither.

**Literature.** [16] shows a light-yield plane from gamma calibration and background with calculated recoil bands, not a neutron calibration [C-001]. It also reports a carrier-event population with phonon signals about 50 times larger.

**Alternatives.** Low light-detector resolution, too few neutron recoils above threshold, or carrier events filling the region would also hide a band.

**Standard practice.** The light-yield plane for the neutron run, with the expected band, is the normal demonstration (P-1).

**Strongest reading.** The collaboration reports not having seen a band. Whether it should have been visible cannot be judged. It is not marked headline: it is the observation the paper sets out to explain, not one of its results; the explanation is judged under E-07.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3; C-001
- **Would settle it:** The neutron-calibration light-yield plot for the composite detectors with the expected recoil bands and counts.
- **Summary:** No neutron-calibration light-yield data are shown or cited.

### A-05: Carriers opaque to NaI light

**Claim (verbatim).** "the carriers are opaque to the scintillation light of the NaI absorber" (Sec. 3, p.4–5)

**Internal evidence.** Fig. 3 (300 dpi): at 300 nm CdWO4 transmits about 0 %, Al2O3 about 75 ± 3 %. The absorbers are pure NaI. The same section also says the carriers only "partially absorb", and Sec. 5 notes the higher Al2O3 transmission.

**Literature.** Sapphire surface reflection alone removes roughly 15 % at normal incidence (recalled, unverified), so most of the missing 25 % need not be absorption.

**Alternatives.** Light could be absorbed in the NaIce6 W film, NTD sensor or glue rather than in Al2O3; nothing separates these.

**Standard practice.** Absorptance, not nominal transmittance of an unstated thickness, is what sets the absorbed fraction (P-9).

**Strongest reading.** CdWO4 absorbs the 300 nm light strongly; an Al2O3 module absorbs at most a modest part of it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Measured absorptance of the two carriers as mounted, at 300 nm.
- **Summary:** Fig. 3 shows Al2O3 transmitting about 75 % at the 300 nm pure-NaI line.

## Group A summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
