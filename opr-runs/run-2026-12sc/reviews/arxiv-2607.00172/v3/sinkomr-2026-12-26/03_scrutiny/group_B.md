# Group B: Inductance and resonance frequency

### B-01: L rises with temperature as a superconductor should

**Check.** Fig. 3a: L rises from 113.3 to 173 nH between 2 and 12.8 K and the dashed Eq. 3–5 curve passes through the points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** L(T) follows the BCS kinetic-inductance form up to 12.8 K.

### B-02: Fitted geometric and sheet kinetic inductance

**Claim (verbatim).** "The fit yields Lg = 106 nH, within 3% of the design value, together with Lk,□ (0) = 1.74 pH/sq." (Sec. III, Fig. 3a)

**Internal evidence.** Recomputed: 106 nH + 4250 sq × 1.74 pH = 113.4 nH, the digitised L(2 K). ħR□/(πΔ0) with R□ = 18 Ω and Δ0 = 2.2 meV gives 1.71 pH. 106 against 103 nH is 2.9 %.

**Literature.** Eq. 4 is the standard form [C-002].

**Alternatives.** Lg absorbs any constant offset in L (bond wires, affine correction; A-04), which is comparable with the 3 nH difference from design.

**Standard practice.** No uncertainties on Lg, Lk,□, Δ0 or Tc (P-2).

**Strongest reading.** As written; the 3 % agreement is within the measurement and formula uncertainties and is not a sharper test than that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3a
- **Summary:** The values reproduce the 2 K inductance and agree with R□ = 18 Ω and the fitted gap.

### B-03: Gap ratio agrees with NbTiN literature

**Check.** Hong et al. abstract: 2Δ(0)/kBTc = 3.72 at Tc = 14.1 K [C-003]. Lap et al. full text (arXiv): 3.71–4.02 for 360 nm films [C-004]. 2×2.2 meV/(kB×13.4 K) = 3.81.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hong reports 3.72 and Lap 3.71 to 4.02.

### B-04: Tc agrees with DC transport

**Check.** Fig. 7: resistive transition between about 13.3 and 13.4 K, against the fitted 13.4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7 shows the D4 transition near 13.35 to 13.4 K.

### B-05: Constant Cself reproduces f0(T)

**Claim (verbatim).** "The excellent agreement between the temperature dependencies of f0 evaluated in these two independent ways (orange dots vs dashed line) is a strong indicator that our assumption around Cself was sound." (Sec. III, Fig. 3a)

**Internal evidence.** Recomputed from the digitised points with Cself = 44 fF: measured minus reconstructed f0 is −0.6, +1.3, +1.6, +1.4 and +1.7 MHz at 2, 4, 6, 8 and 9.4 K, against a measured shift of 34 MHz to 9.4 K. The reconstructed shift is larger than measured by 5–13 %.

**Literature.** Not needed.

**Alternatives.** A temperature-dependent capacitance large enough to matter would show as a growing residual; it stays small.

**Standard practice.** One absolute point (2 K) is used to set Cself, so the test is of the shape only, between two different devices.

**Strongest reading.** As written, for 2–9.4 K, where f0 data exist; the dashed curve above that is untested.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 3a
- **Summary:** Digitised residuals stay below 2 MHz over a 34 MHz shift up to 9.4 K.

### B-06: Device-to-device variation is small

**Claim (verbatim).** "the agreement also indicates that device-to-device variation between nominally identical spirals is likely to be small" (Sec. III)

**Internal evidence.** Cself is obtained from L of one device and f0 of the other at 2 K. Any product L×C difference between the devices goes into Cself; only the normalised temperature dependence is then compared.

**Literature.** Not needed.

**Alternatives.** Devices differing by several per cent in L or C would give the same agreement, provided α is similar.

**Standard practice.** Measure the same quantity on two or more devices (P-9). The paper's own second D2 device (D2†) has BQ 353 against 380 mT, attributed to alignment.

**Strongest reading.** The two devices have similar fractional temperature dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Report f0 of several nominally identical D2 spirals measured the same way.
- **Summary:** Cself was fitted to join the two devices at 2 K, which absorbs any absolute difference between them.

### B-07: Kink near 200 mT

**Claim (verbatim).** "A small feature is visible in L(B∥ ) around 200 mT, which may indicate the onset of flux penetration associated with a residual perpendicular component of the applied field." (Sec. III, Fig. 3b)

**Internal evidence.** Digitised L: 113.83 at 180 mT, 114.05 at 270 mT, 114.16 at 360 mT, a change of slope of order 0.1 nH.

**Literature.** None.

**Alternatives.** Fit noise or drift of the two-port background; nothing excludes these.

**Standard practice.** Error bars, a repeat sweep, and a matching feature in Qi (P-10, P-15).

