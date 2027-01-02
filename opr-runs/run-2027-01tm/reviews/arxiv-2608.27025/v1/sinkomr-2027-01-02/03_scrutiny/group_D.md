# Phase 3: Group D, Calculation and mechanism

### D-01: No Weyl points

**Claim (verbatim).** "distinct topological band structure features, such as Weyl points, are absent" (Discussion p. 4)

**Internal evidence.** Fig. 4(a) samples high-symmetry lines only; no Brillouin-zone search for nodes or chirality calculation is described. Ferromagnets generically can host Weyl nodes off symmetry lines (reviewer's knowledge).

**Literature.** The same group reports Weyl points in isostructural Fe3Sn [C-007].

**Alternatives.** Nodes off the plotted path.

**Standard practice.** Wannier node search.

**Strongest reading.** No Weyl crossing is visible along the plotted path.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** A node search on the Wannier model over the full zone.
- **Summary:** A band plot along lines cannot show absence.

### D-02: Berry curvature hotspots

**Claim (verbatim).** "Berry curvature hotspots can be detected halfway along the Γ − K direction" (Discussion p. 4, Fig. 4(b))

**Internal evidence.** Fig. 4(b) shows six hotspots about 40-55% of the way to the zone corners; the corners and axes are not labelled.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Label high-symmetry points.

**Strongest reading.** The calculation has hotspots at intermediate k.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** Visible in the map.

### D-03: Calculated AHC

**Claim (verbatim).** "The calculation of the AHE conductivity from the band structure using the Kubo formula yields" (Discussion p. 4)

**Internal evidence.** The value 108 Ohm^-1 cm^-1 is stated without the magnetization direction, relaxed or assumed lattice constants, moment per Co or a convergence test. For M in the ab plane, symmetry forbids sigma_xy (the Hall vector follows M), so the number presumably assumes M along c, which matches the saturated measurement but is not said.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** State M direction and structure (P-12).

**Strongest reading.** A PBE value of order 100 for an assumed Co3Sn cell.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 4
- **Would settle it:** Publish the input files.
- **Summary:** Key inputs of the calculation are not stated.

### D-04: Excellent agreement

**Claim (verbatim).** "This calculated value is in excellemt agreement with our experimentally determined value" (Discussion p. 4)

**Internal evidence.** 108 is 10% above the 2 K value (98) and 28% above the 300 K value (85); neither side has an uncertainty.

**Literature.** None.

**Alternatives.** Agreement of one number does not identify the phase or mechanism.

**Standard practice.** Uncertainties on both.

**Strongest reading.** Same order and within about 30%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b),(e), p. 4
- **Would settle it:** Uncertainties and E_F sensitivity of the calculation.
- **Summary:** Agreement is to 10-28%, not shown to be excellent.

### D-05: AHE is intrinsic Berry curvature

**Claim (verbatim).** "Results from first-principles density functional theory calculations attribute this anomalous Hall response to intrinsic Berry curvature hotspots near the Fermi level in the spin-split band structure" (Abstract p. 1; title)

**Internal evidence.** The support is a calculation for a structure not established for the film (A-03), a magnitude match (D-04), a regime chart (D-06) and temperature independence (D-07). rho_xx varies by only 6%, too little to separate mechanisms.

**Literature.** Side jump cannot be told apart from the intrinsic term by its scattering dependence [C-005].

**Alternatives.** Side jump; skew scattering (rho_AHE proportional to rho_xx predicts +6% against -2% observed); AHE from a Co-rich or Co-Pt secondary phase; none excluded.

**Standard practice.** A scaling study over a wider rho_xx range (thickness or temperature series) and buffer correction (P-11).

**Strongest reading.** The measured sigma_AHE is of the size an intrinsic mechanism can give.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-01, A-03
- **Basis:** paper: Fig. 3(b),(e); C-005
- **Would settle it:** Identify the phase, then scale rho_AHE against rho_xx over a wide range with the buffer removed or corrected.
- **Summary:** The calculated material may not be the measured one and the data do not isolate a mechanism.

### D-06: Intrinsic regime

**Claim (verbatim).** "we find that Co3 Sn falls into the intrinsic regime, where Berry curvature contribution should dominate the AHE signal" (Discussion pp. 4-5, Fig. 4(c))

**Internal evidence.** sigma_xx = 6700 is the stack value; if Pt carries 15-60% of the current, the film has about 2700-5700 Ohm^-1 cm^-1. Fig. 4(c) shades intrinsic from about 4e3 and labels the bad-metal side "Side Jump".

**Literature.** The paper's cited review puts the bad-metal regime at sigma_xx < 1e4 and the good metal at 1e4-1e6 [C-005]; Onoda et al. give a wider window from 3e3 [C-006]. In the review, side jump belongs with the intrinsic term in the good-metal regime; the bad-metal regime follows sigma_AH proportional to sigma^1.6.

**Alternatives.** Boundaries are approximate.

**Standard practice.** Quote the boundaries used.

**Strongest reading.** The point lies near the crossover between dirty and intrinsic regimes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); C-005; C-006
- **Would settle it:** Buffer-corrected sigma_xx and a scaling series.
- **Summary:** Near or below the crossover, not safely inside it.

### D-07: Temperature independence indicates Berry curvature

**Claim (verbatim).** "it follows that σAHE is essentially temperature independent, as expected for Berry curvature contributions" (Discussion p. 5)

**Internal evidence.** For constant intrinsic sigma, rho_AHE = sigma rho_xx^2 should rise by (151.4/142.4)^2 = 1.13 from 2 to 300 K; it falls by 2%, so sigma falls 13% (C-09). A drop of M with T could compensate but M(T) is not shown.

**Literature.** Side jump is also independent of the scattering rate [C-005].

**Alternatives.** Skew scattering or a compensating shunt or M(T).

**Standard practice.** Wide-range scaling (P-11).

**Strongest reading.** sigma varies by about 13% while rho_xx varies by 6%; no mechanism is selected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b),(e); C-005
- **Would settle it:** rho_AHE against rho_xx^2 over a series with M(T).
- **Summary:** The small lever arm cannot discriminate, and the trend is not the rho_xx^2 one.

### D-08: T independence implies high Tc

**Claim (verbatim).** "the T -independence of σAHE indicates a Curie temperature of in-plane ferromagnetism much above 300 K" (Discussion p. 5)

**Internal evidence.** A nearly constant rho_AHE up to 300 K suggests the magnetization responsible changes little up to 300 K.

**Literature.** None.

**Alternatives.** AHE need not be proportional to M if mechanisms compensate.

**Standard practice.** M(T).

**Strongest reading.** The Hall-active magnet orders well above 300 K, if rho_AHE tracks M.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e)
- **Would settle it:** M(T) above 300 K.
- **Summary:** Plausible under the proportionality assumption only.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
