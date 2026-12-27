# 03 Scrutiny, group D: Harmonic Hall analysis and origin of the torque

### D-01: Harmonic signal shapes

**Check.** Fig. 3(a, b) shows both behaviours for the 20 nm film over ±2 kOe. Data for the other thicknesses are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for the 20 nm film.

### D-02: Extraction formula

**Claim (verbatim).** "The damping-like and field-like effective field HDL and HFL can be extracted using [37]" (p. 6; Eq. (1))

**Internal evidence.** Eq. (1) is the ratio form without the planar Hall correction. No planar Hall resistance is reported.

**Literature.** Hayashi et al. give that form for negligible planar Hall effect; otherwise the two field components mix and both field directions must be combined, ΔH = −2(B ± 2ξB′)/(1 − 4ξ²), with ξ the planar-to-anomalous Hall ratio [C-002].

**Alternatives.** If ξ is small the formula is adequate. From Fig. 3(b) the H_y slope is about 0.2 of the H_x slope, so the correction to H_DL is of order 0.4ξ relative plus 4ξ² from the denominator: about 30 % at ξ = 0.2, assuming the sign that adds. The field-like value is affected more strongly.

**Standard practice.** Report R_PHE and either correct or show that ξ is negligible, at each thickness. (P-9)

**Strongest reading.** Eq. (1) gives the uncorrected effective fields; it is exact only if the planar Hall effect is negligible, which is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); C-002
- **Would settle it:** Planar Hall resistance at each thickness.
- **Summary:** Formula used without the planar Hall correction or a measurement showing it is negligible.

### D-03: Damping-like dominates

**Claim (verbatim).** "The calculated χDL in MCG single layers is larger than the χFL, indicating that the SOT is dominated by the DL component." (p. 6)

**Internal evidence.** No χ_FL value appears in text or figure. For the 20 nm film, the H_y slopes of Fig. 3(b) are about one fifth of the H_x slopes, which gives raw H_FL ≈ 2.4 Oe against H_DL ≈ 12 Oe before planar Hall or Oersted corrections.

**Literature.** Planar Hall mixing can change H_FL substantially [C-002].

**Alternatives.** Oersted field and planar Hall mixing both enter the raw H_y slope.

**Standard practice.** Tabulate χ_FL with χ_DL. (P-2, P-9)

**Strongest reading.** In the one film shown, the raw damping-like slope is larger than the raw field-like slope.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-002
- **Would settle it:** χ_FL for each thickness after corrections.
- **Summary:** No χFL is reported; only one film's raw slopes allow the comparison.

### D-04: Sign reversal of χDL

**Claim (verbatim).** "A clear sign reversal of the χDL is observed as a function of thickness. The 3 nm film exhibits a negative χDL of -22.71×10-7 Oe·cm2/A, while χDL becomes positive for thicker films" (p. 6; Fig. 3(c, d))

**Internal evidence.** Fig. 3(c) shows negative H_DL at 3 nm and positive at 6, 10, 20 nm, each roughly proportional to J. The sign matches the switching split (C-03). The magnitude carries no stated uncertainty.

**Literature.** Thermoelectric and planar Hall terms can distort magnitudes [C-003, C-002]; a sign change that switching also shows is much less exposed.

**Alternatives.** A thermal signal that changes sign with thickness would not reverse the switching loops. Current-axis dependence [C-001] is not excluded, since the axis is not stated.

**Standard practice.** Error bars with a definition, and the current axis. (P-2, P-8, P-9, P-10)

**Strongest reading.** The sign of the damping-like torque is opposite at 3 nm to that at 6-20 nm; the value −22.71 × 10⁻⁷ is more precise than the data justify.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3(c, d)
- **Summary:** Sign change seen independently in harmonic data and switching.

### D-05: χDL grows from 6 to 20 nm

**Claim (verbatim).** "χDL becomes positive for thicker films and increases from 9.82 to 18.23×10-7 Oe·cm2/A as the thickness grows from 6 to 20 nm [Figs 3(c) and 3(d)]." (p. 6; Fig. 3(c, d))

**Internal evidence.** The slopes reproduce the values. The lines are forced through the origin. The 10 nm points (J in 10⁶ A/cm²; H in Oe: 3, 1.5; 5, 3; 7, 7; 10, 12) give 10.3 × 10⁻⁷ through the origin but 15.6 × 10⁻⁷ with a free intercept of −3.9 Oe. Through the origin 6 and 10 nm are indistinguishable; with free intercepts the 6, 10 and 20 nm slopes are about 10, 16 and 17 × 10⁻⁷, so a rise from 6 to 20 nm remains but its shape changes. Error bars in Fig. 3(d) are undefined.

