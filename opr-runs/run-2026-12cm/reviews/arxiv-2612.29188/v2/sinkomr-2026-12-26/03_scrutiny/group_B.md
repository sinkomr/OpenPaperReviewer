# Group B: Single-ion states

### B-01: Crystal-field levels at 8.6 and 15.1 meV

**Check.** The 8.6 meV excitation is obvious at 7 K (Fig. 2(a),(b)) and the hot band near 6.4 meV appears on warming, as 15.1 - 8.6 requires (Fig. S6). The 15.1 meV feature is weak but placed consistently. Entropy reaching R ln 2 near 6 K (Fig. S3) agrees with an isolated doublet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 8.6 meV peak is prominent and the fit follows the temperature dependence.

### B-02: Ground-doublet wave function

**Claim (verbatim).** "A simultaneous fit to the spectra at all the measured temperatures yields α = 0.989(3) and β = 0.146(19)" (Sec. II, p. 4; Sec. S4)

**Internal evidence.** alpha^2 + beta^2 = 1 holds. The fit has reduced chi-square 70, and fits with B43 fixed reach lower chi-square than the reference (Table S5); the paper states both and takes systematic errors from the spread.

**Literature.** Differs from the susceptibility-based beta of about 0.41 attributed to Sato et al.; only the abstract of that work was read [C-009].

**Alternatives.** A different minimum with larger beta: 11 starting points were tried and the next-best solution gives 0.161.

**Standard practice.** P-4: multi-temperature INS fit cross-checked against susceptibility is met.

**Strongest reading.** As written, within the CEF model. The tension with the low-temperature basal susceptibility is taken up in B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 4; Sec. S4
- **Summary:** The fit and its spread over acceptable solutions are documented.

### B-03: Strong g anisotropy hides in-plane moments

**Claim (verbatim).** "crystal-field spectroscopy reveals a well-isolated Ce Kramers doublet with g∥c ≫ g⊥c , leaving the in-plane pseudospin nearly invisible to neutrons" (Abstract, p. 1; Sec. II)

**Internal evidence.** Recomputed: g_par = 2(6/7)(5/2 alpha^2 - 1/2 beta^2) = 4.17 and g_perp = (6/7)(3 beta^2) = 0.055, matching 4.18(3) and 0.055(14). Dipole intensity ratio (g_perp/g_par)^2 = 1.7e-4.

**Literature.** Standard projection of J onto a Kramers doublet.

**Alternatives.** A larger beta would raise g_perp; even the 0.41 of the earlier scheme keeps g_perp about ten times smaller than g_par, so the qualitative statement survives.

**Standard practice.** P-4 met. Nothing measures g_perp directly; the basal susceptibility, which could, is not explained by it (B-05).

**Strongest reading.** As written; the exact value 0.055 is less secure than the inequality.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 1; Sec. II
- **Summary:** g values follow from the fitted beta; the anisotropy is large for any plausible beta.

### B-04: CEF model reproduces the susceptibility

**Check.** On a 500 dpi crop of Fig. 2(c) the dashed curves follow both orientations; deviations reach roughly 10-20% in places, so "overall" is the right word.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Calculated and measured inverse susceptibilities agree in trend and roughly in size.

### B-05: Low-temperature basal excess attributed to exchange

**Claim (verbatim).** "which suggests an intrinsic origin, such as an enhancement of the in-plane susceptibility by exchange correlations above TN" (Sec. II, p. 4)

**Internal evidence.** Fig. 2(c): calculated 1/chi_perp is about 138 (mol/emu) at low T, chi = 7.2e-3 emu/mol (the Van Vleck term; recomputed from the fitted wave function as 7.1e-3). Measured chi_perp is 9.2e-3 at 4 K and 10.7e-3 at the peak (Fig. 1(b)), an excess of 2.0e-3 to 3.5e-3. With the paper's model A the in-plane pseudospin response of the ordered antiferromagnet is N_A (g_perp muB)^2 / E, with E = J_uniform - J_staggered = 3.43 meV: 0.0323 x 0.055^2 / 3.43 = 2.8e-5 emu/mol (0.0323 is N_A muB^2 / 1 meV in emu/mol). Even a free doublet (Curie law) at 1.59 K gives only 0.094 x 0.055^2 / 1.59 = 1.8e-4.

**Literature.** The repeat of the downturn in another crystal [49] speaks against a sample accident, not for this mechanism; that paper was read in abstract only [C-009].

**Alternatives.** (a) g_perp larger than fitted: about 0.6 would be needed for the excess. (b) c-axis leakage from misalignment of 5 degrees adds up to 0.138 x sin^2 5 = 1.0e-3 but with the c-axis temperature shape. (c) A multipolar or Van Vleck channel coupled by exchange between excited and ground levels. None is examined.

**Standard practice.** P-10: the attribution needs a calculation of its size.

**Strongest reading.** The downturn is probably reproducible; its origin is not established. The paper only "suggests" the mechanism (Sec. II, p. 4), and g_perp comes from the neutron crystal-field fit, not from this excess, so no conclusion depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); Fig. 2(c); Table I
- **Would settle it:** Compute chi_perp(T) from the fitted exchange plus CEF, and measure it on a crystal aligned to better than 1 degree with a rotation scan.
- **Summary:** Exchange acting on a doublet with g_perp = 0.055 is far too weak to give the excess.

### B-06: Order parameter carries higher-rank multipoles

**Claim (verbatim).** "For the ground doublet |a± ⟩, the in-plane dipole is strongly suppressed while the rank3 and rank-5 components remain sizable" (Sec. III, p. 7; Appendix A, Table II)

**Internal evidence.** Checked with the fitted alpha and beta: normalised Jx projects with 0.008, Jz with 0.58, and the rank-5 (Delta m = 5) operator with alpha^2/sqrt 2 = 0.69, as in Table II.

**Literature.** Time-reversal-odd operators of a Kramers doublet project on the same Pauli matrices; this is standard.

**Alternatives.** None: given in-plane pseudospin order (C-03) it follows.

**Standard practice.** No high-|Q| measurement looks for the multipoles; the text does not claim one.

**Strongest reading.** As written, as a statement about the content of the order parameter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 7; Appendix A, Table II
- **Summary:** Recomputed coefficients agree; this is a deduction, not an observation.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
