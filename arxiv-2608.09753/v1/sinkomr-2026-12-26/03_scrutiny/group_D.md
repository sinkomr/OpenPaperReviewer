# Group D: origin of the variation

### D-01: Δ is constant

**Check.** A-04 and A-05 show no visible gap change. Moving ε_γ from 0.38 to 0.10 meV through Δ alone would need Δ to fall by about three quarters, which the spectra exclude. The measurements were not in the Fe-mapped area, a small caveat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Gap changes large enough to explain the shifts are excluded by the spectra.

### D-02: LDOS varies by about ±5%

**Claim (verbatim).** "shows that the LDOS varies by approximately ± 5%, with stronger modulations in the vicinity of the defect" (p. iv)

**Internal evidence.** Fig. 3d and S7 use a dI/dV image taken in constant-current mode at 5 mV, with the lock-in signal recorded at the stabilization bias. In that mode dI/dV(r, V) ≈ I_set ρ(r, V) / ∫₀^{eV} ρ(r, E) dE (matrix element held constant). If ρ(r, E) is nearly constant over 0-5 meV, the ratio is I_set/(e·V) = 1/V times a constant for every r: a local change of ρ near E_F is cancelled by the feedback moving the tip. The image therefore does not measure the spatial variation of the LDOS; what remains reflects changes of the spectral shape between E_F and 5 meV, barrier-height changes and noise. The same holds for the ten images of Fig. S8, each at its own setpoint bias (±5 to ±25 mV), which respond only to how ρ at the bias differs from its average below the bias.

**Literature.** The set-point effect is known: constant-current spectroscopic imaging gives set-point-dependent maps, and constant-height imaging is needed for the intrinsic LDOS [C-003], [C-004]. Ref. [45] mapped the LDOS at E_F at constant height, zero bias, above Tc [C-002].

**Alternatives.** The ±5% structure may be residual noise, tip-height effects or filtering residue.

**Standard practice.** Constant-height or normal-state zero-bias maps, or dI/dV spectra at fixed height (P-14).

**Defence pass.** The constant-current topograph at 5 mV (Fig. 3a) does carry the integrated LDOS up to 5 meV [C-004], and the reviewer's reading of it (methods Topic 2) suggests site-to-site changes of only about 3%. So the ±5% may be of the right order, but the paper neither quantifies the topograph nor derives the number from it.

**Strongest reading.** The normalized conductance at 5 mV varies by about ±5%. This is not itself the LDOS variation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II C, S4, Figs. 3d, S7, S8; C-003; C-004
- **Would settle it:** a constant-height zero-bias dI/dV map of the same area with superconductivity suppressed (above Tc or in field).
- **Summary:** Constant-current dI/dV at the stabilization bias largely cancels local LDOS changes.

### D-03: Friedel oscillations ruled out

**Claim (verbatim).** "This rules out the scenario that the observed YSR variation can trivially be assigned to the influence of Friedel oscillations." (p. iv)

**Internal evidence.** The test is the lack of a trend between ε_γ and the dI/dV values of Fig. 4b and S8. Because those values are largely insensitive to local LDOS changes (D-02), no correlation is expected whether or not the LDOS controls ε_γ. No correlation coefficient is given. S4 itself says the three first sites are an exception.

**Literature.** Ref. [45], on NbSe2, found YSR energies correlating with a zero-bias constant-height LDOS map [C-002], the mechanism this claim dismisses. [C-003].

**Alternatives.** LDOS-driven variation of πSρ0J/2. For scale, with Eq. (1), K = 0 and Δ = 0.60 meV, a ±5% change of ρ0 at ε = 0.37 meV moves ε by about ∓0.019 meV; the far-field standard deviation is about 0.04 meV. A variation of ρ0 of about -15% to +30% would cover the central 90% of sites. Fig. 4b and S8 do not exclude that.

**Standard practice.** An LDOS measurement independent of the feedback condition, then a stated correlation (P-13, P-14).

