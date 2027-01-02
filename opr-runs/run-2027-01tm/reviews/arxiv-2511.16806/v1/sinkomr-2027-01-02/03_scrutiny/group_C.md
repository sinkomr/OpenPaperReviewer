# Group C: Landau-level model and fit

### C-01: Landau-level energies (Eq. 2)

**Claim (verbatim).** "The resulting LL energies at the high-symmetry point are [28, 36]" (p. 7, Eq. 2)

**Internal evidence.** Eq. 2 is applied for n = 0 with both λ = ±1 and both s = ±1, giving four n = 0 levels; Figs. 3b, c and the deposited curve data show them.

**Literature.** The cited Jiang et al. give a single n = 0 state per spin, E0↑ = M − … + (µB ge/2)B and E0↓ = −M − … (their Eq. 2), and reserve the ± square-root form for n ≠ 0 [C-001]. Wang, Lu and Xie likewise find two n = 0 levels [C-007].

**Alternatives.** None: for a Dirac Landau problem the zeroth level is not doubled.

**Standard practice.** n = 0 written separately (P-11).

**Strongest reading.** Eq. 2 is correct for n ≥ 1. For n = 0 two of the four levels plotted do not exist. With the cited source's signs these are the ones that give the 13.9 T crossing; the opposite orientation would remove the 1.06 T crossing instead.

**Defence pass.** The re-crossing the abstract relies on involves n ≥ 1 levels (Fig. 3c) and Eq. 3 does not depend on n = 0, so correcting Eq. 2 leaves C-06 standing; the failures of C-07 and C-08 do not depend on this error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 3; C-001
- **Would settle it:** The n = 0 solution of Eq. 1 written out, and Fig. 3b, c redrawn.
- **Summary:** The formula doubles the zeroth level, against its own cited source.

### C-02: F(B) is spin- and band-independent

**Check.** Differentiating n(B) from Eq. 2 with respect to 1/B gives Eq. 3; the spin-dependent term is constant in 1/B and drops out (supplementary Eqs. 10–13). Correct for n ≥ 1 as a local frequency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra checks.

### C-03: Extremum condition F(B)/B + θ = r (Eqs. 4, 5)

**Claim (verbatim).** "Each extremum satisfies |F(B)/B + θ| = r, where r is an integer for a peak and a half-integer for a valley." (pp. 8–9)

**Internal evidence.** The paper's F is the derivative F = ∂n/∂(1/B). The oscillation phase is 2π times n(B) itself, that is 2π times the integral of F over 1/B, not F/B. From Eq. 2 at E = EF:

n(B) = (EF² − M²)/(2eħv²B) + s·gµB EF/(2eħv²) + g²µB² B/(8eħv²).

The supplementary Eq. 11 is exactly this, with a **plus** sign on the term linear in B. Eq. 15 and main Eq. 5 instead insert F into F/B + θ and obtain a **minus** sign. The two cannot both be right; Eq. 11 follows from the spectrum. The units of both terms are the same, so only the sign is wrong.

**Literature.** Quantization places extrema where a level index takes fixed values at EF, as the paper itself says on p. 9.

**Defence pass.** The index direction is arbitrary, so the fitted curve F0/B − cB + θ can be read as n(B) = −F0/B + cB − θ, which has the physical sign if EF² − M² < 0, that is |EF| ≈ 3.3 meV, inside the gap. This is not the paper's reading (EF ≈ 6 meV, valence band), and then no level reaches EF below about 2 T and none crosses it twice (C-07).

**Alternatives.** A convention in which F(B)/B is the phase would require F to be n·B, which it is not.

**Standard practice.** Phase taken from the level index (P-9).

**Strongest reading.** With the stated EF > M, n(B) = F0/B + cB + constant, c = g²µB²/(8eħv²) > 0, with a minimum at √(F0/c) (about 4 T). Eq. 5 is monotonic.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 2, supplementary Eq. 11 against Eq. 15 and main Eq. 5
- **Would settle it:** Refit of the extrema with n(B) taken directly from the level crossings.
- **Summary:** With the stated parameters the fitted formula has the wrong sign on the Zeeman term and disagrees with Eq. 11.

### C-04: Fitted v and EF

**Claim (verbatim).** "Fitting the oscillation extrema yields v ≈ 1.01(6) × 105 m/s and EF ≈ 6(1) meV, in line with earlier studies" (p. 9)

