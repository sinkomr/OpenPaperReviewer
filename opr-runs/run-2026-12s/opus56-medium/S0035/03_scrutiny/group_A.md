# Group A: Heterostructure, devices and measurement

### A-01: Laterally grown multijunction

**Check.** Fig. 1a and the inset of Fig. 1d show concentric and striped domains of alternating contrast, and the route follows a published one-pot method that already produced three-junction stripes [C-005]. That method paper is mainly about monolayers; the bilayer identification rests on material not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; C-005
- **Summary:** Optical images show the alternating lateral domains and the growth route is an established one.

### A-02: Sharp lateral interface

**Check.** Fig. 1b shows a continuous lattice with a contrast step along one line. It is one image of one interface; it does not show that J1, J2 and J3 of a measured device are equally sharp, which the claim does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** The HAADF image shows a continuous lattice with a narrow contrast step at the interface.

### A-03: Polarity of the two materials

**Claim (verbatim).** "The transfer characteristics (Ids-Vgs) for the MoSe2 domain with Ni/Au contact in FET configuration exhibited n-type characteristics, while WSe2 with Pd/Au contacts demonstrated p-type behavior." (p. 3)

**Internal evidence.** No transfer curve, output curve or on/off trace appears in the main text, and no supplementary file was available from arXiv. The polarity of each domain in the biased thyristor also depends on the substrate potential, which is not stated.

**Literature.** The polarities are the ones usually found with these contacts, but no source was opened for this.

**Alternatives.** Contact-determined polarity rather than domain doping.

**Standard practice.** Transfer curves for each of the four domains of a thyristor (P-1).

**Strongest reading.** The authors report n-type MoSe2 and p-type WSe2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, no data shown
- **Would settle it:** The transfer curves of each domain in a measured thyristor, with substrate bias stated.
- **Summary:** The transfer data that define p and n regions are not in the material available.

### A-04: KPFM potential step

**Claim (verbatim).** "a surface potential difference of ~ 70mV between MoSe2 and WSe2" (p. 3)

**Internal evidence.** The value has no figure, uncertainty or profile in the main text.

**Literature.** None cited.

**Alternatives.** Adsorbates, tip averaging and substrate charge change KPFM contrast.

**Standard practice.** A potential map and line profile with tip calibration.

**Strongest reading.** A 70 mV contrast is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, no data shown
- **Would settle it:** The KPFM map, profile and calibration.
- **Summary:** The KPFM data behind the 70 mV step are not in the material available.

### A-05: Depletion width

**Claim (verbatim).** "From the KPFM measurement, the depletion region width at J2 is estimated to be ~ 1µm." (p. 5)

**Internal evidence.** No profile, uncertainty or bias condition is given. If the scan was at equilibrium, as the 70 mV step suggests, the width does not apply near breakover.

**Literature.** For 2D sheets the depletion width grows linearly with the potential drop [C-004].

**Alternatives.** KPFM lateral resolution and stray capacitance broaden a potential step.

**Standard practice.** KPFM under bias, or an electrostatic calculation with measured doping.

**Strongest reading.** A transition of about 1 µm was seen by KPFM under unstated bias.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, no data shown; C-004
- **Would settle it:** A KPFM profile across J2 at zero bias and at bias near breakover.
- **Summary:** No KPFM profile or bias condition is given, yet the critical field rests on this one number.

### A-06: Bilayer best

**Claim (verbatim).** "Layer number-dependent thyristor characteristics reveal that bilayer devices perform better than their monolayer and trilayer counterparts." (p. 3)

**Internal evidence.** No monolayer or trilayer data, metric or device count is shown.

**Literature.** None cited.

**Alternatives.** Device-to-device spread, which is nearly a factor of two in Fig. 2d.

**Standard practice.** Matched devices of each thickness with a stated metric.

**Strongest reading.** The authors chose bilayers.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, no data shown
- **Would settle it:** The layer-dependent curves and device counts.
- **Summary:** No layer-dependent data are in the material available.

### A-07: Stated sweep settings

**Claim (verbatim).** "DC I-V characteristics were measured with current source sweeps ranging from 1nA to 100 µA in steps of ~99 nA." (Methods, p. 12)

**Internal evidence.** A 99 nA step puts at most one point below 100 nA. Figs 1g, 2a, 2c, 2f, 2h, 2i, 3a-c and 4b all resolve a breakover at 0.1-25 nA, and Fig. 2h has points 0.1 nA apart. The setting can describe Fig. 1d (0-100 µA) but not the others.

**Literature.** Not needed.

**Alternatives.** A separate protocol was used and not reported.

**Standard practice.** Step, dwell time, range and compliance for each figure (P-2).

**Strongest reading.** One sweep protocol is reported; most figures used another.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 12; Figs 1g, 2h, 3c
- **Would settle it:** The step, dwell and range used for each figure.
- **Summary:** A 99 nA step cannot produce curves that resolve breakover at 0.1-25 nA; the real settings are unreported.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05
- Registry changes made in this phase: none