**Literature.** Anomalous Nernst voltage from a vertical temperature gradient is linear in the in-plane field and even in M_z, like the damping-like slope, and matters more in thicker ferromagnets [C-003].

**Alternatives.** Anomalous Nernst signal from Joule heating; planar Hall mixing; nonlinear H_DL(J) from heating. Fig. 3(b) has a large zero-field second-harmonic offset (±3.3 µV), so non-torque terms of comparable size are present.

**Standard practice.** Thermal separation by high-field or angle-dependent measurements; free-intercept fits shown. (P-2, P-5, P-9, P-10)

**Strongest reading.** Raw harmonic slopes are positive at 6-20 nm and largest at 20 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b-d); C-003; C-002
- **Would settle it:** Thermoelectric-corrected, angle- or high-field-dependent harmonic data against thickness.
- **Summary:** Magnitudes lack thermal and planar Hall corrections, and the 10 nm value depends strongly on forcing the fit through zero.

### D-06: ξDL increases with thickness

**Check.** Recomputed with Eq. (2) and Fig. 1(f) M_s: −0.040, 0.066, 0.092, 0.33 at 3, 6, 10, 20 nm, increasing. The values inherit the caveats of D-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted, recomputed values rise with thickness; corrections are a separate issue.

### D-07: The quoted ξDL values

**Claim (verbatim).** "rising from -0.042 at tMCG=3 nm to 0.303 at tMCG=20 nm." (p. 7)

**Internal evidence.** At 20 nm: (2e/ħ) × 3.0 × 10⁵ A/m × 20 × 10⁻⁹ m × 1.823 × 10⁻¹⁴ T m²/A = 3.04 × 10¹⁵ × 1.09 × 10⁻¹⁶ = 0.33. Fig. 3(d) shows ≈ 0.33, and the paper's own ξ/t = 0.01657 nm⁻¹ × 20 nm = 0.331. At 3 nm: −0.040, as −0.01339 × 3 = −0.0402, not −0.042.

**Literature.** Not needed.

**Alternatives.** A transcription slip.

**Standard practice.** Text, figure and ratio should agree. (P-7)

**Strongest reading.** The values are about −0.040 and 0.33.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d), p. 7
- **Would settle it:** Correct the two numbers.
- **Summary:** Text gives 0.303 and −0.042; its own figure and ξ/t values give 0.33 and −0.040.

### D-08: Contrast with 1/t behaviour

**Claim (verbatim).** "This behavior contrasts with the typical 1/t of SOT efficiency observed in heavy metal/Co-based Heusler alloys heterostructures[33] and suggests a bulk SOT mechanism." (pp. 6-7)

**Internal evidence.** χ_DL rises with t from 6 to 20 nm instead of falling.

**Literature.** For an interfacial torque it is ξ_DL that is roughly independent of thickness, so H_DL/J falls as 1/(M_s t) [C-005]. The abstract of [33] reports Pt/Mn-rich Co-Mn-Al bilayers and does not mention a thickness dependence; its full text was not reached [C-015].

**Alternatives.** Thermal signals growing with thickness [C-003].

**Standard practice.** State which quantity scales as 1/t. (P-13)

**Strongest reading.** The observed χ_DL does not fall as 1/t, as an interface-only torque would require, if the values are free of artefacts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-015; C-003
- **Would settle it:** Name χ (not ξ) as the 1/t quantity and cite a thickness series.
- **Summary:** The argument holds for χDL, not for the efficiency ξDL; the cited source was not confirmed to show 1/t.

### D-09: Bulk SOT in a single layer

**Claim (verbatim).** "Here, we realize bulk spin-orbit torque (SOT) in a single-layer Mn1.6Co1.4Ga (MCG) Heusler alloy" (Abstract; p. 7)

**Internal evidence.** Switching occurs without a heavy-metal layer (C-01), and χ_DL does not fall with thickness from 6 to 20 nm. ξ_DL/t is not constant (−0.013, 0.011, 0.009, 0.017 nm⁻¹), and no film above 20 nm gives a torque value. In the paper's favour, ξ_DL rises about fivefold from 6 to 20 nm (0.066 to 0.33), which a purely interfacial torque would not do [C-005], provided the raw harmonic values hold (D-05).

