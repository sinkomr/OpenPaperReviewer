# Group C scrutiny

### C-01: In-plane Bc2 10.65 T far above Pauli

**Claim (verbatim).** "an in-plane upper critical field (Bc2// ~ 10.65 T) that far exceeds the Pauli paramagnetic limit" (Abstract p.1)

**Internal evidence.** 10.65 T appears only in the abstract, with no temperature or criterion. Fig. 2c at 0.2 K gives 0.75 RN near 10.4 T, close to it. Fig. S10a (same orientation) gives R/RN about 0.79 at 4.0 T and 0.97 at 5.6 T at 0.2 K, so 0.75 RN is near 3.8 T: a factor of about 2.7. At 3.8 T Fig. 2c reads R/RN about 0.07. BP = 1.86 Tc is 1.8 T (Tc = 0.95 K) or 2.9 T (Tc = 1.54 K).

**Literature.** Refs. [2],[3] are the paper's citations for the Pauli limit; not opened in this review.

**Alternatives.** Field misalignment or different crystals could explain the two sets; neither is documented.

**Standard practice.** P-7, P-10. No angular dependence.

**Strongest reading.** In-plane resistive critical field above the weak-coupling Pauli estimate, by a factor between about 1.3 and 6.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S9, Fig. S10a,b
- **Would settle it:** Report both measurements on identified crystals with criterion, temperature and field alignment.
- **Summary:** Pauli limit is exceeded in both datasets, but the value and margin depend on which dataset is used.

### C-02: Linear out-of-plane Bc2

