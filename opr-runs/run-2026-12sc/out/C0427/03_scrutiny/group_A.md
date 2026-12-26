# Group A: Device, material and vortex estimates

### A-01: Ring dimensions

**Claim (verbatim).** "The nanoring has an inner diameter of 600 nm and a linewidth of approximately 118 nm." (Sec. 2, p. 2; Methods)

**Internal evidence.** Measured on the embedded SEM image against its 300 nm bar (±10 nm): hole diameter ≈ 400 nm, outer diameter of the arc ≈ 600 nm, wire width ≈ 100 nm. 600 nm matches the outer diameter. If the 118 nm label were used as the scale instead, the hole would be ≈ 450 nm, still not 600 nm.

**Literature.** No outside source is needed.

**Alternatives.** A wrong scale bar would explain the mismatch; then the printed linewidth and the bar cannot both be right.

**Standard practice.** Dimensions stated should agree with the micrograph (P-7).

**Strongest reading.** A wire about 100–120 nm wide bent on an outer diameter of about 600 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Would settle it:** The design dimensions and a calibrated SEM of the measured chip.
- **Summary:** The SEM scale bar gives about 400 nm inner diameter and 100 nm width.

### A-02: Device is a nanoring

**Claim (verbatim).** "we demonstrate a structurally minimal superconducting diode formed by an asymmetric NbN nanoring." (Introduction, p. 2; title)

**Internal evidence.** In Fig. 1(a) the central hole opens downward into the slit separating the I+ and I− leads. Current has one path, over the arc. The text also calls it "π-shaped" (p. 4).

**Literature.** The vortex-ratchet source cited for this geometry simulates a closed ring [C-007].

**Alternatives.** None: this is read from the micrograph.

**Standard practice.** Ring language implies a closed loop with fluxoid states (p. 6 invokes them); none exists here unless a connection not visible in the image closes it.

**Strongest reading.** A superconducting wire with one curved, arc-shaped section between two wide electrodes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Would settle it:** Call it an open arc, or show the closed loop.
- **Summary:** The device is an open Ω-shaped arc, not a closed ring.

### A-03: Transition temperature

**Check.** The inset shows onset near 10 K and zero resistance near 8.5–8.6 K. The criterion used for Tc is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b) inset
- **Summary:** The R(T) inset reaches zero near 8.6 K; the criterion is not stated.

### A-04: Critical current density

**Check.** 185–225 µA over 10 nm × 118 nm gives 1.6–1.9 × 10¹¹ A/m²; with the 100 nm width of Fig. 1(a) it is 1.9–2.3 × 10¹¹ A/m². The order of magnitude holds either way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); calculation
- **Summary:** Ic/(10 nm × 118 nm) reproduces it to within the choice of Ic and width.

### A-05: Granular reference value

**Claim (verbatim).** "is far higher than the typical Jc values of granular NbN films or Josephson-junction arrays (on the order of 107 A/m²)[39]." (Sec. 2, p. 4)

**Internal evidence.** No data of this paper bear on the reference value.

**Literature.** The abstract of ref. [39] reports critical current density up to 1 kA/cm² (= 1 × 10⁷ A/m²) for NbN/InAlN/NbN Josephson junctions with a 3 nm tunnel barrier grown by MBE [C-004]. That is a single barrier chosen to be weak, not a granular film or an array. The full text could not be opened.

**Alternatives.** The full text may contain a granular-film value; the abstract does not indicate one.

**Standard practice.** A benchmark should come from the system it is applied to.

**Strongest reading.** The measured Jc is far above that of a deliberate 3 nm tunnel barrier; its continuity is better argued from the sharp R(T) and large Jc directly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A measured Jc for granular NbN films, cited from a study of such films.
- **Summary:** The cited paper's abstract gives that value for epitaxial tunnel junctions, not granular films or junction arrays.

### A-06: Hysteresis not granular

**Check.** The single abrupt jump in Figs. 1(b) and 4(a) and the large Jc are what a continuous wire with self-heating gives [C-006]. This does not need the reference value of A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 4(a)
- **Summary:** A Jc of order 10¹¹ A/m² and single sharp switching fit a continuous wire with heating hysteresis.

### A-07: Vortex entry field

**Claim (verbatim).** "yielding Bs ≈ 951 G. This confirms that, in the field range applied in our experiments (up to 2 kG), magnetic flux quanta can indeed enter the nanoring." (Sec. 2, p. 3, Eq. (1))

**Internal evidence.** Eq. (1) with W = 118 nm, ξ = 4.5 nm, α = 0.1043 gives 2Φ0/(πW²) = 945 G and ln(αW/ξ) = 1.006, so 951 G, as printed. The result scales with the logarithm of α.

**Literature.** Ref. [41]'s abstract gives an expulsion field of order Φ0/W² for field-cooled Nb strips [C-002], ≈ 1.5 kG here. A later study writes the same logarithmic formula with α = 2/π, and lists 1/π and 1/4 as other choices; none is 0.1043 [C-003]. With α = 2/π, Bs = 2.66 kG, above the 2 kG range; with α = 1/4, 1.78 kG. ξ and its source are not given.

**Alternatives.** A vortex can sit stably in the strip without being able to cross the edge barrier; entry depends on the barrier, the transport current and the field history.

**Standard practice.** State the source of α and ξ; show the sensitivity (P-8).

**Strongest reading.** Vortices may be energetically stable somewhere between about 1 and 2.7 kG, depending on the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); C-002, C-003
- **Would settle it:** Measured flux-flow resistance or field-history dependence, or a GL simulation of entry for this geometry.
- **Summary:** α = 0.1043 is unexplained, and a zero-current stability field does not show entry.

### A-08: No flux-flow branch

**Check.** Figs. 1(b,c) and 4(a) show a direct jump from zero voltage to the ohmic branch. Fig. S1 was not supplied, so a small flux-flow step below the plotted resolution is not excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(b,c), 4(a)
- **Summary:** Main-figure curves jump directly to the normal branch.

### A-09: Edge barrier explanation

**Claim (verbatim).** "it may be attributed to the narrow nanowire width, which creates a strong edge barrier." (Sec. 2, p. 3)

**Internal evidence.** No width series, barrier estimate or time-resolved data are given.

**Literature.** In MoGe nanowires, hysteretic retrapping is accounted for by heating, and heating with thermal fluctuations bounds the switching current [C-006].

**Alternatives.** Switching at a phase-slip or local weak spot with thermal runaway gives the same abrupt jump.

**Standard practice.** P-4.

**Strongest reading.** The absence of a flux-flow branch is compatible with a strong edge barrier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Width or edge-quality series, or switching-current distributions.
- **Summary:** An offered possibility with no test against heating-driven switching.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04, A-05
- Registry changes made in this phase: none
