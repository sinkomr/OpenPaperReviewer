# Phase 3: Group B, measured one-dimensional chains

### B-01: Reconstruction from measured responses

**Claim (verbatim).** "From the complex response matrix measured between all sites (Fig. 1D,E), we reconstruct each chain’s phase-space Hamiltonian" (p. 3; abstract; pp. 6-7)

**Internal evidence.** Shown: response matrices (Fig. 3D,H) and symbol phase (Fig. 3E,I). The reviewer rebuilt the calibrated matrices from the raw spectra with independent code and obtained the printed traces and windings [C-013].

**Literature.** Inversion of a two-port response matrix to obtain a tight-binding Hamiltonian is established [C-004].

**Alternatives.** The per-source complex factors are essential (the source phases are arbitrary and span the full circle); without them reciprocity fails (relative asymmetry above 1) and so does the reconstruction. With them, the reciprocity residual is 0.09 (Case 1) and 0.19 (Case 2). Neither the frequency alignment nor the time gate changes the windings.

**Standard practice.** Comparison of the reconstructed couplings with the design (P-11) is missing; see B-02.

**Strongest reading.** The symbol of the chiral blocks is reconstructed well enough to fix signs, zeros and windings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-013; C-004
- **Summary:** Reproduced from raw data; magnitude fidelity is treated in B-02.

### B-02: Off-diagonal blocks as couplings

**Claim (verbatim).** "Near cavity resonance, onsite detuning and uniform loss reside in the diagonal sublattice blocks of −𝐺 ˆ︁−1 ( 𝑓 ), whereas its off-diagonal blocks capture the intersublattice couplings of 𝐻" (pp. 6-7)

**Internal evidence.** No comparison of measured with designed couplings is printed. From the deposited matrices (reviewer analysis, Hermitianised chiral blocks): intracell signs and sign changes match the design. Magnitudes do not. In units of the mean intercell coupling, most interior intracell values are 20-80 % of design in Case 1 and 24-93 % across Case 2; their raw entries also have large imaginary parts. Case 2 intercell couplings (mean of each bond pair), designed uniform, range from 1.35 to 3.42 (ratio 2.5). With one fitted complex scale, the relative error against design is 0.54 (0.27 in Case 1); full-wave data give 0.03.

**Literature.** Ref. 54 shows the inversion is valid for a suitably normalised response [C-004].

**Alternatives.** The deviation can come from fabrication, port coupling that differs between cavities, temperature drift between acquisition days (April and July 2026), or the calibration; the paper does not separate these.

**Standard practice.** P-11 asks for this comparison.

**Strongest reading.** The off-diagonal blocks give the coupling signs and the positions of the sign changes; they are not a quantitative measurement of the couplings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 6-7; C-013
- **Would settle it:** A bond-by-bond table of reconstructed against designed couplings, with repeat measurements.
- **Summary:** Signs and sign changes match design; magnitudes deviate strongly in both chains.

### B-03: Measured chiral density

