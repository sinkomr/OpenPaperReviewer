# Group F: Tc against T0 and the column picture

Passages re-read before writing this group: Sec. III last two paragraphs, Fig. 8, Fig. 3d, Fig. 4a.

### F-01: Tc shows no systematic dependence on T0

**Claim (verbatim).** "Despite this strong correlation between T0 and disorder, Tc exhibits no systematic dependence on T0" (Abstract; Sec. III, Fig. 8)

**Internal evidence.** Fig. 8 (17 films, my digitisation): Tc 2.1 to 3.8 K, T0 0.0018 to 0.125 K (1.85 decades, which the text itself calls 'nearly two orders of magnitude', against four in the Abstract); pooled rank correlation -0.06 (p = 0.83), slope +0.08 K per decade (p = 0.72). So no pooled trend is detectable. But (i) Tc depends strongly on sputtering power: group means 3.5, 2.7 and 2.2 K at 2.41, 3.29 and 4.39 W/cm², and at T0 of about 0.10 K the 2.41 W/cm² film has Tc = 3.2 K and the 4.39 W/cm² films 2.1 to 2.2 K, so T0 and Tc may be set by different growth variables; (ii) every film has Tc between 2.1 and 3.8 K, whereas the paper's own Fig. 1 shows Tc falling to zero as the film becomes more resistive, so non-superconducting and strongly suppressed films, the ones that would show a correlation, are absent (a film with Tc below the 1.7 to 1.9 K base cannot enter); (iii) Fig. 8 omits the two most resistive films of Fig. 7; (iv) Tc has no stated definition or uncertainty and takes few distinct values; (v) only three films per power class in two of three classes.

**Literature.** C-018 (abstract only): Tc of NbN films scales with sheet resistance as a power law, which would predict Tc falling as R□ and hence T0 rise; the paper never plots Tc against R□. The authors' TiN paper (C-001) analysed Tc against sheet resistance.

**Alternatives.** A power confound or truncation can mask a real dependence.

**Standard practice.** A null correlation needs the full range of the variable, an effect-size bound with uncertainty and control of growth confounds (P-20, P-21, P-22).

**Strongest reading.** Among 17 superconducting films with Tc from 2.1 to 3.8 K there is no pooled trend of Tc with T0; the set is truncated and power-confounded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Fig. 1; C-018
- **Would settle it:** Show Tc and R□ against T0 for all films, including non-superconducting ones, with growth parameters and Tc uncertainties, and test the dependence with power as a covariate.

### F-02: Decoupling of localization physics from the superconducting energy scale

**Claim (verbatim).** "indicating a decoupling between localization physics and the superconducting energy scale" (Abstract; Sec. III)

**Internal evidence.** Three steps are needed: Tc independent of T0 (F-01, partial); T0 a measure of localization (E-03 and E-09, both fail); Tc a measure of the superconducting energy scale. The last fails on the paper's own account: it says that in a granular film 'the resistive transition marks the onset of phase coherence ... rather than the loss of pairing' (F-05), so the resistive Tc is not the pairing scale. Within the paper Tc and R□ go together in the Fig. 1 series (B-01) and R□ and T0 go together (E-07), which predicts a Tc-T0 relation across the full set; its absence in Fig. 8 follows from truncation and power (F-01). The simplest ordinary explanation, that T0 and Tc are set by different growth variables (nitrogen for T0, power for Tc), is not tested.

**Literature.** C-020 (abstract only): in granular systems the intergranular coupling takes a superconducting system through a superconductor-insulator transition, so coupling between grains normally feeds back on Tc.

**Alternatives.** Different growth variables set the two quantities; the sample is truncated; Tc is a resistive midpoint (phase coherence), not a gap.

**Standard practice.** A decoupling claim needs independent measures of both sides, the full range, and the covariates fixed (P-8, P-13).

**Strongest reading.** In this set of 17 superconducting films Tc and T0 show no common trend; calling this a decoupling of localization physics from the superconducting energy scale goes beyond the evidence.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-03, E-09
- **Basis:** paper: Fig. 8; paper: Sec. III, last paragraph; C-020
- **Would settle it:** Measure a pairing-scale quantity (tunnelling or THz gap) and a localization length independently for films spanning the transition, including non-superconducting ones, with growth variables controlled.

### F-03: ξ(0) of 7 nm against 25 nm columns: order parameter confined within columns

**Claim (verbatim).** "With ξ (0) ≈ 7 nm and columnar widths of ≈ 25 nm (Fig. 3), the superconducting order parameter is confined well within individual columns rather than averaging across the boundary network." (Sec. III, p. 5)

