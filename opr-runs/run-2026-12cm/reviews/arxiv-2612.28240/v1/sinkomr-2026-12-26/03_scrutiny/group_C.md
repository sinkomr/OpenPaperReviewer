# Phase 3: Group C, Resistance, size and TMR

### C-01: Device screen

**Check.** The plotted data are consistent with these cuts at reading resolution. The number of devices removed and the reason for the thresholds are not given (P-13); the effect on yield and size statistics is taken up in B-05 and C-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The screen is disclosed; how many devices it removed is not.

### C-02: Reading R_min as size

**Claim (verbatim).** "which assuming it is maintained constant after device fabrication indicates that, for this specific situation, the larger Rmin can be associated to smaller diameters." (p. 4; "it" is the R·A product)

**Internal evidence.** D_elec = sqrt(4 R·A/(π R_min)) assumes that the whole resistance is tunnelling through an undamaged barrier with the blanket R·A. ECD devices from vias of 28 to 34 nm have R_min from about 1 to 500 kΩ (Fig. 5e). Fig. 5f medians are about 10.2, 8.0, 8.0 and 8.3 nm (± 0.5 nm) for 28, 30, 32 and 34 nm: they do not rise with via size. If the junction followed the via with a fixed offset, a 6 nm larger via would give a 6 nm larger diameter. The paper also says the ECD process has a contact resistance and the conventional one a parallel resistance (p. 5).

**Literature.** An electrically dead edge of 2.5 ± 0.7 nm in radius has been measured by TEM in another ion-beam-etched MTJ process [C-001], so D_elec below the physical diameter is expected. That is an offset of about 5 nm, not a factor of several in diameter.

**Alternatives.** Series resistance at the Pt or top contact, barrier edges changed by water, electrolyte or ion beam (R·A rises), partial top contact, or parallel paths (R_min falls). Nothing measured separates these from size. A few high-R devices with TMR near 100 % limit series resistance in those devices, but not a higher local R·A.

**Standard practice.** R_min against TEM diameter on a subset (P-17); conductance against nominal area to extract R·A and a dead width (P-18).

**Strongest reading.** At fixed R·A, higher R_min means a smaller effective tunnelling area; which of area, R·A or series resistance varies is not shown.

**Defence.** The sentence is conditional and states its R·A assumption. The conversion also needs negligible series resistance, and the paper says the ECD process has a contact resistance (p. 5). The abstract and conclusion then quote the diameters without either condition, so the stated assumption does not reduce this to a caveat.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f; C-001
- **Would settle it:** TEM or plan-view diameter of measured devices plotted against R_min.
- **Summary:** R_min spans a factor of about 500 at nearly equal nominal size; no measurement ties it to junction size.

### C-03: Electrical diameters below 10 nm

**Claim (verbatim).** "The resulting magnetoresistive devices reach electrical diameters below 10 nm" (Abstract; conclusion)

**Internal evidence.** At R·A = 5.1 Ω µm², D_elec < 10 nm means R_min > 65 kΩ (calculation: 5.1e-12 Ω m² / (π × (5e-9 m)²) = 6.5e4 Ω). Fig. 5e,f show many such devices, down to about 4 nm (R_min near 400 kΩ). The arithmetic is right; R·A uncertainty moves D_elec by only ± 3 %. The paper states the constant-R·A assumption.

**Literature.** See C-02 and [C-001].

**Alternatives.** As in C-02. The one SEM diameter given is 18.6 nm. The ECD medians do not follow via size.

**Standard practice.** An independent size measurement (P-11, P-17). As a further, weaker consideration (order of magnitude, not decisive): loops with coercivity above 1 mT on a second-scale sweep need Δ of roughly 20. A macrospin disc of 10 nm has Δ = K_eff t π D²/(4 k_B T), about 4 to 19 at 300 K for K_eff t = 0.2 to 1.0 mJ/m² (assumed range) [C-001]. That suggests the magnetic volume of screened devices may be larger than D_elec implies.

**Strongest reading.** Many devices have a resistance equivalent to a sub-10 nm disc of blanket barrier. With a dead edge like that in [C-001], the physical junctions would be a few nm larger than D_elec. That the devices are small is plausible; that their junctions are below 10 nm is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 5e,f, p. 4-5; C-001
- **Would settle it:** Cross-sectional TEM of several devices with D_elec < 10 nm.
- **Summary:** Equivalent diameters below 10 nm follow from R_min, but junctions of that size are not shown.

### C-04: Electrical versus SEM diameter

**Check.** A TEM-calibrated dead region in another MTJ process [C-001] supports the general statement. For the cited works, only the abstract of [30] was read (it distinguishes magnetically and electrically active volumes, not SEM size), and the preprint of [31] contains no such statement; both are recorded as Could not access.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established by a source the reviewer read; the two cited works could not be shown to say it.

### C-05: TMR above 100 %

**Claim (verbatim).** "with some offering tunnel magnetoresistance values above 100 %" (Abstract; conclusion)

**Internal evidence.** Fig. 5e (ECD) has a dense cluster reaching about 110 % and isolated points to about 132 %; the inset loop shows about 107 % (52 to 108 kΩ).

