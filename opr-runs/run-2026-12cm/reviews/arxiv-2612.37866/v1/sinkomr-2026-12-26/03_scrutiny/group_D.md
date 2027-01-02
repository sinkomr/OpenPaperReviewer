# Scrutiny, group D: Magnetic-field measurements

### D-01: HB helicity

**Check.** Fig. 4b and Supp. Fig. 1 show a weak HB line in sigma+ only. HB is weak even at zero field, so the absence in sigma- bounds its weight only roughly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** HB appears in sigma+ at 4 and 8 T and no matching line is seen in sigma-.

### D-02: Singlet and triplet helicities

**Check.** Fig. 4c shows the polarization contrast. The assignment also rests on the monolayer analogy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4c shows the two lines separated by helicity at 0.45e12 cm^-2 and 4 T.

### D-03: Symmetric Zeeman branches

**Check.** Peak shifts from the vector curves of Supp. Fig. 3 (sigma+, sigma-, mean, meV): 2.9e12: -1.34, +0.74 (-0.30); 4e12: -1.43, +0.56 (-0.43); 5e12: -1.22, +0.68 (-0.27); 6e12: -0.94, +0.85 (-0.04); 7e12: -0.87, +0.89 (+0.01). No mean blueshift appears. This review's dispersive-Lorentzian fits (windows +-3 to +-8 meV) give means within 0.1 meV of these.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 3
- **Would settle it:** Tabulate fitted E0 for the three spectra at each density.
- **Summary:** Symmetric at 6-7e12 cm^-2; at 2.9-5e12 the branch mean sits 0.25-0.5 meV below the zero-field resonance.

### D-04: Full spin polarization at 4 T

**Claim (verbatim).** "even when the electrons are fully spin-polarized, as shown in Fig. 4b" (p. 7)

**Internal evidence.** Estimate with the paper's conduction g = 2.62 and m* = 0.62 [C-006]: spin splitting 2 g muB B = 2(2.62)(57.9 ueV/T)(4 T) = 1.21 meV. With n = 5e12 cm^-2 split equally, each layer has 2.5e12; the density of states per valley is m*/(2 pi hbar^2) = 0.62 x 2.09e14 = 1.30e14 /(eV cm^2). Non-interacting polarization P = DOS x splitting / n_layer = 1.30e14 x 1.21e-3/2.5e12 = 0.063. Full polarization needs an interaction enhancement of about 16. Fig. 4b shows HB in sigma+ only. In the paper's model the sigma- HB would need minority-spin electrons, so this indicates a large imbalance that the 6% estimate misses. Supp. Fig. 2 calls the electrons only "substantially" polarized at the highest fields, and its 4 T curve has nearly the same density slope as 0 T, unlike 8 T.

**Literature.** Back et al. found near-complete polarization in monolayer MoSe2 at 1.6e12 cm^-2 and 7 T, needing an effective g above 40, about eight times the single-particle value they quote [C-005]. Large enhancement is therefore possible, but it was shown at lower density and higher field.

**Alternatives.** Partial polarization with a weak minority-spin HB below detection; HB is weak even at zero field (D-01).

**Standard practice.** Polarization from helicity-resolved oscillator strengths or Landau-level filling; P-12.

**Strongest reading.** At 4 T and 5e12 cm^-2 the resident electrons are strongly polarized, if HB is assigned correctly; full polarization is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Figs. 4a,b, 9b, Supp. Fig. 2; C-005; C-006
- **Would settle it:** Measure the polarization against B at 5e12 cm^-2, or repeat the D-03 test at a density and field where full polarization is demonstrated.
- **Summary:** HB helicity indicates strong spin imbalance, within the paper's own assignment; "fully" is not measured, and non-interacting polarization would be only about 6%.

### D-05: Only two electrons in HT

**Claim (verbatim).** "The absence of such a shift supports the identification of HT as a hexciton consisting of an exciton bound to a pair of electrons with the same spin orientation, one in each layer." (p. 7)

**Internal evidence.** The argument is that with four electrons bound at B = 0, polarizing the sea would remove two and blueshift the branch average. It needs (i) high polarization (D-04: indicated, degree unmeasured) and (ii) a predicted size of the blueshift, which is not estimated. The measured mean moves by -0.4 to 0.0 meV (D-03). A weakly bound second pair, or a partially polarized sea, would give a small change.

**Literature.** Six- and eight-body states are reported in monolayer WSe2 [C-009]; none quantifies this case.

**Authors' best reply.** With the strong polarization indicated by HB (Fig. 4b), a bound second pair should be largely unavailable, yet no blueshift appears at any density (Supp. Fig. 3). This disfavours a large second-pair binding energy; it does not show one electron per layer.

**Alternatives.** Partial polarization; compensation between lost binding and interaction shifts.

**Standard practice.** A calculation of the binding-energy difference between the six- and ten-body states.

**Strongest reading.** No average blueshift up to 4 T disfavours a second electron pair contributing substantially to HT binding, given strong polarization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 4b; Supp. Fig. 3
- **Would settle it:** Computed six- versus ten-body energy difference together with the measured polarization.
- **Summary:** The missing blueshift disfavours a strongly bound second pair; its expected size is not estimated, polarization is unmeasured, and one electron per layer is not tested.

