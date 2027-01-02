# Group C: Anisotropy, gap and spin-flop

### C-01: Moment direction

**Check.** Reviewer minimisation of the full model gives moments along a within 2.4°, canted in the ac plane, with no b component (the b canting needs DMI). This agrees with the description of Rousse's result given by Liang et al. [C-003].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3; C-003
- **Summary:** Dipole energy alone puts the moments close to a.

### C-02: Gap reproduced with a discrepancy

**Check.** Model branches at the zone centre are 0.405 and 0.527 meV (reviewer); integrated centroid 0.608 meV against 0.714(2) meV measured (p. 11). The paper states the discrepancy. 'Semi-quantitatively' (abstract) is accurate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 15-20% low, as the paper says.

### C-03: Spin-flop at 4.3 T

**Check.** Fig. 4 shows a sharp jump at ±4.3 T (read ±0.1 T) with no visible hysteresis. No uncertainty, sample mass or alignment tolerance is given. Liang et al. show M(H) along b only [C-003].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The jump is plainly in the data.

### C-04: Simulated spin-flop at 3.5 T

**Check.** Reviewer minimisation: the collinear state gives way at 3.50-3.55 T. This equals Δ/gμB for the lower dipolar branch, 0.405 meV / 0.1158 meV T^-1 = 3.50 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced independently.

### C-05: Dipole-dipole predominant, about 80%

**Claim (verbatim).** "Dipole–dipole thus accounts for about 80% of the observed spin-flop field and is evidently the predominant source of anisotropy in LiFeP2O7." (p. 4)

**Internal evidence.** 3.5/4.3 = 0.81 is correct as a ratio of fields. Anisotropy energy scales as the field squared (H_SF² ≈ 2 H_E H_a [C-001]), so the dipole model supplies (3.5/4.3)² = 66% of the anisotropy needed. The share also depends on the single-ion term the paper sets aside (C-06): D = 4.3 µeV along a would raise the simulated field to 4.52 T and the zone-centre branches by about 0.1 meV; the same D near b leaves 3.50 T.

**Literature.** Boventer et al. give the zero-field gap of a canted antiferromagnet as proportional to sqrt(2 H_E H_a) [C-001].

**Alternatives.** Other sources of the missing third: single-ion anisotropy with a different axis or size than computed; anisotropic exchange (acknowledged by the paper). DMI is excluded by C-09.

**Standard practice.** Bound each candidate by its effect on the observables, not by its bare size (P-13).

**Strongest reading.** As written: the 80% is stated as a share of the spin-flop field, and dipoles stay the predominant source on an energy measure too (about two thirds; about 60% even with D of the computed size placed along a, 12.25/20.4). The paper itself says (p. 4) that the rest needs an additional source.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4; SM pp. 10-11; C-001; reviewer calculation
- **Would settle it:** Refit the zone-centre INS peaks and H_SF with D (axis and sign free) alongside the dipole term; high-resolution INS to resolve the two zone-centre branches.
- **Summary:** True as a share of spin-flop field; dipoles stay predominant in energy terms (about two thirds).

### C-06: Single-ion anisotropy negligible

**Claim (verbatim).** "Single-ion anisotropy is thus negligible" (p. 4; SM S4)

