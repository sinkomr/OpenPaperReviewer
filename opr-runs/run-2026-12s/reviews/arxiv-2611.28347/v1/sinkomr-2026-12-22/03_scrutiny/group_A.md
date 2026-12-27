# Scrutiny, group A

### A-01: J at 4 mm

**Claim (verbatim).** "At the smallest separation, 𝑑 = 4 mm, 𝐽/2𝜋 = 107.8 MHz, well above 𝜅¯𝑙" (p.2-3)

**Internal evidence.** Fig. 1(b), read at p.3, puts the two 4 mm mode circles at 6.143 and 6.420 GHz (±0.003), a splitting of 277 MHz. With the paper's own Ω = √(Δ² + 4J²) and Δ = 20.2 MHz this gives J/2π = √(277² − 20.2²)/2 = 138 MHz, not 107.8 MHz (which implies 216.5 MHz). Fig. S5(a) also shows a dip near 6.43 GHz; the 4 mm column has a second shallow dip near 6.31 GHz, which would give about 80 MHz, so neither pairing gives 107.8. At 12-18 mm the same formula reproduces Fig. 1(c) from the circles (30, 29, 27, 27 MHz); at 6-10 mm it gives 66, 46, 36 against 59, 42, 34.

**Literature.** None needed.

**Alternatives.** A different estimator may have been used at small d; none is described.

**Standard practice.** P-9, P-13.

**Strongest reading.** J at 4 mm is well above the loaded half-width; its value is about 108-138 MHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 1(c), p.3
- **Would settle it:** The fitted mode frequencies at each d with the formula actually applied.
- **Summary:** Plotted 277 MHz splitting implies J near 138 MHz, not the quoted 107.8 MHz.

### A-02: Tracking modes gives J

**Check.** Valid where two dips are resolved and come from a fit of the coupled response (4-6 mm). The dips of a single port are not exactly eigenfrequencies when modes overlap, and the circles do not reproduce J(d) at 4-10 mm (A-01). The word "directly" holds only as an estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b)-(c), p.3
- **Would settle it:** A global fit of all four S-parameters with J and the ring frequencies free.
- **Summary:** Dip splitting estimates J only where modes are resolved, and does not match Fig. 1(c) at small d.

### A-03: J beyond 10 mm from port dips

**Claim (verbatim).** "values in this range are instead obtained from the dip positions in 𝑆11 , 𝑆22 and the peak positions in 𝑆12 , 𝑆21 ." (p.3)

**Internal evidence.** No procedure, fit or uncertainty is given for combining S11, S22 dips and S12 peaks. J(d) levels off at 26-30 MHz from 12 to 18 mm (29 at 12, 30 at 14 mm) although p.2 says J falls steeply. The 27 MHz at 18 mm follows from a 57 MHz dip offset (6.178 to 6.235 GHz) with Δ = 20.2 MHz. My calculation with Eq. (4) and the paper's κ values shows that for Δ = 20 MHz and J = 27 MHz the S11 and S22 minima are only 36 MHz apart, not 57; a 57 MHz offset arises for example with Δ ≈ 40 and J ≈ 27 MHz, or Δ ≈ 55 and J ≈ 10 MHz. Port-dip offsets therefore do not fix J without the in-situ ring frequencies.

**Literature.** The fitting method cited for bare rings is a single-resonator method [C-005].

**Alternatives.** The offset may be mostly ring detuning in the assembly, including loading by the sphere's rod [C-002]. Peak S12 of about −13 dB at 18 mm does favour a J of some tens of MHz (model: J = 27 gives −16 dB, J = 10 gives −24 dB, uncalibrated reference planes), so a small but non-zero coupling is likely.

**Standard practice.** A simultaneous complex fit of S11, S22 and S21 (P-13) with uncertainties is the usual route.

**Strongest reading.** The rings remain coupled to 18 mm, with J below the loaded linewidth; its value beyond 10 mm is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b)-(c), Fig. S6, p.3; C-002; C-005
- **Would settle it:** Complex fit of the measured S-matrix at each d with ω1, ω2, J as free parameters, and the sphere and rod in place.
- **Summary:** Port-dip offsets with an assumed bare detuning do not determine J where modes overlap.

### A-04: Simulation reproduces J(d)

**Claim (verbatim).** "The measured 𝐽 (𝑑) is reproduced by finite-element simulations of the same geometry" (p.3, S10-11)

**Internal evidence.** Fig. S6 shows the same decay shape, but COMSOL is below experiment at every shared d: about 88 vs 108 MHz at 4 mm, 47 vs 59 at 6, 22 vs 34 at 10, 14 vs 27 at 16-18 (±3 MHz read). Simulated points near 11.5 and 13 mm fall to about zero. Fig. S5(c) places the simulated resonances near 6.28 GHz, the measured ones near 6.2 GHz. The supplement calls the agreement "excellent".

**Literature.** None needed.

**Alternatives.** The simulation uses identical rings, and its double-Lorentzian splitting also becomes unreliable for overlapping modes, so it does not independently validate A-03.

**Standard practice.** P-15.

**Strongest reading.** The simulation reproduces the fall of J with d qualitatively, within a factor of about two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5, Fig. S6, S10
- **Would settle it:** Simulation with the measured geometry and detuning, compared as S-spectra with a stated residual.
- **Summary:** Agreement is qualitative; simulated J is up to about two times lower.

### A-05: Band persists to 18 mm

**Check.** Fig. 3(e) and Fig. S7(r,s) show a transmission band at 18 mm peaking near −13 dB, well above the −31 dB floor of the same panels.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(e), Fig. S7
- **Summary:** Transmission at 18 mm is plainly measured.

### A-06: Bare-ring values

**Claim (verbatim).** "Independent reflection measurements on each bare ring give 𝜔2 /2𝜋 = 6.23 GHz, 𝜅𝑙,2 /2𝜋 = 61.2 MHz" (p.2-3)

**Internal evidence.** The Q values follow from the quoted frequencies and half-widths (6230/(2×61.2) = 51; 6210/(2×62.97) = 49). The bare spectra and fits are not shown and no uncertainties are given. In the assembled pair the sphere-carrying ring 2 has the lower dip (S22 about 6.18 GHz, S11 about 6.23 GHz at 18 mm, Fig. S7), the reverse of the bare ordering 6.23 (ring 2) and 6.21 GHz (ring 1). The Fig. S5 caption says the measured separation spectra are averaged over the field sweep, so the Fig. 1(b) data were apparently taken with the sphere in place.

**Literature.** The sphere's ceramic rod can lower a resonator frequency [C-002]; fit method [C-005].

**Alternatives.** Rod loading, or an exchanged label in the text.

**Standard practice.** P-3.

**Strongest reading.** The numbers are self-consistent bare-fit values, but Δ = +20.2 MHz does not describe the loaded pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2-3, Fig. S7; C-002
- **Would settle it:** Bare and loaded spectra of both rings with fits and uncertainties.
- **Summary:** Values self-consistent but unshown, and the loaded pair has the opposite frequency ordering.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: A-03 requoted to the dip-position method
