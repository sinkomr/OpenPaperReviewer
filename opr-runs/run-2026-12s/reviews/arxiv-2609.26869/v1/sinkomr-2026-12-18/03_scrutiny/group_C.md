# Group C: Unpolarised neutron results and the Ising question

### C-01: Near-vertical dispersion along b means strong coupling

**Check.** Fig. 2c shows the intensity near k = 0.577 rising steeply with energy, as in the earlier maps (Duan et al. [C-002]; Halloran et al. [C-009] describe excitations dispersing along b). A steep dispersion means a large velocity, which in a local-moment picture means a large exchange along b; the phrase "strong coupling along the b-axis" is a fair reading. The data are partly the previously published CNCS data, combined from two Ei values (Ei = 12 meV scaled by 5.47) with no stated test of the scale factor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A plain reading of Fig. 2c, in line with earlier maps.

### C-02: Broad, diffusive excitations along c

**Check.** Fig. 2d shows broad, weakly structured scattering over |Δl| ≲ 0.5 and 0–4 meV at (0, 0.577, l), consistent with the weak c-axis correlations reported by Knafo et al. [C-001] ("weak correlations along the direction c").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with Fig. 2d and with the earlier report of weak c-axis correlations.

### C-03: a-axis static magnetism fits the INS data best (Ref. 23)

**Claim (verbatim).** "Using the Ising-type magnetism structure and comparing the simulation among the assumptions of magnetic static moments parallel to the a-axis, b-axis, or c-axis, it was found that the a-axis static magnetism fits the INS data best" (p. 3)

**Check.** Knafo et al. [C-001] compare fluctuating moments μ ∥ a, b, c in their Q_l scan at E = 3 meV and 2.1 K (SI Fig. S4) and report "Best fit to the data is made assuming i) fluctuating magnetic moments µ ∥ a and ii) in-phase magnetic moments on the two U of the primitive cell". The cited source supports the result, but it describes fluctuating moments from a quasielastic signal, not a "static" magnetism or an "Ising-type magnetism structure". The wording of the paper differs from the source in that detail; the finding it cites (a-axis fits best) is the source's.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source reports an a-axis best fit; "static" is the paper's wording, not the source's.

### C-04: The ac-plane fluctuation fits the l-scan best

**Claim (verbatim).** "We believe the ac-plane magnetic fluctuation fits it best." (p. 3)