**Internal evidence.** The fit is to Eq. 5 (C-03). The deposited fit curve is F0/B − cB + θ with F0 = 1.06 T and c = 0.0448 T⁻¹, which three parameters, not the stated two, determine. Since c = g²µB²/(8eħv²), v is fixed by the assumed g; since EF² = M² + 2eħv²F0, EF is mostly fixed by the assumed M = 5 meV. The quoted errors include neither input. The Discussion uses v = 1.06 × 10⁵ m/s and supplementary Fig. S7 1.03 × 10⁵ m/s. My weighted refit of the nine deposited points with the same form gives F0 = 1.47 ± 0.22 T, so the values also depend on weighting. Read with the physical sign (C-03), the same curve gives |EF| ≈ 3.3 meV, not 6 meV.

**Literature.** Not a test: agreement of EF with other work largely restates M.

**Alternatives.** Any g with v scaled in proportion fits equally well.

**Standard practice.** Correlated uncertainties including M and g (P-2).

**Strongest reading.** Empirical coefficients of a three-term curve through nine points.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Eqs. 3, 5; source data Fig. 3a
- **Would settle it:** A fit to the correct level condition with M and g uncertainties propagated.
- **Summary:** The parameters come from a wrong-sign formula and are set largely by the assumed M and g.

### C-05: g = 27 from flux-grown samples

**Check.** Sun et al. report g = 26.49 from spin splitting of Shubnikov-de Haas peaks in Te-flux-grown crystals whose R(T) has the same semiconducting form [C-002]. Their crystals have 1/B-periodic oscillations and a hole density about 180 times this paper's estimate, and Jiang et al. find different electron and hole g-factors (24.3 and 7.5) [C-001], so the transfer is less secure than one number suggests.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source reports the value for flux-grown crystals with similar R(T).

### C-06: Zeeman competition back-bends levels so that they re-cross EF

**Claim (verbatim).** "the competition between Zeeman and cyclotron energies drives a nonlinear evolution and back-bending of Landau levels, causing low-index levels to re-cross the Fermi energy at high fields" (abstract)

**Internal evidence.** For n ≥ 1 one spin branch of each band has energy ±(√(M² + 2eħv²nB) − gµBB/2), which turns over with field; with fixed EF, Fig. 3c shows n = 1–3 levels crossing it between about 28 and 60 T.

**Literature.** Zeeman-shifted Dirac levels that invert or turn over are established [C-001, C-007].

**Alternatives.** A moving chemical potential would change where crossings occur (C-10).

**Standard practice.** n = 0 handled correctly (P-11, see C-01).

**Strongest reading.** As a property of the model Hamiltonian with fixed EF, the claim holds. Whether the observed oscillations come from it is C-07.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The n ≥ 1 levels of the stated spectrum do turn over and re-cross a fixed EF.

### C-07: Reentrant levels are the origin of the oscillations

**Claim (verbatim).** "the origin of the non-1/B-periodic oscillations in ZrTe5 lies in the reentrant LLs crossing the Fermi energy as a consequence of Zeeman-induced back-bending" (Discussion, p. 14)

**Internal evidence.** The only quantitative support is the Eq. 5 fit (C-03). The paper's own spectrum can be compared with the data directly. In the deposited Fig. 3b, c curves, levels cross EF (above 0.3 T) at 0.35, 0.49, 1.06, 13.9, 29.9, 37.2, 52.9 and 60.1 T. **No level crosses between 1.06 and 13.9 T.** The data have four extrema there: 1.50, 2.68, 5.21 and 10.7 T, two full periods. My independent evaluation of Eq. 2 with v = 1.01 × 10⁵ m/s gives the same gap (1.28 to 14.1 T). The crossing at 13.9 T belongs to one of the spurious n = 0 levels (C-01, with the cited source's signs).

With EF = 6 meV, n(B) has a minimum near 4 T, whereas the assigned index is monotonic.

**Defence pass.** The authors could answer that the fitted curve is the exact level index if |EF| ≈ 3.3 meV (C-03). My crossing calculation for that case (M = 5 meV, g = 27) gives at most 2.25, 10.6, 15.5, 31, 37, 53 and 59 T: nothing below 2.25 T, where extrema at 0.50, 0.89 and 1.50 T lie, and no level crosses twice, so there is no re-entrance. Valleys need not coincide with crossings, but the peaks at 2.68 and 10.7 T also lie in the empty window of Fig. 3.

