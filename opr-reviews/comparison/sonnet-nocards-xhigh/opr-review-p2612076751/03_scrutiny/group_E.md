# Phase 3: Scrutiny, Group E: First-principles calculations

### E-01: The compound is a narrow-gap semiconductor (calculation)

**Claim (verbatim).** "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor" (Abstract; Sec. IV, p. 8; Fig. 6(a))

**Internal evidence.** Fig. 6(a) (MBJGGA, nonmagnetic) gives a 27 meV gap. The same paper reports a zero-gap inverted structure in GGA (Fig. S7(a)), a gap of about 15 meV with partially preserved inversion in the ferromagnetic MBJGGA phase, 0.25 eV with a 1% smaller lattice parameter and 0.11 eV in the FM phase at 1% compression (Fig. 6). The equilibrium lattice parameter is not given, the antiferromagnetic ground state is not calculated (P-37), and the treatment of the Dy 4f shell in the nonmagnetic calculation is not stated (P-36). The measured Hall density of 1e18 cm^-3 and the low-temperature metallic resistivity show carriers, not a clean semiconductor; no experimental gap is extracted (P-38).

**Literature.** [C-013] shows the band inversion strength and order of half-Heuslers depend on the exchange-correlation functional, MBJLDA giving the most reliable order; [C-015] (abstract) says inversion depends on atomic charge and lattice parameter.

**Alternatives.** Functional dependence; lattice-parameter dependence; the 4f treatment.

**Standard practice.** A calculated gap is tied to an observable and checked for functional and lattice dependence (P-35, P-38).

**Strongest reading.** In one functional and a nonmagnetic phase the gap is 27 meV; the result changes with functional, lattice parameter and magnetic phase.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Fig. S7; C-013; C-015
- **Would settle it:** Lattice parameter versus experiment, an AFM calculation, and an activation or optical gap measurement.

### E-02: Trivial band order, as for LuPtSb [16]

**Check.** Fig. 6(a) shows the s-type band above the p-type in the nonmagnetic MBJGGA calculation, as stated; the result is functional dependent (E-01). The comparison with LuPtSb [16] rests on an abstract only [C-015] (LuPtSb is within its 28-compound set but its band order there was not read), and a 2010 paper is not "recent".

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### E-03: GGA gives a zero gap with Fermi level at the Dirac point

**Check.** Fig. S7(a) is described as showing the inverted order at zero gap. A standard GGA calculation of a Pt-based half-Heusler commonly gives an inverted zero-gap structure [C-013], and the paper's own MBJ result differs, which is what it reports.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Ferromagnetic phase lies near the trivial-inverted boundary

**Check.** Fig. 6(c),(d) give about 15 meV with partial inversion at equilibrium and 0.11 eV at 1% compression, with GGA fully inverted (Fig. S7(c)). Proximity to a transition within the sensitivity of the functional is shown for the FM phase, which is not the measured ground state; the AFM phase is not computed.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** AFM calculation with a stated lattice parameter and 4f treatment.

### E-05: Anisotropic valence bands and sensitivity to magnetic polarisation (calculation)

**Claim (verbatim).** "showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization." (Abstract; Sec. IV, p. 9; Figs. 7, 6)

**Internal evidence.** Fig. 7(a)-(d) compare MBJGGA+U bands for the FM phase with magnetisation along [001], [011] and [111] and show differences in the valence-band maximum and in E_F; Fig. 6 compares the nonmagnetic and FM phases. As a calculation result this is shown. It uses U_eff = 8 eV on Dy 4f, a ferromagnetic arrangement and a 1% change in lattice parameter as parameters; E_F shifts are tied to a fixed electron count.

**Literature.** None needed.

**Alternatives.** A band-structure difference between magnetisation directions is expected in any magnetic material with strong spin-orbit coupling; its size depends on the 4f treatment.

**Standard practice.** Report convergence checks and the 4f occupation (P-36).