**Strongest reading.** L(B) is not perfectly smooth near 200 mT. The paper hedges with 'may'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III, Fig. 3b
- **Would settle it:** Repeat the set-up 2 field sweep and a decreasing-field branch.
- **Summary:** A change of slope of about 0.1 nH with no point uncertainty or repeat does not show a feature of that origin.

### B-08: Field shifts are mainly inductive

**Claim (verbatim).** "Overall, the field effects on f0 can be primarily attributed to inductive changes given the reasonable reported agreement between the behaviour observed in the two measurement schemes." (Sec. III, Fig. 3b)

**Internal evidence.** Recomputed from digitised Fig. 3b with Cself = 44 fF. Shift from zero field, measured / reconstructed (MHz): 300 mT −2.4 / −6.3; 450 mT −5.1 / −9.8; 600 mT −8.5 / −16.5; 750 mT −18.8 / −30.2. The ratio is 2.6, 1.9, 1.9, 1.6. The absolute curves cross, which hides this in the plot.

**Literature.** Field-induced kinetic inductance is expected; no source sets the size here.

**Alternatives.** (i) More perpendicular field in the set-up 2 mounting than in set-up 1; (ii) a field-dependent error in the two-port extraction (fixed affine background, L changes of 3 nH against a quoted ±2–3 nH); (iii) a compensating capacitance change. None is tested.

**Standard practice.** Both quantities on one mounting with known alignment (P-15).

**Strongest reading.** Both L and f0 change in the direction and order of magnitude expected if the shift is inductive. A dominant inductive cause is plausible; quantitative closure in field is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Measure L(B) and f0(B) with the same, independently determined field angle, ideally on one device with a vector magnet.
- **Summary:** Sign and scale agree, but the reconstruction overpredicts the measured shift by 60 to 90 per cent from 450 to 750 mT.

### B-09: Constant Cself reconstructs both shifts

**Claim (verbatim).** "A single value of Cself , obtained from the temperature-dependent data, is sufficient to reconstruct the resonance frequency shift in temperature and under applied magnetic field, within the uncertainty introduced by unintentional field misalignment between experimental runs." (Sec. III)

**Internal evidence.** Temperature: B-05, residuals under 2 MHz. Field: B-08, predicted shift 1.6–1.9 times the measured one above 450 mT.

**Literature.** Not needed.

**Alternatives.** As B-08.

**Standard practice.** An 'agreement within uncertainty' needs the uncertainty (P-2); none is given for alignment or propagated to f0.

**Strongest reading.** A constant Cself reconstructs f0(T) between 2 and 9.4 K, and reproduces the sign and order of magnitude of f0(B).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** As B-08, with a stated angle uncertainty propagated into the reconstructed f0.
- **Summary:** True in temperature; in field the misalignment uncertainty is never quantified and the mismatch is up to a factor near two.

### B-10: Field mismatch caused by misalignment

**Claim (verbatim).** "The observed deviation of the reconstructed f0 (B∥ ) from the measured values (dashed line vs orange dots in Fig. 3(b)) is attributed to a small misalignment of the in-plane field, since the measurements of f0 (B∥ ) and L(B∥ ) were taken during separate experiments." (Sec. III)

**Internal evidence.** Asserted. The 0.5° angle difference of Sec. V comes from Qi onsets in set-up 1 sessions, not from the set-up 2 run.

**Literature.** None.

**Alternatives.** Extraction drift in set-up 2; a real difference between the two devices; a capacitive term.

**Standard practice.** Estimate the angle needed and check it against an independent determination (P-15).

**Strongest reading.** Misalignment between runs is one possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 3b
- **Would settle it:** Sweep the field angle and show that f0(B) from the two set-ups can be brought together with one angle per run.
- **Summary:** No measurement or model shows that an angle difference accounts for the size of the mismatch.

### B-11: Inductive and capacitive parts separated

**Claim (verbatim).** "By combining weakly coupled resonator measurements with independent two-port inductance extraction, we separate inductive and capacitive contributions to device behaviour and directly identify the origin of resonance shifts" (Abstract)

**Internal evidence.** The two set-ups are a good design: L is measured where the resonance is not used, and f0 where no bond wires load the spiral. Temperature: closes (B-05). Field: does not close (B-08). C is not measured independently; it is assumed constant and set at 2 K.

**Literature.** Not needed.

**Alternatives.** As B-08.

**Standard practice.** P-7.

**Strongest reading.** The origin of the temperature shift is shown to be inductive; the field shift is consistent in sign with an inductive origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b
- **Would settle it:** As B-08.
- **Summary:** The separation closes in temperature but not quantitatively in field.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-08
- Registry changes made in this phase: none
