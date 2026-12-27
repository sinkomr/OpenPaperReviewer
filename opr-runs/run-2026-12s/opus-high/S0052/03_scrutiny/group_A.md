# Phase 3, Group A: Device and SAW set-up

Passages re-read: p. 2–3 (device paragraphs), Fig. 1 and caption (p. 4). Fig. 1(b) peak positions read from the embedded image and the 300 dpi render.

### A-01: Co film preparation

**Check.** A routine description of sputter deposition; the Co film is visible in the Fig. 1(a) micrograph. No thickness measurement (e.g. X-ray reflectivity) or composition check is reported, which is normal for a letter and needed by no conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Routine preparation description, consistent with the micrograph; nothing depends on more detail.

### A-02: 600 K deposition improves quality and narrows the linewidth

**Claim (verbatim).** "The elevated deposition temperature was intentionally selected to improve the crystalline quality of the cobalt layer … These improvements result in narrower ferromagnetic resonance linewidths and more reproducible magnetization dynamics" (p. 3)

**Internal evidence.** No structural characterization (diffraction, microscopy, stress) is shown, and no film grown at a lower temperature is compared. The linewidth is never quantified; read from Fig. 2(a), the full width at half depth at 3.52 GHz is about 120 ± 15 Oe. "Narrower" has no reference value.

**Literature.** None cited.

**Alternatives.** The linewidth could be what any 60 nm sputtered Co film gives; nothing distinguishes an effect of the growth temperature.

**Standard practice.** A claim that a growth condition improves crystallinity and narrows the linewidth normally rests on a comparison series or structural data (P-13). Neither is given. The film quality is not used later in a way that changes a conclusion, so the gap is minor.

**Strongest reading.** The film was grown at 600 K, with the intention of improving its quality.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 2(a)
- **Would settle it:** X-ray diffraction and FMR linewidth for films grown at 600 K and at room temperature.
- **Summary:** No structural data or comparison film; the linewidth is not quantified, so "narrower" has no reference.

### A-03: λ_SAW = 16 µm

**Claim (verbatim).** "The complete IDT periodicity defines the acoustic wavelength according to the electrode pitch, resulting in an effective surface acoustic wavelength of λSAW = 16 μm, determined by λ SAW = 2(w+g)." (p. 3)

**Internal evidence.** With w = g = 4 µm, λ = 2(w+g) = 16 µm is arithmetically right for single-electrode IDTs. But Fig. 1(b) shows peaks at odd multiples of f₁ ≈ 0.32 GHz (1st ≈ 0.32, 11th ≈ 3.52 GHz; reading ± 0.03 GHz). The implied phase velocity is v = f₁λ = 0.32 × 10⁹ s⁻¹ × 16 × 10⁻⁶ m = 5120 m/s (± 10 %).

**Literature.** Zhao et al. [C-001], on 127.86° Y-X LiNbO3 with the same IDT style, derive "3912 m/s" from f₀ = 325 MHz with λ = 12 µm and call it "typical for the velocity of a Rayleigh SAW". With v = 3912 m/s and λ = 16 µm, f₁ = 3912 / 16 × 10⁻⁶ = 244.5 MHz and the 11th harmonic would be at 2.69 GHz, not 3.52 GHz. Conversely, f₁ = 0.32 GHz with λ = 12 µm gives 3840 m/s, within 2 % of the Rayleigh value.

**Alternatives.** A faster (non-Rayleigh) mode, a different actual wavelength, or wrong harmonic labels; the paper gives no velocity or S11 to decide.

**Standard practice.** State the fundamental frequency and velocity and check them against the substrate (P-28; [C-001], [C-002]).

**Strongest reading.** The IDTs were designed with w = g = 4 µm; the frequencies used are those of Fig. 1(b).

The interpretation relies on a Rayleigh wave (Fig. 1 caption); if λ = 16 µm is right, the 3.52 GHz peak is not its 11th harmonic and the mode carrying the effect is unknown.

**Phase 7 re-rating (severity Major → Minor).** No conclusion uses λ: the harmonic analysis and the Kittel comparison use the measured frequencies of Fig. 1(b) directly (p. 3–4, Fig. 1(b); p. 8–9, Fig. 4), and Fig. 1(b) shows the odd-harmonic comb of an IDT-launched wave with f₁ ≈ 0.32 GHz, which with λ = 12 µm gives 3840 m/s, a Rayleigh velocity. The likeliest resolution is a misstated w, g or λ, after which every conclusion stands; the acoustic identity of the gated signal is judged under A-05.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 1(b); C-001
- **Would settle it:** The measured fundamental frequency, the derived velocity, and a micrograph of the IDT fingers with a scale bar.
- **Summary:** Fig. 1(b) harmonics imply ≈5.1 km/s with λ = 16 µm, not the ≈3.9 km/s Rayleigh velocity; wavelength or mode identity is wrong.

### A-04: Delay-line geometry

**Claim (verbatim).** "The delay line length was 4.2 mm, with the Co film positioned at its center and separated from the nearest IDTs by approximately 1 mm" (p. 3)

