# Group A: Devices and length scales

### A-01: Coherence-length estimate

**Claim (verbatim).** "we estimate the Andreev bound state coherence length to be ξABS = √ξ0 l ≈ 671nm, where ξ0 = ℏvF /π∆ ≈ 1.66µm" (p. 2)

**Internal evidence.** kF = (2πn)^1/2 = 2.63e8 m^-1 and vF = 1.27e6 m/s reproduce. ξ0 = ħvF/(πΔ) = 1.66 µm and (ξ0 l)^1/2 = 671 nm reproduce for Δ = 160 µeV. Δ = 1.764 kB(1.1 K) is 167 µeV, not 160, which would give about 657 nm. The density and mean free path are quoted without data.

**Literature.** The ABS decay length ξ/(TN^1/2 |sin φ/2|) matches [C-008]. A related InAs/Al study quotes (ħvF le/2Δ*)^1/2 = 600 nm [C-010]; the same expression with this paper's numbers gives about 840 nm.

**Alternatives.** Under Al the induced gap, renormalised velocity and interface transparency set the relevant length; none is measured here.

**Standard practice.** An estimate of this kind is normally quoted as an order of magnitude (P-4).

**Strongest reading.** ξ is of order several hundred nanometres, comparable to the island lengths.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-008; C-010
- **Would settle it:** A measured length scale (e.g. hybridisation against island length), or the induced gap from tunnelling, with an uncertainty.
- **Summary:** Order-of-magnitude estimate; no uncertainty, induced gap not measured.

### A-02: Which arrays are inside the hybridisation regime

**Claim (verbatim).** "a square array and super-honeycomb array fabricated within this ξABS > dJJ regime, as well as a larger-spacing super-honeycomb control device designed such that ξABS ≲ dJJ" (Abstract; p. 2)

**Internal evidence.** Stated d: square 470 nm; small super-honeycomb 235 and 550 nm; large 670 nm and 1.3 µm; ξ = 671 nm. Then d/ξ is 0.70; 0.35 and 0.82; 1.00 and 1.94. The control's 6-junction plaquettes sit at d = ξ. Taking a hybridisation amplitude of order exp(-d/ξ) (calculation with that assumed form): square 0.50; small 0.70 and 0.44; large 0.37 and 0.14. The introduction asks for ξABS ≫ dJJ; no device satisfies that.

**Literature.** Hybridisation in InAs/Al falls with separation and is seen at 150 and 400 nm but not at 4 µm [C-010]; it sets no sharp boundary near 671 nm.

**Alternatives.** The large array also has a 6-fold larger unit cell, wider islands, a critical current near 1.1 µA against 0.65 µA, and a much weaker frustration response (Fig. 1f), so it is not a single-variable control (P-9).

**Standard practice.** A regime comparison normally varies d/ξ over a wide range with other parameters fixed.

**Strongest reading.** The small arrays have shorter islands than the control; the control is marginal to outside, not cleanly outside.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-010
- **Would settle it:** A series of island lengths spanning d/ξ well below and well above 1 in one lattice geometry.
- **Summary:** The three devices differ only by modest factors in exp(-d/ξ); the control is not clearly outside the regime.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
