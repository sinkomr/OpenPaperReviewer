# Scrutiny, group C: Drude-Lorentz analysis

### C-01: Two excitations converge and merge

**Claim (verbatim).** "two low-energy interband excitations progressively converge and merge upon entering the tilt-free phase" (Abstract)

**Internal evidence.** The data show one peak near 4000 cm⁻¹ at 296 K, not two; L2 is a weak component under the flank of L3 (Fig. S4(b)), their centres 500 cm⁻¹ apart against widths of 1200–1600 cm⁻¹. At 296 K the fit misses the data on the low-frequency side of the pair: R minimum 0.22 fitted vs 0.15 measured; σ1 0.12 vs ≈0 kS/cm near 2300 cm⁻¹ (Fig. S4(a,b)). At high T, L2 and L3 have identical ω0, ωp and Γ, so only their summed weight (∝ ωp,2² + ωp,3²) is determined by the data: the equal split is not a measurement, yet Figs. 3 and S5 give small error bars. The data fill into a featureless continuum, where one broad oscillator would serve as well as two identical ones. The paper calls the decomposition phenomenological (p.4), but Abstract and Summary state the merging without that caveat.

**Literature.** The independent decomposition of La3Ni2O7 [C-008] uses different oscillators (L2 small, L3, L4), showing the model is not unique.

**Alternatives.** (a) One of two oscillators is redundant at high T; (b) a single feature broadens and shifts; (c) the fit was constrained or initialised to merge them. None is excluded; no five-oscillator fit, no covariance, no constraints are reported.

**Standard practice.** Show fits at all T with residuals and an alternative model (P-13).

**Strongest reading.** The structured response near 2000–5000 cm⁻¹ turns into a broad continuum on heating (A-05). Within the authors' model two centre frequencies coincide above ~536 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(b), 3, S4
- **Would settle it:** Refit with 5 and 6 oscillators plus phonons, report residuals and parameter correlations; a data-only signature (second derivative) showing two features at low T.
- **Summary:** The two excitations are not resolved in the data; they exist in a fit that misses the data there.

### C-02: L2 and L3 spectral-weight factors

**Claim (verbatim).** "further associates the largest low-energy spectral-weight enhancement with L2 (5 times more) and L3 (2 times more)" (p.4)

**Internal evidence.** K∞ = d_c ħ² ε0 ωp²/e² = 0.433 meV × (ωp/10³ cm⁻¹)². L3: ωp = 5500 → 13.1 meV (Fig. S6(b): 13.5, agrees). L2 at 296 K: ωp = 2900 → 3.6 meV (S6(b): ≈1.0). At 373 K: ωp = 3250 → 4.6 meV (S6(b): ≈0.1). Fig. S4(b) (L2 peak ≈0.115 kS/cm, Γ ≈ 1200 cm⁻¹) agrees with Fig. 3(b). L2 ratio to 723 K from Fig. 3(b): 7.1 from 296 K, (7730/3450)² = 5.0 from 448 K, so '5 times' follows with a pre-transition reference the text does not state. Fig. S6(b) gives ≈25 from 296 K. L3: (7730/5500)² = 1.98, agrees with '2 times'. L2 and L3 have the largest low-energy gain in either figure.

**Alternatives.** A plotting or export error in Fig. S6(b); the Drude points there also lie about 30 % below Fig. 3(b) at 723 K.

**Standard practice.** Derived weights recomputable from parameters (P-3).

**Strongest reading.** L2 and L3 carry the largest low-energy gain; L3 about doubles; L2 rises severalfold, about fivefold from just below the transition by Fig. 3(b).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b) and caption, Fig. S4(b), Fig. S6(a,b)
- **Would settle it:** A parameter table for all temperatures and corrected Fig. S6.
- **Summary:** L2 and L3 do gain most; the factor 5 needs an unstated reference, and Fig. S6 disagrees with Fig. 3 for L2 at low T.

### C-03: L5 loses weight

**Check.** Recomputed from Fig. 3(b): 1.65; Fig. S6(b): 145/89 = 1.63. The loss is over 296–723 K, gradual, not only across Tst. Model dependence is stated by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. S6(b)
- **Summary:** (18.65/14.5)^2 = 1.65 between 296 and 723 K, within the model.

### C-04: Finite-energy rather than Drude

**Claim (verbatim).** "The changes are dominated by finite-energy excitations rather than the Drude response" (Summary, p.5)

**Internal evidence.** Fig. S3: the 0–1000 cm⁻¹ window changes by −1.6 to +1.7 meV, against +33 and −72 meV in the wide ranges; this is model-free apart from KK extrapolation. The Drude parameters themselves are weakly constrained (A-01).

**Literature.** None needed.

**Alternatives.** A broad Drude-like (incoherent) response absorbed into L1–L3.

**Standard practice.** dc transport to anchor the Drude term (P-12).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, Fig. 2
- **Summary:** The low-frequency window changes by under 2 meV against tens of meV elsewhere.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
