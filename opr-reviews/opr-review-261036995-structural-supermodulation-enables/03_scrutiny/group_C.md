# Group C: HAADF-STEM validation and the bulk axis assignment

Re-read for this group: p. 4, Fig. 2a–b at 250 dpi, Fig. 2c, Methods (HAADF-STEM), and the Raman results of Group B.

### C-01: SM visible in the 45° lamella

**Check.** At 250 dpi, Fig. 2a shows rows of bright Bi columns with a gentle periodic undulation along the horizontal direction, inside and outside the red box; Fig. 2b shows straight rows. This is the expected contrast for a projection along a, perpendicular to the modulation wavevector along b [C-002]. Imaging conditions (21 mrad, 64–200 mrad) are given; dose, lamella thickness and the simulations and Fourier transforms (SI S2, S3) are not available (P-26, P-27). One field of view per lamella is shown. The undulation is visible, so the observation holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: No modulation in the 135° lamella

**Check.** Fig. 2b shows flat BiO rows with regular spacing, as stated, and as expected when viewing along b, where the modulation is projected out. Same limits as C-01 (single field, SI missing).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: STEM independently confirms 45° = b

**Claim (verbatim).** "This independently confirms the assignment of the 45° direction to the b-axis." (p. 4)

**Internal evidence.** Two lamellae cut at 45° and 135° to the Laue reference show modulated and unmodulated BiO layers (C-01, C-02), matching the Raman extrema (B-04). STEM is a different physical probe from Raman, so this is a genuinely independent line of evidence (P-8). The description "cut at 45°" does not say whether 45° is the lamella plane or its normal, but the zone-axis labels [100] and [010] and the physics (modulation seen when viewing along a) fix the meaning consistently.

**Literature.** [20] [C-002]: modulation wavevector along b*; the arXiv version also reports amplitude varying by about 50% over micrometres, with a correlation length of about 50 µm.

**Alternatives.** (1) The lamellae and the Raman spot sample different regions of a crystal with 90°-rotated domains; the paper does not say where the lamellae were taken relative to the Raman spot (Q-10), but a 90° domain inside a cleaved single crystal would be unusual, and [C-002] reports amplitude variations, not rotation of the modulation direction. (2) Misalignment of the FIB cut by a few degrees: this does not change which of two orthogonal directions is modulated. (3) FIB damage hiding the modulation in one lamella (P-25): both lamellae were prepared the same way and the 135° image shows sharp columns, so selective damage is unlikely.

**Standard practice.** Correlating a spectroscopic orientation signal with real-space imaging on the same crystal is a sound design. Replication on a second crystal would be good to have (P-16) but is not needed for this crystal-level claim.

**Strongest reading.** For this crystal, the 45° direction is the b axis, by two independent probes.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Mechanism of the 118 cm−1 anisotropy from Bi spacing along a

**Claim (verbatim).** "reveals an alternating short-long spacing of the Bi atoms which directly modulates the lattice polarizability along the transversal direction, corresponding to the a-axis. This electronic transition is maximal along the ordered a-direction because of the absence of SM-induced disorder" (p. 4)

**Internal evidence.** Fig. 2b shows Bi rows; no measurement of the spacing, of polarizability or of an "electronic transition" is shown. The SI items said to hold crystallographic details (S2, S3) are missing. The mechanism here (order along a, disorder along b) is different from the one given on p. 6 (F-08: coupling to SM-reconstructed intermediate states with opposite weighting), and the paper does not reconcile the two.

**Alternatives.** Any mechanism giving |Raa| > |Rbb|, including the resonance picture the paper itself proposes later.

**Standard practice.** A mechanism for a tensor anisotropy is normally supported by a calculation of the Raman tensor or by a measured dependence (P-7).

**Strongest reading.** A qualitative suggestion consistent with, but not tested by, the data.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 versus p. 6
- **Would settle it:** a calculated Raman tensor for the 118 cm−1 mode in the modulated structure.

### C-05: b axis at the 27 cm−1 maximum, in counter-phase with the 118 cm−1 mode (H-2)

**Claim (verbatim).** "we assign the b axis, along which the incommensurate structural supermodulation propagates, to the intensity maximum of the ∼27 cm−1 supermodulation mode, which varies in counter-phase with the ∼118 cm−1 Bi/Sr mode, along the a axis." (Abstract)

**Internal evidence.** Raman: the 27 cm−1 maximum and the 118 cm−1 minimum coincide at ~45° and the reverse at ~135° (B-04, B-05; Fig. 1e, Fig. 4a–c, Fig. 4e). STEM: the modulated direction is 45° (C-03). Together these establish the correspondence on this crystal at 532 nm. The raw angle data (SI S1) and the STEM details (S2, S3) are missing, but Fig. 4a–c display the data in another form and Fig. 2 shows the images.

**Literature.** Consistent with the modulation along b* [C-002]; the assignment literature [34] could not be checked [C-006].

**Alternatives.** Instrumental polarization dependence would affect all modes alike; at 532 nm the ~61 and ~460 cm−1 modes are nearly isotropic (5% and 3%, Table I), which acts as an internal control against an instrumental artefact on this setup (P-6). A crystal-to-crystal change in the sign of the 118 cm−1 anisotropy is not excluded, because only one crystal was measured (P-16), but this affects generality (D-02), not this assignment.

**Standard practice.** Two independent probes on the same crystal, with an internal isotropic reference mode, is a careful design. Missing: uncertainty beyond fit statistics (B-04), a second crystal, and the raw data.

**Strongest reading.** The claim as written, for this crystal at 532 nm excitation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (B-06), C-05 (D-02, G-01, G-07)
- Registry changes made in this phase: none
