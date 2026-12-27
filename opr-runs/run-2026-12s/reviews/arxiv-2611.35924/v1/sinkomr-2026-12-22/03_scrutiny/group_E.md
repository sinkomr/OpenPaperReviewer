# Scrutiny, group E: Hall effect and interpretation

### E-01: AHE appears below 20 K

**Check.** Fig. 4(b) and Fig. S8 show nonzero RAHE at 30 K in the LSAT film (about 1.8 mΩ). 'Becomes large below about 20-30 K' is what is shown (see Topic 4 on the subtraction).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), Fig. S8
- **Would settle it:** State the onset with the noise floor.
- **Summary:** A smaller signal is still visible at 30 K, and the onset depends on the subtraction.

### E-02: AHE where magnetization saturates

**Check.** Fig. 4(a,b) show a saturating anomalous term at 2-10 K, where Fig. 4(c) shows M approaching saturation. The films differ (GSO and LSAT against STO).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a-c)
- **Summary:** RAHE saturates with field at the same temperatures as M.

### E-03: RAHE scales linearly with M

**Claim (verbatim).** "the observed linear scaling between RAHE and M in our EuTaO3 films" (p. 8; Fig. S8)

**Internal evidence.** Read from Fig. S8, both fitted lines cross RAHE = 0 near M = 1.7 µB/Eu. RAHE/M for LSAT is about 2.8, 2.5, 1.25, 0.7 and 0.3 mΩ per µB at 2, 10, 20, 30 and 50 K; for GSO 1.24, 1.0, 0.47, 0.16 and below 0.1. An offset line is not RAHE ∝ M, the relation the paper states, and the 20 K points lie below the lines. ρxx changes by only about 3 % or less from 2 to 50 K, so it does not explain the fall.

**Literature.** RAHE ∝ M at fixed scattering is the usual expectation; scaling also involves ρxx [C-001].

**Alternatives.** The offset probably arises from the processing: the ordinary term is taken from a high-field linear fit, which also removes any anomalous term still linear in B, as it is when M is unsaturated above about 20 K. M is moreover from a different (STO) film.

**Standard practice.** Separate the Hall terms using measured M(B) of the same film (P-7).

**Authors' reply.** The mechanism does not rest on this plot alone: RAHE saturates with field where M does (Fig. 4(a-c), abstract), and p. 8 already calls the low-T origin 'likely'. That conclusion survives, so the severity is Minor.

**Strongest reading.** At 2-10 K, RAHE and M vary together; proportionality is not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Would settle it:** Fit Ryx = R0 B + Rs M(B) with M from the same film, then plot RAHE against M.
- **Summary:** The fitted lines miss the origin: RAHE/M falls by about eight-fold or more from 2 K to 50 K.

### E-04: AHE driven by Eu 4f spins

**Claim (verbatim).** "the AHE is driven by the Eu2+ 4f spins." (p. 8)

**Internal evidence.** The offered proof is E-03.

**Literature.** EuMoO3 showed AHE following M and attributed it to exchange with Eu2+ [C-004].

**Alternatives.** Ordinary-Hall nonlinearity from two carrier types could contribute; its saturation with M makes this unlikely as the whole signal.

**Standard practice.** Same-film M and Hall data (P-7).

**Strongest reading.** The saturating AHE is most naturally due to Eu magnetization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 4(a-c)
- **Would settle it:** Same-film M(B) and Ryx(B).
- **Summary:** Field and temperature trends support it; the proportionality offered as proof fails.

### E-05: Ferromagnetic 4f-5d interaction

**Claim (verbatim).** "These results demonstrate the presence of a ferromagnetic interaction between the localized Eu 4f spins and the Ta 5d conduction electrons" (Abstract, p. 1; Summary)

**Internal evidence.** The AHE saturating with field shows coupling between carriers and magnetization. Neither the sign of σAHE nor its size determines whether the f-d exchange is ferro- or antiferromagnetic. No band calculation or spectroscopy shows the carriers are Ta 5d, though that is chemically expected.

**Literature.** EuMoO3 used a density-functional calculation alongside AHE to argue for spin polarization by hybridization [C-004]. Eu-containing Ta bronze-type compounds show magnetoresistance from the same coupling [C-016].

**Alternatives.** AHE from skew or side-jump scattering off field-aligned local moments needs coupling but no particular sign.

**Standard practice.** Exchange sign from magnetoresistance analysis, XMCD or calculation.

**Strongest reading.** Conduction electrons in the films couple to the field-aligned Eu 4f moments.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a-c); C-004
- **Would settle it:** Ta L-edge XMCD, or first-principles calculation of the exchange splitting.
- **Summary:** AHE shows the carriers feel the Eu magnetization; it does not fix the sign or show Ta 5d character.

### E-06: AHE scaling regimes

**Claim (verbatim).** "EuTaO3/LSAT film falls within the regime (i), whereas EuTaO3/GSO film reaches the regime (ii)." (p. 9; Fig. 4(f))

