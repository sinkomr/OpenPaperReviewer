# Group D: Long-delay change and lifetimes

### D-01: Enhanced weight persists after hot carriers decay

**Claim (verbatim).** "enhanced occupied-state spectral weight persists for tens of picoseconds after hot carriers decay." (Abstract; p. 5)

**Internal evidence.** Fig. 4(d) and S4(e) show occupied-window weight above the −5 ps reference out to 20–25 ps at high fluence. S4(a–e) also show the unoccupied side: weight reaching 0.4 eV above EF at 0.25 ps has largely gone by 1 ps, and only a weak tail near EF remains at 25 ps. The claim as written is met. One caveat: the −5 ps reference is not the same at all fluences. Read from Fig. 3(c), each curve relative to its value near +0.35 eV, intensity at −0.2 eV over that at −0.03 eV is about 1.0 at the lowest fluences and 2.0 at 1.84 mJ/cm². So something is already changed about 8 µs after the previous pulse, and the paper does not discuss it. This bears on what the signal is (D-02) more than on whether it is there.

**Alternatives.** A component surviving 8 µs, cumulative heating, or pump-induced distortion at negative delay. Fluence-dependent energy correction (S I uses the 25 ps offset for all positive delays).

**Standard practice.** Show the unpumped spectrum and the negative-delay spectrum together (P-8, P-11).

**Strongest reading.** As written, measured against the −5 ps spectrum.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d); paper: Supp. Fig. S4(a–e); paper: Fig. 3(c)
- **Would settle it:** Pump-blocked reference spectra between fluence steps, and unoccupied-state intensity against delay on the same axis.
- **Summary:** Excess occupied weight lasts to 25 ps after most carriers above EF have decayed; the −5 ps reference also changes with fluence, which the paper does not discuss.

### D-02: A transient metastable state is identified

**Claim (verbatim).** "Together, these spectral and dynamical signatures identify a transient metastable electronic state." (Abstract; title)

**Internal evidence.** The evidence is a slow component in integrated occupied weight above a crossover fluence, plus loss of the resolvable gap at 0.1 ps. The paper itself says no single observable identifies a hidden-state analogue and that the gap loss and late reconstruction are not shown to be causally linked (p. 3). A two-component decay does not by itself show metastability (a barrier-separated state).

**Alternatives.** Lattice heating. Order of magnitude, with assumed values: 1.4 mJ/cm² incident, half absorbed within 30 nm (the 1T-TaS2 penetration depth at 800 nm is 22 nm [C-009]) gives about 230 J/cm³; with a heat capacity of about 2 J/(cm³ K) this is a rise of order 100 K or more, cooling on tens of ps to ns by diffusion. Nothing measured excludes it. Cumulative excitation (the −5 ps change noted under D-01) is also open.

**Literature.** Maklar et al. identify the 1T-TaS2 hidden phase by comparing its full spectrum with the ground and high-temperature phases [C-006]; no such comparison is made here.

**Standard practice.** Temperature-dependent reference spectra and a thermal estimate (P-11).

**Strongest reading.** Above about 1.2–1.4 mJ/cm² the photoinduced change in occupied weight has a component lasting tens of ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); paper: Fig. 4(d); paper: p. 3; C-006
- **Would settle it:** Compare the 5–25 ps spectrum with equilibrium spectra at raised temperatures, and vary repetition rate.
- **Summary:** A slowly relaxing spectral change is shown; a distinct metastable state is not separated from slow cooling of a heated lattice or partly melted CDW.

### D-03: Occupied weight from EF to −0.2 eV persists 25 ps

**Claim (verbatim).** "Above Fc, enhanced occupied-state spectral weight from EF to approximately −0.2 eV persists for at least 25 ps [Figs. 3(c) and 3(d)]." (p. 3)

**Check.** S4(e) shows the 25 ps curves above the −5 ps curves from EF to −0.2 eV at high fluence; Fig. 3(d) integrates only −0.18 to −0.08 eV. The reference caveat is in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. S4(e)
- **Summary:** S4(e) shows the 25 ps excess over −5 ps across this range at high fluence.

### D-04: Enhancement emerges for F above Fc

**Claim (verbatim).** "a strong enhancement of the occupied-state spectral weight below EF emerges for F > Fc (Fig. 4(d)), over the same characteristic fluence range as in Fig. 3." (p. 3)

**Check.** In Fig. 3(d) the 0.25–1 ps curves rise steeply between about 0.8 and 1.4 mJ/cm², and in Fig. 4(d) the 1.10 and 1.27 mJ/cm² traces already hold a long-delay offset. It grows through Fc; it does not switch on above it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d); paper: Fig. 4(d)
- **Would settle it:** Describe it as growing from about 1 mJ/cm².
- **Summary:** The enhancement rises smoothly from about 1 mJ/cm², below Fc.

### D-05: Fast recovery is CDW order recovery

**Claim (verbatim).** "While the primary CDW order starts to recover on a picosecond timescale (τfast), a second, much slower relaxation component becomes prominent." (p. 3)

**Check.** τfast comes from the integrated occupied weight, not from the gap or amplitude mode. The two-component shape at high fluence is visible. Identifying the fast part with CDW-order recovery needs gap or mode tracking against delay, which is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,e)
- **Would settle it:** Gap or amplitude-mode frequency against delay on the same timescale.
- **Summary:** Two decay components of an occupied-weight integral are shown; neither is shown to be CDW order.

### D-06: Slow lifetime about 50 ps

**Claim (verbatim).** "This slow component is evidenced by the kink-like behavior appearing between 5 and 10 ps in the integrated spectral-weight kinetics above Fc, and a two-component exponential fit yields a characteristic lifetime of τslow ≈ 50 ps." (p. 3; Fig. 4(e))

**Internal evidence.** Delays end at 20 ps, under half the fitted lifetime. Fitted values are about 58, 41, 53 and 71 ps at 1.27, 1.45, 1.62 and 1.79 mJ/cm², with no monotonic trend. The fit formula, range and offset are not given, so the dependence on an assumed zero baseline cannot be judged. The Fig. 4 caption says two-component fits are used above Fc, yet one is shown at 1.27 mJ/cm².

**Alternatives.** A single decay to a long-lived offset would give the same curves over 20 ps (cf. the −5 ps change, D-01).

**Strongest reading.** A slow component of order tens of ps or longer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,e)
- **Would settle it:** Delays to several hundred ps, with the fit function and offset stated.
- **Summary:** Tens of ps is supported; the value rests on a 20 ps window, spans about 40–70 ps, and includes a fluence below Fc.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-06
- Registry changes made in this phase: none
