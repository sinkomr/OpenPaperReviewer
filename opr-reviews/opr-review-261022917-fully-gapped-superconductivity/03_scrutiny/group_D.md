# Group D: Specific heat and coupling

Re-read for this group: Sec. III.E (pp. 7-9), Figs. 6(a)-(b) and 7 (Fig. 7 re-rendered at 250 dpi), Eqs. 13-16, and Sec. IV. Quantities recomputed: θD from β for N = 3 and 6; McMillan λe-ph for several θD; N(EF) from γ; α-model jump.

### D-01: γn, β, δ from the normal-state polynomial

**Claim (verbatim).** "The fitting yields γn = 10.62 mJ/mol K2 and β = 9.81 mJ/mol K4 and δ = 0.04 mJ/mol K6." (Sec. III.E, pp. 7-8)

**Internal evidence.** Fig. 6(a) plots Cp/T against T² to ≈98 K² with a dashed "polynomial fit". With the stated parameters, Cn/T = γn + βT² + δT⁴ is ≈ 416 mJ mol⁻¹ K⁻² at T² = 36 and ≈ 1360 at T² = 98, while the plotted data and dashed line reach only ≈ 770 at T² = 98: the curve in Fig. 6(a) bends down, which needs δ < 0 over that range. So either the fit covered a narrower range than plotted, or the parameters do not describe the plotted line. The fit range is not stated. Because the lattice term is ≈95% of Cp at Tc (Cp/T ≈ 330-350 vs γn ≈ 10.6 near T² ≈ 32), γn is the small intercept of a large, curved background; a different range or polynomial order can change it appreciably. The Debye fit (D-08) gives γn = 10.93, i.e., 3% different. Sample mass and addenda are not stated (P-21).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** T-SPECIFIC-HEAT item 7 (P-22): range and sensitivity of γ to the lattice model. Not given.

**Strongest reading.** γn ≈ 10-11 mJ mol⁻¹ K⁻² and β ≈ 10 mJ mol⁻¹ K⁻⁴ from a low-T fit; the stated δ does not describe the plotted range.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), Sec. III.E p. 8
- **Would settle it:** the fit range and γn's variation with range and polynomial order.

### D-02: θD = 106.11 K with N = 6

**Claim (verbatim).** "From β, we derived the corresponding Debye temperature, θD = 106.11 K using the relation θD³ = 12π⁴NR/5β, where R is the universal gas constant and N is the number of atoms per formula unit (here N = 6)." (Sec. III.E, p. 8)

**Internal evidence.** In2Bi has 3 atoms per formula unit (6 per hexagonal cell). The paper's own Dulong-Petit comparison uses "3nR = 9R", i.e., n = 3, and the measured C(261 K) ≈ 78 J mol⁻¹ K⁻¹ confirms that "mol" here means a mole of formula units (D-07). With N = 6 the formula gives 105.9 K (matching the stated 106.11 K); with the correct N = 3 it gives ≈ 84 K. The two statements on p. 8 are inconsistent with each other.

**Literature.** [29] [C-002], cited for consistency, could not be read.

**Alternatives.** If β were per mole of cells (Z = 2), N = 6 would be right, but then γ, N(EF) and Dulong-Petit would all be per cell, which they are not.

**Standard practice.** C-CONSISTENCY items 1-2 (P-3, P-4).

**Strongest reading.** From the stated β, the low-T Debye temperature is ≈ 84 K (N = 3).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.E p. 8 (N = 6 vs 3nR = 9R)
- **Would settle it:** a statement of the molar unit and θD recomputed with N = 3.

### D-03: N(EF) = 4.51 states/(eV f.u.)

**Check.** γ = π²kB²N(EF)/3 with γ = 10.62 mJ mol⁻¹ K⁻² gives 4.50 states/(eV f.u.), matching. This is the dressed DOS, as the paper says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Ef = 0.33 eV

**Claim (verbatim).** "The Fermi energy, Ef = 0.33 eV was estimated using the relation Ef = π²kB²NA/2γ, where NA is the Avogadro's number." (Sec. III.E, p. 8)

