# Review of "Competing interaction driven broad magnetic entropy distribution in triangular net compounds Ba3RE(BO3)3, RE= Dy and Ho"

| | |
|---|---|
| Paper | arXiv:2611.02703, v1 (2 Nov 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19; no correction, withdrawal or ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6); Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: six outside sources were opened (two in full text as arXiv preprints, four as abstracts; one of them, C-003, was corrected because its recorded quotation was not in the abstract) and eight remain unverified (seven confirmed only as bibliographic records because publisher pages were refused or could not be reached, and one whose abstract does not address the statement it is cited for). No Critical or Major finding rests on an unverified source; the one unverified source mentioned in a Major block (C-014, for the definition of RCP) is not needed for the argument.

## 1. Summary

The paper reports powder XRD, susceptibility (to 1.8 K, 1 kOe) and isothermal magnetization (1.8-36 K, to 70 kOe) of Ba3Dy(BO3)3 and Ba3Ho(BO3)3, and derives the magnetic entropy change ΔSm, the relative cooling power (RCP), a "universal" scaling curve and field exponents. What holds is the characterisation: hexagonal samples with a minor RE2O3 trace, no ordering or ZFC/FC splitting above 1.8 K, magnetization that departs from free-ion paramagnetism below about 20 K and is plausibly CEF-driven, and a Ho ΔSm of ≈ 7.3 J kg-1 K-1 at 70 kOe near 15 K. What does not hold is most of the interpretation. The title's "competing interaction driven" has no supporting measurement and conflicts with the paper's own single-ion (CEF) account; the "second-order" classification applies tests that presuppose a magnetic transition to a system that shows none; the Dy RCP of 204 J kg-1 needs a half-height width of 45-49 K from data that end at 35 K; the millikelvin claim has no data below 1.8 K. The single most important technical concern is that at low temperature |ΔSm| falls back with field in Fig. 4, which by the paper's own Eq. (2) requires M to rise with temperature, whereas the isotherms of Fig. S4 are ordered the other way.

**In plain language.** The authors cooled two powdered rare-earth borates in a magnetic field and measured how much heat they could absorb when magnetized and demagnetized. The measurements themselves look sound near the maximum (about 15 K), and the compounds do not order magnetically above 1.8 K. But the paper claims more than it shows: it says interactions between the magnetic ions drive the behaviour and that the compounds are promising at millikelvin temperatures, without any data on either. Some numbers, such as the Dy cooling power, need data above the measured range, and the low-temperature curves seem inconsistent with the raw magnetization data.

## 2. What the paper establishes

- Structure and samples (A-01, A-03 in part): a hexagonal cell with layer spacing c/2 ≈ 8.82 Å (Dy) and 8.81 Å (Ho) follows from Table I, and the refinement residuals support a dominant Ba3RE(BO3)3 phase with a minor RE2O3 peak.
- No order above 1.8 K at 1 kOe (B-01), no metamagnetic transition to 70 kOe (C-05), and smooth, non-hysteretic M(H) (Fig. 3a,d).
- Magnetization departs from free-ion H/T scaling below about 20 K (C-01), and the reduced moments and non-collapse are what significant CEF effects would give, as measured by neutron scattering in the Er and Tb analogues (C-02; C-001, C-002).
- The Ho ΔSm maximum is 7.3 ± 0.2 J kg-1 K-1 at 70 kOe near 15 K, consistent across Figs. 4(c), 6(c) and S6(b) (D-05).
- Methods done well: the structural spacings recompute from the tabulated lattice parameters; the R ln 2 arithmetic (5.763 J mol-1 K-1, 7.67 and 7.65 J kg-1 K-1) is correct; the Maxwell-relation approach is the standard indirect method; the supplementary isotherms and ΔSm(T) curves are provided, which allowed the checks in this review; the citations to the Er and Tb analogues are accurate as far as they could be read (E-04, E-05).

## 3. Main problems

### 3.1 Critical

