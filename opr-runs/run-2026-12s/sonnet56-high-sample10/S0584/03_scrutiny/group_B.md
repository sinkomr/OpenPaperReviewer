# Phase 3: Group B — Magnetometry and exchange bias

### B-01: Loop shift at 300 K

**Claim (verbatim).** "A small shift of the hysteresis loop is observed in Figs. 1(d) and 1(e), indicating the presence of exchange bias at room temperature." (Results, p. 3; Fig. 1(d),(e))

**Internal evidence.** Read from the embedded figure: derivative peaks in (e) at about ±27.6 Oe, midpoint 0 ± 4 Oe; M = 0 crossings in (d) about −30 and +24 Oe, midpoint −3 ± 4 Oe. Fig. 2(c) gives about 3.6 Oe at 300 K, below this resolution and without an uncertainty.

**Literature.** Exchange bias at room temperature in IrMn3 of at least 3 nm with Py is reported elsewhere [C-001], so the physical statement is plausible (B-02). Magnet residual fields must be measured and subtracted when shifts are a few Oe [C-029].

**Alternatives.** A residual field of the superconducting magnet after 70 kOe, or a centring error, would give a shift of this size; nothing in the paper excludes either.

**Standard practice.** A shift of a few Oe needs a stated field accuracy and, ideally, reversal of the shift with cooling-field sign (P-14).

**Strongest reading.** Any shift at 300 K is smaller than about 5 Oe on these plots.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d),(e); C-029
- **Would settle it:** The crossing fields with uncertainties, a residual-field calibration and loops for both cooling-field signs at 300 K.
- **Summary:** No shift is resolvable in the plotted loop or its derivative peaks.

### B-02: Exchange bias at room temperature

**Check.** The paper's own 300 K loop does not resolve the shift (B-01), and [20] by its abstract [C-015] concerns a different system. Zhang et al. [C-001] report exchange bias at room temperature and T_B > RT for (001) IrMn3 of at least 3 nm with Py, which supports the statement as physics for a 10 nm film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Established for this kind of bilayer by published work, although the own loop barely shows it.

### B-03: Shift follows the cooling field

**Check.** Read from Fig. 2: after +70 kOe the loop centre is about −62 Oe; after −70 kOe about +33 Oe (±5). The sign reverses. The unequal magnitudes are not mentioned (see B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 10 K loop shift changes sign when the cooling field is reversed.

### B-04: Decrease with temperature

**Check.** Plotted values fall from about 62 Oe at 10 K to about 4 Oe at 200–300 K and 0 at 390 K. The 250 K point lies about 0.5–1 Oe above the 200 K point, within reading accuracy. Above roughly 50 K the values are small and carry no error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted shift falls with temperature within reading accuracy.

### B-05: Blocking temperature of 380 K

**Claim (verbatim).** "At 380 K, the exchange bias effect vanishes, defining the blocking temperature (T B) of the IrMn3(10 nm)/Py bilayer [20]." (Results, p. 5; Fig. 2(c))

**Internal evidence.** Fig. 2(c) has about 1.7 Oe at 350 K and 0 at 390 K; no point is at 380 K. The two 10 K loops give |H_EB| of about 62 and 33 Oe (±5), that is a part of about −14 Oe that does not reverse with cooling field. This is larger than every H_EB value plotted above about 50 K. No field calibration, repeat or uncertainty is given.

**Literature.** [20] concerns Rashba–Edelstein magnetoresistance in graphene and MoS2 by its abstract [C-015]. For 8 nm (001) IrMn3 with Py, [3] states that T_B is close to the bulk value and far above 300 °C [C-001]; (111) Ir19Mn81 of 8 nm or more shows 560 K [C-008]. Growth conditions differ, but 380 K for 10 nm is low.

**Alternatives.** Residual magnet field; training or a non-reversing part of the loop shift; scatter of a few Oe.

**Standard practice.** T_B is normally taken where H_EB is zero within a stated uncertainty (P-2, P-14).

**Strongest reading.** The measured loop shift becomes too small to distinguish from zero somewhere well below 390 K; the data do not locate a blocking temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)-(c); C-001; C-008; C-029
- **Would settle it:** H_EB with error bars from a residual-field-calibrated magnet, both cooling-field signs, with points between 300 and 450 K.
- **Summary:** Shifts near T_B are a few Oe with no uncertainty or field calibration, and no point lies at 380 K.

### B-06: Coercivity at 10 K

**Check.** Fig. 2(a) crosses zero near H1 = −229 Oe and H2 = +106 Oe (±5). The paper's definitions give |H_C| = |H1−H2|/2 ≈ 168 Oe and H_EB ≈ 62 Oe. H1+H2 ≈ −123 Oe matches the quoted −125 Oe, which is −2 H_EB (2 × 62.6 = 125.2). The maximum at 10 K is correct.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a),(c); p. 3 definitions
- **Would settle it:** A corrected value from the paper's own definition.
- **Summary:** Fig. 2(a) gives a coercivity near 168 Oe; -125 Oe equals H1+H2, twice the bias field.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