**Strongest reading.** The calculations show direction-dependent valence bands in the FM phase.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Fig. 6

### E-06: Calculated anisotropy "can account for" the AMR

**Claim (verbatim).** "A comparison of the valence-band structure for the [001], [011], and [111] directions [Figs. 7(b)-(d)] reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (Sec. IV, p. 9; Fig. 7)

**Internal evidence.** No transport quantity is calculated: there is no Fermi surface, velocity or conductivity tensor, and no comparison of calculated and measured harmonics or of their sign. The calculation is for a ferromagnetic arrangement with M along three directions, while the AMR data are at 2 K (AFM, then polarised) and at 4 K (paramagnetic) with B rotating in one plane (C-01). The paper itself says that "a detailed description of the Fermi surface evolution ... is beyond the scope".

**Literature.** None.

**Alternatives.** Ordinary orbital anisotropy of a cubic crystal in a rotating field and the LMR-TMR difference (C-08) give two- and four-fold terms without a magnetisation-direction-dependent band structure.

**Standard practice.** A mechanism for AMR needs at least a calculated resistivity tensor or Fermi surface for the measured plane (P-7, P-36, P-37).

**Strongest reading.** The calculations show that band shapes depend on magnetisation direction; that this accounts for the measured angular MR is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 9; paper: Fig. 7
- **Would settle it:** Compute rho(theta) or the Fermi-surface cross-sections for the measured geometry and compare harmonics and signs.

### E-07: U_eff dependence of the 4f position

**Check.** No calculation with another U_eff is shown, so the statement that smaller values leave the 4f states at the Fermi level is asserted without evidence. If it is right, the 4f states sit at E_F for any U below 8 eV, which affects the nonmagnetic and FM results (P-36).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** DOS for U_eff of 0, 4 and 8 eV in the SM.

### E-08: DOS consistent with the optical conductivity

**Check.** A very small DOS near E_F fits a low carrier density, but the measurement shows a Drude response (D-01) and a metallic-like resistivity below 30 K, and no calculated sigma_1 is compared with Fig. 4(b); the SM labels a measured band near 2.4-2.5 eV (Fig. S6) an estimate of the energy gap, against 27 meV in the calculation. "Consistent" holds for the low DOS only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Calculated sigma_1 from the DFT bands compared with Fig. 4(b).

### E-09: DyPtSb lies close to the trivial/inverted boundary, not a topological semimetal

**Claim (verbatim).** "Rather than identifying DyPtSb as a topological semimetal, the present results suggest that it lies close to the boundary between trivial and inverted electronic structures" (Sec. V, p. 10)

**Internal evidence.** Support: MBJGGA (nonmagnetic) trivial at 27 meV, GGA inverted at zero gap, FM partly inverted at about 15 meV and trivial at 1% compression (E-01, E-03, E-04); an optical null (D-07, D-08). No experiment measures band order; the antiferromagnetic phase is not computed; the optical null does not distinguish (D-08). The statement is hedged ("suggest").

**Literature.** [C-013], [C-015]: band order depends on functional and lattice parameter in half-Heuslers.

**Alternatives.** A trivial or inverted order could be determined only by ARPES or quantum oscillations; calculations differ by functional.

**Standard practice.** A topological classification needs an experimental handle (ARPES, surface states or Berry phase).

**Strongest reading.** Calculations place the compound near a boundary in the tested approximations; the actual band order is not determined, and the optical evidence offered does not exclude Dirac-like carriers.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7, S7; C-013; C-024
- **Would settle it:** ARPES or quantum-oscillation phase for the band order.

### E-10: Sb-based half-Heuslers near the boundary [16]

**Check.** Only the abstract of [16] was read: it studies 28 half-Heusler compounds and states that inversion strength depends on atomic charge and lattice parameter [C-015]; it does not, at abstract level, say that Sb-based members are near the boundary. The statement is plausible and consistent with the paper's own calculation; the source could not be fully checked.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low

## Group E summary

- Verdicts: 2 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
