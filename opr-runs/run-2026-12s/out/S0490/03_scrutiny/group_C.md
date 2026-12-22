# Group C: Kramers-Kronig analysis of the data

Recomputation used in this group (method in `05_methods.md`): the Im σxy curves of Fig. 1c, f (B = 3 T) were digitized and (2/π)∫|Im σxy|/ω dω evaluated from 0.31 to 2.29 THz.

### C-01: high-frequency part is unimportant

**Claim (verbatim).** "contributions at high frequencies are suppressed by the 1/ω factor in the integral. The low-frequency part of the spectrum, on the other hand gives a much larger contribution." (p. 3)

**Internal evidence.** The weighting follows from Eq. (1). But the resonance itself moves to about 2.1 THz at 5 T, close to the stated 2.5 THz limit. For a Drude resonance with the quoted widths (my calculation), cutting at 2.5 THz lowers the integral by about 0.12 e²/h (9%) at 5 T for the lower-mobility sample and 0.03 at 3 T.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Extrapolate both ends or state their weight (P-16).

**Strongest reading.** Suppression holds well above the resonance, not for the resonance's own tail at high field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 1b
- **Would settle it:** the KK result with and without a fitted high-frequency tail.
- **Summary:** At high field the neglected tail is not negligible.

### C-02: windowed KK integral does not reproduce the DC plateaus

**Claim (verbatim).** "Although it largely overlaps with the semiclassical σclassxy, it does not reproduce the plateaus actually observed in DC transport." (p. 3)

**Internal evidence.** Integrating the 3 T curves of Fig. 1c, f from 0.31 to 2.29 THz gives 2.1 (lower mobility, green point 2.2) and 1.8 to 2.1 (higher mobility, green 2.03; the range is the treatment of the small positive values above 1.5 THz), so the window integral is reproduced within reading accuracy. In Fig. 3a the green points slope through the DC plateau (2.2 at 3.0 T, 1.85 at 4.0 T) with no flat region. In Fig. 3b they are flat near 2.0 from 3.0 to 3.5 T and coincide with the DC plateau there; they miss its low-field part (2.4 at 2.6–2.8 T against about 2.05).

The quantity plotted is the integral over 0.3–2.5 THz, as the Fig. 3 caption and p. 3 state. The omitted range is not negligible: continuing Im σxy linearly to zero below 0.31 THz adds about 0.32 e²/h at 3 T and 0.75 at 2 T in the lower-mobility sample. Such a smooth continuation does not restore a plateau: at 3 T it moves the value from about 2.2 to about 2.5, away from the DC 2.05. A Drude resonance with the quoted width, cut to the same window, is 0.14 below its own DC value at 3 T and 0.38 at 2 T. The close overlap of the green points with the semiclassical line therefore does not show what the data's full integral would be. The paper claims no more than that the window integral misses the plateaus and that the range below 0.3 THz must matter.

**Literature.** Not needed.

**Alternatives.** (i) The departures from DC come from the omitted range, whose form is unknown; the paper says so (p. 3). (ii) Reading error, about ±0.1.

**Standard practice.** State extrapolations and vary the limits (P-11, P-16); the paper gives only the range. The dashed line is said to rest on the "extracted carrier density" (Fig. 3 caption) and on "fitted Drude parameters" (p. 3).

**Strongest reading.** The 0.3–2.5 THz integral has no plateau in the lower-mobility sample, and reproduces only the upper part of the DC plateau in the higher-mobility one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 1c, f, p. 3; own recomputation
- **Would settle it:** green points recomputed with stated low- and high-frequency extrapolations.
- **Summary:** Holds for the stated window; in the higher-mobility sample the upper part of the DC plateau is matched.

### C-03: the 0–0.3 THz range must matter

**Claim (verbatim).** "the missing low frequency 0–0.3 THz range must be crucial for recovering the DC quantum Hall response via a KK transform." (p. 3)

**Internal evidence.** Re σxy(0.3 THz) measured at 3 T is about 2.5 e²/h and DC about 2.05, so the response must change below 0.3 THz. A smooth continuation of the measured Im σxy (C-02) gives about 2.4–2.5; reaching the DC value needs a net 0–0.31 THz contribution near −0.1 to zero instead of about +0.3.

**Literature.** Consistent with Eq. (1).

**Alternatives.** A systematic error in the DC or THz calibration of order 20% would weaken the argument; no calibration check is reported (P-14).

**Standard practice.** As above.

**Strongest reading.** As written: the unmeasured range decides the DC value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from KK and the measured 0.3 THz values.

### C-04: Arakawa et al. and the sign change

**Claim (verbatim).** "Arakawa et al. measured the dynamical Hall conductivity in the microwave regime and observed an oscillatory Im[σxy] that changes sign across the center of each Landau level [17]." (p. 3)

**Internal evidence.** Citation only.

**Literature.** The abstract of [17] reports periodic structures in the imaginary parts of σxx and σxy, scaled by filling factor and attributed to intra-Landau-level transitions between orbital angular momenta [C-001]. The abstract does not mention a sign change; the full text was not reached. Yoshioka's abstract concerns bound states around an impurity [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Periodic low-frequency Hall absorption was reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001 (abstract only)
- **Would settle it:** the Hall data in the full text of [17].
- **Summary:** Sign change not stated in the abstract; full text not available.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
