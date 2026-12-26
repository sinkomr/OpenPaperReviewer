# Group F: ratio of the local fields and mechanism

### F-01: ξ ≈ 9.4 exceeds expectation

**Claim (verbatim).** "Our experiments give 𝜉𝜉 ≈ 9.4, which substantially exceeds the expected value." (p. 9)

**Internal evidence.** (43/14)² = 9.4. With BKL 30–60 G and BL 12–17 G (groups C, D), ξ lies roughly between 3 and 25 (calculation). Fits over the full Bz range give the higher values; a fit restricted to |Bz| ≤ 80 G gives ξ near 4. No uncertainty is given.

**Literature.** ξ = 3 for dipole-dipole coupling between like nuclei in the short-correlation-time theory [C-002]. The 1–4 range for multi-isotope systems is taken from [13] and the unopened abstract [20].

**Alternatives.** An overestimated BKL from misfit, or a BL lowered relative to the true kinetic reference by quadrupole anisotropy.

**Standard practice.** Propagate uncertainties (P-2).

**Strongest reading.** ξ is probably above the short-correlation value of 3, by an amount the data fix poorly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5; C-002
- **Would settle it:** BL and BKL with uncertainties.
- **Summary:** Exceeding 3 is likely; the value 9.4 is poorly fixed (about 3–25 across refits) and has no uncertainty.

### F-02: differs from bulk GaAs

**Claim (verbatim).** "The relation of their values is found to be different from that known for bulk GaAs." (abstract)

**Internal evidence.** The paper states no BKL or ξ for bulk GaAs. The discussion compares with theory ("expected value") and with a 1–4 range cited to a CdTe well [13] and a GaAs:Mn conference abstract [20] (C-011, not opened), which may hold a bulk value.

**Literature.** [C-001] measured only BL in n-GaAs; [C-002] concerns CdTe.

**Alternatives.** Not applicable.

**Standard practice.** Give the bulk value and its source (P-6).

**Strongest reading.** The ratio differs from the short-correlation-time theory (ξ = 3 for like nuclei), which is a narrower statement than a comparison with a known bulk GaAs ratio.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: abstract; pp. 4, 9
- **Would settle it:** A cited measurement of BKL/BL in bulk GaAs.
- **Summary:** A difference from theory stands; no bulk GaAs ratio is stated, and the one possible source was not accessible.

### F-03: composition and quadrupole effects cannot explain it

**Claim (verbatim).** "Such a large difference between the kinetic and thermodynamic local fields cannot be explained by the complex composition of the spin system or by the effect of quadrupolar interactions." (p. 11)

**Internal evidence.** No calculation for this spin system; only the range 1–4.

**Literature.** [C-002] treats a spin-1/2 system and says quadrupole effects are excluded there, so it does not bound a quadrupolar spin-3/2 case. [20] is a conference abstract on GaAs:Mn (C-011): a title search found no copy. [C-001] reports GaAs local fields but no kinetic ones.

**Alternatives.** Quadrupole coupling with anisotropic gradients and BL of 14 G could change the heating rate differently from the heat capacity.

**Standard practice.** A ξ calculation for three spin-3/2 isotopes with quadrupole splitting.

**Strongest reading.** The literature range quoted does not reach 9.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 9, 11; C-002
- **Would settle it:** The calculation above.
- **Summary:** No opened source or calculation bounds ξ for a quadrupole-dominated spin-3/2 system.

### F-04: ξ = 3 + (ωNf τc)² attributed to Ref. [28]

**Claim (verbatim).** "They showed that in the long-correlation-time regime, 𝜉𝜉 depends on the correlation time 𝜏𝜏𝑐𝑐 according to 𝜉𝜉 = 3 + (𝜔𝜔𝑁𝑁𝑁𝑁 𝜏𝜏𝑐𝑐 )2 ." (p. 9)

**Internal evidence.** Citation only.

**Literature.** [C-003] (arXiv v2) gives ξ = 3 at short τc and, at long τc, ξ = (τc/T2*)²/4 (its Eq. 7), with T2* = ħ/(a√N_I). With the paper's rms field, 1/T2* ≈ 1.15 ωNf, so the long-τc limit is ξ ≈ (ωNf τc)²/3 (calculation). The formula quoted does not appear. The source concerns strongly localized electrons, including quantum dots, not specifically donor-bound ones.

**Alternatives.** The published version may differ from the preprint; it was not opened.

**Standard practice.** Quote the source's equation.

**Strongest reading.** Ref. [28] predicts ξ growing as τc² at long τc, with a different coefficient.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** The equation number in the published Letter.
- **Summary:** The trend matches the source; the formula as written does not appear in its preprint.

### F-05: τc ≈ 50 ns

**Claim (verbatim).** "We obtain 𝜏𝜏𝑐𝑐 ≈ 50 ns." (p. 9)

**Internal evidence.** With the paper's own formula and numbers, ωNf τc = (9.4 − 3)^½ = 2.53 and τc = 2.53/(3.2 × 10⁸ s⁻¹) = 7.9 ns. 50 ns is 2π times this (49.8 ns). NL ≈ 6.8 × 10⁵, the rms field (I get 360 G) and ωNf reproduce.

**Literature.** With the source's long-τc form ξ = (τc/T2*)²/4 and T2* ≈ 2.7 ns, τc ≈ 17 ns; the source's Fig. 2 suggests order 10 ns [C-003].

**Alternatives.** None: the arithmetic is fixed by the paper's equations.

**Standard practice.** Recompute (P-7).

**Strongest reading.** τc of order 10 ns under the model. The estimate is not used in the conclusions, the paper says it was not checked experimentally (p. 9), and ωNf τc ≈ 2.5 is still in the long-correlation regime.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, Eqs. (14)–(16); C-003
- **Would settle it:** Correcting the factor of 2π; polarization-recovery measurement of τc.
- **Summary:** The paper's own equations give 8 ns, not 50 ns; the long-correlation reading survives, since ωNf τc ≈ 2.5.

### F-06: two candidate mechanisms

**Claim (verbatim).** "The enhanced kinetic local field may arise either from the system entering the long-correlation-time regime or from the suppression of hyperfine transitions between bright and dark exciton states by their exchange splitting." (p. 11)

**Internal evidence.** Offered as alternatives with "may"; the text says further experiments are needed and no τc measurement was made.

**Literature.** [C-003] supports the first qualitatively. For the second, only the abstract of [2] was reached [C-008]; it concerns single excitons in neutral GaAs dots and does not show Eq. (17).

**Alternatives.** Misfit or Knight-field inhomogeneity raising the fitted BKL.

**Standard practice.** A pumping-power or bias test, or polarization recovery (P-6).

**Strongest reading.** Both are candidate explanations, untested here.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** As a hedged statement of possibilities it stands; neither is tested.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
