# Group A: samples and basic transport

### A-01: device architecture

**Check.** The architecture (hexagonal InAs core, EuS on two facets, Al on three facets overlapping on one) is the one the growth description produces (SM p. 1: EuS deposited at about 45° tilt, Al at 27° with rotation) and matches the schematic and SEM of Fig. 1a and Fig. S1. No cross-section image of this device is given, so the facet layout and which facet carries the overlap are inferred, as SM p. 2 ("Shell orientation") says. The same inferred layout is the input to the simulation, which makes it matter for E-01. For the architecture as a statement of how the wire was made, the evidence is ordinary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard architecture, consistent with the growth recipe; the shell orientation is inferred, not imaged.

### A-02: Al etched, EuS left intact in the junction

**Check.** The SEM in Fig. S1b shows the Al shell missing over a segment of about 100 nm, which supports the first half. That the 2 nm EuS layer survives the TMAH etch in the junction is asserted on the strength of "conditions optimized to minimize the impact on the EuS layer" (SM p. 1); a 2 nm layer is not resolved by the SEM, and no cross-section, EDS map or control etch is shown. Transport features that depend on EuS (the hysteretic subgap structure, the phase hysteresis) point to a magnetic element in the device, but they cannot say it lies in the weak link. The strongest reading is that the Al is removed over about 100 nm and that EuS is likely, not shown, to remain. Every conclusion stands as written if it does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a cross-section TEM or EDS image of a junction etched with the same recipe, or an etched control with a nonmagnetic target.
- **Summary:** Al removal is shown; survival of the 2 nm EuS in the weak link is asserted from the process, not imaged.

### A-03: superconducting window of about ±110 mT

**Check.** Fig. 1b,c show a superconducting region bounded near ±110 mT on both sweep directions (my reading ±5 mT from the colour maps), in line with the text. The field is axial and the wire is a 20 nm Al shell, for which an axial critical field of this order is ordinary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly readable in Fig. 1b,c.

### A-04: Δ ≈ 110 μeV from MAR

**Check.** If |V_n| = 2Δ/(en) with Δ = 110 μeV, the orders n = 2, 3, 4, 5 fall at 110, 73, 55 and 44 μV; the markers in Fig. S3a (read to about ±5 μV) sit at those positions, and the fit in Fig. S3b is linear in 1/n with the quoted (110 ± 3) μeV. The independent tunnelling device (Fig. S4c) gives conductance peaks near ±120 μV, a coherence-peak position equal to Δ/e, so the two estimates differ by about 10%. The assignment of orders is an assumption (n = 1 at 220 μV lies outside the plotted window of ±150 μV, and the text concedes extra peaks that deviate from the sequence), but two techniques agree. The tunnelling device is a different wire from the same growth batch, so the comparison supports the scale, not this junction's gap to better than about 10%. "Roughly half the bulk Al gap": about 0.18 meV is the usual bulk value (recollection, unverified here) and the paper's own simulation uses 0.23 meV for the shell (SM Table I), so 110 μeV is 0.5–0.6 of either.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** MAR positions and tunnelling peaks agree to about 10%; the order assignment is an assumption and the quoted error is the fit's alone.

### A-05: reduced gap and hysteretic subgap structure show magnetic proximity

**Claim (verbatim).** "The reduced superconducting gap and hysteretic subgap structure highlight the influence of magnetic proximity on superconducting transport in the hybrid junction." (p. 2)

**Internal evidence.** The gap is 110 μeV against a simulated shell value of 230 μeV and a bulk value near 180 μeV (the simulation's own Table I), and the subgap features change abruptly near ±25 mT in both sweep directions (Fig. 1b,c). Hysteresis in subgap features when sweeping a field that reverses a ferromagnet is a direct sign that the ferromagnet affects the transport. That part is shown.

**Literature.** The paper cites [39, 40] (titles: zero-bias peaks at zero field in ferromagnetic hybrid nanowires; spin-polarized bound states in such islands) for spin-split superconducting states in the same material family; I did not open them in this run, and I rely on the paper's own data here.

**Alternatives.** A reduced gap in a 20 nm epitaxial Al shell has ordinary sources: the shell thickness and disorder, the ex situ Al contact quality (200 nm Al on an Ar-cleaned surface), and the finite-length weak link, where MAR peaks measure an effective gap smaller than the lead gap. The paper offers no comparison with a nonmagnetic junction of the same Al thickness. The reference wire has a 7 nm Al shell, which is not a like-for-like control. The hysteresis near ±25 mT rules out a purely nonmagnetic origin for that feature; it does not isolate the reduction of the gap value.

**Standard practice.** Attribution of a gap reduction to exchange needs a nonmagnetic control with the same Al thickness, or a gap-versus-field study in which the gap recovers when the EuS is demagnetised (P-6, P-7). Neither is shown. The claim is hedged ("highlight the influence"), and nothing downstream rests on the gap value.

**Strongest reading.** The subgap structure is hysteretic in the axial field, which shows that the EuS magnetisation influences the junction's transport; the reduction of the gap value is consistent with, but not isolated to, a magnetic proximity effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 1b,c; Fig. S3; SM Table I
- **Would settle it:** the same MAR analysis on a nonmagnetic InAs/Al junction with 20 nm Al made from the same batch.
- **Summary:** Hysteresis shows magnetic influence; the gap reduction is not separated from shell-thickness and contact effects.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02 (all of B, C, E depend on the junction being the ferromagnetic one)
- Registry changes made in this phase: none
