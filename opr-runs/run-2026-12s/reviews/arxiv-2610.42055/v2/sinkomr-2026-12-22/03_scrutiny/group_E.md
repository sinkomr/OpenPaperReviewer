# Group E

### E-01: detection efficiency 0.9%

**Claim (verbatim).** "The product is 𝜖det ≈ 0.9%" (Sec. 2.4, Eq. (4))

**Internal evidence.** 0.2x0.8x0.6x0.6x0.8x0.2 = 0.0092. Only Q has a citation (a CsI photocathode review, not the tube). The 1 mm entrance slit against a beam of about 1 mm and the pulse-counting acceptance are not in the product.

**Literature.** Other SBO reports give an efficiency with uncertainty or quote power at the crystal exit [C-001, C-002, C-003]. A 5 mm SBO specimen transmits 25.1% at 148.4 nm including reflections [C-003]; if all of that loss were bulk absorption, 1 mm would still transmit 0.251^(1/5) = 0.76 before reflections, against 0.2 here (different crystal and growth, so not decisive).

**Alternatives.** Each factor could move the power up or down.

**Standard practice.** P-10, P-11 depart.

**Strongest reading.** An efficiency good to perhaps a factor of a few (judgement).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, Eq. (4); C-001, C-002, C-003
- **Would settle it:** Measured transmission of this plate and each element, and the calibrated sensitivity of this PMT.
- **Summary:** Most factors are unsourced or unmeasured, notably the 0.2 crystal transmission, and no uncertainty is given.

### E-02: 1.9 nW output

**Claim (verbatim).** "The directly estimated output is 1.9 nW at room temperature" (Abstract; Sec. 3.5; Sec. 4; Conclusion)

**Internal evidence.** Eq. (4) divides by εSBO = 0.2 and Sec. 3.5 says "generated in the crystal". At the exit face: 1.9 x 0.2 = 0.38 nW. Sec. 4 says "delivering an output power of 1.9 nW". N Eγ/εdet = 13e6 x 1.34e-18/0.0092 = 1.9 nW. With the line/slit ratio of 10 (E-04): 1.6 nW.

**Literature.** Other SBO reports quote power at the exit [C-002, C-003], so 1.9 nW is not comparable with them.

**Alternatives.** The exit power does not depend on the unmeasured εSBO.

**Standard practice.** P-2, P-10 depart.

**Strongest reading.** About 0.4 nW at the exit; of order 2 nW generated if 80% is absorbed in the plate; both with large unstated uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (4), Sec. 3.5, Sec. 4; C-002, C-003
- **Would settle it:** A calibrated detector directly behind the crystal, and the plate transmission.
- **Summary:** 1.9 nW is an inferred power inside the crystal; the same numbers give about 0.4 nW leaving it.

### E-03: 4.8 nW at the best temperature

**Claim (verbatim).** "scaling the measured temperature dependence gives an inferred 4.8 nW at the best observed temperature" (Abstract; Sec. 3.5; Sec. 4; Conclusion)

**Internal evidence.** Sec. 3.5 multiplies 1.9 nW by 2.5, which is 6.3e3/2.5e3 (Sec. 3.4). The 2.5e3 value is the first point of Fig. 6(c), near 32 °C, and the trace returns to about that level after cooling (Fig. 6(a)). So the factor is the gain from the unheated start of that scan to its best temperature. It carries over to 1.9 nW only if that power was measured at the same temperature and spot, which is not stated: the abstract says only "room temperature", and the Fig. 6 rates are over 100 times below the 1.1 Mcps used for the power. 4.8 nW is also an inside-crystal value (E-02).

**Literature.** Not needed beyond the paper.

**Alternatives.** The 1.9 nW may already have been taken near an optimum, leaving no gain.

**Standard practice.** P-2, P-14 depart.

**Strongest reading.** In one scan the rate at the best temperature was about 2.5 times that near 32 °C; about 4.8 nW generated is an untested extrapolation from that ratio, not a demonstrated output.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sec. 3.4, Sec. 3.5
- **Would settle it:** Measure the rate at the optimum temperature at the pump power used for 1.9 nW.
- **Summary:** The 2.5 gain from the scan's ~32 °C start is real, but applying it to the power measurement is an untested assumption; 4.8 nW is an extrapolation.

### E-04: integral over peak and photon rate

**Claim (verbatim).** "its integral is about twelve times the peak of the recorded histogram. At the highest pump power the peak reaches 1.1 Mcps, so 13 Mcps of 148.4-nm photons reach the PMT" (Sec. 3.5)

**Internal evidence.** Slit 0.1 mm at 150 mm = 0.038°; sqrt(2π) x 0.152°/0.038° = 10.0. A sum over histogram bins exceeds this if the step is smaller than the slit (step not stated). Eq. (4) contains Q, so N is photoelectrons; photons at the PMT are N/Q ≈ 65e6/s.

**Literature.** Not needed beyond the paper.

**Alternatives.** Distance or slit width may differ by 20%.

**Standard practice.** P-6.

**Strongest reading.** About 11 to 13 Mcps integrated detected rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5, Eq. (4)
- **Would settle it:** State the scan step and integration rule.
- **Summary:** Geometry gives a line/slit ratio of 10, not 12, and 13 Mcps are detected counts, not arriving photons.

### E-05: power in range for absorption spectroscopy

**Claim (verbatim).** "This output power places the source within the range relevant to absorption spectroscopy of the 229 Th isomer in a host crystal [18, 19]" (Sec. 4)

**Internal evidence.** Only power and a nm-scale width bound are given.

**Literature.** A nuclear-clock absorption experiment used up to about 750 pW [C-004]; [18] expects at least 0.3 nW on target from about 0.7 nW after the crystal and relies on a narrow laser [C-001].

**Alternatives.** None.

**Standard practice.** P-2.

**Strongest reading.** Power is of a useful order; suitability depends on linewidth and delivery losses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001, C-004
- **Would settle it:** Linewidth, and power after beam delivery.
- **Summary:** Power is within an order of magnitude of that used elsewhere, but the needed linewidth was not measured.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