### D-06: HT g-factor

**Check.** Peak splittings from Supp. Fig. 3 at 4 T divided by muB B = 0.2315 meV give g = -9.0, -8.6, -8.2, -7.7, -7.6 at 2.9, 4, 5, 6, 7e12 cm^-2; this review's dispersive fits give -7.0 to -7.5 at 6-7e12. Fig. 4e (from 3.5e12) goes from about -8 to -9.5, the opposite trend, and its band does not reach -7.7. Both use 3.2 K data; the paper does not say how Fig. 4e was obtained (possibly slopes over all fields).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e; Supp. Fig. 3
- **Would settle it:** State the data, fit and uncertainty behind Fig. 4e.
- **Summary:** Fig. 4d supports about -9 at 5e12; Supp. Fig. 3 gives about -7 to -7.7 at 6-7e12, where Fig. 4e shows about -9.4.

### D-07: g-factors match band values

**Claim (verbatim).** "Notably, the measured g-factors of HT and X0 are consistent with the Zeeman shifts of the corresponding energy bands." (p. 7)

**Internal evidence.** Recomputed: -2(4.48 - (-0.04)) = -9.04 and -2(4.48 - 2.62) = -3.72. The HT value uses the upper conduction band alone. The paper says interlayer coupling at q ~ 1/aB greatly exceeds Delta_c (p. 3) and that the HT electron spreads over both layers. If g mixes in proportion to band weight (an assumption of this review), equal weights give -2(4.48 - (2.62 - 0.04)/2) = -6.4. The measured -9 then points to little admixture, or to another source of g, and does not by itself confirm the picture.

**Literature.** Back et al. measured attractive-polaron g-factors up to 18 in doped MoSe2, far from the neutral-exciton value, from interaction and phase-space effects [C-005]. Single-particle agreement in a doped, polarized system is not diagnostic.

**Authors' best reply.** The sentence claims only numerical consistency, which holds at 5e12 cm^-2 (Fig. 4d), and the X0 value supports the DFT numbers. The assignment of HT rests on other data (pp. 4-6), so the finding calls for a caveat.

**Alternatives.** Interaction-enhanced splitting of a polaron whose bare g is smaller; a mostly interlayer-electron configuration.

**Standard practice.** A g-factor computed for the finite-momentum, many-body wavefunction, with DFT uncertainty; P-13.

**Strongest reading.** The measured HT splitting is numerically close to the DFT value for a V to upper-CB transition at K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9b; p. 3; C-005
- **Would settle it:** Calculated layer and band weights of the HT electron and the resulting g-factor.
- **Summary:** The numbers agree for pure K-point band states; a layer-hybridized electron would give about -6 if g mixes with band weight, so agreement does not test hybridization.

### D-08: Conduction spin-orbit splitting

**Claim (verbatim).** "This enables us to provide rough estimate for a spin-orbit splitting of ∆c ≈ 6−8 meV from the splitting at higher B-fields." (p. 7)

**Internal evidence.** The splitting varies from 6.45 to 8.05 meV with density at 8 T. From 0 to 8 T it rises by 2.0 to 2.7 meV. Single-particle Zeeman predicts the opposite: (g_HT - g_HB) muB B/2 = (-9 + 3.72)(0.05788)(8)/2 = -1.2 meV, taking g_HB as the X0 value (unmeasured). So 3 to 4 meV of field-induced shift is unexplained; even with g_HB = g_HT, 2 to 3 meV is. The difference in HB and HT binding energies is also not estimated.

**Literature.** The DFT value is 34 meV (Fig. 9a). For monolayer WSe2 the measured splitting is 14 meV [C-011] against about three times more in DFT by the paper's account (the source says a factor of two) [C-011]; here the factor would be 4 to 6.

**Authors' best reply.** The paper calls the estimate rough and uses high field, where Supp. Fig. 2 varies less with n. The variation at 8 T is still 1.6 meV, and "rough" does not cover the unexplained field shift.

**Alternatives.** Splitting set mainly by a binding-energy difference and interaction shifts, with Delta_c anywhere in a wide range.

**Standard practice.** An error budget, or an independent measurement (dark exciton, or filling threshold of the upper band); P-3.

**Strongest reading.** The HB to HT,+ separation is 6.5 to 8 meV at 8 T; Delta_c is not determined by it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 2; Fig. 9a; C-011
- **Would settle it:** Upper-band filling onset or dark-exciton spectroscopy in the same bilayer.
- **Summary:** The HB-HT splitting contains unequal binding energies and field and density dependent shifts larger than the estimate's quoted range.

### D-09: Similar redshifts at high field

**Check.** At 8 T the Supp. Fig. 2 separation falls from 8.05 to 6.45 meV between 4.1 and 7.4e12 cm^-2. Similar redshifts suggest comparable, not absent, filling effects; no quantitative comparison for HT,- is plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 2
- **Would settle it:** Plot all three energies against n at 8 T.
- **Summary:** The redshifts are of similar sign and size, but the HB-HT,+ separation still changes by 1.6 meV with density at 8 T.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
