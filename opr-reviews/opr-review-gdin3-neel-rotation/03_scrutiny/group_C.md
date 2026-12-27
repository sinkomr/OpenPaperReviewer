# Group C: Susceptibility, Curie-Weiss analysis and high-field estimates

### C-01: Cusp at TN ≈ 46 K confirms long-range AFM order

**Claim (verbatim).** "DC magnetic susceptibility measured along B ∥ [100] reveals a sharp cusp at the Néel temperature TN ≈ 46 K, confirming long-range antiferromagnetic order." (Abstract; Fig. 3)

**Internal evidence.** Fig. 3(a) shows a sharp maximum at about 46 K for all fields 0.01-0.2 T, and Fig. 6(a) shows a λ peak at the same temperature, a bulk thermodynamic signature. One place in the text says "orders antiferromagnetically at ∼ 45 K" (Sec. III D), otherwise 46 K. Long-range order itself is established by the cited diffraction (C-006).

**Literature.** C-006 (abstract) reports bulk TN ≈ 44 K and a single bulk transition in specific heat and susceptibility, with long-range AFM order seen by resonant x-ray diffraction. A 1-2 K difference is within what different thermometry and samples give (P-54).

**Alternatives.** A spin-glass cusp would not give a λ peak with large entropy; excluded by Fig. 6.

**Standard practice.** χ cusp plus Cp anomaly plus prior diffraction: adequate for a known compound.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), Fig. 6(a); C-006

### C-02: µeff ≈ 7.99 µB and θCW = −105.16 K

**Claim (verbatim).** "Curie–Weiss analysis yields µeff ≈ 7.99 µB per Gd3+ ion, and a negative Weiss temperature θCW = −105.16 K, confirming dominant antiferromagnetic exchange." (Abstract; Fig. 3(b))

**Internal evidence.** Reading the inverse susceptibility in Fig. 3(b) at 50 K (≈ 19.6 mol emu⁻¹) and 300 K (≈ 50.5 mol emu⁻¹) gives C ≈ 250/30.9 ≈ 8.1 emu K mol⁻¹, µeff = √(8C) ≈ 8.0 µB, and θ ≈ 300 − 50.5 × 8.1 ≈ −108 K, in agreement with the stated values within reading accuracy. The free-ion value 7.94 µB is reproduced. The fitting range (the red line spans roughly 60-300 K), the uncertainty and the effect of the 0.1 T field are not stated (P-3, P-30); the five-digit precision of θCW is not justified, and the exchange constants in Group E inherit it.

**Literature.** Free-ion moment of Gd3+ is standard.

**Alternatives.** A fit range starting close to TN can shift θ by several kelvin through short-range correlations; this does not change the sign.

**Standard practice.** State fit range and uncertainties (P-30). Missing, but the claim as written (values and dominant AFM exchange) stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)

### C-03: "Considerably high frustration" from |θCW|/TN ≈ 2.29

**Claim (verbatim).** "The ratio |θCW|/TN ≈ 2.29 indicates a considerably high frustration generated due to the competing exchange interactions beyond nearest-neighbor RKKY coupling [29]." (Sec. III C, p. 4; title)

**Internal evidence.** 105.16/46 = 2.286, correct. But the paper's own molecular-field analysis shows that a J1-J2 model with antiferromagnetic couplings gives f = 3 for the C-type state (Eqs. 4-5, E-01), and the measured f is smaller, not larger; the fit then needs a ferromagnetic J3. A ratio of about 2 to 3 is what molecular-field theory gives for an ordinary collinear antiferromagnet with several neighbour shells, so f = 2.29 alone does not indicate strong frustration. No other frustration signature (suppressed TN relative to the exchange scale, diffuse scattering, residual entropy) is presented; Fig. 6(b) shows most of R ln 8 released by TN.

**Literature.** The paper cites Ramirez [29] (C-010; record only, not opened). Johnston et al. (C-002, full text) obtain f ≈ 3-5 for BaMn2As2 within MFT of a J1-J2-Jc model, which shows f of this size arising in MFT from the neighbour-shell structure.

**Alternatives.** Further-neighbour RKKY exchange without frustration in the strong sense, which the paper's own model already describes.

**Standard practice.** A claim of strong frustration normally rests on f well above the values ordinary multi-shell MFT gives, or on direct evidence of degeneracy (P-11).

**Strongest reading.** Exchange beyond nearest neighbours is present and competes (J1, J2 vs J3 within MFT); the degree of frustration indicated by f = 2.29 is modest. The title word "Frustrated" holds only in this weak sense.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III C Eqs. (4)-(5), p. 5 ("θCW = −3TN"); C-002
- **Would settle it:** inelastic neutron or resonant x-ray measurement of spin correlations, or exchange constants determined independently of TN and θCW.

### C-04: Saturation field Bc′ ≈ 78 T

**Claim (verbatim).** "This yields an estimated saturation field of Bc′ ≈ 78 T, indicating that full polarization of the Gd3+ sublattice requires fields far exceeding those accessible in conventional laboratory measurements." (Sec. III C; Eq. 1)

**Internal evidence.** With MS = 7 µB = 7 × 5585 emu mol⁻¹ and χ(TN) = 0.0527 emu mol⁻¹ Oe⁻¹: 39 095/0.0527 = 7.42 × 10⁵ Oe = 74 T. The 78 T follows only from the rounded "≈ 9 × 10⁻⁶" (exact 9.44 × 10⁻⁶ µB Oe⁻¹ Gd⁻¹). From the 2 K M(B) slope in Fig. 4(a) (≈ 0.76 µB at 7 T) linear extrapolation reaches 7 µB at about 64 T. All give tens of tesla.

**Literature.** Eq. (1) is the standard MFT relation for an antiferromagnet with χ⊥ = χ(TN) (C-002 gives χ⊥ = χ(TN) in MFT).

**Alternatives.** None that change the conclusion.

**Standard practice.** Arithmetic should match stated inputs (P-14).

**Strongest reading.** Saturation requires fields of order 64-78 T, far above 7 T; the specific value 78 T does not follow from the stated χ(TN).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Sec. III C; Fig. 4(a)
- **Would settle it:** a corrected value from the unrounded χ(TN), or high-field magnetization.

### C-05: Earlier report of a 32 T metamagnetic transition at ≈ 3.5 µB

**Claim (verbatim).** "a previous high-field study on GdIn3 [15] reported an additional metamagnetic transition near 32 T, at which the magnetization reaches only ∼ 3.5 µB/Gd3+" (Sec. III C)

**Internal evidence.** None in the paper. Note that the paper's own 2 K slope, about 0.108 µB T⁻¹, extrapolates to 3.5 µB at 32 T, so the quoted magnetization at 32 T is what a featureless linear M(B) would give; what kind of anomaly [15] saw cannot be judged from the description.

**Literature.** Ref. [15] (C-008) could be reached only as a bibliographic record (Physica B 281-282, 163 (2000)); no abstract or text was available through the reachable services.

**Alternatives.** Not assessable.

**Standard practice.** Not applicable.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** reading Kletowski et al. (2000) for the field, field direction, temperature and nature of the 32 T anomaly.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02 (Group E), C-03 (F-14, G-04), C-05 (F-09)
- Registry changes made in this phase: none