**Internal evidence.** The arithmetic gives 0.33 eV. But the formula is the free-electron relation for one conduction electron per formula unit and ignores the mass enhancement (1 + λe-ph). In2Bi has 11 valence electrons per formula unit (In 5s²5p¹ ×2, Bi 6s²6p³) and, per [24] [C-001], a multi-sheet Fermi surface with 12 bands crossing EF in DFT. A free-electron Ef of 0.33 eV for a good metal with ρ0 ≈ 1 μΩ cm is not physically meaningful. The value is used nowhere else.

**Literature.** C-001 (band structure, Supporting Information Sec. 5).

**Alternatives.** Not applicable.

**Standard practice.** P-4.

**Strongest reading.** A formal number; not a Fermi energy of In2Bi.

- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III.E p. 8; C-001
- **Would settle it:** an Ef from band structure or quantum oscillations, or removal of the number.

### D-05: λe-ph = 0.67 "from MacMillan's formula"

**Claim (verbatim).** "The value λe-ph = 0.67 is consistent with previous report [29] and obtained from low temperature specific heat data using MacMillan's formula described in equation (14)." (Sec. III.E, p. 8)

**Internal evidence.** Eq. 14 with the paper's own inputs (θD = 106.11 K, Tc = 5.69 K, μ* = 0.13) gives 1.049, as the paper states half a page later (D-06). So 0.67 is not what Eq. 14 gives; the two values are presented as if both came from the same formula. The abstract uses 1.05.

**Literature.** [29] [C-002] could not be read, so whether 0.67 is [29]'s value is unknown.

**Alternatives.** 0.67 might come from a different θD or μ*, or from [29]; none is stated.

**Standard practice.** P-3.

**Strongest reading.** McMillan's formula with the paper's inputs gives ≈1.05, not 0.67.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.E p. 8, Eq. 14
- **Would settle it:** the inputs that give 0.67, or its removal.

### D-06: λe-ph = 1.05

**Claim (verbatim).** "Taking θD = 106.11 K, Tc = 5.69 K and µ* ≈ 0.13, the value of λe-ph = 1.05 falls at the boundary of, and conventionally just within, the strong-coupling regime." (Sec. III.E, p. 8; abstract)

**Internal evidence.** The arithmetic is right (1.049). The input θD uses N = 6 (D-02); with the correct N = 3 (θD ≈ 84 K), Eq. 14 gives ≈ 1.23; with the BG θD (95 K), ≈ 1.12; with the high-T Debye fit (106.65 K), 1.045. μ* = 0.13 is assumed, and McMillan's formula is itself an approximation (±10-20% in λ for given inputs is common). No uncertainty is given. The paper's own wording ("at the boundary of") is appropriately cautious; the abstract's "suggest strongly coupled" is less so (see E-02).

**Literature.** Not needed for the arithmetic.

**Alternatives.** Not applicable.

**Standard practice.** P-4, P-13.

**Strongest reading.** McMillan's formula gives λe-ph ≈ 1.0-1.25 depending on which θD is used; In2Bi has intermediate-to-strong electron-phonon coupling.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Eq. 14, Sec. III.E p. 8; D-02
- **Would settle it:** λe-ph recomputed with the correct θD and a range of μ*, or obtained independently (e.g., from γ against a calculated bare DOS).

### D-07: Dulong-Petit

**Check.** Fig. 6(b) shows Cp ≈ 78-80 J mol⁻¹ K⁻¹ near 260-300 K, ≈ 5% above 9R = 74.83 J mol⁻¹ K⁻¹; the excess is of the size expected from γT plus anharmonic and Cp − Cv terms. The citation [12] (a PdTe paper) is an odd source for Dulong-Petit, a note only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Debye fit, γn = 10.93, θD = 106.65 K

**Check.** Fig. 6(b) shows a Debye curve (Eq. 13) lying close to the data over 2-300 K with small systematic deviations near 50-100 K, as is usual for a single Debye temperature. The values are within 3% (γ) and 0.5% (θD, N = 6 version) of D-01/D-02, which is what "consistent" asserts. Whether Eq. 13 used N = 3 or 6 is not stated; the high-T limit in Fig. 6(b) (≈ 75-80 J mol⁻¹ K⁻¹) implies N = 3, which makes the agreement with the N = 6 value of D-02 a coincidence rather than a confirmation, but the claim as written (the two fits give similar numbers) holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-09: ΔC/γnTc = 1.61

