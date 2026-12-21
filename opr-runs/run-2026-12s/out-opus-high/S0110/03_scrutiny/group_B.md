# Group B: Transport in the CCR

Passages re-read: §3.1 (p. 4–5), Fig. 1b, 1c, Fig. 2b, Fig. 4a (cropped at 300 dpi; Fig. 1b also measured from the pixel columns of the coloured traces), Eq. 1 and its definitions (p. 8).

Readings used throughout this group (Phase 0, §3): in Fig. 1b (CCR, 4.5 K) the forward sweep (− → +) stays at V = 0 from ≈ −2 mA to **+12.1 mA**; the backward sweep (+ → −) stays at V = 0 from ≈ +2.2 mA to **−12.2 mA**. Current step 1 mA, so each value is ± 1 mA. Fig. 4a shows the same loop. In Fig. 1c (4 K) the switching currents are ≈ ±17 mA at 0 T and ≈ ±12.5 mA at 0.5 T, equal in magnitude at every field to within ≈ 0.5 mA reading.

### B-01: Pronounced hysteresis in the CCR

**Check.** In Figs. 1b and 4a the superconducting-to-resistive switch occurs at |I| ≈ 12 mA and the return to V = 0 at |I| ≈ 2 mA on both sweep directions, so the loop encloses ≈ 10 mA of hysteresis on each side; Fig. 1c shows the same at every field. Single sweeps only, number of repeats not stated (P-20), which does not matter for a ten-step effect.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Switching ≈12 mA versus retrapping ≈2 mA on both polarities (Figs. 1b, 4a) is pronounced hysteresis.

### B-02: Pronounced current-direction asymmetry in the CCR (abstract)

**Claim (verbatim).** "Pronounced current-direction asymmetry and hysteresis are observed in current-voltage characteristics measured in a closed-cycle refrigerator (CCR)." (Abstract, p. 1; judged here for the asymmetry, the hysteresis being B-01)

**Internal evidence.** The paper defines the SDE as Ic+ ≠ Ic− (p. 2). The critical (superconducting-to-resistive) current for positive current is +12.1 mA (forward sweep) and for negative current −12.2 mA (backward sweep), Fig. 1b; the retrapping currents are ≈ +2 and ≈ −2 mA. Every feature of the forward branch at +I has its mirror image on the backward branch at −I: the loop is unchanged under (I, V) → (−I, −V) within the 1 mA step. The diode efficiency of [3] (C-001, Eq. 7) is (12.1 − 12.2)/(12.1 + 12.2) = −0.004, with an uncertainty of ≈ √2 × 1 mA / 24.3 mA ≈ 0.06 from the step size: zero. The same holds at 4 K for all fields 0–0.5 T (Fig. 1c). The asymmetry the paper reports comes from Eq. 1, which compares the switching current of one sweep with the retrapping current of the same sweep (C-04): that is the hysteresis of B-01 again, not a dependence on current direction.

**Literature.** C-001 defines the SDE and its efficiency from the two critical currents, and treats return currents separately. C-002 measures Ic+ and Ic− as the superconducting-to-normal transitions and sets aside the much smaller retrapping currents, "often attributed to self-heating".

**Alternatives.** A genuine but small asymmetry below the 1 mA step (< ≈ 4%) cannot be excluded; nothing larger is present.

**Standard practice.** Comparing Ic+ with |Ic−|, each measured from the superconducting state, with repeated sweeps (P-24, P-25, P-27). Not done.

**Strongest reading.** The CCR I–V curves are strongly hysteretic and reciprocal: |Ic+| = |Ic−| within ≈ 1 mA.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Fig. 4a, Fig. 1c, p. 4 and 7; paper: Eq. 1 definitions, p. 8; C-001
- **Would settle it:** Ic+ and |Ic−| from repeated sweeps started at zero current in each direction.
- **Summary:** Positive and negative critical currents are equal (+12.1 vs −12.2 mA, Fig. 1b); the reported asymmetry is switching vs retrapping hysteresis.

### B-03: Switching currents differ between polarities

**Claim (verbatim).** "In particular, the switching currents differ between the two current polarities, resulting in a pronounced diode-like, nonreciprocal transport response." (§3.1, p. 4)

**Internal evidence.** As in B-02: the switching currents from the superconducting state are +12.1 mA and −12.2 mA (Fig. 1b; Fig. 4a), equal within the 1 mA step. What differs between the two polarities within a single sweep is the type of transition: switching at one end, retrapping at the other. The restatement on p. 8, "distinctly different switching currents in the two current directions", rests on the same figure.

**Literature.** C-001; C-002 (as in B-02).

**Alternatives.** None needed: the figure answers the question.

**Standard practice.** P-24, P-25.

**Strongest reading.** Within one sweep, the current at which the film leaves the superconducting state differs from the current at which it re-enters it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1b, p. 4; Fig. 4a, p. 7; C-001
- **Would settle it:** the same as B-02.
- **Summary:** The two switching currents are +12.1 and −12.2 mA; the curve is reciprocal, so the headline asymmetry claims fall with this one.

