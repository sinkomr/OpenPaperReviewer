# Group D: Designed filters and triplexer (simulation)

### D-01: Design solutions at three bands

**Claim (verbatim).** "We obtained quasi-lumped element design solutions for 8th-order BPFs at 150, 220, and 270 GHz." (Sec. III-A, p. 4; Abstract)

**Internal evidence.** Fig. 5 passbands read at −3 dB: about 128.5–172.5, 201–240 and 252–290 GHz (±1 GHz), close to targets 150/45, 220/40, 270/40. Table IV lengths are self-consistent. The simulation is lossless, with a zero-thickness film and no radiation loss, all stated.

**Literature.** Kinetic inductance can contribute significantly in superconducting CPW or be negligible, as for a 10 µm Al line [C-001], so the dimensions hold only for Ls = 1 pH/□ (calculation: at w = 2 µm, Ls/w = 0.5 pH/µm, at least 35% of 1.44 pH/µm).

**Alternatives.** Real films, finite thickness and radiation would shift or lower the response; the paper claims simulated solutions only.

**Standard practice.** Tolerance analysis (Ls, line width) and loss would be expected before fabrication (P-13, P-17); neither is needed for the existence of design solutions.

**Strongest reading.** Simulated design solutions at three bands under the stated model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; Table IV; C-001
- **Summary:** Simulated responses meet the targets under the stated lossless model.

### D-02: In-band return loss above 9 dB

**Check.** Fig. 5 (cropped at 500 dpi): highest in-band S11 maxima are about −9 to −10 dB (±0.5 dB).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Agrees with the plot.

### D-03: Nearly equal-ripple Chebyshev response

**Check.** S11 maxima in Fig. 5 range from about −9 to −22 dB, that is, insertion ripple from about 0.6 dB to below 0.05 dB (calculation: −10·log10(1 − 10^(RL/−10))), against 0.2 dB designed. The shape has Chebyshev-like reflection zeros but the ripple is not equal. The paper states the 9 dB against 13.5 dB itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, Sec. III-A
- **Would settle it:** A plot of in-band insertion loss on an expanded scale.
- **Summary:** Chebyshev-like zeros, but ripple heights vary widely.

### D-04: No higher-order harmonics up to 350 GHz

**Check.** Fig. 5 shows no second passband; the 150 GHz curve starts rising from below −100 dB to about −67 dB in the last GHz before 350, so what lies just above is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** True over the plotted range; the response turns up at its edge.

### D-05: Elements no longer than about λg/4

**Check.** Table IV maximum is 64.7 µm; λg/4 at 350 GHz with εeff 9.9 is 68 µm (calculation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table IV
- **Summary:** Recomputes.

### D-06: Triplexer crosstalk below −30 dB

**Claim (verbatim).** "a low band-to-band crosstalk of less than −30 dB was achieved." (Sec. III-B, p. 4)

**Internal evidence.** Fig. 6b: neighbouring outputs stay below about −55 dB inside each other's passbands, and S21 and S31 cross near 245 GHz, between bands, near 246 GHz at about −32 dB (±2 dB), so the margin to −30 dB there is small. The model cascades filter matrices with 90 Ω lines and ideal junctions, stated in Sec. III-B. 'Crosstalk' is not defined. A narrow S41 feature near 114 GHz reaches about −53 dB.

**Literature.** A systematic manifold design approach uses EM simulation on the manifold junctions [C-009], abstract only.

**Alternatives.** Junction parasitics, coupling between filters and the slot-line mode could raise leakage; none is in the model.

**Standard practice.** Full-structure EM of the multiplexer (P-16). The paper states the ideal-junction model, so the value is a circuit-model result.

**Strongest reading.** In the stated circuit model, leakage stays below −30 dB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, Sec. III-B
- **Summary:** Holds for the stated lossless circuit model with ideal junctions.

### D-07: Feasibility of the triplexer design

**Claim (verbatim).** "We showed the feasibility of a triplexer design by interconnecting the 150, 220, and 270 GHz BPFs optimized using the proposed method." (Sec. V, p. 6; Abstract)

**Internal evidence.** The only evidence is the circuit-level response of Fig. 6b. The layout of Fig. 6a is a schematic; no dimensioned or EM-simulated junction is shown. The conclusion says 'feasibility of a triplexer design' without the ideal-junction qualifier of Sec. III-B.

**Literature.** CPW discontinuities excite a slot-line mode that needs ground-plane ties [C-005]; a CPW filter bank design found them required to avoid a spurious transmission peak [C-006].

**Alternatives.** The junctions may behave nearly ideally once bridged, or may add parasitics that degrade the passbands. The paper does not test either.

**Standard practice.** A feasibility claim for a CPW multiplexer normally includes the junctions and ground ties in full-wave simulation (P-15, P-16).

**Strongest reading.** A lossless circuit model indicates the three filters can be manifolded with modest interaction. Physical feasibility in CPW is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sec. III-B, Sec. V; C-005; C-006
- **Would settle it:** Full-wave EM of the complete triplexer including ground crossovers.
- **Summary:** Only a circuit model with ideal junctions; CPW junction effects are absent.

### D-08: Triplexer footprint

**Check.** Calculation: λg at 150 GHz with εeff ≈ 10.5 is 0.62 mm, so 2.4 × 1.1 mm is 3.9 × 1.8 λg²; the filter lengths of Table IV plus l1–l4 give about 2.41 × 1.09 mm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6, Table IV
- **Summary:** Recomputes.

### D-09: Size comparison with earlier triplexers

**Check.** The sizes for [7] and [9] are the authors' visual estimates from figures. The published [7] and the thesis [9] could not be opened [C-010], [C-011]; a related proceedings paper [C-002] is a different version and gives no footprint for this check.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table V footnote
- **Would settle it:** Figures of [7] and [9] with scale bars.
- **Summary:** The two comparison sizes could not be checked.

### D-10: Why the triplexer is large

**Check.** Calculation: each filter is eight inductors of 40–65 µm plus nine capacitor sections, so order sets length, and elements exceed the lumped limit. Table V cannot separate the two causes, but both act in this direction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables IV, V
- **Summary:** Both factors lengthen the filter; their shares are not separated.

## Group D summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-08
- Registry changes made in this phase: none
