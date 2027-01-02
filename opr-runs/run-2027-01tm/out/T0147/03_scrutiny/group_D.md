# Group D: Interferometric parity and lifetime

### D-01: h/2e bimodality

**Claim (verbatim).** "By controllably switching the wire parity, we observe h/2e-periodic bimodal shifts in the quantum capacitance of a quantum dot coupled to the hybrid nanowire in an interference loop." (Abstract; Sec. 4, Fig. 6(b,c))

**Assessment (evidence, literature, alternatives, standard practice).** The resonant row of Fig. 6(b) has four maxima, near -1.8, -0.65, +0.55 and +1.65 mT. A sinusoidal fit to the row (marker pixels masked) gives a period of about 1.17 mT, against 1.0 ± 0.3 mT for h/2e and about 2 mT for h/e. The 10 µs traces show two levels following the square wave at the maximum and none at the minimum, which is a built-in null against direct pick-up from the QD4 pulse (P-3, P-16). Checklist: P-3, P-16.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(b,c)
- **Summary:** Injection-driven switching appears at resonance with a period of about 1.2 mT, matching h/2e within the stated loop-area uncertainty.

### D-02: ~20 s switching time

**Claim (verbatim).** "Further time-resolved measurements reveal a characteristic parity switching time of ∼ 20 s with some instances reaching minute-scale." (Abstract; Sec. 4, Fig. 6(d,e))

**Assessment (evidence, literature, alternatives, standard practice).** Fig. 6(e), read bin by bin (323 of 324 counts recovered, total about 8.8 × 10^3 s), has mean dwell about 27 s, median about 14 s and longest about 145 s, so '∼20 s' with minute-scale events is right in order. The levels (about 60 and 520 aF) are comparable to the pulsed-injection contrast. Any parity flip should move C_Q between them, so if some switches had another cause the parity lifetime would be longer still.

Not shown: a long trace at the minimum-visibility flux with injection off, which would tie the slow signal to flux (P-3); the field and temperature of the run (P-15). These are notes, since a slow charge fluctuator would not shorten the inferred lifetime. Checklist: P-3, P-6, P-15.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(d,e)
- **Summary:** Two-level switching on a tens-of-seconds scale at a parity-sensitive point; dwell times up to about 145 s.

### D-03: Single exponential

**Claim (verbatim).** "The data are consistent with a single exponential distribution, as expected for a homogeneous Poisson process due to high-energy quasiparticle poisoning." (Sec. 4, p. 8, Fig. 6(e))

**Assessment (evidence, literature, alternatives, standard practice).** Bars of Fig. 6(e), bin width about 4.88 s (from the axis ticks), were read from the embedded raster. Against τ = 22 s with N = 323: above 68 s there are 36 dwells against 14.5 expected; above 98 s, 17 against 3.8. Pearson χ² = 68 for 13 degrees of freedom (bins pooled to expected ≥ 5). The best single exponential (τ = 27 s) still gives χ² = 44 for 16 degrees of freedom (p about 2 × 10^-4). A two-exponential mixture (about 29% at 6 s, 71% at 36 s) raises ln L by about 14 for two extra parameters. The excess is visible by eye above the fit line. The first bin is also high (81 counts); leaving it out, a single exponential with τ ≈ 30 s is marginally compatible (χ² = 24 for 15, p ≈ 0.07), so short false switches could explain part of the misfit. Rate variation between the nine traces or gate settings, or a second process, would give this shape; the paper does not separate them. So the data as plotted do not support a single homogeneous Poisson process. The tens-of-seconds scale (Fig. 6(d,e); Sec. 5, p. 8) does not depend on it. Checklist: P-12, P-15.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(e)
- **Would settle it:** Per-trace mean dwell times and a goodness-of-fit test on the unbinned intervals.
- **Summary:** The plotted histogram does not fit one exponential; the tens-of-seconds lifetime is unaffected.

### D-04: τ_Z = 22 ± 1 s

**Claim (verbatim).** "We extract a characteristic parity lifetime and corresponding fit uncertainty of τZ = 22 ± 1 s by performing an exponential fit on the measured dwell time distribution" (Sec. 4, p. 8, Fig. 6(e))

**Assessment (evidence, literature, alternatives, standard practice).** The plotted line gives about 22 s, but the mean of the binned dwells is about 27 s and depends on the weighting of the tail. For 324 intervals even a pure exponential has a statistical error of τ/√N ≈ 1.2 s at 22 s (1.5 s at 27 s). Censoring of first and last intervals, trace-to-trace spread and threshold choice are not included. The order of magnitude stands. Checklist: P-2, P-12, P-15.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(e)
- **Would settle it:** Quote the mean or a mixture fit with a between-trace uncertainty, and state the censoring treatment.
- **Summary:** Mean dwell is about 27 s; ±1 s is the fit error of a model the data reject.

### D-05: Majorana parity lifetime

**Claim (verbatim).** "we observe Majorana parity lifetimes exceeding 20 s" (Sec. 5, p. 8)

**Assessment (evidence, literature, alternatives, standard practice).** The tetron wire was tuned only by rf spectroscopy. Sec. 3 says the model state 'may be present as part of a trivial or topological phase', and [61] [C-003] states that this interferometric measurement by itself does not unequivocally distinguish Majorana modes from fine-tuned trivial Andreev states. The TGP data of Fig. 3 are from a different test wire (and see B-03). Small E_M and signal at both ends (Figs. 4–5) are compatible with Majorana modes but do not exclude trivial states. Established: a Z-parity lifetime of tens of seconds at one operating point of one wire. Checklist: P-4, P-6.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, Sec. 4; C-003
- **Would settle it:** TGP or an equivalent discriminating test on the measured device, or X-loop measurements with E_M scaling.
- **Summary:** A long parity lifetime of a low-energy state is shown; that the state is Majorana is not.

### D-06: Driven switching

**Check.** The 2 ms square-wave response is present at the star and absent at the circle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 2 ms square-wave response is present at the star and absent at the circle.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