**Check.** In Fig. 7 the jump at Tc reaches ≈ 17 mJ mol⁻¹ K⁻²; 17/10.62 ≈ 1.6, matching. The jump is sharp, consistent with bulk superconductivity (P-17). The construction (sharp step taken at the peak) is not described and the value depends on γn (D-01). Its interpretation as strong coupling is handled in E-02, and its consistency with the α-model fit in D-10.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-10: electronic specific heat best described by s-wave, 2Δ0/kBTc = 4.05

**Claim (verbatim).** "In the superconducting state, the electronic specific heat is best described by an s-wave BCS model with a gap 2∆0/kBTc = 4.05." (abstract; Sec. III.E p. 9, Fig. 7)

**Internal evidence.** Fig. 7 shows ΔC/T from ≈ 1.9 K to 7 K with an α-model curve (α ≈ 2.025) passing through the data. Four checks fail or are open.
1. *Low-T limit.* In the α-model ΔC/T = Ces/T − γn must tend to −γn ≈ −10.6 mJ mol⁻¹ K⁻² as T → 0. The fitted curve in Fig. 7 flattens at ≈ −7.2 mJ mol⁻¹ K⁻² below 1.5 K. So the curve corresponds to an effective γ of ≈ 7.2, or to a residual ungapped term γres ≈ 3.4 mJ mol⁻¹ K⁻² (≈ 30% of γn), neither of which is mentioned. A reading of the curve (my estimate) shows its positive and negative areas balance with this −7.2 limit, so it is internally an entropy-conserving curve for γ ≈ 7.2, not for γn = 10.62.
2. *Jump vs α.* Within the α-model ΔCe/γnTc = 1.426 (α/1.764)² [C-005]. α = 2.025 predicts ≈ 1.88, while the measured jump is 1.61, which corresponds to α ≈ 1.87 (2Δ0/kBTc ≈ 3.75). If instead γ ≈ 7.2 is used, the jump ratio is ≈ 2.4, corresponding to 2Δ0/kBTc ≈ 4.5. Either way, 4.05 is not consistent with the jump and γ used together.
3. *Range.* Data start at t ≈ 0.33, so the exponential low-T region that tests for a full gap is barely reached; above 0.33 Tc, a single-gap and a two-gap or anisotropic model are hard to tell apart.
4. *Background.* The lattice term is ≈ 95% of Cp at Tc (D-01); a 1% error in Cn at 5 K (≈ 3 mJ mol⁻¹ K⁻²) is ≈ 30% of γn. No sensitivity check is shown. "Best described" implies a model comparison that is not shown.

**Literature.** Johnston [C-005], Eq. 50: "ΔCe(Tc)/γnTc = ... ≈ 1.426 (α/αBCS)²".

**Alternatives.** (i) A non-superconducting fraction or residual γ ≈ 30%, which would bear on how "bulk" and "fully gapped" the state is. (ii) Two gaps or an anisotropic gap. (iii) Errors in the lattice subtraction. None is tested.

**Standard practice.** T-SPECIFIC-HEAT items 7-8 (P-22, P-23) and P-34: entropy balance with the stated γn, sensitivity to the lattice model, and fits from well below Tc/3. Not done.

**Strongest reading.** Between ≈ 2 K and Tc the electronic specific heat is consistent with a single moderately strong-coupled gap; given the jump, 2Δ0/kBTc ≈ 3.7-4.5 depending on how γ is treated, and the low-T behaviour of the plotted fit implies an unexplained residual term.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 (fit curve limit ≈ −7.2 vs γn = 10.62), Fig. 6(a), Sec. III.E pp. 8-9; C-005
- **Would settle it:** Cp down to ≈ 0.4 K (³He) to measure γres and the low-T exponential directly, with an entropy-balance check and the fit parameters (including any γres) stated.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-09 (E-02); D-10 (E-01, E-03, F-04)
- Registry changes made in this phase: none
