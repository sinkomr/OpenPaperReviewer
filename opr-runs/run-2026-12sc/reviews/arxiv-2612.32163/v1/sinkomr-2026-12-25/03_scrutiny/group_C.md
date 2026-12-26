# Phase 3: Group C: 8-bit adder: measurement and simulated energy

### C-01: 8-bit adder demonstrated correct

**Claim (verbatim).** "The quasi-reversible RCA chip operated correctly for the ten input vectors40 with sufficiently wide operating margins of 5.8 dB and 4.9 dB for Ix1 and Ix2" (pp. 6-7, Fig. 3d; Abstract)

**Internal evidence.** Fig. 3d read at 600 dpi: the tenth label in row VS1 is '1', but the trace in that cycle stays at baseline, while every other '1' label (all rows) has a full pulse in its cycle and every '0' label has none. Either the circuit returned 0 where 1 was expected, or the label (and only the label) is wrong and the expected bit is 0. The paper's text does not allow the two to be told apart: only input B0 is shown, and the ten vectors are given by citation.

**Literature.** The vectors are attributed to ref 40; only its abstract was accessible [C-007], so the expected tenth sum could not be checked.

**Alternatives.** A rendering or annotation slip in the figure is an ordinary explanation; a bit error or marginal operating point is another. Nothing in the paper excludes either.

**Standard practice.** A logic demonstration normally lists inputs and expected outputs beside the measured ones (P-4).

**Strongest reading.** The adder returned the annotated values for nine of the ten vectors and for seven of the eight sum bits and the carry of the tenth; the remaining bit is unresolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, row VS1, tenth output cycle; p. 7
- **Would settle it:** The raw VS1 record for the tenth vector, with all sixteen input bits and expected outputs of the ten vectors.
- **Summary:** One of 90 output bits is labelled 1 while its trace shows no pulse.

### C-02: Ideal minimum energy of the adder

**Check.** Fig. 3a shows two erased outputs per full adder, giving 16; 16 kBT ln2 at 4.2 K = 6.4e-22 J. It is an ideal floor: the weak-coupling term noted for qr gates (B-04) is not included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, p. 5
- **Summary:** 8 full adders x 2 erased bits; ideal-circuit floor.

### C-03: Frequency dependence of the two designs

**Claim (verbatim).** "The energy dissipation of the quasi-reversible design decreases almost linearly with decreasing frequency, whereas that of the irreversible design saturates at ~2 × 10−19 J due to nonadiabatic switching." (p. 5, Fig. 3b)

**Internal evidence.** On the enlarged log-log panel the quasi-reversible points fall close to unit slope between 0.1 and 1 GHz and the irreversible curve flattens near 2.4e-19 J at 0.1 GHz, matching '~2e-19' as an order of magnitude.

**Literature.** Matches the behaviour reported for reversible and irreversible AQFP gates [C-001].

**Alternatives.** None within a noise-free simulation.

**Standard practice.** No spread over the ten input vectors is shown (P-2); optional for the shape.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The plot shows both behaviours; the plateau reads about 2.4e-19 J.

### C-04: All non-erasing AQFPs operate adiabatically

**Claim (verbatim).** "all AQFPs, except for data erasing ones, in the quasi-reversible design operate adiabatically" (p. 5)

**Internal evidence.** Linear scaling excludes large nonadiabatic events. The paper's own estimate of ~1e-22 J per weak-coupling event (p. 5) summed over several gates would be a few per cent of the 9e-21 J at 0.1 GHz and would not be visible on this log plot. Phase trajectories are not shown.

**Literature.** Ref 27 showed time-reversible phase evolution for a single RQFP gate [C-001].

**Alternatives.** Small frequency-independent events at erasing outputs' neighbours.

**Standard practice.** A zero-frequency extrapolation would settle it.

**Strongest reading.** No large frequency-independent dissipation appears down to 0.1 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; p. 5 (weak-coupling caveat)
- **Would settle it:** Per-junction phase trajectories or the energy extrapolated to zero frequency minus the erasure term.
- **Summary:** No large nonadiabatic events are seen; small ones cannot be excluded from the total.

### C-05: Simulated adder energy at HSTP parameters

**Claim (verbatim).** "The energy dissipation of the quasireversible design is 9.21 × 10−20 J per cycle at 1 GHz, which is 26% of that of the irreversible design." (p. 5, Fig. 3b)

**Internal evidence.** 9.21e-20 / 0.26 = 3.5e-19 J, as plotted. The 'irreversible' or 'conventional' adder is identified only as an 8-bit ripple-carry adder (p. 5): its gate set, junction count and netlist are not given. Simulations are at 0 K with 16 kBT ln2 added to one design only (stated).

**Literature.** The energy method follows ref 33 [C-005]. Ref 40 measured about 1.5 aJ per operation on a different (carry look-ahead) AQFP adder [C-007], four times the unnamed baseline here, which shows how much the baseline choice matters.

**Alternatives.** A differently designed irreversible adder would change the ratio.

**Standard practice.** The baseline of a ratio is normally specified (P-11).

**Strongest reading.** 26% relative to one irreversible ripple-carry adder whose netlist is not given, in noise-free nominal simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3b
- **Would settle it:** Netlist, junction count and phase count of the irreversible adder, and the spread over the ten vectors.
- **Summary:** The value matches the plot, but the baseline netlist is not given.

### C-06: Energy reduced to 12% of a conventional adder