**Internal evidence.** Fig. 2g (E = 2.8 meV, 70 mK and 2.35 K) compares the F²(Q) curve (a-axis moments, gray dashed) with F²(Q)(1 − Q_z²/2Q²) (a and c equal, blue dashed). With Q = (0, 0.577, l), b = 6.12 Å and c = 13.95 Å, the extra factor is 1.00, 0.82, 0.65, 0.58 at l = 0, 1, 2, 3 (my calculation; the paper's Eq. in Sec. 6.4 gives the same form). Read off the plot (±0.5): the data are ≈ 14–15 at l = 0, ≈ 2 at l ≈ 1.9, ≈ 4.5 at l ≈ 3; the blue curve is ≈ 6 and the gray curve ≈ 9–10 at l ≈ 3.5. The blue curve is the closer, but the data lie below both for l ≳ 2.5. The text attributes the remaining difference to "deformation of the electron orbits due the U-dimerisation". No fit statistic is given, the fits of other models are in the missing supplement, and the two curves are drawn with a scale not stated.

**Literature.** Knafo et al. [C-001] find a good fit with μ ∥ a at (0, 1.43, l), where |Q_b| is large and the a-versus-a+c difference is smaller: at l = 3 the extra factor there is 0.77 against 0.58 here (my calculation). The two scan geometries are not equally sensitive; the present one is the more discriminating.

**Alternatives.** A different background or form-factor shape (U³⁺ against U⁴⁺, J2 term) can move the large-l tail; the paper uses only J0 of U⁴⁺ and says J2 and J4 are "almost constant and are small" (supplement).

**Standard practice.** A fit statistic for each hypothesis with the same background (P-26); not given.

**Strongest reading.** The l-dependence of Fig. 2g is closer to the equal-a-and-c prediction than to the a-only prediction at l ≳ 2, but neither describes the data there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, Sec. 6.4; C-001
- **Would settle it:** fit statistics for a-only, c-only and a+c with common background and amplitude, and the supplementary fits.
- **Summary:** a+c is closer than a-only at l ≳ 2 but neither matches the data; no fit statistic; independent of the polarised result.

### C-05: Dimer form factor confirms in-unison response

**Claim (verbatim).** "The good agreement with the magnetic form factor of the dimer F 2 (Q) (see Sec. 6.5 for further details) confirms the picture in which the 5 f2 -moments sitting on the two uranium ions making up the dimer respond in unison because of the strong FM interaction between them." (p. 10)

**Check.** The l-dependence with a zero near l ≈ 1.9 appears in Fig. 2g and Fig. 3g–i. The zero position c/(2d1) = 13.95/(2 × 3.72) = 1.88 for in-phase moments on the two U (d1 = 3.72 Å from [C-001]) agrees with the plotted zero (≈ 1.85–1.9); Knafo et al. [C-001] report that an antiparallel pre-factor "do[es] not reproduce the experimental data". So in-phase moments on the dimer are supported by this data and by [C-001]. The words "because of the strong FM interaction between them" is the theoretical interpretation, which a form factor does not test. Eq. 13 uses cos(Q_z d_dimer) with d_dimer undefined; the plotted zero corresponds to d_dimer = d1/2 = 1.86 Å (my reading).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, Fig. 3g–i, Eq. 13; C-001
- **Would settle it:** the definition of d_dimer in Eq. 13; the FM cause is separate from the data (see D-01).
- **Summary:** In-phase dimer moments agree with the form factor; "because of the strong FM interaction" is not tested by it.

### C-06: The results rule out the assumed Ising anisotropy

**Claim (verbatim).** "Our results rule out the assumed Ising anisotropy" (Abstract)

**Internal evidence.** The decisive quantity is M_c/M_a at the Y point: 1.00 ± 0.20 combined (B-02), against 0 for a-axis Ising fluctuations; the single-energy values 1.02 ± 0.36, 0.89 ± 0.33, 1.10 ± 0.35 each exclude 0 by 2.7–3.1σ, and together by about 5σ. The unpolarised l-scan (C-04) points the same way, more weakly. The scope is the AFM fluctuations at Y for 1–2.8 meV at 70 mK; the paper's wording "the assumed Ising anisotropy" refers to those.

**Literature.** The a-axis assumption came from unpolarised intensities: Knafo et al. [C-001] ("fluctuations of magnetic moments µ ∥ a"), Duan et al. [C-002] ("spin fluctuations are highly anisotropic in spin space with a large magnitude along the a-axis direction"), Raymond et al. [C-008] and Halloran et al. [C-009] ("preferential orientation along the crystallographic a-axis"). None measured the polarisation directly. Tei et al. [C-005] build their pairing model on "Ising-like" fluctuations. A direct polarised measurement is the appropriate test, and this paper's result contradicts the unpolarised-intensity inference.

**Alternatives.** (i) Unequal SF backgrounds (A-03): the shift needed is an order of magnitude beyond the leakage. (ii) The a-axis inference of Knafo et al. was made at 3 meV and 2.1 K and in a different Q geometry; a temperature or energy dependence of the anisotropy would reconcile them, and is untested here (B-05). (iii) An in-plane anisotropy that is not Ising (M_a:M_c up to about 1.4:1 at 1σ) is allowed.

**Standard practice.** Polarised analysis is the standard test of spin anisotropy; replication and the NSF data are lacking here.

**Strongest reading.** At the Y point, 1–2.8 meV, 70 mK, M_c/M_a is 1.0 ± 0.2, so a-axis Ising fluctuations (M_c = 0) are excluded and the earlier inference from unpolarised data does not hold for these conditions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, g–i; C-001; C-002
- **Summary:** M_c/M_a = 1.0 ± 0.2 excludes a-axis Ising fluctuations at Y for 1–2.8 meV and 70 mK.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06 (F-01, F-04)
- Registry changes made in this phase: none