**Internal evidence.** From Figs. 2, 4(a,b) and S5: GSO σxx = 9.9 x 10^3 S/cm, σAHE = 5.6 S/cm; LSAT 1.8 x 10^3 and 0.41. The exponent between them is ln(5.6/0.41)/ln(9900/1805) = 1.54, and Fig. 4(f) draws one 1.6-slope dashed line through both. The paper's own definition of regime (ii) is 10^4-10^5 S/cm with α about 0.

**Literature.** The dirty regime, α 1.6-1.8, is σxx < 10^4 S/cm; the plateau is 10^4-10^6 [C-001].

**Alternatives.** Regime boundaries are soft, but no plateau is visible in these two points.

**Standard practice.** An exponent needs more than two films with a common mechanism.

**Strongest reading.** Both films follow about σxx^1.6, the dirty-metal behaviour.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(f), Fig. 2; C-001
- **Would settle it:** A series of films spanning σxx above 10^4 S/cm.
- **Summary:** The GSO film is below 10^4 S/cm and lies on the same σxx^1.6 line as the LSAT film.

### E-07: σAHE compared with other Eu oxides

**Claim (verbatim).** "Although AHE of EuTaO3 films is slightly lower than the values reported for a series of EuTiO 3 films11, it is comparable to those of EuMoO3 films14" (p. 9; Fig. 4(e,f))

**Internal evidence.** Saturated values in Fig. 4(e): EuTaO3 about 5.6 (GSO) and 0.4 (LSAT) S/cm; the EuMoO3 and EuTiO3 traces about 15. In Fig. 4(f) the EuTiO3 series spans about 0.1 to 20 S/cm, so both EuTaO3 values lie inside its range, but near σxx = 2 x 10^3 it gives 1-3 S/cm against 0.4 for LSAT. The EuMoO3/SrTiO3 superlattice points (about 0.3-20) bracket both films; the single EuMoO3 film is about 15.

**Literature.** Comparison values are as replotted by the paper [C-009, C-014].

**Alternatives.** Comparison at equal σxx or over whole series gives different answers.

**Standard practice.** State the basis of comparison.

**Strongest reading.** EuTaO3 values fall within the ranges of the EuTiO3 and superlattice series; at equal σxx they are below most EuTiO3 films, and in absolute value below the EuMoO3 film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(e,f)
- **Would settle it:** Quote the values and the σxx at which they are compared.
- **Summary:** Comparable to the superlattice series, but several-fold below the EuMoO3 film and, at equal conductivity, below most EuTiO3 films.

### E-08: Small low-field hump on GSO

**Check.** Fig. 4(a) shows the 2 K curve peaking near 1.5 T about 2-3 % above its 4 T value, with the same shape on the negative side.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** A few-percent maximum near 1.5 T is visible at 2 K.

### E-09: Hump suggests topological Hall effect

**Claim (verbatim).** "suggesting the presence of the topological Hall effect (THE)." (p. 9)

**Internal evidence.** One film, one temperature at which it is clear.

**Literature.** Even in EuTiO3, non-monotonic AHE was explained by band-structure changes on magnetization, not real-space topology [C-009].

**Alternatives.** Band-crossing AHE not proportional to M, two-component AHE from inhomogeneity, multi-carrier ordinary Hall effect surviving the linear subtraction, or longitudinal mixing. Fig. 4(e) symmetry is consistent with any of these.

**Standard practice.** Compare Hall data with M(B) of the same film and show independence from the subtraction (P-7).

**Strongest reading.** A weak non-monotonic anomalous Hall feature exists in the GSO film; the text already words THE as a possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-009
- **Would settle it:** Same-film M(B), thickness series and subtraction-range test.
- **Summary:** A 2-3 % hump from one film with no control for ordinary causes.

### E-10: Mobility cannot explain THE difference

**Claim (verbatim).** "For a band-crossing-induced THE, its magnitude plausibly depends on the Fermi surface size, meaning variations in carrier mobility cannot explain this difference." (p. 9)

**Internal evidence.** μ = σ/(ne): GSO 9900/(1.1e22 x 1.6e-19) = 5.6 cm²/Vs; LSAT 1805/(1.3e22 x 1.6e-19) = 0.87 cm²/Vs. The carrier densities are quoted with no Hall data, fit range or uncertainty.

**Literature.** EuTiO3 non-monotonic terms were revealed in high-quality films with long scattering time [C-009].

**Alternatives.** Disorder broadening of band crossings, strain (different Eu-Ta geometry) and different magnetic anisotropy can all differ between substrates.

**Standard practice.** Vary one parameter at a time.

**Strongest reading.** The two films have similar quoted carrier densities and differ in mobility and strain.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. S5
- **Would settle it:** A disorder series at fixed substrate.
- **Summary:** Mobility differs about six-fold by the paper's numbers and can suppress a weak feature.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, E-02, E-03, E-08
- Registry changes made in this phase: none
