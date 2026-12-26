# Group A: Device, drive and mechanism

### A-01: modulation opens a Purcell channel

**Claim (verbatim).** "we engineer dissipation in a flux-tunable transmon qubit by using sideband modulation to bring it into resonance with a lossy resonator, opening an on-demand Purcell decay channel" (Abstract)

**Internal evidence.** Fig. 3a: with the drive on, Pe falls from about 0.77 to about 0.02 at one modulation frequency, 1.308 GHz = (ωr − ωq,on)/2. Fig. 1b gives the same. A single-window two-level model with the stated geff and κ reproduces the Fig. 3a curve (rms 0.005, this review's refit with a duration of 5.35 µs and a vertical scale of 0.77, neither stated in the paper).

**Literature.** Parametric frequency modulation that brings a sideband of a lossy mode into resonance with a cavity is established [C-001].

**Alternatives.** Direct driving or heating of the qubit by the tone: it would not give a dip centred on (ωr − ωq)/2 with a width set by κ and geff. The frequency match excludes it.

**Standard practice.** A swap or ring-down trace against time would show the channel directly (P-18); optional for this claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 3a; C-001
- **Summary:** A sharp modulation-induced loss dip appears at the expected frequency.

### A-02: parametric modulation is standard

**Check.** Background statement; the sideband and gate literature cited in Sec. I exists and the two sources opened here [C-001] [C-003] use the technique as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established technique.

### A-03: assumed form of the frequency modulation

**Claim (verbatim).** "resulting in a time-dependent qubit frequency ωq (t) ≈ ωq + Am cos(ωm t), where ωq is the static transition frequency, Am is the effective modulation amplitude, and ωm is the modulation frequency." (Sec. II.A, p. 2)

**Internal evidence.** The sentence before it says the transmon is biased at the flux sweet spot, and the flux tone is at ωm (Fig. 1a; Sec. II.B). At a sweet spot dωq/dΦ = 0, so a flux tone at ωm moves the frequency quadratically: a mean shift plus an oscillation at 2ωm, with no component at ωm. The paper's own numbers fit this: 2ωm,0/2π = 2.6169 GHz = (ωr − ωq,on)/2π, a first-order resonance of the 2ωm modulation.

**Literature.** "At the flux sweet spots … the odd Fourier coefficients vanish", and the leading modulation is at twice the flux frequency [C-002].

**Alternatives.** The bias could be off the sweet spot, which would give a component at ωm; that would contradict the stated bias point.

**Standard practice.** Consistency estimate (this review, pure quadratic response assumed): mean shift and 2ωm amplitude are then equal, A2/2π = ωq,off − ωq,on = 12.3 MHz (±0.5 MHz from the rounding of 4.259 GHz). Index A2/2ωm = 12.3/2616.9 = 0.0047; J1 ≈ index/2 = 0.00235; geff = g0 J1 gives g0/2π = 0.14/0.00235 ≈ 60 MHz, an ordinary value. Under the printed form, geff = g0 J2(Am/ωm) with the same g0 needs Am/2π ≈ 180 MHz of linear modulation at the sweet spot. g0 is not stated, so this estimate is illustrative (P-17).

**Strongest reading.** The drive resonance satisfies 2ωm = ωr − ωq,on; it arises from a frequency modulation at 2ωm (a first-order sideband), not from the second sideband of a modulation at ωm. The effective Hamiltonian and the factor 2 in Eqs. (4)–(6) are unaffected, and geff is used as a measured number.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A–B; C-002
- **Would settle it:** A measured flux-dispersion curve with the bias point marked, and geff against drive amplitude (linear in power at a sweet spot).
- **Summary:** At the stated sweet spot the modulation is at 2ωm, not ωm; conclusions are unaffected.

### A-04: coupling vanishes without the sideband drive

**Check.** In the dispersive limit the static exchange is off resonance by about 2.6 GHz; the data away from Δm = 0 sit on a flat baseline (Fig. 3a). "Strictly" holds within the effective model; a small static Purcell rate remains and is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard dispersive statement consistent with the data.

### A-05: origin of the frequency shift

**Claim (verbatim).** "the qubit frequency is shifted to ωq,on /2π = 4.259 GHz due to modulation-induced AC Stark shift." (Sec. II.B, p. 3)

**Internal evidence.** A shift of about 12 MHz is stated; no measurement of it is shown.

**Literature.** For flux modulation at a sweet spot the shift is the average of the frequency over the modulation, set by the curvature of the flux dispersion [C-002]. That is a different mechanism from an AC Stark shift by an off-resonant drive field.

**Alternatives.** A genuine Stark shift from stray charge coupling of the flux line could add to it; nothing separates the two.

**Standard practice.** A Ramsey or spectroscopy measurement of the shift against drive amplitude (P-15).

**Strongest reading.** The qubit frequency is lower while the drive is on; the likely cause is flux rectification.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B; C-002
- **Would settle it:** Shift against drive amplitude compared with the flux-dispersion curvature.
- **Summary:** The shift is plausible; calling it an AC Stark shift is not borne out.

### A-06: values of geff and κ

**Claim (verbatim).** "We measure modulation-induced qubit-resonator coupling geff /2π = 0.14 MHz and a resonator decay rate of κ/2π = 0.375 MHz." (Sec. II.B, p. 3)

**Internal evidence.** No measurement, trace or uncertainty is shown. The values are consistent with some data: with a free vertical scale, Eq. (3) with these values fits the Fig. 3b data for N = 1 and 2 (rms 0.015 and 0.017, this review's refit with a free frequency offset and off-period detuning). The points labelled N = 3 are not (rms 0.055); they are fitted about equally by geff/2π ≈ 0.18 MHz at N = 3 or by the stated coupling at N = 5 (D-02).

**Literature.** Not applicable.

**Alternatives.** The N = 3 misfit could come from a wrong block label, amplitude drift, from the unmodelled baseline loss, or from switching transients; nothing separates them.

**Standard practice.** Swap-oscillation or spectroscopy data with a fit and uncertainties (P-15, P-18).

**Strongest reading.** The quoted coupling describes most of the data; the quoted value is not independently shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B, Fig. 3b
- **Would settle it:** The calibration data for geff and κ with uncertainties.
- **Summary:** Values fit most of the data but their measurement is not shown.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-06
- Registry changes made in this phase: none
