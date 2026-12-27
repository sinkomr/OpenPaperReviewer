# Group D

### D-01: Broader 10 K MR in rough device

**Check.** 300 dpi crop of Fig. 3: peak positions about -28/+24 mT (rough) and ±12 mT (smooth). S1 smooth devices (30, 35 nm) peak near ±17 and ±22 mT, so thickness also moves them; the matched 20 nm pair supports the comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,d
- **Summary:** Peaks sit near -28/+24 mT in the rough device and ±12 mT in the smooth one.

### D-02: Smooth devices have flat R(T)

**Check.** S1 shows two devices flat to 2 K; Fig. 4a shows a 2 K level near 0.07 Ω for a third. "All devices" has no count (P-8). The residual resistance is nonzero and unexplained, which does not affect flatness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S1a,c
- **Summary:** The shown smooth devices are flat below about 6 K at 0.07-0.08 Ω.

### D-03: No response in smooth devices

**Check.** Fig. 4a,b and S1b,d show no switching at 2 K; residual scatter is about 0.2-2 mΩ, far below the 0.2-0.4 Ω rough-device signal. The number of smooth devices measured is not stated (P-8). The abstract's wording "within measurement resolutions" matches.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a,b, S1b,d
- **Summary:** The three smooth devices shown have featureless 2 K MR to within about 2 mΩ.

### D-04: Opposite switching on the two sweeps

**Check.** Fig. 4a: forward jumps up near +40 mT, reverse drops near -50 mT; ΔR returns to zero at large field (Fig. 4b). Also seen in S2c. The field-odd slope of about 1.7 Ω/T in both rough sweeps is not explained (Topic 1), but it cancels between sweeps. Measurement current and repeats are not given.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a,b, S2c
- **Summary:** Forward and reverse sweeps of rough devices differ by up to 0.42 Ω between about -50 and +40 mT and jump in opposite senses.

### D-05: Signature of a spin valve

**Claim (verbatim).** "which is a clear signature of a spin valve behavior." (p. 4)

**Internal evidence.** Hysteretic ΔR in a single-ferromagnet device (Fig. 4a,b). ΔR is 0.2-0.4 Ω on a device resistance of 0.02-0.67 Ω, and S2d has negative side lobes that a two-state valve does not give.

**Literature.** Stray dipolar fields from domains are a recognized source of hysteretic superconducting response that must be excluded before claiming triplet effects [C-005].

**Alternatives.** In a resistive superconducting state, resistance follows the local field: stray fields and pinned vortices from the Ni (and Nb flux trapping) give history-dependent R that depends on roughness. Current-polarity dependence also arises from nonreciprocal (diode-like) critical current, which [34] reports in Pt junctions, or from thermoelectric voltages under Joule heating. None is tested.

**Standard practice.** P-3, P-4, P-10.

**Strongest reading.** The rough devices show a resistance that depends on magnetic history and on current polarity. It behaves like a valve in the operational sense.

The operational narrower statement stands, so Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, S2; C-005
- **Would settle it:** Rough-device controls without Ni and without Pt, current-magnitude dependence, field-angle dependence, and a Ni switching probe on the same device.
- **Summary:** A magnetization-history-dependent resistance is shown; a spin-valve mechanism is one of several that produce it.

### D-06: Switching concurrent with Ni reversal

**Claim (verbatim).** "Clearly, the rough interface device has a significant resistance switching concurrent with the switching field of the Ni layer." (p. 4)

**Internal evidence.** Fig. 4a jumps near -50/+40 mT against 10 K peaks near -28/+24 mT in Fig. 3b (whether the same device is not stated). S2c (20 nm) switches near -32/+28 mT, near its 10 K peaks of about -40/+30 mT. S2d (40 nm) has a plateau between about ±15 mT and lobes at about ±(30-45) mT against 10 K peaks near -40/+30 mT. Reading uncertainty about ±5 mT.

**Literature.** Coercivity can change between 10 K and 2 K, especially with superconducting electrodes screening the field; this is not measured.

**Alternatives.** Flux-related fields could set the transition, not the Ni coercivity.

**Standard practice.** P-7.

**Strongest reading.** Some transitions fall in the field range where the Ni reverses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 4a, S2b,d
- **Would settle it:** M(H) or AMR of the same device at 2 K alongside ΔR.
- **Summary:** The 2 K transition fields do not all match the 10 K Ni reversal: the 40 nm device plateau ends near ±15 mT, its 10 K peaks lie near -40/+30 mT.

### D-07: Sign reverses with bias current

**Check.** Fig. 4d: +0.42 and -0.31 Ω at 2 K; S2c: +0.27 and -0.13 Ω. The sign reversal is shown; the unequal size is not discussed and points to a polarity-even part (P-9). The paper's preceding sentence, which gives the cause (a reversed Pt spin moment), is judged under C-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4d, S2c
- **Summary:** ΔR changes sign with current polarity in both traces shown; its size differs by 25-50 percent.

### D-08: Reproducible across devices and thicknesses

**Claim (verbatim).** "This same general feature was reproducible in multiple devices across various thicknesses of Ni layer as shown in the supplementary Fig S2(c) and (d)." (p. 4)

**Internal evidence.** S2c (20 nm) shows both polarities. S2d (40 nm) shows only +I although its caption says positive and negative. S2d also has negative lobes of -0.12 Ω flanking a +0.22 Ω plateau, unlike Fig. 4.

**Literature.** Not applicable.

**Alternatives.** Lineshapes that differ between devices suggest more than one contribution.

**Standard practice.** P-7, P-8.

**Strongest reading.** A hysteretic ΔR appears in the rough devices of Ni 20 and 40 nm (Fig. S2c,d), and it reverses with current on the 20 nm devices shown (Figs. 4d, S2c). Reproduction of the hysteresis stands; the text and caption need correcting for the 40 nm polarity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2c,d; p. 4
- **Would settle it:** ΔR for both polarities on every measured rough device, with the number measured.
- **Summary:** Only two rough supplementary devices are shown, polarity reversal for one; the second has a different lineshape.

### D-09: Signal falls with temperature

**Check.** Fig. 4d plateau about 0.42, 0.40, 0.32, 0.22, 0.08 Ω from 2 to 4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** The plateau falls from about 0.42 Ω at 2 K to 0.08 Ω at 4 K.

## Group D summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-07
- Registry changes made in this phase: none