No finding reaches Critical: each of the headline claims that fails has a narrower form that the paper's data support, so each sits at Major.

### 3.2 Major

#### I-1: "Competing interaction", frustration and correlated state are asserted, not measured (E-01, B-04, C-06)

The title attributes the broad ΔSm distribution to competing interactions. The evidence for competing exchange in Dy or Ho consists of θ_CW = +18, +20 K from a 190-300 K fit (B-02, B-04) and the non-collapse of M vs H/T (C-06). The positive sign is not the usual frustration signature, a high-temperature θ_CW in rare-earth compounds carries CEF contributions, and no frustration index is computed (a lower bound from the data is ≈ 10). The non-collapse is also what a CEF-split Ising-like system gives without exchange, and the abstract assigns it to CEF in the same paper (C-02, Sec. III.D: "governed by local crystal electric field splitting"). The sister-compound papers [15] and [13] established their physics with heat capacity, neutron scattering and CEF modelling to 0.1 K (C-001, C-002); none of this is here. What stands: broad, reversible ΔSm(T) at 70 kOe above about 7 K. What would resolve it: low-T heat capacity and a single-ion CEF model of M(H,T) for each compound. Basis: Title; Fig. 3(c,f); Sec. III.B; Sec. III.D (p. 6).

#### I-2: Low-temperature ΔSm(H) is inconsistent with Eq. (2) and the isotherms (D-03)

By Eq. (2), d ΔSm/dH = (∂M/∂T)_H. Fig. S4 shows M decreasing with T at every field, yet Fig. 4(a,c) shows |ΔSm| falling back after a maximum for T ≲ 10 K (Dy: from ≈ −4.1 near 14 kOe to ≈ 0 at 70 kOe at 2.5 K; Ho at 3 K: −3.1 to −1.35). A +4 J kg-1 K-1 rebound for Dy over 20-70 kOe requires ⟨∂M/∂T⟩ ≈ +0.11 μB/f.u./K, i.e. M(3 K) above M(2 K) by about 2%, which Fig. S4(a) does not show. For Ho the isotherms at 70 kOe (1.8, 2, 3, 4 K) lie near 7.28, 7.25, 7.15 and 7.0 μB, i.e. ∂M/∂T ≈ −0.1 μB/f.u./K, whereas the 3 K rebound needs about +0.06 μB/f.u./K over 30-70 kOe (500 dpi crops, re-read in Phase 7). The ideal-doublet expectation (calculation under stated assumptions) is the opposite: the largest |ΔSm| at the lowest T. The feature determines the quoted Dy "4.2 at 24 kOe" (D-04), the negative values of n in Fig. 6(b) (D-11), and the low-T ends of Fig. S6, and it shapes the "broad" distribution of the title. The peak region near 15 K is not affected. What would resolve it: M(T) at fixed fields from the 2, 3 and 4 K isotherms, and ΔSm recomputed. Basis: Fig. 4(a,c), Fig. S4(a,b), Fig. S6(a), Eq. (2). This is read from figures (confidence medium).

#### I-3: The Dy RCP of 204 J kg-1 is not obtainable from the measured range (D-06)

RCP ≈ |ΔSm^max| × δT_FWHM gives δT = 204/4.2 = 48.6 K (or 204/4.5 = 45.3 K) from data spanning 2.5-35 K. The lower half-height (≈ 2.25) is crossed near 7 K, and at 35 K ΔSm(70 kOe) is still −3.3 ± 0.1, above half of the ≈ 4.5 peak; the upper half-height lies beyond the data (≈ 43-48 K by extrapolation, which gives a FWHM of 36-41 K and an Eq. (6) value of ≈ 160-185 J kg-1; 204 would need ≈ 52-56 K). Integration over the measured window gives ≈ 1.1-1.25 × 10^2 J kg-1 (± 15%). The Ho value (230) corresponds to a FWHM of about 32 K, whose upper edge (≈ 38 K) is also just beyond the data, so it needs a small unstated extrapolation (D-07). What stands: RCP ≈ 110-125 J kg-1 within 2.5-35 K for Dy, and the table comparison (D-08) loses force accordingly. What would resolve it: ΔSm to ≈ 55 K or stated integration limits. Basis: Fig. S6(a), Eqs. (5)-(6), Sec. III.D.

