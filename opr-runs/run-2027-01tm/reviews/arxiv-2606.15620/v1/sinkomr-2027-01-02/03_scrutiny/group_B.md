# Scrutiny: group B, resistivity and crystal quality

### B-01: Metallicity and structure

**Claim (verbatim).** "All three compositions exhibit metallic behaviour, with resistivity decreasing monotonically on cooling, confirming that the Td crystal structure of WTe2 is preserved across the entire doping range studied." (Sec. III.B, p. 4)

**Internal evidence.** Fig. 2 shows monotonic metallic rho(T) for all three. Metallicity is not a structural probe; the structural evidence is the XRD (A-02).

**Alternatives.** Other polytypes of WTe2-family compounds are also metallic.

**Strongest reading.** All three are metallic; XRD is consistent with Td.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Cite the XRD instead.
- **Summary:** Metallic behaviour is shown; it does not by itself identify the crystal structure.

### B-02: Residual resistivities

**Claim (verbatim).** "It increases slightly from 0.358 μΩ.cm in pristine WTe2 to 0.619 μΩ.cm at x = 0.05, then drops to its lowest value of 0.244 μΩ.cm at x = 0.1." (Sec. III.B, p. 5; Table I)

**Internal evidence.** Read from Fig. 2 at 300 K: 0.52, 2.24, 4.27 mOhm cm (each about 0.05). The paper defines RRR = rho(300 K)/rho(4 K). Calculation: rho(4 K) = rho(300 K)/RRR = 520/145 = 3.6, 2240/176 = 12.7, 4270/362 = 11.8 uOhm cm, against 0.358, 0.619, 0.244 in Table I (ratios 10, 21, 48). So Fig. 2, the RRR values and Table I cannot all be right, and on Fig. 2 plus RRR the pristine crystal, not x = 0.1, has the lowest residual resistivity.

**Alternatives.** A unit or plotting error in Fig. 2 or Table I; the paper gives nothing to decide which. Errors in crystal geometry would not break the identity rho0 = rho(300 K)/RRR for one sample.

**Standard practice.** Consistent values and stated contact geometry (P-2, P-11).

**Strongest reading.** The numbers as a set are inconsistent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Table I
- **Would settle it:** Raw R(T) with sample dimensions for each crystal.
- **Summary:** rho(300 K) from Fig. 2 divided by the quoted RRR gives residual resistivities 10 to 48 times larger, in a different order.

### B-03: Improved crystal quality

**Claim (verbatim).** "Ta doping also leads to a substantial improvement in crystalline quality, reflected in a pronounced increase in the residual resistivity ratio." (Abstract; Sec. IV)

**Internal evidence.** Fig. 2 shows rho(300 K) rising from 0.52 to 4.27 mOhm cm. The implied residual resistivities (B-02) are higher for both doped crystals than for the pristine one. A larger RRR then reflects a larger numerator, not less impurity scattering. One crystal per composition is evidently shown, and no scatter between crystals is given.

**Literature.** Flynn et al. found the opposite for polycrystals: 1 % Ta lowers RRR from 19.5 to 6 and raises the 2 K resistivity from 0.045 to 0.15 mOhm cm [C-002]. The paper cites that work for MR only and attributes the difference to nothing tested.

**Alternatives.** Crystal-to-crystal variation within one growth (RRR in CVT WTe2 varies widely); wrong contact geometry; a change in carrier density with Ta. None is excluded.

**Standard practice.** RRR and residual resistivity for several crystals per composition; carrier density for doped crystals (P-6, P-9).

**Authors' best reply (checked in Phase 7).** RRR (Table I) is a ratio on one sample, so contact geometry cancels, and an eight-fold spread in rho(300 K) (Fig. 2) could itself be a geometry error. That keeps the RRR rise as an observation; it does not restore a quality ordering, since carrier density was not measured for the doped crystals and Table I and Fig. 2 disagree.

**Strongest reading.** One crystal of each composition gave a higher RRR with more nominal Ta.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Table I; C-002
- **Would settle it:** RRR, rho0 and Hall density on several characterized crystals per x.
- **Summary:** The RRR rise comes with an eight-fold rise in room-temperature resistivity and an implied higher residual resistivity.

### B-04: Least scattering at x = 0.1

**Claim (verbatim).** "At x = 0.1, ρ₀ falls below the pristine value, directly confirming that the 10% Ta crystal has the least elastic scattering of all three compositions and hence the highest carrier mobility at low temperature." (Sec. III.B, p. 5)

**Internal evidence.** On Fig. 2 and the RRR values the residual resistivity of x = 0.1 is about three times the pristine one (B-02). Even with Table I, rho0 = 1/(n e mu) does not give mobility or scattering rate without n, and n is not measured for doped samples.

**Alternatives.** A change in carrier density or sample geometry changes rho0 without any change in scattering.

**Strongest reading.** None: the ordering depends on which of the paper's numbers is used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Fig. 2; paper: Table I
- **Would settle it:** Hall data on the doped crystals and consistent rho0.
- **Summary:** rho0 depends on carrier density as well as scattering, and Fig. 2 with the RRR values reverses the ordering.

### B-05: Temperature laws

**Claim (verbatim).** "At low temperatures (T ≤ 50 K), the resistivity of all three compositions is well described by ρ ∝ T2, consistent with Fermi-liquid behaviour [42, 34]. At higher temperatures, ρ(T) crosses over to approximately linear behaviour" (Sec. III.B, p. 6)

**Internal evidence.** Eq. (1) has T^2 and linear terms, but no fitted A, B or rho0 is reported and no fit is drawn. The text then speaks of fitted rho0 values that are not listed. Fig. 2 is too compressed to test T^2 below 50 K.

**Literature.** Ref. [42] is a study of bismuth; its abstract concerns electron-electron scattering there [C-009], so it is background only.

**Strongest reading.** The curves look superlinear at low T and near linear at high T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B; C-009
- **Would settle it:** rho against T^2 plot with fitted coefficients.
- **Summary:** No fit, coefficient or residual is shown.

## Group B summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