**Internal evidence.** The film is 4 mm long (p. 3, "4 × 4 mm2"). A 4 mm film centred with 1 mm to each IDT needs at least 1 + 4 + 1 = 6 mm between the IDTs, not 4.2 mm. The Fig. 1(a) micrograph shows the film filling most of the gap, with the "4.2 mm" label along it, which fits neither a 1 mm separation nor a 4.2 mm delay line with a 4 mm film unless the film nearly touches the IDTs.

**Literature.** Not needed: a matter of arithmetic.

**Alternatives.** One of the three dimensions is misstated.

**Standard practice.** Dimensions consistent throughout (P-16).

**Strongest reading.** A Co film of a few mm sits between the IDTs.

The geometry sets the transit time (A-05) and the propagation length through the film, but no conclusion is stated in terms of it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 1(a)
- **Would settle it:** The IDT-to-IDT distance and film length measured on the device.
- **Summary:** A 4 mm film 1 mm from each IDT needs ≥ 6 mm, not the stated 4.2 mm delay line.

### A-05: Time gate isolates the acoustic signal

**Claim (verbatim).** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line." (p. 3)

**Internal evidence.** The acoustic transit time across the stated 4.2 mm delay line is t = L/v = 4.2 × 10⁻³ m / 3912 m s⁻¹ = 1.07 µs (with the 5120 m/s implied by Fig. 1(b), 0.82 µs). The gate, 122.5–167.5 ns, corresponds to an acoustic path of 0.48–0.66 mm at 3912 m/s. A SAW that crosses 4.2 mm, or even the 4 mm film alone, arrives long after the gate closes. No time-domain trace is shown that would locate the acoustic pulse.

**Literature.** Time gating is the standard way to separate the SAW from electromagnetic crosstalk ([C-002]: "isolated from spurious signals such as electromagnetic cross-talk and multiple transit signals by Fourier transformation and time gating"; [C-003]). The gate must then contain the acoustic transit. Zhao et al. [C-001] use a gate of the same centre and width (145 ns, 45 ns) for a delay line of L = 438 µm, for which 438 µm / 3912 m s⁻¹ = 112 ns, just before the gate window (122.5–167.5 ns), to which the IDT lengths and electrical delays add.

**Alternatives.** The gate values are misstated; the time origin is offset; or the gate selects a signal other than the SAW transit (crosstalk). The paper cannot decide among them.

**Standard practice.** Show the time-domain response with the acoustic pulse at the expected delay and the gate around it (P-24, P-9, P-11). Not shown.

**Strongest reading.** A time gate was applied. Whether it isolates the acoustic transit is not established; by the stated numbers it does not.

All SAW results (Figs. 3, 4) rest on this gate; if it excluded the SAW, the headline claims need evidence they lack.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; C-001; C-002
- **Would settle it:** The time-domain S21 trace showing the acoustic pulse at its transit delay and the gate actually used.
- **Summary:** A 145 ns gate cannot contain the ≈1 µs SAW transit across the stated 4.2 mm delay line.

### A-06: Odd-order harmonics in Fig. 1(b)

**Check.** Fig. 1(b) shows peaks at odd multiples of ≈ 0.32 GHz, as the sentence says. The vertical axis is positive dB (up to +16 dB) with no stated reference; that is taken up under C-01, and does not affect the presence of the harmonics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks at odd multiples of ≈0.32 GHz are plainly visible in Fig. 1(b).

### A-07: The geometry maximizes the magnetoelastic interaction

**Claim (verbatim).** "This geometry maximizes the dynamic magnetoelastic interaction responsible for exciting ferromagnetic resonance through the strain generated by the propagating acoustic wave." (p. 3)

**Internal evidence.** The geometry is "an angle θ" between H and k_SAW, but θ is never given for any measurement. The claim cannot be tested.

**Literature.** For a Rayleigh wave and in-plane magnetization, the magnetoelastic driving field depends on the field angle and vanishes at particular angles: Dreher et al. [C-002], Eq. (11), give the in-plane-relevant component "µ0 h2 = + 2b1 sin θ0 sin φ0 cos φ0 [εxx − εyy]" (θ₀ = π/2 for in-plane magnetization, φ₀ the in-plane angle to k_SAW), which vanishes at φ₀ = 0° and 90°; Zhao et al. [C-001] note that the driving field "is zero at θ 90º. Thus, the SAW cannot excite the FMR in that configuration." Which θ maximizes the drive depends on which strain components dominate.

**Alternatives.** Not applicable.

**Standard practice.** State θ and, preferably, show the angular dependence (P-26).

**Strongest reading.** The field was applied in-plane at some angle to k_SAW.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; C-002; C-001
- **Would settle it:** The value of θ used, and the ΔS21 peak amplitude measured at several θ.
- **Summary:** θ is never stated, so whether the geometry maximizes the drive cannot be tested.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (all SAW results), A-03
- Registry changes made in this phase: none
