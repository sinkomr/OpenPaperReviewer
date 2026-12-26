# Group F: Symmetry analysis

### F-01: all TRS-breaking momentum-space states are nodal

**Claim (verbatim).** "all possible TRS breaking order parameters from the E-channel, T1 -channel and T2 -channel will lead to nodal superconducting gap functions." (p. 8)

**Internal evidence.** For E, the singlet components vanish together on the eight body diagonals (checked). For T1 and T2 only the (1, ±i, 0) state is examined, not other TRS-breaking combinations such as (1, ω, ω²). The d-vectors printed for T1 and T2 do not follow from Table S2: (1, i, 0) on the T1 rows gives (-ikz, ky, ikx - kz), not (-ikz, kz, ikx - ky); T2 is similar. Table S2 also mixes diagonal terms (kx x - ky y type) into the T1 and T2 vector bases. Main text and supplement give different E functions (the √3 is missing on p. 15) (P-12). Accidental A1+iA2 combinations are outside the analysis.

**Literature.** Standard GL classification.

**Alternatives.** Other TRS-breaking minima; multiband gaps.

**Standard practice.** Enumerate all minima with a correct basis.

**Strongest reading.** The particular states examined have nodes on a spherical Fermi surface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7-8, Table S2
- **Would settle it:** corrected basis functions and all minima of Eq. 7.
- **Summary:** Only some TRS-breaking states are examined and the printed T1, T2 d-vectors do not follow from the table.

### F-02: GL phase condition

**Claim (verbatim).** "The TRS-breaking states (η1 , η2 ) = √12 (1, ±i) emerge when the ratio of GL parameters satisfies β ′ /β > 0." (Fig. 4 caption)

**Internal evidence.** In Eq. 6, (η1*η2 - η1η2*)² equals -1 for (1, ±i)/√2 and 0 for (1, 0). The free energies are β - β' and β, so the TRS state wins when β' > 0. A bounded quartic free energy needs β > 0 (and β > β'), and there β'/β > 0 is the same condition. The β < 0 half of Fig. 4a, including its TRS region at β' < 0, is outside the stable range; comparing the quartic terms there would give the opposite assignment.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Draw only the stable region.

**Strongest reading.** For β > 0 the stated condition is right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 6, Fig. 4a
- **Would settle it:** Fig. 4a restricted to β > 0 and β > β'.
- **Summary:** The condition holds for β > 0, the stable region; the β < 0 half of Fig. 4a is unphysical and mislabelled.

### F-03: loop-supercurrent state

**Claim (verbatim).** "Symmetry analysis based on the Ginzburg-Landau theory suggests a loop-supercurrent-ordered superconducting state, yielding a full gap alongside spontaneous TRS breaking." (Abstract)

**Internal evidence.** pp. 15-16 show that a complex combination of the two-fold eigenvectors of a 12×12 Pd-site matrix is allowed (eigenvalue 0.486 recomputed). No quasiparticle spectrum is computed, so "full gap" is not shown. The example matrix has a non-degenerate eigenvalue 1.656 and three-fold ones at 0.245, 0.142, 0.070; nothing selects the two-fold channel. Eq. 24 gives phases ±60°, 180°; Eqs. 21-22 give ±120°, 0°, the time-reversed partner up to a sign (cosmetic).

**Literature.** The source of the construction says its gap zeros are accidental, so it "allows for the spectrum to be fully gapped"; this is possibility, not necessity [C-005].

**Alternatives.** Conventional s-wave with no TRS breaking fits everything that is established (P-6).

**Standard practice.** Compute the Bogoliubov spectrum with the material's bands.

**Strongest reading.** Symmetry permits a loop-supercurrent state that could be fully gapped.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: pp. 15-16; C-005
- **Would settle it:** established TRS breaking and a band-resolved gap calculation.
- **Summary:** The state is symmetry-allowed; neither its selection nor its full gap is shown, and the TRS premise is unestablished.

## Group F summary
- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
