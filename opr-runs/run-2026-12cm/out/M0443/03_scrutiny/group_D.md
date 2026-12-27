# Phase 3, group D: thermal limitation

### D-01: Higher contact resistance slows the rise

**Check.** Fig. 4d shows monotonically slower rise from 250 to 4000 mm² K W⁻¹. Cross-check: ρcd for 10 µm Si plus 2 µm PZT is about 22 J m⁻² K⁻¹ (assumed handbook values), so τ = R·C ≈ 22 ms at R = 1000 mm² K W⁻¹, matching the curve's early time constant of about 19 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Curves and a lumped estimate agree.

### D-02: Incomplete relaxation above 1000

**Claim (verbatim).** "Under such conditions, thermal relaxation becomes substantially incomplete for Rth,c > 1000 mm2 K W−1." (p.3)

**Internal evidence.** At 0.05 s the Fig. 4d step (35 °C to about 55–56 °C) is 87% complete at 1000, about 64% at 2000 and 42% at 4000. So "substantially incomplete" holds from about 2000 up at 50 ms of contact, or at 1000 only for contact much shorter than 50 ms, which is unmeasured.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** Contact duration needed (P-15).

**Strongest reading.** Incomplete for R of 2000 or more at a 50 ms contact.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Measure contact duration.
- **Summary:** At 1000 the plotted response is 87% complete at 50 ms.

### D-03: Suppression consistent with R ~ 10³ or higher

**Claim (verbatim).** "The experimentally observed suppression of the pyroelectric response at higher frequencies is consistent with the transient thermal response calculated for Rth,c on the order of 103 mm2 K W−1 or higher." (p.3)

**Internal evidence.** No predicted current against frequency is plotted over the data. A single heating step is compared by eye. For alternating contacts of duration t_c, excursion/ΔT = tanh(t_c/2τ): a ratio of 0.24 at 10 Hz needs τ ≈ 100 ms (R ≈ 4700) for t_c = 50 ms, or τ ≈ 20 ms (R ≈ 950) for t_c = 10 ms.

**Literature.** No outside source needed.

**Alternatives.** R and contact duration are degenerate; other suppression (partial contact, smaller ΔT at the pad) is possible.

**Standard practice.** Fit a periodic simulation to the frequency sweep (P-16).

**Strongest reading.** Some R ≥ about 10³ with a plausible contact time can reproduce the size of the suppression.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4d
- **Would settle it:** Periodic-contact simulation overlaid on corrected data.
- **Summary:** Qualitative only; contact time and R are degenerate.

### D-04: Interface heat transfer is a key limit

**Claim (verbatim).** "we identify heat transfer across the dynamic contact interface as a key factor limiting high-frequency operation." (Introduction, p.2)

**Internal evidence.** Suppression relative to Eq. (2) is real (C-04), and interface resistance dominates the thermal time constant of so thin a stack (D-01). But Rth,c is a free parameter, not measured; contact duration, stroke and whether contact occurs at each frequency are not measured; and no quantitative fit is made.

**Literature.** [4] (abstract) also identifies contact conductance as central in a model of a contact-cycled cantilever [C-004].

**Alternatives.** Incomplete or shortened contact at high drive frequency; pad temperature swing smaller than the thermistor ΔT; separation error (B-01). A fit to Fig. 4a gives a red/black phase of about 30° (roughly 40° for the difference), which a single-pole model would put at τ ≈ 27 ms, while the 5 Hz amplitude ratio (≈0.33) would need τ ≈ 90 ms. This assumes common timing of the traces. A single pole does not describe switched contact, so this is only a weak hint of a further factor.

**Standard practice.** An independent measurement of R or of the pad temperature against frequency (P-8, P-14, P-15).

**Strongest reading.** Interfacial heat transfer is a physically plausible, probably important, limit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4d; C-004
- **Would settle it:** Measure pad temperature or contact duration against frequency, or vary the interface (e.g. a compliant coating) and show the roll-off moves.
- **Summary:** Plausible, but not isolated from contact kinematics or measured.

### D-05: Better contact is essential for more power

**Claim (verbatim).** "improving the dynamic thermal contact is essential for maintaining a sufficient temperature excursion in each cycle and further increasing the output power at high frequencies." (p.3)

**Internal evidence.** A design recommendation from D-04. Output power is not measured.

**Literature.** No outside source needed.

**Alternatives.** Longer contact or lower thermal mass could also raise the excursion.

**Standard practice.** Test by changing the interface.

**Strongest reading.** Better contact would be expected to help if D-04 holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4d
- **Would settle it:** Device with modified contact surface.
- **Summary:** Reasonable expectation, not shown to be the only route.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
