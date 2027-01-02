# Scrutiny: group B, The long-lived excitation

### B-01: Long-lived excitation exists

**Claim (verbatim).** "We observe long-lived spin-valley excitations that barely decay within the full delay range of 10 μs, indicating a remarkable lifetime of at least tens of microseconds" (Results, p.5; Fig. 1g)

**Internal evidence.** Fig. 2e: the D = -6 mV/nm, 2.5 K trace levels at 0.55 to 0.6 out to 9 µs. The level survives to the next pulse (ED Fig. 9a), which independently requires τ of at least tens of µs. The sign reversal with polarizer angle (A-03) makes it magnetic. Seen in D2 and, more weakly, D3 (ED Fig. 6).

**Literature.** Nothing needed.

**Alternatives.** Slow heating would not reverse sign with polarizer angle in this way and is not expected to switch off between D = -6 and 60 mV/nm at equal fluence. A persistent switched patch that the 100 mT field does not erase is itself a long-lived magnetic state and is compatible with the sentence.

**Standard practice.** The delay window is shorter than the lifetime; the paper says so and adds a modulation test (P-16).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e; Extended Data Fig. 9a,c
- **Summary:** Flat traces plus a non-zero pre-pulse level require a lifetime well beyond 10 µs.

### B-02: Lower bound 50 µs

**Claim (verbatim).** "which indicate a lifetime of at least 50 μs" (Methods, Estimation of the chiral domain wall lifetime; Extended Data Fig. 9b)

**Internal evidence.** I read the seven points in ED Fig. 9b (3 to 9 µs: 0.945, 1.00, 0.99, 0.945, 0.97, 0.895, 0.915; ±0.01) and fitted ln A against t: rate 0.012 ± 0.006 µs⁻¹, so τ ≈ 80 µs, about 40 µs to unbounded at two standard errors. The data are normalized to their largest point and compared with curves that start at 1 at t = 0, which is a choice. The accumulated-pulse 'simulation' is algebraically just exp(−t/τ).

**Literature.** Nothing needed.

**Alternatives.** Chopper-period drift can flatten or tilt a 10% trend.

**Standard practice.** No fit interval is given (P-5).

**Strongest reading.** τ of a few tens of µs or more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 9b
- **Would settle it:** A fit with its confidence interval, or a delay window of 100 µs or more.
- **Summary:** The plotted points allow about 40 µs at two standard errors; the bound rests on the chosen normalization.

### B-03: Upper bound

**Claim (verbatim).** "This sets an upper limit of a few hundred μs on the lifetime." (Methods, lifetime estimate; Extended Data Fig. 9c)

**Internal evidence.** A first-order response 1/√(1+(2πfτ)²) at f = 280 Hz is 0.98 for τ = 100 µs and 0.88 for 300 µs. The points are flat within about ±10%, so τ above about 300 µs is disfavoured. The text's 'faster than 1 kHz' is stronger than data ending near 280 Hz can show (the 1 kHz curve falls only a few percent there), but the quoted 'few hundred µs' holds.

**Literature.** Nothing needed.

**Alternatives.** Camera and chopper synchronization effects at higher frequency are not described.

**Standard practice.** P-16.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 9c
- **Summary:** A first-order response flat to 280 Hz implies τ below about 0.3 ms.

### B-04: D window of the long-lived state

**Claim (verbatim).** "it only appears at displacement field range of -60 mV/nm < D < 40 mV/nm (white dashed line in Fig. 1g), which is substantially smaller than the range of SVP states" (Results, p.5; Fig. 1g)

**Internal evidence.** Fig. 1g and ED Fig. 5j show plateaus for D between about -60 and 40 mV/nm and decay outside; the SVP range is -120 to 140 mV/nm. The edges are graded (D = 34 mV/nm sits at an intermediate level). D2 shows a similar narrowing (ED Fig. 6f).

**Literature.** An optical switching study on the same device reports helicity reversal only for -90 to 40 mV/nm, narrower than the ferromagnetic range [C-005].

**Alternatives.** Signal-to-noise falls at high |D|, which the caption states; the fast decay outside the window is still visible.

**Standard practice.** P-3.

**Strongest reading.** As written, with soft edges.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1g; Extended Data Fig. 5j
- **Summary:** Traces inside the window hold a plateau; those outside decay.

### B-05: Metastable below 3.7 K, survives reverse field

**Claim (verbatim).** "We observe a metastable spin-valley excitation in the QAH magnet below T ~ 3.7 K that survives reverse magnetic field several times larger than the saturation field." (Abstract)

**Internal evidence.** Fig. 3e,g: the long-lived component is present at 200 mT, about four times the quoted 50 mT saturation field, though its amplitude falls from 0.44 (60 mT) to 0.04 (200 mT). It disappears between 3.5 and 4.1 K depending on field (Fig. 4d), consistent with 'T ~ 3.7 K'.

**Literature.** Nothing needed.

**Alternatives.** A strongly pinned reversed domain can also survive fields above the macroscopic coercive field; that bears on identity (D-01), not on this observation.

**Standard practice.** Field sweep with the opposite sign as a null is shown (P-3). Shown for D1 only.

**Strongest reading.** As written, for device D1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,e,g; Fig. 4d
- **Summary:** Long-lived signal persists at 200 mT and vanishes near 3.5 to 4 K.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-05
- Registry changes made in this phase: none