**Check.** Fig. 3C,G show the B/A pattern of the tight-binding maps (Fig. 2H,I), and the traces reproduce (B-08). The map uses the near-zero projector of the chirally projected operator, so its sublattice labels follow that construction (see B-07, B-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3C,G; C-013
- **Summary:** Pattern matches prediction and reproduces.

### B-04: Vortices in the measured symbol

**Check.** A plaquette search of the whole (x, k) plane on the measured symbol finds exactly two vortices in Case 1, at cells 7.55 (k = 0.99 π, +1) and 8.1 (k = 0, −1), against a design zero at 7.5, and four in Case 2 at cells 3.8 and 11.4-11.6, against 3.75 and 11.25 (reviewer analysis of C-013).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3E,I; C-013
- **Summary:** Vortices are where theory puts them, and there are no others.

### B-05: Measured shell windings

**Claim (verbatim).** "evaluates to −1 and +1 in Case 1, and −1, +1, +1 and −1 in Case 2 in both experiment and simulation" (p. 7; Fig. 3F,J; abstract)

**Internal evidence.** Reproduced from the raw spectra. The windings stay correct with the time gate removed, with the reciprocity frequency shifts removed, with the Wigner window between 1 cell and none, and, with default processing, from 2266 to 2325 Hz (Case 1) and 2256 to 2325 Hz (Case 2) [C-013]. Shells at k = ±π/2 give zero.

**Literature.** The shell winding is the semiclassical shell invariant [C-001].

**Alternatives.** The winding is set by the signs of the reconstructed couplings, so it tests that the fabricated couplings and their calibration have the designed signs; its frequency independence is expected because on-site and frequency terms lie in the discarded diagonal blocks. It is not by itself evidence for modes (see B-11).

**Standard practice.** No control sample without a sign change (P-4); not needed for the values. Gap along the shell is open: minimum |q| over median 0.21-0.55 (0.06 for one Case 2 shell without the window).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3F,J; C-013; C-001
- **Summary:** Independently reproduced and robust to processing choices.

### B-06: Null and enlarged shells

**Check.** Shells placed at k = ±π/2 on the measured data give winding 0 in all six cases tried (reviewer). The deposited translation and expansion scans show the steps −1, 0, +1 and −1 to 0 [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-013
- **Summary:** Reproduced for empty shells; scans in the deposit agree.

### B-07: Near-zero count

**Claim (verbatim).** "The number of these near-zero states is read from the spectrum reconstructed from the measured response rather than imposed, as two (Case 1) and four (Case 2) eigenvalues are more than a factor of 30 smaller in magnitude than the rest" (p. 7; Fig. S3c,d)

**Internal evidence.** For the operator H_ch the ratios reproduce (238 in Case 1, 42 in Case 2). H_ch keeps only the off-diagonal sublattice blocks of −G^-1, Hermitianised, so it is exactly chiral. For the full −G^-1 with the mean diagonal removed, the ratio of the (2m+1)th to the 2mth smallest eigenvalue magnitude is 4.3 (Case 1) and 1.4 (Case 2); on real parts it is 6.7 and 3.0. Over 2250-2325 Hz, default processing, the magnitude ratio never exceeds 5.8 and 3.4 [C-013]. The H_ch ratio also depends on frequency: about 9 at 2305 Hz in Case 2.

**For the authors.** The paper says it uses a Hermitianised chiral operator (p. 7). The two- and four-state clusters also survive without it: they stay separated from the other eigenvalues along the path from H_ch to the full matrix (the deposit computes this path), and their traces (−0.93, +0.93; −0.77, +0.75, +0.77, −0.75) match those printed in sign and roughly in size. The count is therefore not created by the projection; the factor of 30 is.

**Standard practice.** State the size of the discarded terms next to the isolation factor (P-12).

**Strongest reading.** The factor of more than 30 holds for the chirally projected operator; in the full inverse response the clusters exist but are far less isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-013
- **Would settle it:** Report the spectrum of the full −G^-1 (mean on-site term removed) beside that of H_ch.
- **Summary:** The factor of 30 holds only after chiral symmetry is imposed; the full response keeps the two- and four-state clusters, far less isolated.

### B-08: Measured mode traces

**Check.** All six values reproduce from the raw spectra to the printed digits. Without gating or frequency shifts they move by at most about 0.03 [C-013]. No uncertainty is given and each chain is a single sample measured once per source-receiver pair (P-2, P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7; C-013
- **Summary:** Reproduced to the printed precision.

### B-09: Frequency stability

**Check.** Across 2270-2305 Hz the reviewer's traces stay within about 0.05 of the printed values (0.08 at 2260 Hz) [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-013
- **Summary:** Reproduced.

### B-10: Cancellation of traces

**Check.** From the printed values the sums are −0.025, +0.032, −0.004 and +0.011.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7
- **Summary:** Arithmetic agrees.

### B-11: Independence of the two sides

**Claim (verbatim).** "The shell windings and mode traces derive from the same measured response matrix, but their agreement is not automatic, since each winding samples only the gapped shell and each trace measures the chiral weight of near-zero states inside it" (p. 7)

**Internal evidence.** Both numbers come from the off-diagonal blocks of the same −G^-1 (with a window for the winding, Hermitianised for the trace). The deposit's homotopy between the two symbols keeps all windings.

**Literature.** The mode-shell correspondence is a theorem for chiral operators in the semiclassical regime [C-001]. Once H_ch is built to be chiral, agreement of its mode index with the winding of its symbol is what the theorem predicts for any smooth enough H_ch, whatever device produced it.

**For the authors.** Traces computed from the full, unprojected −G^-1 agree as well (B-07), so the agreement does not come from Hermitianisation; it still rests on the same response.

**Alternatives.** The agreement therefore checks numerical consistency and smoothness more than it tests the physics. The more independent evidence for the mode side is the sublattice-selective response without projection (C-01): 21 and 20 dB in Case 1, 13-15 dB in Case 2.

**Standard practice.** P-12.

**Strongest reading.** The two are computed differently, but are not independent experimental tests of the correspondence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-001
- **Would settle it:** A mode-side measurement that does not use the reconstructed couplings, such as resolved spectra with sublattice and momentum of each mid-gap resonance.
- **Summary:** For a chiral matrix the agreement is predicted by the theorem itself; independent support comes from the unprojected response.

## Group B summary

- Verdicts: 8 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
