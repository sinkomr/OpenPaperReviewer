# Group D: Entanglement depth at 35 K

### D-01: nQFI exceeds six at the zone boundary

**Claim (verbatim).** "The resulting momentum-dependent QFI, shown in Fig. 3(c), peaks sharply at the zone boundary, |qchain| = 0.5 r.l.u. (|qchain| = π), where it exceeds six" (p. 5)

**Internal evidence.** Fig. 3c (600 dpi; +/-0.05 in nQFI): the point at q = +0.497 reads 6.07, error bar about 5.68 to 6.46 (stat., +/-0.39). That is 0.07 above 6, or 1.2% of the value and 0.18 standard errors; the probability that the true value (statistics only, Gaussian) exceeds 6 is about 57%. The same data exceed 5 by 2.7 standard errors. The point at q = -0.50 on the opposite side reads 4.13 (+/-0.33) against theory 6.0: the two zone-boundary points differ by 1.94, or 3.8 standard errors on counting statistics alone (sqrt(0.39^2 + 0.33^2) = 0.51). Fig. 4c gives 35 K at q = -0.48 of 6.5 (bar 6.05 to 6.95); Fig. 3c at q = -0.475 gives 2.6 and the same data at q = +0.475 give 3.8. The grids differ (Fig. 4c uses 12 momenta, Fig. 3c 0.025 steps), so the two figures cannot be compared point for point, but they disagree by a factor of 1.7 to 2.5 within 0.01 r.l.u. of q = 0.48. The only point above 6 in either figure is one of them. The disagreement is not confined to q = 0.48: in the Phase 7 re-read, Fig. 4c gives 2.45 and 2.38 (35 K) at q = -0.44 and -0.42 against 1.9 at -0.45 and 1.4 at -0.425 in Fig. 3c. All error bars are counting statistics only (captions).

**Literature.** For an ideal Heisenberg chain Menon et al. [98] give f_Q(T = 0.01 J) of about 5.9; extrapolating their scaling form to 35 K (kBT/J = 0.0121) gives about 5.6 to 5.7 +/-0.3 (calculation, ref_98.md) [C-005]. That is below 6. The paper's theory curve is for T = 0 and L = 128 (App. C.2), not 35 K.

**Alternatives.** (i) A statistical fluctuation (the margin is 0.18 sigma). (ii) A systematic scale error of 5 to 15% from the d-d normalisation (A-04), the Gamma factor (C-04, C-08), the global scale (C-07) or the phonon/elastic fit (A-05); the quoted uncertainty contains none of these. (iii) Geometry: +q and -q correspond to different incident and emission angles at the zone boundary; the SM says the geometry is grazing there (SM S2B).

**Standard practice.** An entanglement witness near a threshold is normally reported with an uncertainty that holds all the components, and the claim is the lower end of it (P-3, P-4, P-21, P-23).

**Strongest reading.** nQFI near the zone boundary is about 6 (+/-0.4 stat.) on one side and lower on the other, certifying at least 6-partite entanglement at about 2.7 sigma on the best point, and not establishing a value above 6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c (q = +0.497 and -0.50), Fig. 4c (q = -0.48), captions; C-005
- **Would settle it:** an uncertainty that includes calibration, fit and projection components; the nQFI at both signs of q and at repeated momenta near 0.5; nQFI versus integration cutoff
- **Summary:** 6.07 +/- 0.39 on one point, 0.18 standard errors above 6; the opposite side reads 4.1

### D-02: at least 7-partite entanglement

**Claim (verbatim).** "We detect at least 7-partite spin entanglement in the model one-dimensional cuprate Sr2CuO3" (Abstract)

**Internal evidence.** By Eq. (3) and B-01 at least 7 spins needs f_Q > 6. The evidence is the single value of D-01 (6.07 +/- 0.39, statistics only), and that value is above 6 on one side of the zone and about 4.1 on the other (Fig. 3c). The depth criterion is a bound, so a value near the threshold is a coin flip: 57% (statistics only). With the scale uncertainty of 10 to 15% (A-04, C-08) the range of nQFI is about 5.2 to 7.0. At least 6-partite requires f_Q > 5: 6.07 exceeds it by 2.7 standard errors, and 18% of margin. The Fig. 4c value at 35 K (6.5, bar 6.05 to 6.95, q = -0.48) lies above 6 at 1.1 sigma.