**Defence pass.** The strongest reply is the topograph (Fig. 3a; "neither the STM topography nor LDOS exhibit correlated changes", p. v): at 5 mV constant current it follows the integrated LDOS [C-004]. The reviewer's reading (Topic 2) gives neighbor height differences of about 1.6 pm rms, about 3% in integrated LDOS or 0.012 meV in ε, against 0.06 meV observed. The paper does not quantify this, and it assumes no compensating height change and that the tip sees the ρ0 that enters Eq. (1). Verdict raised from Unsupported to Partially Supported.

**Strongest reading.** Large changes of the tip-accessible LDOS are unlikely to explain the site-to-site differences; this follows from the topograph, not from the dI/dV test offered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Figs. 3a, 4b, S8; C-003; C-004
- **Would settle it:** the correlation of ε_γ with a constant-height E_F map, or at least with the measured site heights.
- **Summary:** The dI/dV test cannot see the LDOS; the unquantified topograph suggests, but the paper does not show, that it is minor.

### D-04: potential scattering is not the main mechanism

**Claim (verbatim).** "Based on the YSR asymmetry and width, we can therefore confirm that potential scattering is not the main mechanism at play." (p. v)

**Internal evidence.** The γ intensity asymmetry (Fig. 4c) scatters between -0.2 and +0.13 with no clear trend. Weights of the two YSR peaks depend on the potential scattering and also on the phase of the wave function at the tip position, and no model links a given change of K to a change of asymmetry, so no trend does not bound K's effect on ε. The width (Fig. 4d) does change systematically, from about 0.09 to 0.065 meV, a strong correlation with ε_γ; comparing that 0.025-0.03 meV change with a 0.3 meV energy change compares unlike quantities.

**Literature.** Refs. [46], [47] treat disorder broadening and energy fluctuations from surrounding potential scatterers [C-005], [C-006]; ref. [46] finds the effect on the energy small when k_F·l is large. That concerns disorder around the impurity, not the adatom's own K in Eq. (1).

**Alternatives.** Site-dependent K entering Eq. (1) through B; not tested.

**Standard practice.** A model giving asymmetry and ε for varied K and J, or an independent probe of K (P-16).

**Strongest reading.** No simple trend of γ asymmetry with energy is seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d, Eq. (1); C-005
- **Would settle it:** a calculation of intensity asymmetry and ε against K and J at the tip position, compared with the data.
- **Summary:** Neither asymmetry nor width is a calibrated measure of the adatom's potential scattering.

### D-05: width trend

**Check.** Fig. 4d values run from about 0.055 to 0.12 meV, matching "between 60 µV and 120 µV" closely. The fall of the running mean from about 0.09 to 0.065 meV is a quarter to a third, more than "slight".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direction and range match Fig. 4d.

### D-06: exchange coupling is the dominant origin

**Claim (verbatim).** "we identify spatial variations of the exchange coupling as the dominant origin of the observed YSR-energy shifts" (p. vi)

**Internal evidence.** The identification is by elimination. Δ is excluded (D-01). In Eq. (1) J appears only in the product A = πSρ0J/2, and ρ0 was not measured by the maps offered (D-02, D-03), although the topograph suggests its tip-visible changes are small (D-03). Potential scattering is not bounded (D-04). The sign of ε relative to the quantum phase transition is not determined.

**Literature.** Ref. [45] writes the energy in terms of the product Jρ0 and finds it follows the LDOS on NbSe2 [C-002].

**Alternatives.** ρ0(r), K(r), a change of adatom height or relaxation (which changes hybridization), and measurement-series effects.

**Standard practice.** Independent ρ0 and a model separating A and B (P-9, P-16).

**Strongest reading.** The shifts arise from site-to-site changes of the adatom-substrate scattering parameters (ρ0J and possibly K), not from Δ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, D-04
- **Basis:** paper: Eq. (1), Sec. II C; C-002
- **Would settle it:** constant-height E_F LDOS at the same sites, with a model for K.
- **Summary:** J is not cleanly separated from ρ0 or K; a change in coupling parameters, not Δ, is shown.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-06
- Registry changes made in this phase: none
