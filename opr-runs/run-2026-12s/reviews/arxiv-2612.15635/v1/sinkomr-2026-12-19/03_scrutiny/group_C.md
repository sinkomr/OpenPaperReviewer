# Group C: Supercurrent across the phase diagram and the pairing selection rule

### C-01: The R_N map reproduces the BLG phase diagram

**Check.** Fig. 1f shows a diagonal band of low R_N bounded by resistive edges, labelled IF, PIP1 and PIP2, with the same ordering as the phase sequence described in [45] [C-001]. A side-by-side comparison is not given, the R_N colour scale saturates at 2000 Ω and the map is coarse. For a tier-1 statement this is adequate, though the boundaries at D = −1.2 and −1.0 V/nm are never marked on the later figures (Q-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The map has the expected banded structure; no quantitative comparison is shown.

### C-02: I_c finite over almost the whole phase diagram

**Check.** Fig. 1e: I_c ≈ 0 (dark blue) over a region at low |n| that I measured by pixel classification at about 28 % of the plotted area (±5 %), and about 44 % of the area is saturated at the top of the 0–4 nA scale. "Almost the entirety" is too strong for the 28 %. The finite region does include PIP1 and PIP2, which the sentence says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, p. 2
- **Would settle it:** the fraction of the (n, D) plane with a measurable I_c, stated with the colour scale extended above 4 nA.
- **Summary:** Roughly three quarters of the map has finite I_c; "almost the entirety" overstates it.

### C-03: Both PIP1 and PIP2 support a supercurrent

**Claim (verbatim).** "both PIP1 and PIP2 can be proximitized by the superconducting contacts and support a supercurrent." (p. 3)

**Internal evidence.** Fig. 1d shows zero-bias dips at n = −4.70, −5.10 and −2.80 × 10¹¹ cm⁻² (read: to ≈ 130, ≈ 280 and ≈ 430 Ω against ≈ 450–500 Ω at |I_DC| ≈ 3 nA, ±20 Ω). Josephson origin is shown by the field dependence: flux-modulated zero-bias resistance for PIP2 (Figs. S4, S6) and for PIP1 (Figs. 2e,f, 4b, S3), with I_c from AH fits of 1–2 nA or less. In the weak PIP1 pocket the junction is strongly thermally dominated (E_J/k_BT ≈ 0.3–1) and never reaches zero resistance. The weak-supercurrent states are supported by the AH fits, not by a zero-resistance state.

**Literature.** The existence of induced superconductivity in BLG/graphene junctions with MoRe contacts is routine; there is no conflicting report among the sources opened.

**Alternatives.** Non-superconducting nonlinearities (Coulomb, quasiparticle heating) would not produce flux-periodic lobes with period set by the junction area, so a Josephson origin is secure. The assignment of the points to PIP1 and PIP2 rests on the coarse map in Fig. 1f.

**Standard practice.** Flux modulation plus a fit to a thermally rounded Josephson model is what the field normally shows for sub-nA supercurrents (P-23).

**Strongest reading.** In the regions labelled PIP1 and PIP2 the junction carries a thermally rounded Josephson supercurrent of 0.3–3 nA.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d,g, 2e,f, 4b, S2–S4, S6
- **Summary:** Flux-modulated, thermally rounded supercurrent is shown in the PIP1 and PIP2 regions of the map.

### C-04: IF carries no supercurrent

**Check.** Fig. 1g (D = −1.0 V/nm) shows a resistive region at the lowest densities. The clearest low-density pocket there is at n ≈ −1.4 × 10¹¹ cm⁻² (zero-bias ≈ 330 Ω against 600–800 Ω around it), not at the −2.9 pocket the text discusses. Whether the n ≈ −1.4 pocket lies in IF or in PIP1 is not marked; Fig. 1f's arrow for IF points to D ≈ −0.75 V/nm. If it were IF the statement would be contradicted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1f,g, p. 3
- **Would settle it:** the IF/PIP1 boundary at D = −1.0 V/nm from R_N or quantum oscillations in this device.
- **Summary:** No supercurrent is seen where the map is resistive; the n ≈ −1.4 pocket is not assigned.

### C-05: Injected pairs convert to different-flavor pairs

**Check.** For a translation-invariant, valley-conserving interface the statement follows from conservation of crystal momentum (the lead has no valley; a zero-momentum pair in BLG sits at K and K′). The SI says exactly this condition: "For valley-conserving (atomically smooth) contacts…". The contacts here are made by a partial CHF₃/Ar/O₂ etch and sputtered MoRe (SI p. 9). Atomic roughness at the interface relaxes momentum conservation and allows other pairings, so "necessarily" holds only under the condition, which is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, SI p. 13, p. 9
- **Would settle it:** a measurement or estimate of intervalley scattering at the contacts (for example a comparison of devices with different contact roughness).
- **Summary:** True for valley-conserving contacts, which the paper states as an assumption and does not test.

### C-06: Single-flavor states carry no supercurrent; I_c grows with minority population

**Check.** The first half follows from C-05 and from the antisymmetry of an s-wave pair. The second half agrees in outline with the pockets at the low-polarization edges of PIP1 and PIP2 (Fig. 1g) and with IF being resistive, but no calculation of I_c against minority population is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 13, Fig. 1g
- **Summary:** Qualitatively consistent; the quantitative growth of I_c with minority population is not shown.

### C-07: Time-reversal-invariant order gives an unpolarized response

**Check.** With S = iσ₂ρ₁ and Θ = SK, the algebra S Σ̄ S† = Σ′ holds for k-independent Σ (SI Eq. 6), so for Σ′ = Σ the Andreev matrix Π_θ = e^{iΣτ}e^{−iΣτ} = 1. I verified this step from the definitions in the SI. The definition of S and the choice of the boundary condition come from the unpublished Ref. 7 (placeholder identifier).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The identity follows from the SI definitions; the model itself is in an unavailable companion paper.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-07
- Registry changes made in this phase: none