**Internal evidence.** The argument compares D = 0.035 cm^-1 = 4.3 µeV with other energies. In an antiferromagnet the gap goes as sqrt(2 H_E H_a) [C-001]. With H_E = z S ΣJ = 2 × 5/2 × 0.630 = 3.15 meV and H_a = 2 S D (1 - 1/2S) = 17.4 µeV, sqrt(2 × 3.15 × 0.0174) = 0.33 meV, comparable with the gap itself. Full LSWT: D near b (paper's axis, taken as easy) lowers the upper zone-centre branch from 0.527 to 0.417 meV; the same D along a raises the branches to 0.524 and 0.623 meV and the spin-flop field from 3.50 to 4.52 T.

**Literature.** Boventer et al., the paper's ref. [32], Eq. (2) [C-001].

**Alternatives.** The computed axis could be right and D small in effect along a; but the effect along other axes is not small. A point-charge FeO6 cluster may not fix either the axis or the size of so small a term.

**Standard practice.** Include D in the spin model and show its effect (P-13).

**Reading in context.** The sentence follows "Both point to an additional source of anisotropy" (p. 4), so "negligible" can be read as "negligible as that source", and the SM (p. 11) concludes "an unlikely origin of the discrepancy". That narrower statement holds for the computed axis. "Negligible" as an effect on the spectrum does not hold: with the axis easy the upper branch moves further from the data (0.527 to 0.417 meV); with the sign reversed it moves toward them (to 0.618 meV).

**Strongest reading.** Single-ion anisotropy with the computed axis, taken as easy, does not supply the missing anisotropy; its effect on the zone-centre spectrum is not negligible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 and SM p. 11 (D value and axis); C-001; reviewer calculation
- **Would settle it:** Run the Sunny model with the CASSCF D and axis and quote gap and H_SF.
- **Summary:** The paper's own D shifts a zone-centre branch by about 0.11 meV, as large as the discrepancy being discussed.

### C-07: Would slightly lower the gap

**Claim (verbatim).** "and would, if anything, slightly lower the spin gap." (p. 4; SM)

**Internal evidence.** With D easy-axis near b, one branch falls 0.110 meV (21%) and the other 0.005 meV. The direction is as stated; 'slightly' is not. The SM gives D = +0.035 cm^-1 and calls the axis easy without stating the sign convention; in the usual H = +D S_z² a positive D is a hard axis, and the reviewer then finds the upper branch rising to 0.618 meV.

**Literature.** None.

**Alternatives.** Sign convention of the code used may define an easy axis differently.

**Standard practice.** State the Hamiltonian convention and include the term.

**Strongest reading.** If the axis near b is easy, the gap is lowered, substantially for one branch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM pp. 10-11; reviewer calculation
- **Would settle it:** State the convention; show the LSWT result.
- **Summary:** The sign depends on an unstated convention and the size is not slight.

### C-08: Total zero-field splitting 4 µeV

**Claim (verbatim).** "complete active space (CAS) calculations for the FeO6 octahedron yield a total zero-field splitting of only ∼4 µeV" (p. 4)

**Internal evidence.** For S = 5/2 with a uniaxial D, the levels span D(25/4 - 1/4) = 6D = 26 µeV. The quoted 4 µeV equals D (0.0043 meV), not the total splitting.

**Literature.** Elementary spin Hamiltonian.

**Alternatives.** 'Total' may have been meant as the axial parameter.

**Standard practice.** Quote D and E.

**Strongest reading.** D is about 4 µeV; "total" is a wording slip that changes no conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 4 against SM p. 11
- **Would settle it:** Give the three Kramers doublet energies from the calculation.
- **Summary:** The number given is D; the total splitting would be about 6D.

### C-09: DMI cannot explain the gap

**Claim (verbatim).** "DMI can explain the ferromagnetic canting observed in Ref. [9], but its contribution to the spin gap is expected to be far too small to explain the observed discrepancy." (p. 4; SM S5)

**Internal evidence.** Recomputed: θ = 0.024/5 = 4.8e-3; H_E term 2S(J2+J3+J4+J5) = 3.15 meV; gμB H_D = 2θ × 3.15 = 0.030 meV (0.26 T); sqrt(0.6² + 0.030²) - 0.6 = 0.75 µeV.

**Literature.** Liang et al. report 0.024 µB/Fe along b [C-003]; Boventer et al. give the gap formulae [C-001].

**Alternatives.** DM components that do not produce canting are not bounded by the moment; their second-order gap contribution scales as D_M²/J and is expected to be small.

**Standard practice.** Estimate is adequate for the canting-producing component.

**Strongest reading.** As written, for the canting-producing DM component.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM p. 11; C-001; C-003
- **Summary:** The arithmetic is right and the effect is below 1 µeV.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
