# Group A: Device and SAW measurement

### A-01: Co film deposition

**Check.** A statement of how the film was made. Nothing in the paper conflicts with the thickness or the deposition conditions. The lateral size is used in A-04, where it is checked against the delay line. No film characterization (thickness measurement, structure) is shown, which a routine statement does not need.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine deposition statement with nothing in the paper against it; the film size is tested separately in A-04.

### A-02: Effect of the deposition temperature

**Claim (verbatim).** "The elevated deposition temperature was intentionally selected to improve the crystalline quality of the cobalt layer by reducing structural disorder and residual stress while promoting grain growth and magnetic homogeneity. These improvements result in narrower ferromagnetic resonance linewidths and more reproducible magnetization dynamics" (p. 3)

**Internal evidence.** Asserted. The paper shows one film. There is no film grown at another temperature, no structural data, and no linewidth value for this film (B-02).

**Literature.** No reference is cited for it.

**Alternatives.** Not applicable: the statement is about a comparison that was not made.

**Standard practice.** A statement that a growth condition narrows the linewidth needs two films and two linewidths (P-6, P-19).

**Strongest reading.** The film was deposited at 600 K with this intention.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 2(a)
- **Would settle it:** FMR linewidths of films deposited at room temperature and at 600 K.
- **Summary:** No comparison film, structural data or linewidth value is given, so the stated improvement is an intention, not a result.

### A-03: SAW wavelength of 16 μm

**Claim (verbatim).** "resulting in an effective surface acoustic wavelength of λSAW = 16 μm, determined by λ SAW = 2(w+g)" (p. 3)

**Internal evidence.** The arithmetic is right: 2 × (4 μm + 4 μm) = 16 μm. The measured spectrum does not agree with it. The peaks of Fig. 1(b) are odd multiples of 0.32 ± 0.01 GHz (11th at 3.52 GHz, annotated in Fig. 2a). A 16 μm wave at 0.32 GHz travels at 0.32 × 10⁹ Hz × 16 × 10⁻⁶ m = 5120 m/s.

**Literature.** On 127.86° Y-X LiNbO3, a 12 μm IDT gives f0 = 325 MHz and a velocity of 3912 m/s, "typical for the velocity of a Rayleigh SAW" [C-004]. With that velocity, 16 μm gives 3912 / 16 × 10⁻⁶ = 245 MHz and an 11th harmonic at 2.69 GHz, not 3.52 GHz. The measured 0.32 GHz corresponds to 12.2 μm.

**Alternatives.** A faster, non-Rayleigh mode would reconcile the numbers; the paper calls the wave Rayleigh-type (p. 2, Fig. 1 caption). A different finger pitch on the measured device would also reconcile them.

**Standard practice.** The fundamental frequency and the velocity are normally stated and checked against the pitch (P-16, P-23). Neither number is given.

**Strongest reading.** The mask dimensions are as stated. The spectrum shown is not that of a 16 μm Rayleigh device on this cut.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 and Fig. 1(b); C-004
- **Would settle it:** The measured fundamental frequency, the velocity, and a micrograph of the IDT fingers with a scale bar.
- **Summary:** A 0.32 GHz fundamental with a 16 μm wavelength implies 5120 m/s, about 30% above the Rayleigh velocity of this cut; the spectrum matches a 12 μm pitch.

### A-04: Delay line of 4.2 mm with 1 mm gaps

**Claim (verbatim).** "The delay line length was 4.2 mm, with the Co film positioned at its center and separated from the nearest IDTs by approximately 1 mm" (p. 3)

**Internal evidence.** The film is 4 × 4 mm² (A-01). A 4 mm film with about 1 mm to each transducer needs about 6 mm between the IDTs, not 4.2 mm. In the micrograph of Fig. 1(a) the film fills nearly all of the gap labelled "4.2 mm", which fits a gap of about 0.1 mm on each side and not 1 mm.

**Literature.** None needed.

**Alternatives.** "4.2 mm" could be a centre-to-centre distance and "1 mm" could be measured from somewhere else; the paper does not say so, and the micrograph label spans the gap.

**Standard practice.** One set of dimensions throughout (P-15, P-16).

**Strongest reading.** The IDT gap is 4.2 mm and the film nearly fills it; the "approximately 1 mm" is not consistent with the other two numbers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (film 4 × 4 mm², delay line 4.2 mm, 1 mm separation); Fig. 1(a)
- **Would settle it:** A dimensioned drawing of the device.
- **Summary:** A 4 mm film with about 1 mm to each IDT needs about 6 mm, not the stated 4.2 mm; the three dimensions cannot all hold.