**Claim (verbatim).** "Numerical simulations indicate that the energy dissipation of the quasi-reversible adder can be reduced to 12% of that of a conventional adder at 1 GHz by adopting high-quality Josephson junctions." (Abstract; p. 6; Conclusions)

**Internal evidence.** p. 6: 4.41e-20 J (quasi-reversible, beta_c ~890) over the irreversible design at beta_c ~190. So the ratio includes a change of process for one side only. From Fig. 3b the irreversible adder at beta_c ~890 is about 3.0e-19 J at 1 GHz, giving about 15% like for like (+-2%); at the real process (beta_c ~190) the paper gives 26%. The abstract's 'conventional adder' does not say it is on the lower-quality process. The high-quality process is assumed from a mixer-junction report [43], not fabricated or simulated with spread.

**Literature.** Only the abstract of ref 43 was read; it reports high-quality Nb mixer junctions but not the 15 kA/cm2 or Rsg/Rn values [C-008].

**Alternatives.** Part of the headline reduction is better junctions, which also helps the baseline; a different baseline adder would move the ratio (C-05).

**Standard practice.** Ratios are normally quoted like for like (P-3); spread and noise would be considered (P-12) [C-002].

**Defence (Phase 7).** p. 6 states that the 12% is against the irreversible design at beta_c ~190 and that the irreversible design changes little with beta_c, and p. 5 says both are 8-bit ripple-carry adders. A large reduction therefore survives like for like (about 15%). The figure still needs the basis the abstract and Conclusions leave out, and a baseline netlist that the paper does not give, so the finding stays Major for a headline claim; experts might weigh it as Minor.

**Strongest reading.** In nominal simulation: 26% of the authors' irreversible adder on the fabrication process used, and about 15% if both designs used the hypothetical higher-quality junctions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3b
- **Would settle it:** The ratio at equal junction parameters for a specified baseline adder, with the junction-quality gain quoted separately.
- **Summary:** 12% compares across two junction processes, against a baseline whose netlist is not given.

### C-07: Junction quality helps only the quasi-reversible design much

**Claim (verbatim).** "the energy dissipation of the quasi-reversible design decreases significantly with increasing βc value from ~190 to ~890" (p. 6, Fig. 3b)

**Internal evidence.** 9.21e-20 to 4.41e-20 J (factor 2.1) at 1 GHz; the irreversible curve moves about 15%. tau falls by 2.6, so the direction and size are reasonable.

**Literature.** Proportionality of adiabatic dissipation to tau is the usual scaling [C-001].

**Alternatives.** Inductances or bias could have been retuned for the new process; not stated.

**Standard practice.** No spread shown; optional.

**Strongest reading.** As written, for nominal parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Factor of about two in the plot, as expected from the shorter time constant.

### C-08: Energy per junction

**Check.** 9.21e-20/896 = 1.03e-22 J and 4.41e-20/896 = 4.92e-23 J; in units of kB x 4.2 K they are 1.8 and 0.85.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** Recomputed from the totals and 896 junctions.

### C-09: Junction quality value for the high-quality process

**Claim (verbatim).** "Noguchi et al. have reported43 15 kA/cm2 Nb junctions with a quality factor of Rsg/Rn > 15" (p. 5)

**Internal evidence.** Methods turns this into RsgA = 170 ohm um2 using Rn = 17 ohm for a 100 uA junction; the arithmetic is consistent.

**Literature.** Only the abstract of ref 43 was read; it does not state the 15 kA/cm2 or Rsg/Rn > 15 values, and the full text was not reachable [C-008].

**Alternatives.** Sub-gap quality of mixer junctions may not carry over to multi-junction logic wafers.

**Standard practice.** The paper presents the process as an assumption ('Assuming this high-quality junction technology').

**Strongest reading.** Cannot be judged here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5; C-008
- **Would settle it:** The full text of ref 43.
- **Summary:** The source's full text could not be opened and its abstract does not give the values.

### C-10: Junction parameters and maximum frequency

**Check.** Recomputed: beta_c 194 and 889, tau 0.207 and 0.081 ps, fmax 12.4 and 6.9 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods, p. 8
- **Summary:** All six values recompute from the stated inputs.

### C-11: Thermal noise does not change mean dissipation

**Claim (verbatim).** "the mean energy dissipation for adiabatic and nonadiabatic switching does not change with thermal noise" (p. 5)

**Internal evidence.** Used to justify noise-free simulation.

**Literature.** Ref 21 (abstract) reports no lower bound on switching energy with thermal noise [C-004]. Ref 27 (full text) shows 500-run averages at 4.2 K following the noise-free curves for reversible and irreversible gates [C-001].

**Alternatives.** Larger circuits or bit errors are outside those tests.

**Standard practice.** Checked for single gates, not for the adder.

**Strongest reading.** As written, at the gate level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-001
- **Summary:** Abstract of ref 21 and the thermal-noise simulations in ref 27 agree.

### C-12: Work is returned to the power supplies

**Check.** 1e-22 J per junction is about a thousandth of IcPhi0, as expected for adiabatic ac-driven logic. The statement about single-flux-quantum families is a general textbook contrast; refs 44 and 45 were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Summary:** Follows from dissipation far below the switching-energy scale under ac drive; refs not opened.

### C-13: Benefit grows at lower frequency

**Check.** In Fig. 3b the ratio of quasi-reversible to irreversible energy falls steadily from 10 GHz to 0.1 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The gap between the curves widens toward 0.1 GHz.

## Group C summary

- Verdicts: 8 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06
- Registry changes made in this phase: none
