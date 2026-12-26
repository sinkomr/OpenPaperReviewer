# Group B: Spin-wave model

### B-01: Parameter-free agreement

**Claim (verbatim).** "in a remarkable agreement with a microscopic spin-wave model without any fitting parameter" (Abstract; Outlook)

**Internal evidence.** Positions of the dispersion use neutron exchanges with no adjustment, and I reproduce them (B-04). But the spectrum differs from Fig. 1b: upper peak 82.4 against 89.8 meV (7.4 meV, far above the sub-meV width of the measured features' edges); no measured counterpart of the 55–80 meV continuum; calculated weight ends near 91 meV, data near 97 meV; the sharp 62–75 meV bands are not produced. Eq. S27 defines the interaction as the value 'that shifts the calculated peak onto the observed value', so the correction is fitted; Bflip and Bsat enter the field curves from photoluminescence.

**Literature.** Not applicable.

**Alternatives.** A different origin of the upper band (A-04) would explain the mismatch.

**Standard practice.** A parameter-free claim needs the full calculated and measured curves overlaid, with resolution broadening and a residual (P-14). Intensities are normalised, so only shape is tested. (P-7, P-14)

**Strongest reading.** Narrower statement established: with independently measured intralayer exchanges and no adjustment, the model places an edge at 46 meV and a peak at 82 meV near measured features at 47 and 90 meV. The second differs by about 8 meV, and the line shape does not agree. The paper itself notes the shift (p. 4), but the abstract and Outlook do not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b; SI Eq. S27; p. 4
- **Would settle it:** Overlay calculation and background-subtracted data on one axis with all adjustable quantities listed.
- **Summary:** Parameter-free positions lie near two measured bands (one 8 meV off); line shape, intermediate structure and cut-off differ, and the offered correction is fitted.

### B-02: Model captures the full spectrum

**Claim (verbatim).** "The computed lineshape captures the full measured spectrum (Fig. 1(b)), with both predicted peaks clearly resolved in the data." (p. 3, Main)

**Internal evidence.** Fig. 1b, read at 600 dpi: measured bands at about 62, 65.5, 69 and 74.5 meV have no calculated counterpart; near 52 meV the data are within a few counts of the 90 counts/s baseline (about 0.05 of the 90 meV peak height) where the calculation is about 0.4 of its maximum.

**Literature.** Not applicable.

**Alternatives.** Background treatment could change weak continua but not add the discrete bands.

**Standard practice.** See P-14. (P-7, P-14)

**Strongest reading.** Two measured bands lie near two calculated features (one of them 7 meV away).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** Report a quantitative residual over 10–100 meV.
- **Summary:** Several measured bands are absent from the calculation and a calculated continuum is absent from the data.

### B-03: Only the diagonal interlayer bond is active

**Check.** Follows from the Fleury–Loudon polarization factor for in-plane light.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI Eq. S12
- **Summary:** Follows from the Fleury–Loudon polarization factor for in-plane light.

### B-04: Acoustic and optical magnon branches

**Check.** Linear spin-wave theory with Table S1 reproduces Fig. 1d (optical 33.8–45.3 meV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1; C-003
- **Summary:** Linear spin-wave theory with Table S1 reproduces Fig. 1d (optical 33.8–45.3 meV).

### B-05: 46 meV edge from the optical gap

**Check.** Within the model the edge is ω_op(Γ) + ω_ac(Γ) = 45.3 + 0.15 meV; whether the measured band is this edge is A-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 1b
- **Summary:** Within the model the edge is ω_op(Γ) + ω_ac(Γ) = 45.3 + 0.15 meV; whether the measured band is this edge is A-04.

### B-06: 82 meV peak from the M-point saddle

**Claim (verbatim).** "the dominant 82 meV peak Mop−op max from the M -corner saddle of 2ωop (q) in the op + op channel" (p. 3; SI S4, Fig. S2d)

**Internal evidence.** Recomputed from Table S1 and K = 50 µeV: stationary points of 2ω_op are Γ (90.5 meV, maximum), M = (π/a, π/b) (88.3 meV, maximum) and a saddle at about (0.62 π/a, 0.37 π/b) at 82.3 meV. At M the two diagonal bond phases are −1 and +1, so F(M) ∝ Λ₂ − Λ₁: it vanishes only when the two diagonals are projected equally (for example parallel polarization along a or b), not in general.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** A numerical van Hove analysis should locate the gradient zeros. (P-8)

**Strongest reading.** The model does have an op+op peak at 82 meV, from a saddle elsewhere in the zone.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, Eq. S18
- **Would settle it:** Correct the location of the saddle in the text and Fig. S2 caption.
- **Summary:** With Table S1 the M point is a maximum of the optical band at 2ω = 88.3 meV; the 82.3 meV saddle is inside the zone.

### B-07: Blueshift from magnon–magnon repulsion

**Claim (verbatim).** "a ladder/RPA resummation of the quartic spin-wave terms recasts as a repulsive interaction that pushes the optical-optical pair into an antibound state above the bare continuum" (p. 4; SI S5)

**Internal evidence.** The pair is one magnon in layer A and one in layer B (Eq. S16). In Eq. S1 the only terms containing operators of both layers carry J⊥; the single-ion anisotropy is on-site and intralayer exchange acts within one layer. The quartic density term from J⊥ S^z S^z is −J⊥ n_a n_b (attractive). Its size is at most about z⊥J⊥ ≈ 4 × 7.7 µeV ≈ 0.03 meV even with the larger exchange of B-09, about 300 times below the 10–15 meV of SI S5. No Voooo is evaluated and no RPA spectrum is shown.

**Literature.** The cited source [54] [C-006] treats magnon–hole coupling in the doped Fermi–Hubbard model, not this interaction.

**Alternatives.** A different origin of the 90 meV band (A-04).

**Standard practice.** A ladder calculation must compute the vertex from the Hamiltonian, not solve for the value that fits (P-15). (P-15)

**Strongest reading.** Nothing about the shift is established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Eq. S1, S15, Table S1; C-006
- **Would settle it:** Evaluate Voooo from Eq. S1 and show the resulting spectrum.
- **Summary:** Magnons in different layers interact only through the µeV interlayer exchange, so a 10 meV pair interaction does not follow from the paper's Hamiltonian.

### B-08: Flat optical band gives a well-defined antibound resonance

**Claim (verbatim).** "the nearly flat optical band yields a large two-magnon density of states that lets repeated scattering build a well-defined antibound resonance" (p. 4; SI S5)

**Internal evidence.** 2ω_op spans 67.7–90.5 meV (from Table S1), wider than the 10 meV shift; SI S5's estimate assumes W = 5–10 meV.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Show Eq. S28. (P-15)

**Strongest reading.** The optical branch is narrower than the acoustic one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Fig. 1b, SI S5
- **Would settle it:** Plot Eq. S28 with the computed vertex.
- **Summary:** No resonance is computed; the optical pair band is about 23 meV wide, more than the shift it is said to be flat against.

### B-09: Effective interlayer exchange

**Claim (verbatim).** "Inverting Eq. (S30) gives the effective interlayer exchange from the measured Bflip ≈ 0.4 T" (SI S8.1, Eq. S31; Table S1)

**Internal evidence.** Eq. S1 sums over bonds, so E per spin is ∓J z S²/2; equating AFM and FM gives J z S = gµB B, J = 115.8 µeV/T × 0.4 T/(4 × 1.5) = 7.7 µeV. Eq. S29 uses ∓J z S² per spin. The same convention in Eqs. S33–S35 cancels in K (about 50 µeV either way).

**Literature.** Not applicable.

**Alternatives.** A convention in which each bond appears twice would give the printed value but is not that of Eq. S1.

**Standard practice.** State the counting convention. (P-8)

**Strongest reading.** K is unaffected and the Raman line shape does not use J⊥.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eq. S1, S29
- **Would settle it:** Correct Eqs. S29–S31 or state the convention.
- **Summary:** With bonds counted once as in Eq. S1, Bflip = 0.4 T gives J⊥ = 7.7 µeV, twice the quoted 3.9 µeV.

### B-10: Probe reports the dynamical bond correlator

**Check.** A correct statement of what a Loudon–Fleury cross-section measures, if the signal is that process.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1; C-008
- **Summary:** A correct statement of what a Loudon–Fleury cross-section measures, if the signal is that process.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