#### I-4: "Second-order nature" is assigned to a system with no transition (D-10, supported by D-09)

The Arrott slope, universal curve and exponents c and n are tests applied around a transition temperature (C-003, abstract: the rescaled curves collapse "for materials with second-order phase transition as opposed to the first-order phase transition compounds", i.e. the curve is a criterion for materials that have a transition). The paper reports none above 1.8 K (B-01). A polarising paramagnet gives positive Arrott slopes trivially, a field-shifting broad ΔSm(T), n → 2 at high T falling on cooling as the response saturates, and RCP ∝ H^c with 1 < c < 2; no model or reference value for c is given, and the two compounds differ by 40% in c (1.61 and 1.16). In addition, the t axes of Fig. 5 (≈ 0.01 wide) cannot follow Eqs. (3)-(4): they imply T_r2 − T_peak ≈ 2.5 × 10^3 K (D-09). What stands: the response is smooth and reversible, with no hysteresis (Fig. 3a,d) and no metamagnetic step (C-05). What would resolve it: drop the "second-order" wording, or show the transition it refers to. Basis: Abstract, Fig. S5, Fig. 5, Fig. 6; B-01; C-003.

#### I-5: The "millikelvin range" claim has no data behind it (E-02)

The lowest ΔSm temperatures are 2.5 K (Dy) and 3 K (Ho); the measured |ΔSm| is smallest at the lowest temperatures and largest at 15 K (Ho) and 15-19 K (Dy) (Fig. S6; D-03). There is no heat capacity, no ΔT_ad, and no energy scale for the sub-kelvin regime (the dipolar scale for 10 μB moments at 5.4 Å is of order 0.4 K, by calculation). The n(T) argument (D-11) is a saturation effect. What stands: ΔSm of 4-7 J kg-1 K-1 for 70 kOe at 2.5-35 K. What would resolve it: heat capacity and magnetization below 1 K. Basis: Abstract; Sec. II; Fig. S6; Fig. 6(b,d).

## 4. Minor and cosmetic points

- Space group: P63mc in the abstract against P63cm (no. 185) in Sec. I and Table I (A-02, Contradicted, Minor).
- Dy ΔSm at 70 kOe is 4.2 in the abstract, ≈ 4.5 in Figs. 6(a) and S6(a); 4.2 is a 24 kOe value (D-04).
- μ_eff = 9.31 and 9.30 μB is 12% below the free-ion values, described as "close" (B-03); θ_CW and μ_eff have no uncertainty or second fit window (B-02).
- "≤ 3%" RE2O3 has no stated basis; if by mass it carries about 11% of the RE ions (A-04).
- The statement "|ΔSm| increases ... over the entire temperature interval" is contradicted by Fig. 4 (D-02).
- The nonlinear M(H) range is "up to 20 K" on p. 5 and "up to 16 K" in the conclusion; the field range of Fig. 5 is "10-70 kOe" in the text and 15-70 kOe in the legend (C-01, D-09).
- "Saturation magnetization" is used for values still rising at 70 kOe (C-03); the "phase boundaries" of Fig. 3(b,e) are undefined crossover lines (C-04).
- Table II has no stated field change and mixes RC and RCP; the Dy ΔSm is 3-10 times smaller than the Dy entries compared (D-08).
- "Comprehensive magnetic study" overstates the scope (E-03); the Ho singlet ground state is asserted from a different compound (D-13); the R ln 2 cap is not shown to hold at 15 K (D-14).
- Text calls the Arrott plot "M² vs. M/H"; Fig. S5 plots M² vs H/M. Ref. [11] has no journal. The Raman data (Fig. S3) and the C 1s XPS peak are not discussed. No data availability statement, and no uncertainties on any ΔSm or RCP value.
- Ref. [14] is dated 2026 in the paper against 2025 in the record (trivial).

