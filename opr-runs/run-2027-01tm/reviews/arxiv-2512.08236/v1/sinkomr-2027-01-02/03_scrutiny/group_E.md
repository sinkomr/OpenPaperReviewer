# Phase 3: Group E: High-field regime and node annihilation

### E-01: Conductivity turns over at B1

**Check.** The turnover is plain at three temperatures. Only one crystal's data are shown and the pulsed-field conditions are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Fig. 5a shows the maximum at about 21.5 T (4.2, 20 K) and 41 T (50 K).

### E-02: Activated form reproduces data above B1

**Claim (verbatim).** "The Eq. (3) is applied to fit the region 𝐵 > 𝐵1 giving highly identical reproduction of experimental results." (Results, p. 7; Fig. 5a)

**Internal evidence.** Eq. (3) at one temperature has σ0, σ1 and a function Δ_T(B) that is not specified; any monotonic decrease can be reproduced. The dashed fits extend to 50e3 S/cm or more at B = 0, outside their range, with no meaning given.

**Literature.** [C-006] uses the same expression, fitted to the temperature dependence at fixed field to extract Δ(B); the paper applies it the other way.

**Alternatives.** Ordinary quantum-limit magnetoresistance or return of positive MR from neutral-impurity scattering [C-016].

**Standard practice.** Arrhenius analysis at fixed field (P-15).