**Literature.** Bulk torque in FeTb is identified by ξ_DL linear in t and insensitivity to the two interfaces [C-005]. Epitaxial Fe/GaAs(001) has an interfacial torque comparable to metal bilayers [C-004], and this film sits on GaAs under an oxidizable Al cap.

**Alternatives.** (i) Interface torques from GaAs or AlOx, which could give the negative value at 3 nm while another term dominates thicker films: not tested (no cap or buffer variation). (ii) Thermoelectric signals raising the apparent torque with thickness [C-003]: not tested. (iii) Bulk torque from composition or order gradients: see D-12.

**Standard practice.** Cap and buffer variation; thermal separation; a thicker-film series. (P-3, P-4, P-10, P-12, P-13)

**Strongest reading.** A current-induced damping-like torque acts in a nominally single magnetic layer, large enough to switch it, and its χ_DL does not decay as 1/t between 6 and 20 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); C-005; C-004; C-003
- **Would settle it:** The same films with a different capping layer and buffer, with thermally corrected harmonic data.
- **Summary:** A torque in a single layer is shown; that it is volume-generated is not separated from interface and thermal terms.

### D-10: DMI excluded

**Claim (verbatim).** "No threshold-like variation characteristic of DMI is observed, indicating that the bulk SOT does not arise from this mechanism (see S3 in Supporting Information)." (p. 8; S3)

**Internal evidence.** No data in the main text.

**Literature.** Not assessed.

**Alternatives.** A gradient-induced DMI can accompany a gradient torque [C-023].

**Standard practice.** Loop-shift or domain-wall data against field. (P-4)

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** S3.
- **Summary:** Evidence is only in the missing S3.

### D-11: Out-of-plane spin current excluded

**Claim (verbatim).** "the out-of-plane effective field Hoop showed no systematic dependence on current density, suggesting a negligible contribution from σz (see S4 in Supporting Information)." (p. 8; S4)

**Internal evidence.** No data in the main text. Switching at zero field is absent in Fig. 2(d, e), which is at least consistent.

**Literature.** Not assessed.

**Alternatives.** Not testable here.

**Standard practice.** Loop-shift data against J. (P-4)

**Strongest reading.** Cannot be judged; zero-field loops show no field-free switching at 3 and 10 nm.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 2(d, e)
- **Would settle it:** S4.
- **Summary:** Evidence is only in the missing S4.

### D-12: Reversed Mn gradient test

**Claim (verbatim).** "reversing the Mn concentration gradient does not change the switching polarity or amplitude, ruling out composition induced bulk SOT (see S5 in Supporting Information)." (p. 8; S5)

**Internal evidence.** Neither the gradient samples, their thickness, nor any composition depth profile appears in the main text. The statement would need proof that the intended gradient was realized.

**Literature.** A composition gradient is a demonstrated source of bulk torque in single layers [C-006].

**Alternatives.** Interdiffusion at GaAs that the deliberate gradient does not reverse.

**Standard practice.** Depth profiles of both gradient samples and their loops and harmonic data. (P-3, P-4)

**Strongest reading.** Cannot be judged from the material supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; C-006
- **Would settle it:** S5 with depth-resolved composition (SIMS, or STEM-EDS).
- **Summary:** The key exclusion of composition gradients rests wholly on the missing S5.

### D-13: Trend inconsistent with composition mechanisms

**Claim (verbatim).** "The SOT in MCG exhibits thickness dependence, including a sign reversal and suppression at large thickness, which is inconsistent with composition driven mechanisms." (p. 8)

**Internal evidence.** No torque value is reported at 40 nm, and ξ_DL is largest at 20 nm, so 'suppression at large thickness' rests on the absent switching alone (C-02). No argument is given why composition could not vary with thickness.

**Literature.** A composition gradient has been reported to give a torque that grows with thickness [C-006], and the torque sign can change with composition [C-016, C-005].

**Alternatives.** Thickness-dependent composition, interdiffusion with GaAs, or ferrimagnetic compensation (M_s at 3 nm is half that at 6 nm).

**Standard practice.** Composition depth profiles. (P-4)

**Strongest reading.** The observed trend does not by itself select or exclude a composition-driven origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(c), 3(d); C-006; C-016; C-005
- **Would settle it:** Depth-resolved composition at 3, 6 and 20 nm.
- **Summary:** Composition-driven torques can change sign and grow with thickness; no suppression of torque was measured.