## 5. Concerns raised at intake

Not applicable (standard review; the intake question was not asked because the run was automated).

## 6. References

- Supports: [15] (Er compound, mixed ferro/antiferromagnetic two-sublattice exchange; full text, C-001); [13] on no magnetic Bragg or diffuse scattering to 75 mK and f ≳ 95 (arXiv full text, C-002).
- Supports in part: [34] (the universal curve collapses for second-order and not for first-order transitions, i.e. it is a criterion for materials with a transition; abstract, C-003, corrected); [10] (single-ion anisotropy for Dy and Ho in a different borate family; abstract, C-004); [38] (n(T) without an overshoot for second-order cases, in a different system; abstract, C-007).
- Could not be read (publisher pages not reachable): [16], [33]; so the paper's claimed consistency with [16] and the t definition in [33] are unverified. [31] (abstract only) does not mention a singlet ground state, so the Ho singlet statement stays unverified. Their records match.
- Record check on 46 of 49 references by identifier lookup: 44 match, one year difference ([14]), one without an identifier ([18]); [20], [22], [25] not looked up. No notice found.
- Work the reader would expect to be cited: the Arrott-plot criterion source and the indirect-ΔSm reference (C-008, record only; C-009, abstract).

## 7. Methods

Sound: the structural refinement as a self-consistent main-phase characterisation; the susceptibility and isotherm data as measurements (smooth, no ZFC/FC split, no hysteresis); the Maxwell-relation method; the R ln 2 arithmetic; supplying the raw isotherms and ΔSm(T). Gaps: impurity basis (Topic 1); single Curie-Weiss window, no uncertainties, 12% moment deficit (Topic 2); same observation assigned to CEF and to correlations (Topic 3); low-T ΔSm inconsistent with the isotherms, no numerical details (Topic 4); RCP outside the window, t axis, transition-based tests on a paramagnet (Topic 5); comparison table without field changes, singlet assertion (Topic 6); no uncertainties or data statement (Topic 7).

## 8. What would settle the open questions

Smallest set for the findings above, most decisive first:

1. Tabulated M(T) at 50 and 70 kOe from the 2, 3, 4 K isotherms and the recomputed ΔSm(T) (I-2); this is the cheapest and most decisive step, since it uses existing data.
2. Stated T_cold, T_hot and integral for RCP, or ΔSm(T) to ≈ 55 K (I-3); T_peak, T_r1, T_r2 for Fig. 5 (I-4).
3. Low-T (≤ 1 K) heat capacity and magnetization for both compounds, with a single-ion CEF model of M(H,T) (I-1, I-5, and the "second-order" wording in I-4).
4. A multi-window Curie-Weiss analysis with uncertainties and a sample-mass statement (B-02, B-03).
5. Phase fraction of RE2O3 by mass, and correction of the abstract's space group and Dy ΔSm.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: deviation from pure paramagnetic behaviour below about 20 K | established |
| C-02: non-overlapping M vs H/T and reduced moments suggest significant CEF splitting | established |
| D-05: Ho ΔSm^max ≈ 7.3 J kg-1 K-1 at 70 kOe | established |
| D-06: Dy RCP = 204 J kg-1 | established in part |
| D-10: positive Arrott slopes, scaling and exponent c indicate a second-order nature | established in part |
| E-01: competing-interaction-driven broad ΔSm distribution (title) | established in part |
| E-02: promising candidates in the millikelvin range | established in part |

## Appendix A: Verdict for every claim

