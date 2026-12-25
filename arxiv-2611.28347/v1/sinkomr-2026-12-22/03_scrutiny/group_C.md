# Scrutiny, group C

### C-01: Magnon seen from ring 1

**Claim (verbatim).** "The magnon appears clearly in the reflection from ring 1 [Fig. 3(b),(d)], even though ring 1 carries no magnetic material." (p.6)

**Internal evidence.** Figs. 3(b),(d) and the S11 column of Fig. S7 show the field-dependent magnon line in the reflection of ring 1, which carries no sphere, at 4-18 mm.

**Literature.** Consistent with coupled-mode expectation; no outside source needed.

**Alternatives.** Ring 1's own near field reaching the sphere (possible at 4 mm, unlikely at 18 mm) or feed leakage. Either would still be wireless readout from ring 1. A run with ring 1 removed or detuned was not reported.

**Standard practice.** P-5: a detuned-ring control would be good to have, not required for the observation.

**Strongest reading.** The magnon resonance is visible in ring 1 reflection across the measured separations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. S7
- **Summary:** Magnon line directly visible in reflection of the sphere-free ring.

### C-02: Mode migrates with its ring

**Claim (verbatim).** "since ring 2 is the lower in frequency, the lower mode comes to reside increasingly in ring 2 and the upper mode in ring 1" (p.6)

**Internal evidence.** In the assembled pair the ordering the sentence states is measured: at 18 mm the S11 (ring 1) dip is at 6.231 GHz and the S22 (ring 2) dip at 6.177 GHz (Fig. S7(q),(t), read from the colour maps), matching the two circles of Fig. 1(b). Each mode is then seen mainly from its own ring. The bare values on p.2-3 (ring 2 at 6.23, ring 1 at 6.21 GHz) give the opposite order and the paper does not explain the change; that inconsistency is counted under A-06.

**Literature.** Hybrid-mode couplings (gu ± gl)/√2 [C-002].

**Alternatives.** Loading by the sphere's rod could reverse the bare ordering [C-002].

**Standard practice.** P-8: the in-situ frequencies should be stated.

**Strongest reading.** As written, for the assembled pair.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.6, Fig. 1(b), Fig. S7(q),(t); C-002
- **Summary:** Spectra of the assembled pair show ring 2 lower and each mode in its own ring at 18 mm.

### C-03: Mode couplings 17.0-18.5 and 13.5-12.0 MHz

**Claim (verbatim).** "in the reflection of ring 1, the coupling to the lower mode rises from 17.0 to 18.5 MHz between 𝑑 = 4 and 12 mm, while that to the upper mode falls from 13.5 to 12.0 MHz" (p.6)

**Internal evidence.** No fit, data points, procedure or uncertainty are shown. Upper-mode 12.0 MHz at 12 mm is quoted although that crossing is said to be unresolved beyond about 10 mm (p.7). Changes of 1.5 MHz are small against linewidths of order 60 MHz. My calculation from Eq. (4) with Δ = 20.2 MHz (ring 2 lower) and g0 = 21.8 MHz predicts lower 16.1 to 17.8 and upper 14.7 to 12.6 MHz, close to the quoted values, and 17.0² + 13.5² ≈ 18.5² + 12.0² ≈ 471-486 MHz² agrees with g0² = 475.

**Literature.** None needed.

**Alternatives.** The agreement with the two-mode sum rule may reflect the model used in extraction, which is unstated.

**Standard practice.** P-2, P-3.

**Strongest reading.** The model predicts a redistribution of this sign and size; the quoted values are compatible with it but not demonstrated as independent measurements.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6-7
- **Would settle it:** The crossing fits at each d with residuals and uncertainties.
- **Summary:** Quoted mode couplings have no shown extraction or uncertainty.

### C-04: Upper crossing lost beyond 10 mm

**Check.** Fig. S7(q) at 18 mm shows a single band and crossing in S11; the dips at 10 mm are weak. It conflicts with quoting an upper coupling at 12 mm (C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, p.7
- **Summary:** Upper feature is not seen at 18 mm.

### C-05: Transmission coupling 15.5 to 19.5 MHz

**Claim (verbatim).** "its coupling to it rises from 15.5 to 19.5 MHz between 4 and 12 mm" (p.6)

**Internal evidence.** Only the two endpoint numbers are given: no fit, data, model for a coupling to a "single transmission band", or uncertainty. Fig. 3(c),(e) show 6 and 18 mm, not the 4 and 12 mm quoted.

**Literature.** None.

**Alternatives.** An effective splitting read from an overlapping band changes with band shape as J falls, without a change in any coupling.

**Standard practice.** P-2, P-3, P-13.

**Strongest reading.** The magnon feature in transmission is visible at all d; these coupling values are not established. The conclusion that the interaction with the transmitted signal grows with separation rests also on the measured modulation at 6 and 18 mm (Fig. 4, p.7; D-01), so it survives without them. Not marked headline.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6
- **Would settle it:** Define the fitted quantity and show the fits at each d.
- **Summary:** Endpoint values asserted with no extraction shown.

### C-06: Asymmetry from lossy coupling

**Check.** The dissipative Jd in Fig. S8, set by hand, gives asymmetry; ring detuning also does, and the S8 model omits it. The attribution is plausible, not unique.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6, S12-13
- **Would settle it:** Fit with both detuning and Jd free.
- **Summary:** Dissipative coupling is one of two candidate causes not separated.

### C-07: Ring 2 needs no wire

**Check.** Stated "in principle". The rings in Fig. 3(a) both have feeds and S11 was part of a full two-port scattering matrix, so ring 2 was presumably terminated by the analyser port, which sets part of its linewidth. No unconnected-ring measurement is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7, p.9, Fig. 3(a)
- **Would settle it:** S11 with ring 2's feed open or with an unfed ring.
- **Summary:** Operation with an unfed ring 2 was not measured.

### C-08: Transmission gives higher contrast

**Check.** Figs. S7 and 4 show the magnon line with much larger dB excursion in transmission than in reflection at 18 mm; no contrast or noise metric is defined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, Fig. 4
- **Summary:** Visibly larger dB excursion in transmission.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: D-07 and C-05 set to headline no; D-07 narrowed to the delay