**Literature.** The ideal-chain expectation at this temperature is about 5.6 to 5.7 (C-005); Hauke et al. [38] say finite resolution lowers the integral, so a measured value above the ideal one would need a positive systematic error [C-001]. Hyllus [36] gives the bound [C-002].

**Alternatives.** The same as in D-01, plus residual phonon or elastic weight at |q| near 0.5, where the continuum edge (7 meV at q = 0.497, calculation) lies within the elastic line.

**Standard practice.** Quote the depth at the lower confidence limit including systematics (P-12, P-15, P-21).

**Strongest reading.** At least 6-partite spin entanglement at 35 K, with at least 7-partite possible but not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3c, Fig. 4c; Eq. (3); C-005
- **Would settle it:** a nQFI at the zone boundary whose lower uncertainty limit (statistics and systematics) lies above 6
- **Summary:** the value sits 1.2% above the 7-partite threshold; at least 6-partite is established, 7 is not

### D-03: nQFI follows the EHM at every measured momentum

**Check.** Fig. 3c (600 dpi, +/-0.1): between |q| = 0.2 and 0.3 data and theory agree within the error bars. On the left side near |q| = 0.40 to 0.47 the data are below the line: at q = -0.45 the data are 1.9 against about 2.2; at q = -0.425, 1.4 against about 1.7; at q = -0.50, 4.1 against 6.0. The error bars there are +/-0.15 to 0.3, so the offsets of 0.3 are about 1 to 2 standard errors each and appear on every point in that range (a systematic shift of 15 to 25%). On the right side the points follow the line. The text says "quantitatively ... at every measured momentum". The theory is a T = 0, L = 128 DMRG calculation; the data are at 35 K with a finite momentum and energy resolution that is not stated for the theory curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** agreement within 15 to 25% over the zone, with a one-sided offset beyond the error bars

### D-04: "agrees with Hubbard-model expectations"

**Claim (verbatim).** "The observed entanglement depth agrees with Hubbard-model expectations" (Abstract)

**Internal evidence.** The depth is set by the zone-boundary value: +0.497 reads 6.07 against a theory line of about 6.0; -0.50 reads 4.13 against 6.0. At 220 K no theory is plotted (Fig. 4c), so there the agreement is not shown. The comparison curve is at T = 0 and L = 128; the data at 35 K (the ideal-chain value would be about 5.6 to 5.7, C-005). The data are scaled by the sum rule with the EHM projection (C-04, C-07), so agreement of shape is partly built in (D-03). SM Figs. 7 and 8 test the theory curve against U and V, not the projection.

**Literature.** Menon [98] gives the thermodynamic-limit expectation [C-005].

**Alternatives.** Agreement could result from the projection and scale being taken from the same model.

**Standard practice.** Compare with theory at the measured temperature and with the instrument resolution, and with independent scale (P-18, P-29).

**Strongest reading.** The nQFI agrees with the EHM curve in shape over the zone within 15 to 25% and, on one side, at the zone-boundary value; it is not compared with theory at 220 K or at 35 K with resolution; and the agreement is partly set by construction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3c, Fig. 4c, App. C.2 (ground-state DMRG), SM Figs. 7, 8
- **Would settle it:** theory curves at 35 K and 220 K with the experimental resolution, compared with the data at both signs of q
- **Summary:** agreement in shape within 15 to 25%, matched on one side at the zone boundary; no T-matched theory

### D-05: the chain is close to its critical ground state at 35 K

**Check.** kBT/J at 35 K is 3.016 meV / 250 meV = 0.0121 (calculation), the paper says 0.013 (a 7% difference; J = 232 meV would give 0.013). The physical statement holds: [98] gives f_Q of about 5.7 at kBT/J of 0.012, close to the zero-temperature L = 128 value of about 6 [C-005]. The numerical slip is cosmetic and is listed in the synthesis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the physical argument holds; kBT/J is 0.012 for J = 250 meV, not 0.013

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02 (E-03, E-04, F-01, F-07)
- Registry changes made in this phase: none