Counts: 8 Supported, 18 Partially Supported, 6 Unsupported, 3 Contradicted, 1 Cannot Evaluate.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Hexagonal structure and 8.8 Å layer spacing | 1 | Supported | none | High |
| A-02 | Space group in the abstract | 1 | Contradicted | Minor | High |
| A-03 | Single-phase samples | 1 | Partially Supported | Minor | Medium |
| A-04 | Secondary phase negligible | 1 | Partially Supported | Minor | Medium |
| A-05 | Large interlayer distance implies 2D magnetic exchange | 2 | Unsupported | Minor | Medium |
| A-06 | XPS confirms Ho3+ | 1 | Partially Supported | Minor | Medium |
| A-07 | Lattice parameters similar to earlier reports | 1 | Cannot Evaluate | Minor | Low |
| B-01 | No long-range order or spin freezing down to 1.8 K | 1 | Supported | none | Medium |
| B-02 | θ_CW = 18 K (Dy) and 20 K (Ho) | 1 | Partially Supported | Minor | Medium |
| B-03 | μ_eff "close to the theoretical free-ion values" | 1 | Partially Supported | Minor | Medium |
| B-04 | θ_CW and absence of order "suggest significant magnetic frustration" | 2 | Unsupported | Major | Medium |
| C-01 | Deviation from pure paramagnetic behaviour below about 20 K | 1 | Supported | none | High |
| C-02 | CEF splitting suggested by non-collapse and reduced moments | 2 | Supported | none | Medium |
| C-03 | Reduced "saturation magnetization" owing to CEF and anisotropy | 1 | Partially Supported | Minor | Medium |
| C-04 | "Phase boundaries" from dM/dH contour maps | 1 | Unsupported | Minor | Medium |
| C-05 | No metamagnetic transitions up to 70 kOe | 1 | Supported | none | High |
| C-06 | Correlated magnetic state | 2 | Unsupported | Major | Medium |
| D-01 | ΔSm from the integrated Maxwell relation | 1 | Partially Supported | Minor | Medium |
| D-02 | |ΔSm| increases with field at all temperatures | 1 | Contradicted | Minor | High |
| D-03 | Fall-back of |ΔSm|(H) at low T "consistent with isothermal M(H) data" | 2 | Contradicted | Major | Medium |
| D-04 | Dy maximum ΔSm = 4.2 J kg-1 K-1 | 1 | Partially Supported | Minor | Medium |
| D-05 | Ho maximum ΔSm = 7.3 J kg-1 K-1 at ΔH = 70 kOe | 1 | Supported | none | Medium |
| D-06 | Dy RCP = 204 J kg-1 | 1 | Partially Supported | Major | Medium |
| D-07 | Ho RCP = 230 J kg-1 | 1 | Partially Supported | Minor | Medium |
| D-08 | RCP "comparable" to other materials (Table II) | 1 | Partially Supported | Minor | Medium |
| D-09 | Nearly universal scaling of ΔSm/ΔSm^max | 1 | Partially Supported | Minor | Medium |
| D-10 | Arrott slope, scaling and exponent c indicate a "second-order nature of entropy distribution" | 2 | Partially Supported | Major | Medium |
| D-11 | n(T) "implies a possible transition ... in the millikelvin range" | 2 | Unsupported | Minor | Medium |
| D-12 | Dy better than Ho at low fields (H < 10 kOe) | 2 | Partially Supported | Minor | Medium |
| D-13 | Ho3+ "frequently exhibits a singlet ground state" | 2 | Unsupported | Minor | Medium |
| D-14 | Doublet limit R ln 2 = 5.763 J mol-1 K-1 (7.67 J kg-1 K-1) | 1 | Partially Supported | Minor | Medium |
| E-01 | "Competing interaction driven broad magnetic entropy distribution" | 3 | Partially Supported | Major | Medium |
| E-02 | Promising candidates "in the millikelvin range" | 2 | Partially Supported | Major | Medium |
| E-03 | "Comprehensive magnetic study" | 1 | Partially Supported | Minor | Medium |
| E-04 | Er analogue shows competing two-sublattice exchange [15] | 1 | Supported | none | High |
| E-05 | Tb analogue, absence of LRO to 75 mK and f ≳ 95 [13] | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Ennis et al., Realization of two-sublattice exchange physics in the triangular lattice compound Ba3Er(BO3)3, Communications Physics 7, 37 (2024) | full_text | confirmed |
| C-002 | N. D. Kelly et al., Low-temperature magnetic behavior on the triangular lattice in hexagonal Ba3Tb(BO3)3, Physical Review B 111, 054427 (2025) | full_text | confirmed |
| C-003 | C. M. Bonilla et al., Universal behavior for magnetic entropy change in magnetocaloric materials: An analysis on the nature of phase transitions, Physical Review B 81, 224424 (2010) | abstract | corrected |
| C-004 | L. G. M. Rooney, S. E. Dutton, N. D. Kelly, Magnetic properties of the quasi-1D magnesium lanthanide borates MgLnB5O10, Journal of Physics: Condensed Matter 38, 045802 (2026) | abstract | confirmed |
| C-005 | Y. Gao, L. Xu, Z. Tian, S. Yuan, Synthesis and magnetism of RE(BaBO3)3 (RE=Dy,Ho,Er,Tm,Yb) series with rare earth ions on a two dimensional triangle-lattice, Journal of Alloys and Compounds 745, 396 (2018) | metadata | unverified |
| C-006 | V. Franco, A. Conde, Scaling laws for the magnetocaloric effect in second order phase transitions: From physics to applications for the characterization of materials, International Journal of Refrigeration 33, 465 (2010) | metadata | unverified |
| C-007 | L. M. Moreno-Ramirez et al., Analysis of the magnetic field dependence of the isothermal entropy change of inverse magnetocaloric materials, Results in Physics 22, 103933 (2021) | abstract | confirmed |
| C-008 | B. K. Banerjee, On a generalised approach to first and second order magnetic transitions, Physics Letters 12, 16 (1964) | metadata | unverified |
| C-009 | V. K. Pecharsky, K. A. Gschneidner Jr., Magnetocaloric effect from indirect measurements: Magnetization and heat capacity, Journal of Applied Physics 86, 565 (1999) | abstract | confirmed |
| C-010 | V. Franco et al., Magnetocaloric effect: From materials research to refrigeration devices, Progress in Materials Science 93, 112 (2018) | metadata | unverified |
| C-011 | X.-Y. Zeng et al., Magnetic and magnetotransport properties in the vanadium-based kagome metals DyV6Sn6 and HoV6Sn6, Physical Review B 109, 104412 (2024) | abstract | unverified |
| C-012 | J. R. Cox, D. A. Keszler, J. Huang, The Layered Borates Ba3M(BO3)3 (M = Dy, Ho, Y, Er, Tm, Yb, Lu, and Sc), Chemistry of Materials 6, 2008 (1994) | metadata | unverified |
| C-013 | T. Khamaganova, N. Kuperman, Z. G. Bazarova, The Double Borates Ba3Ln(BO3)3, Ln=La-Lu, Y, Journal of Solid State Chemistry 145, 33 (1999) | metadata | unverified |
| C-014 | M. Wood, W. Potter, General analysis of magnetic refrigeration and its optimization using a new concept: maximization of refrigerant capacity, Cryogenics 25, 667 (1985) | metadata | unverified |

## Appendix C: Limits of this review

- Not read: the full texts of [10], [34], [38], [31] (abstracts only), [16] and [33] (not opened), the journal versions of [13] and [15] (arXiv preprints were read), and the Table II references [39]-[49] (not opened); the Table II values are taken as printed.
- Values read off plots (Figs. 4, 5, 6, S4, S6) carry reading uncertainties of 0.03-0.15 J kg-1 K-1 or μB as stated in the claim blocks; the I-2 finding rests on the order of isotherms in Fig. S4 as seen in 400-500 dpi crops (re-checked in Phase 7) and on figure readings, not on the raw data, which were not supplied; its confidence is medium.
- No raw data, code or sample details (mass, molar mass used) were available; effects of these on per-mass quantities could not be assessed.
- Web access was available; the Phase 7 verification was done by a separate agent.