**Literature.** Values of this size are ordinary for CoFeB/MgO junctions.

**Alternatives.** Noise or telegraph switching could inflate single extreme points; the claim does not rest on them.

**Standard practice.** The blanket-film TMR and the read bias are not given; the ECD maximum exceeds the reference maximum of about 100 %, which is not discussed (P-12). Neither changes the claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5e shows many devices above 100 %, up to about 132 %.

### C-06: TMR maintained below 10 nm

**Claim (verbatim).** "We observe that we can reach electrical diameters below 10 nm using the electrodeposition process, while maintaining a TMR above 100 %." (p. 5)

**Internal evidence.** Fig. 5e has a handful of points above 100 % at R_min > 65 kΩ (for example about 125 % near 146 kΩ). Most devices there lie between 10 and 90 %, and TMR falls with R_min. In Fig. 5f the points below 10 nm are mostly yellow and olive (about 30 to 60 %) with some orange; overplotting hides whether any are above 100 %.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Report the median TMR and count above 100 % for D_elec < 10 nm.

**Strongest reading.** Some devices with D_elec < 10 nm have TMR above 100 %, as the conclusion says; it is not maintained across that size range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f
- **Would settle it:** TMR histogram for devices with D_elec below 10 nm.
- **Summary:** A few such devices exist; typical TMR below 10 nm is much lower.

### C-07: ECD TMR trend

**Check.** The upper envelope and the bulk of Fig. 5e fall from about 90-100 % at low R_min to about 40-50 % near 500 kΩ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The downward trend is plain despite large scatter.

### C-08: Pt shunt

**Claim (verbatim).** "This is commonly associated to a parallel resistance that becomes more important as the resistance of the device increases, usually coming from redeposition in, our case Pt." (p. 4)

**Internal evidence.** A parallel path does lower TMR more at high junction resistance, so the trend allows it. No bias dependence, temperature dependence or cross-section is shown. If shunts were present, D_elec from R_min would be too large, not too small.

**Literature.** None cited.

**Alternatives.** Edge damage that weighs more in small junctions, superparamagnetic fluctuation reducing the measured swing, or barrier changes from the wet step give the same trend.

**Standard practice.** R(V) or R(T) on low-TMR devices, or TEM with elemental mapping.

**Strongest reading.** The trend is compatible with a shunt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e
- **Would settle it:** Elemental map of a low-TMR device sidewall, and R(V), R(T).
- **Summary:** No measurement identifies a shunt or its material.

### C-09: Contact resistance in the reference

**Claim (verbatim).** "we see a decrease of TMR as the resistance of the device decreases. This behaviour is usually associated to a contact resistance." (p. 4, Fig. 5e)

**Internal evidence.** RIE devices with TMR 10 to 30 % have R_min of about 1 to 4 kΩ, below the healthy cluster near 5 to 12 kΩ. A series resistance only raises R_min. To give TMR = 10 % at R_min = 1.5 kΩ with an intrinsic 90 % needs a junction of R = 1.5 × 10/90 = 0.17 kΩ, a diameter near 200 nm (sqrt(4 × 5.1/(π × 167)) µm). The inset pillars have bases of about 80 to 115 nm; with a junction that wide, series resistance could give some of the TMR 15 to 30 % points. The series reading therefore needs these devices to be much wider than the healthy ones and to have a contact resistance larger than the junction. A shunt lowers R_min and TMR together and needs neither.

**Literature.** None cited.

**Alternatives.** Redeposition shunt (the paper assigns it a 'much smaller contribution'), pinholes from 12 min of trimming.

**Standard practice.** Fit series and shunt terms, or image low-TMR devices.

**Strongest reading.** Some combination of parasitic resistances lowers TMR in the reference devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f
- **Would settle it:** Cross-section of reference devices with R_min below 3 kΩ.
- **Summary:** A sidewall shunt explains the low-R, low-TMR devices more simply and is not excluded.

### C-10: Completeness of the dispersion plot

**Claim (verbatim).** "Figure 5 (f ) shows the comparison of the dispersion in electrical diameter for the conventional process (for a nominal EBL diameter of 50 nm) and for the electrodeposition process." (p. 5, Fig. 5f)

**Internal evidence.** Fig. 5e (ECD) has a column of points at R_min ≲ 2 kΩ with TMR 10 to 50 %. R_min = 2 kΩ corresponds to D_elec ≈ 57 nm. Fig. 5f (ECD) has no point above about 43 nm, so these devices are absent there, while the RIE column shows its low-TMR large-D_elec devices. No additional cut is stated.

**Literature.** Not applicable.

**Alternatives.** A further screen (for example on D_elec) may have been applied to panel f only.

**Standard practice.** One stated screen for all panels.

**Strongest reading.** Fig. 5f compares the dispersions of a subset of the ECD devices; with the omitted ones the ECD spread is wider.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f
- **Would settle it:** State the selection used for panel f and replot with all devices of panel e.
- **Summary:** ECD devices at R_min of a few kΩ or less in Fig. 5e do not appear in Fig. 5f.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05
- Registry changes made in this phase: none