### A-05: Field geometry

**Claim (verbatim).** "the external magnetic field was applied within the film plane, forming an angle θ with respect to the SAW propagation vector kSAW, as illustrated in Fig. 1(a). This geometry maximizes the dynamic magnetoelastic interaction" (p. 3)

**Internal evidence.** No value of θ appears in the text, the captions or the figures. Fig. 1(a) draws H at an oblique angle without a number.

**Literature.** The drive of FMR by a Rayleigh wave depends strongly on this angle. In Ni/LiNbO3 the resonance is seen at 60° and "When H is applied at θ 90º, only the magnetization switching dips remain" [C-004]; the angular pattern is the test used to identify elastically driven FMR [C-001, C-002].

**Alternatives.** Not applicable.

**Standard practice.** The angle is stated, and normally varied (P-24). The claim that the geometry maximizes the interaction needs the angle; the angular scan is needed by E-02, not by this claim.

**Strongest reading.** The field was in the film plane at some oblique angle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 1(a); C-004
- **Would settle it:** The value of θ, and the transmission at two or more angles.
- **Summary:** The angle θ is never given, so the statement that the geometry maximizes the magnetoelastic drive cannot be checked.

### A-06: Time gate isolates the acoustic signal

**Claim (verbatim).** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line." (p. 3)

**Internal evidence.** The gate is open from 122.5 to 167.5 ns. The delay line is 4.2 mm long (p. 3; Fig. 1a). At the Rayleigh velocity of this cut, 3912 m/s [C-004], the acoustic transit takes 4.2 × 10⁻³ m / 3912 m/s = 1.07 μs. Even at the 5120 m/s implied by A-03 it takes 0.82 μs. A wave arriving at 145 ns after 4.2 mm would travel at 29 km/s. The gate as stated closes more than 0.6 μs before a surface wave launched at one IDT reaches the other. In the gate window a 3912 m/s wave has covered 0.48 to 0.66 mm.

**Literature.** Gating is the standard way to remove crosstalk [C-001]. The same gate values, "centered at 145 ns and spanning over 45 ns", are reported for a delay line of 438 μm with 12 μm wavelength [C-004], where 438 μm / 3912 m/s = 112 ns and the gate fits. They do not fit a 4.2 mm line.

**Alternatives.** If the delay line were about 0.5 mm the gate would be right, but then a 4 × 4 mm² film could not sit inside it.

**Standard practice.** Gate centre equal to the acoustic delay, with the time-domain response shown (P-22, P-10). No time-domain trace is shown.

**Strongest reading.** A gate was applied. With the stated dimensions, the gated signal is not the first acoustic transit, so the paper has not shown that the signal in Figs. 1(b), 3 and 4 is acoustic.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 (gate 145 ns, width 45 ns; delay line 4.2 mm); C-004
- **Would settle it:** The time-domain S21 of the device with the gate marked, and the delay-line length confirmed.
- **Summary:** A surface wave needs about 1.07 μs to cross 4.2 mm, so a gate at 145 ± 22.5 ns cannot contain the acoustic signal it is said to isolate.

### A-07: Odd-order acoustic harmonics

**Claim (verbatim).** "The spectrum exhibits well-defined odd-order acoustic harmonics corresponding to the resonant modes supported by the IDTs." (p. 3, Fig. 1b)

**Internal evidence.** Fig. 1(b) shows six peaks at 0.32, 0.96, 1.61, 2.24, 2.88 and 3.52 GHz (± 0.03), which are 1, 3, 5, 7, 9 and 11 times 0.32 GHz. That part is shown. That the peaks are acoustic rests on the gate (A-06). The axis reads 0 to 24 dB with every value positive; a passive delay line has S21 below 0 dB, so the axis is relative to an unstated level. The 11th peak is about 7.7 dB here and about 10 dB in Fig. 3(a) and 3(b) (± 1 dB on the 3D plots).

**Literature.** Odd harmonics up to the 13th are reported for a comparable device [C-004].

**Alternatives.** None beyond A-06.

**Standard practice.** Absolute insertion loss, or the reference level, stated (P-5, P-17).

**Strongest reading.** The gated spectrum has peaks at odd multiples of 0.32 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: Fig. 1(b); Fig. 3(a), 3(b)
- **Would settle it:** The reference level of the dB axis and the time-domain response.
- **Summary:** Peaks at odd multiples of 0.32 GHz are shown; that they are acoustic depends on the gate, and the dB scale has no stated reference.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (E-02), A-06 (C-07, C-08, C-09, D-05, E-01, E-02)
- Registry changes made in this phase: none