Severity note: B-03 is not itself headline, but if this finding is right the headline claims B-02 and F-05 do not stand in any narrower form; by the rubric's test it is Critical.

### B-04: Asymmetry persists under magnetic field

**Claim (verbatim).** "The I-V curves retain their hysteretic behavior and current-direction asymmetry under a magnetic field, indicating that the nonlinear transport response persists beyond the zero-field condition." (§3.1, p. 4)

**Internal evidence.** Fig. 1c (4 K): at each field the positive and negative switching currents are equal in magnitude (≈ ±17 mA at 0 T, falling step by step to ≈ ±12.5 mA at 0.5 T; for each field the positive and negative switching edges mirror each other to within ≈ 0.5 mA), and the retrapping currents are ≈ ±3 mA. Hysteresis persists; current-direction asymmetry is absent at every field. Only positive fields were applied, so the field-odd test that the paper's own introduction describes as characteristic of the SDE (p. 2) was not made. The caption's "field-dependent nonreciprocal transport response" has no support in the panel.

**Literature.** C-001: the SDE efficiency reverses sign with field polarity (Fig. 1 caption, "η … changes its sign when the polarity of magnetic field (B) is reversed").

**Alternatives.** Not applicable.

**Standard practice.** B → −B and ΔIc(B) (P-26). Not done.

**Strongest reading.** The hysteretic loop persists to 0.5 T with field-reduced, polarity-symmetric switching currents.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c and caption, p. 4
- **Would settle it:** ΔIc = Ic+ − |Ic−| versus B for both field polarities.
- **Summary:** At every field in Fig. 1c the positive and negative switching currents are equal; only the hysteresis persists.

### B-05: Critical current decreases with field

**Check.** In Fig. 1c the switching current falls monotonically from ≈ 17 mA (0 T) to ≈ 12.5 mA (0.5 T), as stated. The text says "JC", but no film width or probe geometry is given, so this is a current, not a current density (P-3, Q-8); a wording point only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Switching current falls from ≈17 to ≈12.5 mA between 0 and 0.5 T (Fig. 1c).

### B-06: Hysteresis plus asymmetry indicates weakly coupled regions

**Claim (verbatim).** "The simultaneous observation of hysteresis and current-direction asymmetry indicates that the superconducting transport is nonlinear and may involve weakly coupled or spatially inhomogeneous superconducting regions." (§3.1, p. 4)

**Internal evidence.** "Nonlinear" is plain from the I–V curves. The inference to weakly coupled regions is built on the current-direction asymmetry, which is absent (B-03). Hysteresis alone in a film carrying ≈ 1 mW after switching (I²Rn = (12 mA)² × 7.2 Ω ≈ 1.0 mW) has an ordinary electrothermal explanation (C-003).

**Literature.** C-003 shows directly that switching/retrapping hysteresis in lateral junctions comes from overheating in the resistive state.

**Alternatives.** Self-heating hysteresis in a homogeneous film; nothing in the paper rules it out, and the paper later adopts it.

**Standard practice.** Weak-link transport would be tested by Fraunhofer-like field dependence, Shapiro steps or junction-like I–V shape (P-8).

**Strongest reading.** The transport is nonlinear and hysteretic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 1b, p. 4; C-003
- **Would settle it:** a weak-link signature (e.g. Shapiro steps or interference patterns in Ic(B)).
- **Summary:** Rests on an asymmetry that is absent; hysteresis alone does not indicate weak links.

### B-07: Weak links underlie the nonreciprocal response (Fig. 2 caption)

**Claim (verbatim).** "The schematic microstructure and corresponding asymmetric transport highlight the role of intrinsic weak links in the nonreciprocal response of the granular superconducting film." (Fig. 2 caption, p. 5)

**Internal evidence.** Fig. 2a is a schematic; no measurement locates oxide between grains (A-08), and there is no nonreciprocal response to explain (B-03). The paper itself later concludes the response "cannot be attributed solely to an intrinsic weak-link" mechanism (p. 10).

**Literature.** None cited.

**Alternatives.** As B-06.

**Standard practice.** As B-06.

**Strongest reading.** A hypothesis, illustrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-08, B-03
- **Basis:** paper: Fig. 2, p. 5
- **Would settle it:** spatially resolved evidence of intergranular oxide plus a junction signature in transport.
- **Summary:** A schematic and an absent asymmetry cannot establish a role for weak links.

### B-08: Fig. 2b shows distinct I+ and I− branches

**Check.** Fig. 2b plots one trace, labelled "I+ (forward)", which follows the forward branch of Fig. 1b (zero voltage from ≈ −2 to ≈ +12 mA). No I− branch is shown, so the caption's "distinct I+ and I- branches" does not describe the panel, and a single branch cannot show polarity asymmetry. Labelled "Representative", so the reuse of the Fig. 1b data is not itself a problem (P-19).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2b and caption, p. 5
- **Would settle it:** a corrected caption or the missing branch.
- **Summary:** Only the forward branch is plotted; the caption describes two branches and an asymmetry the panel cannot show.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