### D-14: Disorder at 3 nm and ordering

**Claim (verbatim).** "For ultrathin films (3 nm), the structural disorder is stronger, and the SOT efficiency is relatively large but negative. As the thickness increases to 6-20 nm, the crystalline ordering improves" (p. 8)

**Internal evidence.** No disorder or order measure against thickness is given. A broad 3 nm peak is expected from finite thickness alone. 'Relatively large' holds for |χ_DL| at 3 nm (22.7) but not for |ξ_DL| (0.040, the smallest of the four).

**Literature.** Not needed.

**Alternatives.** Finite-size broadening.

**Standard practice.** Order parameters, rocking curves or microscopy. (P-2)

**Strongest reading.** The 3 nm film may be more disordered; this is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1(c), 3(d)
- **Would settle it:** Order parameter and microscopy against thickness.
- **Summary:** No measurement of disorder or ordering is presented.

### D-15: Suppression at 40 nm by relaxation

**Claim (verbatim).** "When the thickness further increases to 40 nm, lattice relaxation significantly reduces the distortion and suppresses the bulk SOT." (p. 8)

**Internal evidence.** No SOT value is given for 40 nm. c(40 nm) = 6.13 Å is still 0.36 Å above 5.77 Å (0.44 Å at the maximum) and above c(3 nm) = 6.05 Å, where the torque is present. No switching at 40 nm has other explanations (C-02).

**Literature.** Not needed.

**Alternatives.** Coercivity about 2 kOe and a current that stops near 1.6 × 10⁷ A/cm².

**Standard practice.** Harmonic measurement at 40 nm. (P-3, P-7)

**Strongest reading.** The 40 nm film did not switch at the currents applied.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(e, f), 2(c), 3(d)
- **Would settle it:** χ_DL of the 40 nm film.
- **Summary:** The torque at 40 nm was not measured, and c there is only modestly reduced.

### D-16: Behaviour correlates with distortion

**Claim (verbatim).** "The observed behavior in MCG films correlates directly with the thickness dependent lattice distortion." (p. 8)

**Internal evidence.** c: 6.057, 6.160, 6.205, 6.183 Å at 3, 6, 10, 20 nm. ξ_DL: −0.04, 0.066, 0.092, 0.33. c peaks at 10 nm and then falls, while ξ_DL rises 3.6 times from 10 to 20 nm. χ_DL changes by a factor of about 1.8 between 10 and 20 nm while c changes by −0.02 Å. Across the four films c and χ_DL do co-vary (correlation coefficient 0.94; 0.65 for ξ_DL), but through the 3 nm point: among 6, 10 and 20 nm the coefficient is below 0.1.

**Literature.** Not needed.

**Alternatives.** Both quantities depend on thickness, which alone produces loose co-variation.

**Standard practice.** Vary strain at fixed thickness. (P-7)

**Strongest reading.** The 3 nm film has both the smallest c and the negative torque; above 6 nm the torque does not track c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(f), 3(d)
- **Would settle it:** Torque against strain at fixed thickness.
- **Summary:** The sign change coincides with the smallest c, but above 6 nm the torque does not track it: c peaks at 10 nm while ξDL keeps rising.

### D-17: Distortion breaks z symmetry

**Claim (verbatim).** "These results suggest that the bulk SOT in MCG is related to lattice constant and distortion, which breaks the structural symmetry along the z direction." (p. 8)

**Internal evidence.** A uniform change of c leaves the xy mirror of the cell intact: a tetragonal cell is as symmetric under z → −z as a cubic one. Only a variation through the thickness, or the unlike interfaces, breaks it. The paper's Fig. 1(a, b) makes the same distinction. Read with p. 11, 'distortion' may mean one that varies through the thickness; that reading answers the symmetry point, but the variation is not measured (F-02) and the argument built on it fails (F-05).

**Literature.** An inverse-Heusler arrangement can lack an inversion centre, but that is not the argument made and is not analyzed.

**Alternatives.** Interfaces; composition or order gradients.

**Standard practice.** A space-group or gradient argument with depth-resolved structure. (P-4, P-14)

**Strongest reading.** The torque may depend on a gradient of the lattice constant; uniform distortion alone cannot produce it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 1(a, b)
- **Would settle it:** Depth-resolved lattice constant.
- **Summary:** Uniform tetragonal distortion does not break z→−z symmetry, and the depth variation that would is not measured.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 4 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-09, D-16, D-17
- Registry changes made in this phase: none
