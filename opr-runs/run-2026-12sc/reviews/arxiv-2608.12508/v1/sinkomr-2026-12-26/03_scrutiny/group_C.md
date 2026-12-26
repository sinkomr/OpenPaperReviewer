# Phase 3: Group C, Simulated gap against disorder

### C-01: Simulated gap grows at large disorder

**Check.** Fig. 1d shows all four curves rising beyond V about t to 2t. Ghosal et al. (mean field) and Bouadim et al. (QMC) report the same qualitative rise [C-003, C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-003; C-004
- **Summary:** Growth at strong disorder matches earlier mean-field and QMC work; absolute values are judged in C-02 and C-03.

### C-02: Factor of two at weak coupling

**Claim (verbatim).** "may reach more than a factor of 2 increase at large disorder for a weak electron coupling, U = 1.5t" (p.3)

**Internal evidence.** Fig. 1d, U = 1.5t: 0.40 at V = 0, about 0.25 near V = 1, 0.52 at V = 3, 1.00 at V = 5.

**Literature.** Ghosal et al., U = 1.5t, density 0.875, 24x24: E_gap/t about 0.153 at V = 0, 0.09 at V = 2 and 0.11 at V = 3, so no doubling up to V = 3 [C-004]. The same work's mean-field curve with a uniform Hartree shift, run to V = 8t (its Fig. 12), gives about 0.14 to 0.15t at V = 5t and about 0.2t at V = 8t, a rise of about 1.3 over V = 0, against 2.5 at V = 5t in Fig. 1d [C-004]. In the site-localized limit every state has gap |U|/2 and at large disorder E_gap = |U|/(2 zeta^2) with zeta >= 1 [C-004]; that is 0.75t here, below the 1.00t plotted (calculation of the review; finite hopping and lattice effects are corrections, so this is a flag rather than a strict bound).

**Alternatives.** Finite-size level spacing at small U on L <= 16, maximum-entropy resolution, or a different filling (not stated) could give these values. A review calculation of the clean mean-field gap at U = 1.5t gives 0.19t (density 1), 0.16t (0.875), 0.04t (0.5), so filling does not explain 0.40t.

**Standard practice.** P-28: agreement with earlier results, or an explanation, is needed.

**Strongest reading.** The plotted U = 1.5t curve rises at large V. The mean-field comparison is a different approximation from DQMC, so the verdict is that the factor is not established, not that it is contradicted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-004
- **Would settle it:** E_gap for U = 1.5t from imaginary-time decay, with filling, lattice-size dependence and error bars, next to BdG on the same disorder realizations.
- **Summary:** The U = 1.5t values are far from earlier results for this model and exceed the strong-localization value U/2.

### C-03: Gap values in Fig. 1d

**Claim (verbatim).** "Panel (d) depicts the calculated gap against the disorder parameter V at T = 0 using quantum Monte Carlo (QMC) simulation for different U" (Fig. 1 caption, p.2)

**Internal evidence.** At V = 0 the gaps for U = 1.5, 2, 3 and 4t coincide at 0.40t. App. B defines the gap as the peak-to-peak separation; for U = 4t, V = 0.5t the peaks of Fig. 8a and 3a are about 1.5t apart while Fig. 1d plots about 0.35t, which is nearer a gap edge. In Fig. 8a (U = 4t, T/t = 0.1, V = 0.1t) the peaks sit near +/-0.8t and the spectrum vanishes within about +/-0.45t, so Fig. 1d at small V (about 0.40t) follows the edge of the empty region, not the peak position that App. B defines. The peak position would be close to the 0.92t of ref. [39]. 'T = 0' is not reachable by DQMC; Fig. 8 uses T/t = 0.1.

**Literature.** Bouadim et al., same model and method, U = 4t, density 0.875, T = 0.1t: single-particle gap about 0.92t at V = 0 and about 1.2t at V = 3t [C-003]; the paper shows about 0.40t and 0.45t. Mean-field values at U = 1.5t are about 0.15t [C-004]. The review's clean mean-field calculation gives 0.16t, 0.35t, 0.83t and 1.36t for U = 1.5, 2, 3, 4t at density 0.875.

**Alternatives.** A different filling: at density 0.5 the clean mean-field U = 4t gap is still 1.08t. A normalization of E_gap not stated in the paper cannot be excluded.

**Standard practice.** P-28.

**Strongest reading.** The curves show the qualitative disorder dependence; their absolute values and U dependence are not reliable as printed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Fig. 8a; App. B; C-003; C-004
- **Would settle it:** State the filling, gap definition and temperature, and overlay Fig. 1d on the data of ref. [39] at U = 4t.
- **Summary:** The plotted U = 4t gap is half the peak position of Fig. 8a and under half the cited QMC value; at V = 0 it does not depend on U.

### C-04: Non-monotonic gap near the transition

**Check.** Fig. 1d shows a minimum near V = t; Ghosal et al. report the same non-monotonic behaviour [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-004
- **Summary:** Matches earlier results for the model.

### C-05: Superconducting below, paired insulator above

**Check.** Fig. 1d shows rho_s (U = 4t) vanishing near V = 2t with a finite gap beyond; Bouadim et al. found the same with a transition near 1.6t [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-003
- **Summary:** Vanishing superfluid density with a finite gap is what the cited QMC study found.

### C-06: Fluctuations included in DQMC

**Check.** Determinant QMC treats the Hubbard-Stratonovich fields exactly up to Trotter and statistical error, which includes amplitude and phase fluctuations [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B; C-003
- **Summary:** A property of determinant QMC.

### C-07: Mechanism of the gap growth

**Claim (verbatim).** "This localization enhances the repulsion energy experienced by Cooper pairs, effectively increasing the gap ∆ ∝ U/2ξ2." (p.3)

**Internal evidence.** U is the attractive interaction in Eq. 1. Fig. 1d at V = 5t is not proportional to U (1.00, 0.64, 0.52, 0.69 for U = 1.5 to 4t).

**Literature.** Bouadim et al. give a gap |U|/(2 xi^2) from 'enhanced effective attraction' [C-003]; Ghosal et al. derive the same for large disorder [C-004].

**Alternatives.** None needed.

**Standard practice.** Wording and regime.

**Strongest reading.** At strong disorder the gap scales as |U|/(2 xi^2) because pairs confined to a smaller volume attract more effectively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3, Fig. 1d; C-003; C-004
- **Would settle it:** Reword, state the regime, and compare the formula with the computed localization length.
- **Summary:** The formula holds at strong disorder, but it comes from enhanced attraction, not repulsion.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: splits or merges, or none: none
