# Group F: Projections

### F-01: near-unit transmission efficiency

**Claim (verbatim).** "By optimizing the design of the pickup coil, it is possible to achieve a near-unit transmission efficiency." (p. 4)

**Internal evidence.** No design is given. η = M_in/(L_p + L_in). For a given SQUID, M_in = c√L_in with c = 1.5 nH/√1.5 nH = 1.22 √nH. η√L_p is largest at L_in = L_p, giving field-to-flux A c/(2√L_p). For L_p = 18 nH this is A × 0.144, only 1.9 times the present A × 0.077. Adding pickup turns N scales flux by N and L_p by N², leaving this maximum unchanged.

**Literature.** Circuit theory; no source needed.

**Alternatives.** A different SQUID with a much larger loop inductance, or a different pickup geometry, changes c or L_p; the SQUID noise then changes too. With L_p held at 18 nH, η near 1 needs M_in ≈ L_p + L_in, which with M_in² ≤ L_in L_SQ requires L_SQ ≥ 4 L_p = 72 nH. The other route the sentence allows, a pickup coil with L_p well below L_in = 1.5 nH, would give η near 1 literally; no coil of 0.8 cm² around the rods with so small an inductance is shown, and shrinking the coil instead would lower the collected flux ηA.

**Standard practice.** An inductance-matching calculation (P-22).

**Strongest reading.** About a two-fold gain in field sensitivity from matching the input coil to the present pickup coil; more needs a new pickup design that keeps the area at far lower inductance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, p. 3
- **Would settle it:** A circuit design with SQUID inductance and noise that reaches the claimed coupling.
- **Summary:** No design is shown; matching to the present pickup coil gives only about 14 %.

### F-02: several thousand times better

**Claim (verbatim).** "With these parameters and 1-year data accumulation, the constraints are expected to be improved by several thousand times" (pp. 4–5)

**Internal evidence.** No formula is given. The dashed line (about 7e-14) is 5700 below the floor. This equals 13 (η: 0.077 → 1) × 100 (N2, linear) × 10^{1/4} (N3) × 36.5^{1/4} (time) = 5700, so the curve appears to assume signal linear in N2 with unchanged noise (my reconstruction).

Two limits apply. (i) N2 sensors on one SQUID add inductance as well as flux; with matching, the amplitude gain is at best √N2 = 10, and η gains about 1.9 (F-01). Then 1.9 × 10 × 1.8 × 2.5 ≈ 80. Even fully coherent combination of all 1000 sensors gives 1.9 × 32 × 2.5 ≈ 150. Granting η = 1 through a new pickup coil (13 in place of 1.9) gives 13 × 10 × 1.8 × 2.5 ≈ 600, still short of several thousand. (ii) The simulated ferrite noise in Fig. 10 is only about 10–14 times below the present floor; a single sensor cannot gain more than that from better readout.

**Literature.** Not needed.

**Alternatives.** Larger rods, larger pickup area, lower-noise SQUIDs or a lower-loss core would add gain; none is in the stated parameters.

**Standard practice.** A scaling formula with noise sources (P-22).

**Strongest reading.** Two to three orders of magnitude for the stated numbers of sensors and time: about two with the present sensor, SQUID and pickup coil, under three even if η reached 1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** F-01
- **Basis:** paper: Figs. 4, 10
- **Would settle it:** The projection formula with inductances and the ferrite noise floor.
- **Summary:** The curve needs linear N2 scaling and near-unit coupling, neither shown.

### F-03: more than four orders of magnitude

**Claim (verbatim).** "In the future, an improvement on the constraints of more than 4 orders of magnitude is foreseeable through arrays of superconductor-spin hybrid magnetometers with optimized designs." (Abstract)

**Internal evidence.** The body says "several thousand times" (p. 5) and Fig. 4's projected line is about 5700 below the floor: 3.8 orders (3.6–3.9 with reading error). The summary and the Fig. 4 caption repeat "more than 4 orders". 10^4 is not reached by the paper's own figure.

**Literature.** Not needed.

**Alternatives.** In Fig. 4b the ratio of the floor to the dashed line is 3.7 to 3.9 orders across the band; only narrow spikes exceed 4, which is not the stated comparison.

**Standard practice.** Abstract matches results (P-12, P-14).

**Strongest reading.** Arrays can improve the limit; see F-02 for the size.

- **Headline:** no (an outlook sentence: neither the title nor the measured results in the abstract depend on it; settled when the verdict was given)
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Depends on:** F-02
- **Basis:** paper: p. 5, Fig. 4
- **Would settle it:** A projection whose curve and text agree.
- **Summary:** The paper's own curve gives under four orders, and its assumptions are not shown.

### F-04: demonstrates potential

**Check.** A working device with a sub-100 aT/√Hz floor in part of the band and a new limit among dark-matter searches supports a statement of potential.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The demonstration itself shows potential.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
