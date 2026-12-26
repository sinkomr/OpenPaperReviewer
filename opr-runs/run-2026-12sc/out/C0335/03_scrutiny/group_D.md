# Group D: In situ post-oxidation

### D-01: Factor of two

**Claim (verbatim).** "post-oxidised devices exhibit room-temperature junction resistances that are at least a factor of two lower than those fabricated using the standard process for comparable junction sizes." (Sec. 3.1.2, p. 11, Fig. 3a,b)

**Internal evidence.** Linear axes: (a) 2.7/2.1 = 1.29 at 400 µC/cm², 1.5/0.9 = 1.7 at 1300; (b) 1.33/0.93 = 1.4 at 500, 0.89/0.49 = 1.8 at 1300. Reading uncertainty ±0.05 kΩ.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Numbers should match the figure.

**Strongest reading.** Post-oxidised arrays have Rj lower by a factor of 1.3 to 1.8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Correct the text or the figure.
- **Summary:** Fig. 3 shows ratios of about 1.3 to 1.8; none reaches 2.

### D-02: SEM comparison

**Claim (verbatim).** "Scanning electron microscopy of post-oxidised and non-post-oxidised devices does not reveal any discernible differences in junction morphology" (Sec. 3.1.2, p. 11)

**Internal evidence.** Fig. 3 has no SEM panel.

**Literature.** Not needed.

**Alternatives.** Top-view SEM would not resolve barrier thickness changes.

**Standard practice.** Show matched images.

**Strongest reading.** Nothing can be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1.2
- **Would settle it:** Matched SEM images with measured areas.
- **Summary:** No images of post-oxidised devices are shown.

### D-03: Cited effect of post-oxidation

**Claim (verbatim).** "This procedure has previously been shown to suppress water-vapour absorption and improve the stability of the tunnel barrier upon exposure to ambient conditions" (Sec. 3.1.2, p. 11)

**Internal evidence.** The statement motivates the process.

**Literature.** The abstract of Ref. [26] concerns ageing, annealing and plasma cleaning and does not mention post-oxidation or water vapour [C-006]; the body could.

**Alternatives.** Not applicable.

**Standard practice.** Cite the passage or a source that tests post-oxidation.

**Strongest reading.** Unchecked background.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Full text of Ref. [26].
- **Summary:** The cited abstract discusses annealing and plasma cleaning; the full text was not reached.

### D-04: Slope and stiffness after post-oxidation

**Claim (verbatim).** "in-situ post oxidation produces a clearly distinguishable reduction in the local critical-voltage scaling and increase in the effective stiffness inferred within the pinned-Luttinger-liquid framework." (Sec. 3.1.2, p. 12)

**Internal evidence.** The six post-oxidised points lie 0.3 to 1.4 below the standard curve in ln v (digitised), and re-fitted slopes (2.9 to 3.0) agree with the quoted 2.82 to 2.92. So critical voltage is lower and the slope steeper; 'reduction in the local ... scaling' should say so. The Keff values inherit C-06. No uncertainties are given, and one chip per process is compared.

**Literature.** Not needed.

**Alternatives.** Run-to-run variation between the two depositions.

**Standard practice.** Replicate runs and slope uncertainties.

**Strongest reading.** The post-oxidised set has lower v at the same w, with the gap closing as w rises.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Eqs. 4-6
- **Would settle it:** Replicate runs; fit with K(w).
- **Summary:** The data differ clearly, with a higher slope; the stiffness derived from the slope is not the model's K.

### D-05: Coefficient changes, form preserved

**Claim (verbatim).** "Likewise, in situ post-fabrication oxidation alters the scaling coefficient while preserving the functional form of the scaling law" (Abstract)

**Internal evidence.** The post-oxidised points follow an Eq. 4 curve well when Λ is refitted (rms 0.13). The fitted prefactor hardly changes (ln a -1.48 against -1.53); the screening parameter, which sets the exponent, changes from about 4.2 to 2.9. Six points over ln w -3.08 to -1.74 cannot test the form independently.