**Check.** Figs. 2f and S10d are linear in T within reading error. The temperature normalization of Fig. 2f is a separate problem (point spacing of 0.069 in T/Tc for 0.1 K steps implies Tc near 1.45 K, not 0.95 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Fig. S10d
- **Summary:** Both datasets follow a line.

### C-03: Coherence length 41.35 nm

**Claim (verbatim).** "a remarkably large in-plane GL coherence length ξ// = 41.35 nm" (p.9)

**Internal evidence.** Fig. 2f intercept is Bc2/BP = 0.052. With BP = 1.86 x 0.95 K = 1.77 T, Bc2(0) = 0.092 T and xi = sqrt(Phi0/(2 pi Bc2)) = 60 nm. With Tc = 1.45 K, 48 nm. 41.35 nm needs 0.19 T, about twice the 0.25 RN field at 0.2 K in Fig. 2b. The panel labels it zeta-perp while the text calls it in-plane.

**Literature.** Standard GL relation.

**Alternatives.** A different, unstated Tc or criterion: none reproduces it from Fig. 2b.

**Standard practice.** P-8.

**Strongest reading.** An in-plane coherence length of several tens of nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b,f, p.9
- **Would settle it:** State BP, Tc and the fitted slope.
- **Summary:** The plotted critical field gives about 60 nm (48 nm with the other Tc), not 41.35 nm.

### C-04: Out-of-plane coherence length 2.05 nm

**Claim (verbatim).** "the out-of-plane coherence length ξ⟂ corresponds to an effective superconducting thickness dSC = ξ⟂ = 2.05 nm" (p.9)

**Internal evidence.** No equation is given. With Bc2(0) = 6.8 T and xi = 41 nm (60 nm), Phi0/(2 pi xi Bc2) = 1.2 nm (0.8 nm); the Tinkham thickness sqrt(12) Phi0/(2 pi xi Bc2) = 4.1 nm (2.8 nm). The text then attributes the same field to spin protection, so it is not an orbital field from which a length follows.

**Literature.** None needed.

**Alternatives.** A different formula or Bc2: not stated.

**Standard practice.** P-8.

**Strongest reading.** No reliable out-of-plane length is obtained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9, Fig. 2g
- **Would settle it:** Angle-dependent Bc2 fitted to 2D Tinkham and anisotropic GL forms, with the formula stated.
- **Summary:** The value does not follow from the quoted inputs, and an orbital formula is applied to a Pauli-limited field.

### C-05: Ising field 35.67 T

**Claim (verbatim).** "From this fit, we extract the effective Ising field HSO = 35.67 T" (p.9; Fig. 2g)

**Internal evidence.** Fig. S9: HSO = 35.67, 50.26, 83.99 T for 0.25, 0.50, 0.75 RN, with Tc = 0.95, 1.05, 1.07 K not defined. The equation is not written. Using the Ising pair-breaking form [C-001], Bc2(0) = sqrt(1.31 Tc HSO) reproduces the 0.25 RN curve (6.7 T). HSO muB = 2.1 to 4.9 meV (total splitting twice that).

**Literature.** The same form gave HSO about 660 T (2 x Delta about 76 meV) for monolayer NbSe2 [C-001], some 8 to 19 times the values here.

**Alternatives.** Interlayer coupling, disorder or spin-orbit scattering also set the effective parameter; not separated.

**Standard practice.** P-13, P-2.

**Strongest reading.** An effective fit parameter of tens of tesla describes the 0.25 to 0.75 RN data of Fig. S9.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, Fig. S9; C-001
- **Would settle it:** Fit both datasets with stated Tc, g and equation; give uncertainty; compare with calculated splitting.
- **Summary:** A fit parameter for one criterion; it ranges up to 84 T and corresponds to only a few meV.

### C-06: Consistent high Ising field across criteria

**Claim (verbatim).** "The experimental data across all criteria can be excellently described by the theoretical pair-breaking equation (see Methods), consistently yielding a remarkably high effective Ising spin-orbit field HSO" (SM p.30; S9)

**Internal evidence.** Fig. S9 data follow their curves. HSO spans 35.67 to 83.99 T. In Fig. S10b the same equation saturates at 1.16 BP while the data reach 1.57 BP and rise, and Fig. S9c reaches about 5.9 BP for the same 0.75 RN criterion.

**Literature.** [C-001] for the equation.

**Alternatives.** Different crystals or alignment.

**Standard practice.** P-5, P-7.

**Strongest reading.** Each criterion of one dataset can be fitted separately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9, Fig. S10b
- **Would settle it:** One fit procedure applied to all in-plane data, including Fig. S10.
- **Summary:** Fig. S9 curves fit, but HSO varies 2.35-fold and the second dataset departs from the fit.

### C-07: Anisotropy 77

**Claim (verbatim).** "Transport measurements reveal extreme superconducting anisotropy (γ ~ 77)" (Abstract p.1; p.9)

**Internal evidence.** Extrapolated T = 0 fits give 3.85/0.052 = 74 (0.25 RN) and about 4.55/0.060 = 76 (0.50 RN, Fig. 2h), so the number is recoverable. At measured temperatures the ratio is about 90 to 115 near 0.2 K and diverges toward Tc because one field goes as sqrt(1 - t) and the other as (1 - t). At 0.75 RN, the raw curves of Fig. S10a,c give about 3.8/0.067 = 57 at 0.2 K; the plotted points of S10b,d give about 74 at T/Tc = 0.34, and their fits 1.16/0.031 = 37 at T = 0. No uncertainty is given. The text cites Fig. 3h for 2h.

**Literature.** None needed.

**Alternatives.** Alignment error in either orientation changes the ratio strongly; alignment is not described.

**Standard practice.** P-2, P-5, P-7.

**Strongest reading.** A large anisotropy, of order several tens.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f-h, Fig. S10
- **Would settle it:** State temperature, criterion and uncertainty; use angle-dependent Bc2 on one crystal.
- **Summary:** About 75 is the ratio of two extrapolated fits for one dataset; the ratio depends on temperature, criterion and dataset.

### C-08: Anisotropy surpasses most bulk superconductors

**Claim (verbatim).** "This giant anisotropy significantly surpasses that of most pristine and intercalated bulk 2D superconductors ... and rivals those of genuine monolayer TMDs" (p.9)

**Internal evidence.** The sentence says 77 surpasses most bulk 2D superconductors and then offers kappa-(BEDT-TTF)2Cu(NCS)2 with 220 as the instance, which is larger.

**Literature.** Farrell et al. give a mass-anisotropy lower bound of 4e4, that is a length ratio of at least 200 [C-008]. A bulk Ba0.75ClTaSe2 superlattice reports about 150 [C-007]. The monolayer TaS2 value 28 matches only a lower bound (in-plane above 34.5 T, out-of-plane about 1.2 T) [C-009]; the MoS2 value 83 was not found in the opened preprint [C-010].

**Alternatives.** Not applicable.

**Standard practice.** P-7.

**Strongest reading.** Among the larger anisotropies reported for bulk crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9; C-008; C-007
- **Would settle it:** Compare at matched reduced temperature and criterion.
- **Summary:** Large for a bulk crystal, but the example offered as surpassed has a larger value.

### C-09: Ising superconductivity

**Claim (verbatim).** "This robust spin-momentum locking mechanism effectively competes with the Pauli paramagnetic pair-breaking effect" (p.8; also the title, "Ising superconductivity")

**Internal evidence.** In-plane resistive fields exceed BP (C-01) and Fig. S9 is fitted by the Ising form. The two in-plane datasets differ by a factor of about 2.7 (C-01) and fitted HSO varies (C-05).

**Literature.** Ising protection is established for monolayer NbSe2 [C-001]; a related bulk superlattice argues spin-orbit scattering would need unphysically short times, by explicit estimate [C-007].

**Alternatives.** Spin-orbit scattering (relevant given the short mean free path, B-05), strong coupling or g-factor reduction, FFLO: none tested here.

**Standard practice.** P-4, P-13. No angular data.

**Strongest reading.** Superconductivity with an in-plane field above the Pauli estimate in a material with non-centrosymmetric NbS2 layers, for which Ising protection is a likely but untested explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S9, S10; C-001; C-007
- **Would settle it:** Angle- and azimuth-dependent Bc2 on one identified crystal, extended to lower T and higher field, with fits comparing Ising, spin-orbit-scattering and Rashba forms.
- **Summary:** Pauli-limit excess is consistent with Ising protection but the mechanism is not isolated.

### C-10: Strong Ising SOC through the bulk

**Claim (verbatim).** "strong Ising spin–orbit coupling and spin-split bands persist throughout the bulk" (Abstract p.1)

**Internal evidence.** No splitting is measured. The only number is the fitted HSO, 36 to 84 T (C-05).

**Literature.** Monolayer NbSe2 gives about 660 T in the same analysis [C-001].

**Alternatives.** Pauli excess from scattering (C-09).

**Standard practice.** P-6, P-13.

**Strongest reading.** Spin-orbit coupling of the NbS2 layers is expected to act in the bulk; "strong" and "throughout" are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2g, S9; C-001
- **Would settle it:** Resolve the K-valley splitting by ARPES or spin-resolved ARPES and compare with calculation.
- **Summary:** Ising-type protection is plausible from layer symmetry; its strength is not measured and the fitted field is small.

### C-11: Orbital FFLO state

**Claim (verbatim).** "This low-temperature enhancement can be directly attributed to the emergence of the orbital Fulde-Ferrell-Larkin-Ovchinnikov (FFLO) state" (SM p.31; Conclusion p.14)

**Internal evidence.** The evidence is data rising above one fit in Fig. S10b, at 1.6 BP; Fig. S9 data at far higher fields show no upturn. The SM says finite-momentum pairs survive "independently within the 2D layers", while p.9 reports weak residual Josephson coupling; the Conclusion says only "likely suggestive".

**Literature.** The orbital FFLO state of ref. [38] arises from interlayer Josephson coupling in multilayers (J = 0 in a monolayer; no upturn in bulk or few-layer flakes), and was identified by vortex-dynamics and six-fold anisotropy signatures [C-006].

**Alternatives.** A fit fixed at too low a saturation, inhomogeneity (two-step transitions), or multiband effects: not excluded.

**Standard practice.** P-4, P-6.

**Strongest reading.** One dataset departs upward from a single-parameter fit at low T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM p.31, Fig. S10b; C-006
- **Would settle it:** Upturn in both datasets to low T, plus in-plane angular symmetry change or thermodynamic transition.
- **Summary:** No FFLO signature is shown, and the picture of independent layers does not match the cited orbital mechanism, which rests on interlayer coupling.

## Group C summary

- Verdicts: 1 Supported, 7 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-09
- Registry changes made in this phase: E-06 split from C-10
