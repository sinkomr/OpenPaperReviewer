# Group D: Density estimates

Re-read: main p. 4, Ref. [57], Table I, Fig. 2(b), SM III.A-B (Eq. 11), SM III.D (Table III, Fig. 7). Reference [51] read in full (04_references/ref_51.md).

Recomputation. SM Eq. (11) with A = 6.5e3 ns·ppm, T_nuc = 850 ns and ρ = ρ̃/0.34: H3 (210 ns) gives ρ̃ = 23.3 ppm, ρ = 68.6 ppm; M3 (390 ns) gives ρ̃ = 9.0 ppm, ρ = 26.5 ppm. These reproduce Table I. hBN has ~1.0e23 atoms cm^-3 (density 2.1 g cm^-3, 24.8 g mol^-1 per BN); 68 ppm per atom gives n ≈ 7e18 cm^-3 and n^(-1/3) ≈ 5.2 nm, 27 ppm gives ≈ 7.1 nm, matching the quoted 5 and 7 nm. The paper does not say that ppm is per atom; per BN unit the spacings would be ~6.6 and ~9 nm.

### D-01: ρ ≈ 68 ppm from DTWA calibration

**Claim (verbatim).** "we estimate the V_B^− densities [Table I] by comparing the measured T2XY8 values with predictions from discrete truncated Wigner approximation (DTWA) simulations [42]. For the highest-density samples, we obtain ρ ≈ 68 ppm" (main p. 4)

**Internal evidence.** The number follows from SM Eq. (11) as recomputed above. It rests on three model inputs, none given an uncertainty (P-3, P-4, P-39): the DTWA constant A (from one simulated point, 380 ns at 17 ppm, with N ≈ 100 spins), the driven fraction 0.34 (single-spin pulse simulation), and the assumption that nuclear and dipolar decay rates add as for exponentials, although H2's decay is not exponential. J0 = 2π×52 MHz nm³ is the free-electron dipolar constant; its use for the {0, −1} subspace of V_B^− is not discussed. No uncertainty is quoted on 68 or 27 ppm.

**Literature.** Ref. [51] [C-004], with the same defect and the same XY-8-plus-simulation approach, reports 123-236 ppm for comparable T2 in He+-implanted natural hBN. The paper's own comparison (SM III.D) lists methods giving values from 0.01 to 2200 ppm.

**Alternatives.** The only independent cross-check is the ODMR E-splitting (SM Fig. 7), where the donor-to-vacancy ratio is chosen so that the E-splitting reproduces the XY-8 densities; with the conventional random-charge model the same spectra give 130 and 320 ppm. The cross-check is therefore not independent. If the true density were ~320 ppm, the inter-defect spacing (~3 nm) would equal the flake thickness.

**Standard practice.** P-12, P-26, P-28: a density that enters the headline 2D criterion would normally carry a propagated uncertainty and an independent measurement (e.g. EPR spin counting on the bulk crystal, or NV relaxometry).

**Strongest reading.** Under the paper's DTWA calibration, its driven-fraction correction and a rate-additive nuclear baseline, H3's T2XY8 corresponds to about 68 ppm (27 ppm for M3); the value carries no stated uncertainty and is not independently confirmed.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Eq. (11), SM III.A-B, SM Fig. 7; C-004
- **Would settle it:** an independent spin count (e.g. calibrated EPR on the irradiated bulk crystal) compared with 68 ppm, plus a propagated uncertainty on A and the driven fraction.

### D-02: Inter-defect spacing ~5 nm, consistent with 3D in H3 and 2D in H2

**Claim (verbatim).** "corresponding to an average inter-defect spacing of ∼ 5 nm [57]. This spacing is consistent with the observed three-dimensional dynamics in H3 (70 nm thickness) and two-dimensional dynamics in H2 (3 nm thickness)." (main p. 4)

**Internal evidence.** The conversion is correct on a per-atom basis (above). 3 nm < 5 nm, and 70 nm ≫ 5 nm. For the driven sub-ensemble Ref. [57] gives 7 nm. The margin (thickness/spacing = 0.6) is modest and depends on D-01.

**Literature.** None needed.

**Alternatives.** At literature-style densities (SM Fig. 7, conventional model) the margin disappears.

**Standard practice.** State the ppm basis and carry the density uncertainty into the spacing (P-14, P-15).

**Strongest reading.** If ρ = 68 ppm per atom, the mean spacing is ~5 nm, larger than the 3 nm thickness.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Ref. [57], SM III.B
- **Would settle it:** the independent density measurement named under D-01.

### D-03: Sublinear density vs fluence suggests other charge states

**Claim (verbatim).** "Notably, the extracted density does not scale linearly with neutron irradiation fluence, suggesting that a substantial fraction of the created boron vacancies possibly remain in charge states other than V_B^−" (SM III.B)

**Internal evidence.** Fluence rises 6× from M to H while the model density rises 2.5×. The sublinearity is a property of the model-derived densities (D-01): because the nuclear baseline is subtracted, M3's density is more sensitive to the 850 ns value than H3's, so calibration errors would also change the apparent scaling. The charge-state explanation is hedged ("possibly") and agrees with the low V_B^− fraction reported in Ref. [51] [C-004].

**Alternatives.** Defect saturation or recombination at high fluence; calibration nonlinearity. Not tested.

**Strongest reading.** The model-derived densities rise sublinearly with fluence; a reduced V_B^− fraction is one possible reason among several.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Table I, SM III.B; C-004
- **Would settle it:** a charge-state-resolved measurement (e.g. absorption or EPR of other charge states) across fluences.

### D-04: Random-charge assumption can make ODMR overestimate density

**Check.** SM Fig. 7 shows that a Monte Carlo with Coulomb-correlated donors and vacancies yields the same E-splitting at lower V_B^− density than the random-charge model, so the statement "can lead ... to systematically overestimate" is demonstrated as a possibility. The donor ratio is chosen to match the XY-8 densities, so this is not an independent confirmation of D-01 (noted there). The caption's "donor-to-vacancy ratios of 20 and 30" conflicts with the text's "N_D/N_VB ∼ 0.04 (corresponding N_VB/N_D ∼ 25)"; the caption appears to mean vacancy-to-donor (P-14).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: Nuclear-noise treatment as a key source of the discrepancy with Ref. [51]

**Claim (verbatim).** "A key source of this discrepancy is the treatment of nuclear spin noise." (SM III.D.1)

**Internal evidence.** Using the paper's own calibration without the nuclear term (ρ = A/(0.34 T2)): H3 would give 91 ppm instead of 68 (factor 1.3), M3 49 ppm instead of 27 (factor 1.8). Ref. [51] reports 123-236 ppm for T2 values the paper calls "comparable" [C-004]. The nuclear correction therefore accounts for a factor 1.3-1.8, while the gap to [51] is a factor ~2-4 or more; the remainder must come from the simulation constant, driven fraction or sample differences, which the paper mentions only in passing ("Additional differences may arise from the numerical methods"). The two studies also used different crystals (natural vs h10B15N) and creation methods.

**Alternatives.** Different calibration constants A between the two simulations; real density differences between He+-implanted and neutron-irradiated samples.

**Strongest reading.** Accounting for a nuclear-limited baseline lowers the inferred density by a factor 1.3-1.8 at these coherence times; this is one contribution to, not the main explanation of, the factor ~2-4 difference from Ref. [51].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Eq. (11), SM Table III; C-004
- **Would settle it:** run the paper's calibration on the T2 values of Ref. [51] (or vice versa) to separate the nuclear term from the simulation constant.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (C-05, C-07, E-11)
- Registry changes made in this phase: none
