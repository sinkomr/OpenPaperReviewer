# Phase 3: Group B

### B-01: Single-exponential decay, xi = 0.31 nm

**Claim (verbatim).** "The critical current decays as a single exponential over more than four orders of magnitude with decay length ξMn5Si3 = 0.31±0.03 nm" (Abstract; III, Fig. 3)

**Internal evidence.** Ten junctions from 1.0 to 3.5 nm lie on one line in Fig. 3. My unweighted log fit to values read from the figure gives ξ = 0.308 ± 0.008 nm and IcRN(0) = 195 µV, reproducing 0.31 ± 0.03 and 200 ± 70. Sensitivity: dropping 1.0 nm gives 0.313; dropping 3.5 nm gives 0.287; both give 0.282. All lie within the quoted uncertainty. Residual scatter is about 25 % rms. IcRN spans 3.5 decades; Ic = IcRN/RN spans 4.0 decades (18.6 mA to 1.8 µA, using ARN from Fig. 3 and a 3 µm diameter), so the statement about Ic holds. The fitted quantity is IcRN, not Ic.

**Literature.** Exponential decay is the expected form [C-003].

**Alternatives.** An oscillation hidden between sampled points is treated in D-02. The 1.0 nm junctions have width of about 4-5 λJ by the paper's own λJ formula (calculation from Fig. 3: Jc about 2.2e9 to 3.0e9 A/m2), which could suppress their Ic; dropping them changes ξ by only 0.005 nm.

**Standard practice.** Fit range stated, one point excluded with a reason, replicates at four thicknesses (P-12, P-16, P-19).

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Eq. 4
- **Summary:** Refit of the plotted data gives 0.31 nm, robust to fit range within the quoted error.

### B-02: 0.5 nm point is in the large-junction limit

**Claim (verbatim).** "the 0.5 nm junction falls below the trend. A likely explanation is the crossover into the large junction limit." (III, p. 4)

**Internal evidence.** Extrapolation gives IcRN = 38-40 µV at 0.5 nm against 10.5 measured (factor 3.6-3.8). The paper's numbers recompute: Jc about 1.9 MA/cm2, λJ = 0.25 µm with 2λL + d = 216 nm, maximum current 29-57 mA against 35 mA measured. For self-generated currents in electrodes of finite thickness the magnetic thickness is λL coth(dS/λL) per electrode (reviewer's background knowledge, no source opened), about 310 nm here; that gives λJ about 0.21 µm and 24-48 mA, still consistent with the measurement. SM S3 finds electrode self-field reductions of only 7-11 %, small against the deficit.

**Literature.** Large-junction screening is textbook physics; the textbook the paper cites was not opened.

**Alternatives.** Pt intermixing or a discontinuous 0.5 nm layer (roughness 0.33-0.48 nm, Table S1) could also lower IcRN; this junction also has ARN above the line (2.1 against 1.4 fΩ m2). A 0-π transition below 0.65 nm is allowed by SM S4, which the SM states. The claim says "a likely explanation", which leaves room for these.

**Standard practice.** A second diameter at 0.5 nm would test screening, since its effect depends on w/λJ (P-8, P-19); this is a note.

**Strongest reading.** As claimed: screening is a likely explanation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: III p. 4, SM S3-S4
- **Summary:** The large-junction estimate accounts for the measured current; other causes are not excluded, as the wording allows.

### B-03: No supercurrent at 4.5 nm

**Check.** The observation is stated, without the I-V curve. The step size is not the real limit. The trend predicts IcRN about 1e-4 µV and, with ARN = 14.6 fΩ m2 and a 3 µm diameter, Ic about 40-50 nA (about 20-50 nA over fit ranges). At 4.2 K the thermal current scale 2ekT/ħ is about 176 nA, so ħIc/(ekT) is about 0.5 and the supercurrent step is smeared away [C-040]. The non-detection therefore agrees with the trend and does not bound Ic at 10 nA (P-21).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: III p. 4, Fig. 3; C-040
- **Summary:** The non-detection is expected from the trend because of thermal smearing.

### B-04: CPP resistivity 320 µΩ cm

**Claim (verbatim).** "The best fit to our data gives ρMn5Si3 = 320 ± 10 µΩ cm" (III, p. 4; Abstract)

**Internal evidence.** Unweighted linear fit to values read from Fig. 3 gives slope 3.22 ± 0.15 fΩ m2/nm, that is 320 ± 15 µΩ cm, and intercept -0.22 ± 0.37 fΩ m2. The slope depends on range: 1-3.5 nm gives 330; 0.5-2.5 nm gives about 234 µΩ cm. The 2.5 nm point lies below and the 3.0 nm point above the line. The area is nominal, two diameters were fabricated, and one fitted magnetic width is 7 µm (A-06).

**Literature.** The CPP slope method is standard [C-003].

**Alternatives.** Area errors or curvature in ARN(d) would move the slope. The in-plane value 330 ± 20 µΩ cm, from separate films, agrees and limits how large such an error can be.

**Standard practice.** An area uncertainty and fit-range dependence should be stated (P-12, P-18); ±10 reflects the fit alone.

**Strongest reading.** About 320 µΩ cm, supported by two methods; the realistic uncertainty is some tens of µΩ cm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, III p. 2 and p. 4
- **Summary:** Refit reproduces 320; in-plane resistivity agrees. Quoted error omits area and range effects.

### B-05: Negligible interface resistance

**Claim (verbatim).** "an intercept consistent with zero, 2AR = −0.2 ± 0.5 fΩm2, which bounds the combined contribution of the interfaces and Pt layers to 2AR <∼ 0.5 fΩm2." (III, p. 4; V, p. 7)

**Internal evidence.** My refit reproduces the intercept (-0.22 ± 0.37 fΩ m2) over all points, but 0.5-2.5 nm gives about +0.92 ± 0.19. The measured total at 0.5 nm is 2.1 fΩ m2. The stack holds about 13 nm of Pt (6 nm buffer, about 7 nm cap after milling): 0.5 fΩ m2 would need a Pt resistivity below 4 µΩ cm with zero interface resistance (calculation).

**Literature.** The review by two of the present authors states that ARN in metallic Nb S/F/S junctions is about 10 fΩ m2, mainly from boundary resistances [C-003]. Nb/Pt/CoB/Pt/Nb junctions in cited work show ARN of about 18-30 fΩ m2 at sub-1.5 nm barriers [C-026]; that stack also has Au and Nb inserts, so it is not identical.

**Alternatives.** A junction area smaller than nominal would lower every ARN and could explain part of the difference; a slope that is not constant would bias the intercept.

**Standard practice.** An intercept far below usual values needs an independent check, for example a Pt-only junction (P-11, P-22).

**Strongest reading.** The series resistance outside the Mn5Si3 is small compared with the barrier at d >= 1 nm, at most about 1-2 fΩ m2 by the thin-junction data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-003; C-026
- **Would settle it:** A Nb/Pt/Pt/Nb junction from the same run, with measured pillar areas.
- **Summary:** The <0.5 fΩ m2 bound depends on fit range and is unusually low; no transport conclusion rests on it.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