**Internal evidence.** ξ(0) is the extrapolated zero-temperature Ginzburg-Landau length (D-07), but the resistive transition is measured close to Tc, where the length is ξ(T) = ξ(0)/(1 − T/Tc)^(1/2) (textbook relation, not from an opened source): about 22 nm at T = 0.9 Tc and 31 nm at 0.95 Tc, comparable to the columns, and the zero-field transition lies within 10% of Tc. The columns are 21 to 34 nm wide (Fig. 3d), not 25 nm for any identified film, and ξ(0) = 7 nm belongs to one unidentified film. No measurement distinguishes order within columns from order across the array (no critical-current, fluctuation-conductivity or local-probe data).

**Literature.** C-020 (abstract only): in granular systems the control parameter is the coupling between grains; whether grains or coupling govern depends on the coupling, not on ξ alone.

**Alternatives.** Superconductivity can span several columns through proximity or Josephson coupling even for ξ(0) below the column width; the paper's own later reasoning (F-05) needs exactly that coupling.

**Standard practice.** Confinement is tested by a measure of coupling between columns (critical current density, fluctuation conductivity, anisotropy) or by imaging (P-26).

**Strongest reading.** ξ(0) of 7 nm is smaller than 21 to 34 nm columns, which is compatible with pairing inside columns but does not show it; the transition is observed where ξ(T) approaches the column width.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; paper: Fig. 4b
- **Would settle it:** Image or probe the order parameter (STM gap map, TEM plus local transport) or measure intercolumn coupling (Jc, fluctuation conductivity above Tc).

### F-04: Pairing in column interiors, hopping at intercolumnar boundaries

**Claim (verbatim).** "Pairing is therefore set by the local environment of the column interior, while hopping transport is governed by the highest-resistance path through the film, namely the intercolumnar boundaries. T0 and Tc consequently probe spatially distinct regions of the same film." (Sec. III, p. 5; Conclusion)

**Internal evidence.** No data in the paper test the split of roles. If hopping were controlled by boundaries and Tc by column interiors, R□ and T0 would track boundary properties and Tc would not, yet Tc falls with nitrogen flow in Fig. 1 (B-01) and differs by power in Fig. 8. The weakest-link argument (C-010) applies where resistances vary exponentially, which E-03 shows is not the case in the fitted window, and the 'highest-resistance path' is not the percolation criterion (the critical resistor on the optimal path). In granular superconductors the coupling between grains normally feeds back on Tc (C-020), the opposite of the claimed independence.

**Literature.** C-010 (full text): for resistances that vary exponentially 'the overall resistance will be determined by the weakest link'. C-020 (abstract only): tuning the intergranular coupling takes a granular superconductor to an insulator, so boundaries act on the superconducting state.

**Alternatives.** T0 and Tc may depend on different growth variables (nitrogen and power) without any spatial split.

**Standard practice.** A claim of spatially distinct probes needs a local or directional measurement (P-8, P-13).

**Strongest reading.** A boundary-controlled T0 and interior-controlled Tc is a possible picture; the paper provides no test.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-03, E-03
- **Basis:** paper: Fig. 1; paper: Fig. 8; C-010; C-020
- **Would settle it:** Compare Tc and T0 in films with deliberately varied boundary density at fixed composition, or measure transport along and across the columns.

### F-05: Resistive transition marks phase coherence across the columnar array

**Claim (verbatim).** "since in a granular film the resistive transition marks the onset of phase coherence across the columnar array rather than the loss of pairing within columns" (Sec. III, p. 5)

**Internal evidence.** A statement of general physics applied to films not shown to be granular in the Josephson-coupled sense: they are continuous columns of 200 nm length, no weak links are shown, and field broadening occurs in homogeneous films as well (fluctuations, vortex motion), so Fig. 4a does not discriminate. If it holds, it undermines the paper's use of the resistive midpoint to define Hc2 and hence ξ(0) as a pairing length (D-07), and of Tc as 'the superconducting energy scale' (F-02).

**Literature.** C-020 (abstract only) treats granular superconductors with intergranular coupling as the control parameter: the right context, with no evidence for these films.

**Alternatives.** In a homogeneous film, field broadening comes from fluctuations and vortex motion.

**Standard practice.** Whether a transition is phase-coherence limited is shown by the width against current and field angle or by I-V exponents (P-8).

**Strongest reading.** Phase coherence across a columnar array is plausible; the broadening in Fig. 4a does not demonstrate it.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-020
- **Would settle it:** Measure the transition width against current and magnetic-field angle, or I-V exponents, to show whether the transition is phase-coherence limited.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03, F-04
- Registry changes made in this phase: none