**Strongest reading.** σyy above B1 can be parametrised by Eq. (3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (3); Fig. 5a; C-006
- **Would settle it:** State Δ_T(B), σ0, σ1 and the number of free parameters; fit ρ(T) at fixed fields.
- **Summary:** The curves overlay, but with an unspecified free function Δ_T(B) the overlay tests nothing.

### E-03: Fitted gaps support an opened gap

**Claim (verbatim).** "The comparable energy values between 𝛥T and 𝑘B 𝑇 are reasonable to the opened gap case since the gap size need to be large enough to conquer thermal broadening effect." (Results, p. 7; Fig. 5b)

**Internal evidence.** Read from Fig. 5b: Δ_T ≈ 0.6, 2.2, 4.4 meV at 4.2, 20, 50 K, so Δ_T/kBT ≈ 1.7, 1.3, 1.0 while kBT changes 12-fold. A tunnelling gap is set by B and band structure. The paper quotes Δ_T at B1, which differs at 50 K, but B1 is the same (about 21.5 T) at 4.2 and 20 K while Δ_T rises from 0.6 to 2.2 meV. An exponential fit at a single temperature constrains only Δ_T/kBT, so Δ_T of order kBT is what the fit returns for any curve that falls by a factor of order e.

**Literature.** [C-006] and [C-007] obtain gaps from the temperature dependence; [C-007] reports an activation gap of 14 K.

**Alternatives.** Temperature-dependent scattering reshaping the curve; not excluded.

**Standard practice.** P-15.

**Strongest reading.** None for a gap value; the numbers are fit parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 5b; Eq. (3); C-006; C-007
- **Would settle it:** Gap at fixed field from the temperature dependence, shown to be independent of the temperature window.
- **Summary:** A gap that scales with temperature indicates a fit artefact rather than a band gap.

### E-04: Node separation 0.018 A^-1 from B1

**Claim (verbatim).** "The estimated 𝛥𝑘W is 0.018 Å-1 at 4.2 K (Fig. 5b) after taking 𝐵1 = 21.5 T into account." (Results, p. 7)

**Internal evidence.** sqrt(eB1/ħ) = 0.0181 A^-1 for 21.5 T. But the relation given is a proportionality, used as an equality; and with B1 ≈ 41 T at 50 K the same rule gives 0.025 A^-1 (Fig. 5b), a 40% change in what should be a band-structure distance.

**Literature.** The criterion k_mag ~ Δk is used as a scale in [C-007]; in [C-006] the separation comes from a model fit of Δ(B).

**Alternatives.** B1 set by scattering or a temperature-dependent background rather than node separation.

**Standard practice.** Uncertainty including the unknown prefactor (P-3).

**Strongest reading.** If the turnover is tunnelling, the separation is of order 0.02 A^-1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; p. 7
- **Would settle it:** An independent measurement or parameter-free calculation of the separation.
- **Summary:** The arithmetic is right; it is an order-of-magnitude scale, and it changes with temperature.

### E-05: Calculated separation at 22 T matches

**Claim (verbatim).** "where 𝛥𝑘W value between WP2+ in the first BZ and WP2- in the second BZ is also 0.018 Å-1 for 𝐵𝑦 = 22 T, implying the complete chirality breakdown at 𝐵1" (Results, p. 7; Fig. 5c)

**Internal evidence.** Methods (p. 9): ε_y is chosen so that calculated and experimental Δk_W both equal 0.018 A^-1, which gives g = ε_y/(μB B1) = 0.11 eV/(5.79e-5 eV/T × 21.5 T) = 88.4. The "also 0.018" at 22 T is that input returned. Fig. 5c reads 0.022 ± 0.004 A^-1.

**Literature.** None needed.

**Reply from the paper.** The value 88.4 is said to be similar to 77.5 reported for Bi-Sb (p. 9). That is another material and field axis, and no separation is computed with it, so it does not make the 22 T value a prediction.

**Alternatives.** Circularity.

**Standard practice.** Independent input for a comparison (P-9).

**Strongest reading.** With g ≈ 88 the calculated ring nearly closes the zone near 22 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: pp. 7, 9; Fig. 5c
- **Would settle it:** A g factor measured independently of B1, then the separation computed at B1.
- **Summary:** The agreement is imposed by how g was chosen.

### E-06: Effective g factor 88.4 and consistency

**Claim (verbatim).** "Therefore, the value of 88.4 is adopted to estimated calculated magnetic field by 𝐵 =" (Methods, p. 9)

**Internal evidence.** The same value converts Bz = 2 and 4 T (Fig. 3) and By = 4 and 22 T (Figs. 4, 5). It inherits the unknown prefactor in Δk ∝ 1/l_B. The text then says it yields "good consistency with experimental results".

**Literature.** [C-008] reports calculated g of -77.5 and -72.3 for Bi-Sb along its trigonal axis and stresses that g is a tensor; that supports large values being possible, not this value.

**Alternatives.** Any g between perhaps tens and a hundred could be defended; the calculated features move accordingly.

**Standard practice.** Independent calibration (P-3).

**Strongest reading.** A large g is plausible in Bi-based bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: p. 9; C-008
- **Would settle it:** g from SdH spin splitting or Landau-level spectroscopy for each field direction.
- **Summary:** g is fitted to the quantity later compared, assumed isotropic, and set from a heuristic.

### E-07: Only WP2 contributes

**Check.** sqrt(e·4 T/ħ) = 0.0078 A^-1. The 0.003 A^-1 WP1 spacing is below this too, so the conclusion about WP1 holds by the paper's rule. The same rule mixes WP1 above about 0.6 T, below the NMR onset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 7; Fig. 4c
- **Would settle it:** Landau-level calculation for the full ring.
- **Summary:** The threshold at 4 T is 0.008 A^-1, not 0.018; WP1 are still mixed, but two ring end points are then the only claimed carriers.

### E-08: Loss of NMR is node annihilation

**Claim (verbatim).** "A prominent negative magnetoresistivity is observed at low magnetic field with preserved mirror symmetry and disappears at high magnetic field, which is correlated to the chiral anomaly and its annihilation of Weyl nodal ring, respectively." (Abstract, p. 1)

**Internal evidence.** Evidence: the turnover (E-01), fits with a free Δ_T(B) (E-02) whose values track temperature (E-03), and a calculated separation that matches by construction (E-05). The calculation has only a Zeeman term, so it cannot produce a tunnelling gap; the Gaussian "DOS" humps in Figs. 5d,e are drawn, not computed. The paper's anomaly premise is itself open (D-05). The ring persisting at 22 T in Fig. 5c is not itself an objection, since the paper's mechanism is tunnelling across the zone boundary (p. 7).

**Literature.** [C-006] and [C-007] establish tunnelling gaps by activated behaviour in Weyl semimetals with separate point nodes; their criteria are borrowed here without that test.

**Alternatives.** A minimum-then-positive longitudinal MR from competing neutral and ionized impurity scattering in the quantum limit is predicted for generic metals [C-016], exactly a turnover of σ; also changes in current distribution, or movement of E_F.

**Standard practice.** P-15; P-5.

**Strongest reading.** The negative magnetoresistance ends at a temperature-dependent field B1.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-05, E-03, E-05
- **Basis:** paper: Figs. 4c, 5a-c; pp. 7, 9; C-006; C-007; C-016
- **Would settle it:** Temperature-activated gap at fixed field above B1 that is independent of temperature window, with an orbital-field calculation giving the gap.
- **Summary:** The turnover is observed; neither a gap nor annihilation is shown.

### E-09: Reversible phase diagram

**Check.** Three B0 and three B1 points with shaded boundaries. As a map of where σyy rises or falls it stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-05, E-08
- **Basis:** paper: Fig. 5g
- **Would settle it:** More temperatures between 20 and 80 K.
- **Summary:** It is a map of the resistivity turnover from three temperatures; the phase names depend on D-05 and E-08.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-08
- Registry changes made in this phase: none