**Literature.** Ref. 35 already fitted n ≈ C0/B + C1·B to oscillations in flux-grown ZrTe5 and attributed the linear term to Zeeman-shifted levels, noting that it is usually small [C-004]. Ref. 34 attributes similar data to discrete scale invariance [C-003].

**Alternatives.** Not excluded: discrete scale invariance [C-003], Fermi-level motion, other bands, background structure (B-02).

**Standard practice.** Simulated R(B) or crossing fields overlaid on the data (P-10, P-4).

**Strongest reading.** A Zeeman-Dirac spectrum can produce non-1/B crossings, but not, with the paper's M and g and either reading of EF, the ones measured.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3b, c and Fig. 3a; supplementary Eq. 11; published source data for Fig. 3
- **Would settle it:** A parameter set (v, EF, M, g) whose level crossings fall on all nine extrema, or a demonstration that none exists.
- **Summary:** The paper's own spectrum has no level crossing where four of the nine extrema are.

### C-08: Which levels give the low- and high-field oscillations

**Claim (verbatim).** "At low magnetic fields (B < 3 T), the oscillations arise from spin-up and spin-down LLs within the valence band. At higher fields, however, the dominant contributions originate from spin-up LLs of the conduction band and spin-down LLs from the valence band." (p. 9)

**Internal evidence.** This reads the calculated spectrum. It describes which branches can cross, but the crossings do not match the extrema (C-07): the model has none between 1.06 and 13.9 T, including the 1.5–2.7 T extrema assigned here to valence-band levels.

**Literature.** No independent test.

**Alternatives.** As for C-07.

**Standard practice.** Crossings matched to extrema (P-10).

**Strongest reading.** A description of the model, not an assignment of the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: Fig. 3b, c
- **Would settle it:** As C-07.
- **Summary:** The assigned levels do not cross at the measured fields.

### C-09: Log(B) spacing follows from Eq. 5

**Claim (verbatim).** "This demonstrates that the apparent log(B)-like spacing of oscillation extrema does not require invoking discrete-scale invariance" (p. 14)

**Internal evidence.** The expansion is of Eq. 5, whose linear term has the wrong sign. With the stated EF = 6 meV, the correct dn/dln B = −F0/B + cB changes sign near 4 T, so the model then gives no log-linear index. A monotonic, nearly log-linear index arises only for EF inside the gap, where low-field levels are absent (C-07). The printed relation A′ = A/2 is also not exact: the quadratic coefficient is (F0/B0 − cB0)/2, not A/2.

**Literature.** Ref. 34 argues for discrete scale invariance [C-003]; this review does not endorse either.

**Alternatives.** Discrete scale invariance remains untested here.

**Standard practice.** A test that discriminates between the two over the data (P-4).

**Strongest reading.** A three-term curve of the form F0/B − cB + θ can look nearly linear in ln B over 0.5–60 T; it has no derivation from the model with the stated parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: pp. 9, 14; supplementary Eq. 11
- **Would settle it:** Comparison of both models, correctly derived, on the same extrema.
- **Summary:** The argument rests on the wrong-sign formula.

### C-10: A fixed Fermi energy is justified

**Claim (verbatim).** "we have adopted a fixed Fermi energy, a choice that is well justified for ZrTe5 given the extremely low carrier density of its Dirac cones" (pp. 14–15)

**Internal evidence.** The paper argues that a small reservoir would pin EF, that back-bending keeps states near EF, and that extrema do not move with temperature. No reservoir is shown, and temperature independence does not test a field-driven shift. Low density argues the other way: with n = 1.5 × 10¹⁶ cm⁻³ in a single spin-resolved lowest level, kz = πhn/(eB) is about 3 × 10⁻⁴ Å⁻¹ at 60 T, against a zero-field kF,b of 1.3 × 10⁻² Å⁻¹, so the Fermi energy measured from that level's edge falls by a large factor.

**Literature.** Ref. 35 also assumes a fixed EF [C-004]; that is the same assumption, not a test.

**Alternatives.** Density-pinned chemical potential, which moves every crossing field.

**Standard practice.** Solve for EF(B) at fixed density, or show the reservoir (P-13).

**Strongest reading.** A simplifying assumption of unknown accuracy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 14–15; level-degeneracy estimate
- **Would settle it:** Self-consistent EF(B) and Hall data to 60 T.
- **Summary:** Asserted; at this density the chemical potential would be expected to move.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-07
- Registry changes made in this phase: none
