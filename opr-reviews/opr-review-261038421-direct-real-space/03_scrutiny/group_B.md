# Group B: The SJTM signal and its theory

Passages re-read: pp. 2–3, p. 8 (Eq. 1), SM pp. 17–18, 21–22; Fig. 1E–F; figs. S3, S10.

### B-01: Fluctuation-dominated Cooper-pair tunneling signatures

**Check.** Fig. 1E–F show, as the setpoint current rises from 0.1 to 4.5 nA at Vs = 5 mV, an I–V with a local maximum Im ≈ 65 pA at roughly +70 µV (and a mirror minimum) and a zero-bias conductance peak up to ≈2 µS with negative-conductance shoulders. This is the shape expected in the phase-diffusive regime described by Naaman et al. [C-009] and seen in later SJTM work (ref. 37 [C-005]).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Im ∝ gJ ∝ Ic²

**Claim (verbatim).** "The Im is proportional to the zero-bias conductance gJ = dI/dV (V = 0) (fig. S3), and both Im and gJ are proportional to the square of the Josephson critical current Ic (26, 29–31, 37)." (p. 3)

**Internal evidence.** Fig. S3 shows Im linear in gJ over 0–2 µS (about 12 points, through the origin). The Ic² dependence is taken from theory (P(E)/IZ) and not tested directly: the usual test is that gJ (or Im) scales as the square of the normal-state junction conductance as the tip approaches (P-44). Fig. 1E–F contain the data for such a plot (setpoints 0.1–4.5 nA), but it is not shown. Recomputed: Im/gJ ≈ 65 pA / 2.0 µS ≈ 33 µV, constant, as fig. S3 implies.

**Literature.** Ref. 37 [C-005] states that the maximum Josephson current is proportional to Ic² in this regime; Naaman et al. [C-009] describe the fluctuation-dominated regime. Refs. 29–31 (records checked, not opened) are the standard theory.

**Alternatives.** A non-Josephson zero-bias feature would not show the antisymmetric I–V with a current maximum at tens of µV; Fig. 1E rules this out.

**Standard practice.** Showing gJ ∝ GN² (P-44) is good practice; optional for this claim because the relation is standard and Im ∝ gJ is shown.

**Strongest reading.** As written, with the Ic² step resting on established theory.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: fig. S3, Fig. 1E–F; C-005; C-009

### B-03: Tip gap Δt ≈ 0.92 meV

**Check.** Fig. S10C marks Δs ≈ 1.41 meV and Δt + Δs ≈ 2.33 meV on Pb/Si(111); 2.33 − 1.41 = 0.92 meV, as stated. No uncertainty is given (P-3). A Pb-coated tip gap below bulk Pb (~1.35 meV) is common and does not affect any claim. Whether the same tip was used for Fe(Te,Se) is not stated ("prepared using the same recipe", P-46).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Interference between channels survives the DCB regime

**Claim (verbatim).** "if there are multiple Josephson tunneling channels, their interference depends on the relative phase-difference between the different channels, which can survive in this regime and provide rudimentary phase-sensitivity for the SJTM (32)." (p. 2)

**Internal evidence.** SM pp. 21–22 argue that only the relative phase of channels within one junction needs to be stable, as in a SQUID. Within lowest-order tunneling, Ic(r) is a coherent sum over pockets (SM Eq. for Ic(r)) evaluated before the fluctuating tip–sample phase enters, so the argument is consistent.

**Literature.** Karan et al. [C-007] demonstrate exactly this kind of two-channel interference, with sign sensitivity, in an STM junction in the DCB regime. The extension to channels from two Fermi pockets is the paper's step.

**Alternatives.** None that would undo the principle; the open question is only whether the specific channels behave as assumed (handled in D-01, D-06).

**Standard practice.** A precedent experiment plus an argument is what such a claim needs.

**Strongest reading.** As written ("can survive", "rudimentary").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM pp. 21–22; C-007

### B-05: σ-odd pairing forces Ic = 0 at invariant positions

**Claim (verbatim).** "Particularly, if the pairing function of the sample is odd under certain symmetry operation … enabling the symmetry-protected zero Josephson critical current [Ic(r) = 0] at the high symmetry positions" (p. 8)

**Internal evidence.** The argument: with an s-wave tip, Ic(r) inherits the transformation of Fs(r,r); if Fs is odd under an operation Ô, Ic(Ôr) = −Ic(r), so Ic = 0 where Ôr = r. This is correct within lowest-order tunneling provided the tunneling matrix element (tip apex orbital and its coupling) is itself invariant under Ô. The paper does not state this assumption or test the tip's symmetry (P-47). A tip apex with px/py character or an asymmetric cluster would break it and shift or fill in the zeros; observing zeros on the mirror lines with two tips (C-07) is itself indirect evidence that the junction is symmetric enough.

**Literature.** Choubey and Hirschfeld [C-001] derive the same expression and state that, for a dx²−y² sample and an s-wave tip, Ic vanishes where the d-wave symmetry is exact, independent of the tip and Wannier details within their model.

**Alternatives.** A symmetric junction with a σ-even pairing function gives no forced zero (relevant to D-05, D-06), and a non-symmetric junction can remove forced zeros; neither undoes the logical statement.

**Standard practice.** For a symmetry argument, stating its assumptions is what is needed; the omission of the junction-symmetry assumption is a note.

**Strongest reading.** As written, under the implicit assumption of a symmetric junction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, Eq. (1); SM pp. 17–18; C-001

### B-06: gJ cannot give the sign of Ic

**Check.** Follows from gJ ∝ Ic² (B-02); the paper states it explicitly in SM p. 21 and describes its method as "partial phase-sensitivity". This statement matters for how the title (D-11) is read.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Phase-sensitive tests established d-wave in cuprates

**Check.** Established; Tsuei and Kirtley [C-012] (a 2000 review by the authors of ref. 2, abstract read) state that phase-sensitive tests provide strong evidence for predominantly d-wave pairing in hole- and electron-doped cuprates. Refs. 1–4 records match.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Phase-sensitive tests in FeSCs complicated by multiband pairing

**Check.** Hirschfeld, Korshunov and Mazin (ref. 5) [C-013, abstract] describe gap structures that "vary substantially from family to family" with likely s± symmetry, supporting the complexity part; refs. 23–25 (records checked) are the few junction experiments the paper names. The statement is a fair summary of the field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-05, B-06 (C-04, D-01, D-02, D-05, D-11, F-03)
- Registry changes made in this phase: none