**Literature.** Ref. [15] shows that Λ changes the w-dependence of the exponent [C-001].

**Alternatives.** Any smooth two-parameter curve fits six points on a gentle arc; a change of capacitance to ground, substrate or run could move the fitted Λ.

**Standard practice.** Report fitted parameters and uncertainties; compare with alternative forms.

**Strongest reading.** Post-oxidised data are consistent with Eq. 4 with a smaller effective Λ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Eq. 4
- **Would settle it:** More post-oxidised devices over a wider w range, with fitted Λ and a.
- **Summary:** Six points are described by Eq. 4 with a different screening parameter; which coefficient changed is not identified and it is not the prefactor.

### D-06: Prefactor or exponent

**Claim (verbatim).** "Post-fabrication oxidation primarily modifies the scaling prefactors while preserving the functional form of the scaling behaviour." (Sec. 1, p. 3)

**Internal evidence.** At fixed w, Eq. 4 with the same Λ has the same α, so a change of a alone shifts ln v by a constant. The offset from the standard data falls from about 1.4 at ln w = -3.07 to about 0.3 at -1.74, and the two plotted curves converge towards ln w = 0. With Λ fixed at the standard value and a free, residuals run from -0.6 to +0.6. With Λ free, a is unchanged within 0.05 in ln a.

**Literature.** Not needed.

**Alternatives.** If Λ is the same for both, the data contradict a pure prefactor change; if Λ differs, the exponent changes. Either way 'primarily prefactors' does not hold.

**Standard practice.** Fit parameters with uncertainties.

**Strongest reading.** Post-oxidation changes the w-dependence of v, describable through the screening parameter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Eq. 4
- **Would settle it:** Report fitted a and Λ for both sets.
- **Summary:** A prefactor change is a constant vertical shift; the measured shift varies from about 1.4 to 0.3 in ln v.

### D-07: Cause of the reduced VC

**Claim (verbatim).** "the observed reduction in VC is more naturally interpreted as resulting from reduced junction-to-junction variations in the tunnel-barrier properties, leading to a weaker effective pinning potential" (Sec. 3.1.2, p. 12)

**Internal evidence.** No spread of junction resistance or area before and after post-oxidation is reported. Rj is lower by 1.3 to 1.8 times, so EJ, barrier and possibly capacitance changed together.

**Literature.** Bard et al. identify junction-energy fluctuations as one source of QPS-amplitude disorder and stray charges as another [C-002]; they do not link post-oxidation to either.

**Alternatives.** Change of screening length or dielectric environment; change of offset-charge environment (dismissed by expectation only); run-to-run differences.

**Standard practice.** Measure the disorder that is invoked.

**Strongest reading.** Reduced barrier disorder is one hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1.2, Fig. 3; C-002
- **Would settle it:** Statistics of junction resistance across test junctions with and without post-oxidation, and Λ for both.
- **Summary:** Junction-to-junction variation was not measured, and other changes are not excluded.

### D-08: Comparable K0 in Table 2

**Claim (verbatim).** "At small values of ln(w), the calculated bare phase stiffness remains comparable for the two fabrication procedures, despite the clear divergence in the critical-voltage scaling over the same range" (Sec. 3.1.2, p. 12, Table 2)

**Internal evidence.** As for C-07, K0 is fixed by ln w. Some post-oxidised rows nevertheless deviate: K0 = 0.2879 at ln w = -2.3097 equals 0.2882 at -2.4796, and matching them needs Λ between 5.19 and 5.42 instead of 5.50 (rows at -3.08, -2.79, -2.31, -1.95, -1.74).

**Literature.** Not needed.

**Alternatives.** The deviating rows may be transcription errors or use other Λ values.

**Standard practice.** One consistent table of EJ, ECP, w and K0.

**Strongest reading.** No information about device differences.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: Eqs. 1-3, Table 2
- **Would settle it:** Publish EJ, ECP and VC per device.
- **Summary:** Comparable K0 at matched ln w follows from the definitions; several Table 2 rows also break the single K0(w) relation.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
