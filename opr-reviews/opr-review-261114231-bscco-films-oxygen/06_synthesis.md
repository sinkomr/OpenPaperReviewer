# Review of "From Growth to Devices: Oxygen-Controlled Superconductivity in BSCCO Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.14231, version v1 (10 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: of the ten outside sources the review cites, eight were opened (four in full text, four as abstracts) and two, Presland et al. [52] (C-003) and Nane et al. [31] (C-009), were reached only as bibliographic records. No verdict rests on those two.

## 1. Summary

The paper anneals room-temperature-sputtered Bi-2212 films on SrTiO3 at 830–880 °C for 0.5–5 h and reports that 860 °C for 3 h gives the highest Tc (≈69 K). It attributes this to a non-monotonic "lattice oxygen" content seen in XPS, which it says governs hole doping and gives a Tc dome. It then patterns microbridges by lift-off and FIB, reports a planar Josephson weak link, and shows a device unchanged after 60 days. The processing result and the device demonstrations hold: annealing controls whether and how well the films superconduct, 860 °C/3 h gives the best transition, both patterning routes give superconducting bridges, and one bridge was stable for two months. The mechanism does not hold as stated. Hole concentration is never measured; the Tc dome is computed from Tc with a dome-shaped formula, as the SI itself concedes; the best film is placed at optimal doping although the SI says every film is underdoped; and the XPS "lattice oxygen" share neither tracks Tc nor can it represent the small change in excess oxygen that sets doping. The Josephson claim rests on 55 K data at which the device is resistive and its I–V shows no switching. The single most important reason: no measurement in the paper connects oxygen content to hole doping or to Tc.

**In plain language.** The authors found a recipe (heat the films at 860 °C for 3 hours) that gives the best superconducting films in their set, and they made small working devices from them that survived two months in storage. Their explanation, that the recipe works by setting the right amount of oxygen and hence the right number of charge carriers, is not tested by any measurement of carriers, and their plot of the classic "dome" is drawn from a formula rather than measured. The claim of a working Josephson junction is not supported by the data shown.

## 2. What the paper establishes

- **A complete, repeatable recipe** for sputtered Bi-2212 films with post-anneal, with thickness measured by AFM (A-01).
- **Annealing controls superconductivity.** Films go from non-superconducting (830–850 °C, 0.5 h) to zero-resistance transitions (860–880 °C, 1–5 h) (C-01). The 860 °C/3 h film has the highest transition of all eleven films, by 3–5 K over its neighbours, in every reading of Fig. 4 and Fig. S14 (C-03, C-08, C-10). Above the optimum, Tc falls and the transition broadens (C-05).
- **The films are multiphase,** with Bi2O3 and Bi-2201 throughout, and the paper says so plainly, drawing the correct consequence that transport reflects an inhomogeneous network (A-09). Its discussion that the Tc maximum marks a balance of competing processes rather than maximum oxygen content is consistent with its data (D-06).
- **Patterned devices superconduct.** A lift-off and a FIB microbridge both reach zero resistance, the FIB device ~6–8 K lower, with appropriately hedged explanations and an explicit statement that more devices are needed (E-01, E-02, E-03). Bridge width from 100 to 5 µm lowers Tc modestly (E-08). Device D4 had the same R(T) after 60 days (E-09).
- **Arithmetic** for the flux-quantum area (E-05) and the Presland conversion (D-01) is correct.
- **Methods done well:** full deposition details; four-terminal transport; raw dR/dT data with fits shown (Fig. S14); raw XPS points shown under the fits; and an SI note that states frankly that p was not measured and that the Tc–p plot is not an independent demonstration of the dome.

## 3. Main problems

### 3.1 Critical

**3.1.1 The Tc dome is assumed, not observed (D-03, blocked by D-01).** Each p in Fig. 4(f) is computed from that film's Tc through the Presland parabola (SI Eq. 7), so the points must fall on a dome whatever the films' doping; they lie exactly on the curve. The SI says: "the resulting Tc –p plot should not be regarded as an independent experimental demonstration of the superconducting dome" (SI p. 15), but the abstract says the oxygen evolution "produces the characteristic dome-like dependence of Tc on doping concentration" and the main text that Fig. 4(f) "demonstrates" it. Resolve by measuring p independently on each film: Hall coefficient or room-temperature thermopower [C-004]; otherwise remove the claim from the abstract and main text.

**3.1.2 Lattice oxygen is not shown to govern hole doping (D-04, blocked by B-02).** Hole doping is never measured. XRD and SEM do not measure oxygen; XPS gives a fitted share of the O 1s envelope from ~7 nm below an Ar⁺-etched surface of a multiphase film. That share does not track Tc: ~67 % at 850 °C (not superconducting), ~55 % at 870 °C (Tc 63 K), ~67 % at 880 °C (Tc 49 K), ~70 % at 1 h (Tc 48 K) (Fig. 3c; Table 1). Using the paper's own p range (0.10–0.16), the change in excess oxygen δ is about 0.06 per formula unit, under 1 % of the oxygen, while the fitted share swings from ~46 % to ~88 %. Carrier concentration in Bi-2212 is set by δ [C-005], but nothing here measures δ. The share also depends on a "satellite" component whose fitted size varies 12–32 % between films, which an instrumental satellite cannot do (B-01). The paper's own discussion (p. 8) concedes that Tc "cannot be reduced to a simple change in oxygen content". Resolve with an independent p and a bulk-sensitive oxygen probe on the same films.

**3.1.3 The Josephson weak link is not demonstrated (E-07, blocked by E-04).** The abstract reports "a planar Josephson junction" and p. 11 "a field-modulated switching current at temperatures as high as 55 K". At 55 K, device D3 is resistive: R(T) has not reached zero (Fig. 5c), and the 55 K I–V (Fig. S16a) is smooth, with no switch, the voltage reaching roughly 0.7–0.9 mV at the plotted "Ic" of ~113 µA. That value is larger than the ~110 µA at which the same device switches at 2 K, whereas a critical current falls with temperature. The Ic(B) trace (Fig. 5d) is a single sweep whose side features modulate the current by ~1 %, asymmetric in ±B, with no minima near zero (E-04); the constriction width is not given, so the area comparison cannot be checked (E-06; flux focusing would enlarge, not shrink, the effective area [C-002]). Resolve with Ic(B) at a temperature where the zero-voltage state is clear, swept both ways and repeated, plus Shapiro steps.

### 3.2 Major

- **Tc values for two films disagree with the curves shown (C-06).** Table 1 gives Tc = 49 K (880 °C) and 48 K (860 °C, 1 h), but Fig. S14(c,d) shows dR/dT already zero below ~58–60 K for both, with peaks at 71 and 70.5 K, and Fig. 4(a,c) agrees. No Tc criterion is stated; no common criterion reproduces these values. By dR/dT peak, the superconducting films span 70.5–78.5 K, not 48–69 K. These Tc values feed the p values and the dome.
- **The best film is assigned optimal doping although the SI says all films are underdoped (D-01).** Eq. (7) takes Tc,max = 69 K, the best film, as optimal (p = 0.16), while SI p. 14 concludes from Fig. S10, which includes that film, that "the samples lie in the underdoped region". Optimally doped Bi-2212 has Tc ≈ 89–91 K [C-005]; the source cited for the procedure takes Tc(popt) as the measured maximum of a device gated through its own dome and warns that disorder modifies the relation [C-007].
- **Doping as the cause of the insulator-to-superconductor change (C-02) and of the decline above 860 °C (C-07)** is asserted. The non-superconducting films are those with little 2212 phase (830 °C: Bi2O3; 850 °C: 81 % 2201), and at 880 °C the 2212 fraction drops to 28 % while the XPS share rises.
- **XPS methodology (B-01, B-02; Methods Topic 3).** The low-binding-energy component is called an instrumental Kα3,4 satellite, cited to a paper on band gaps of low-k organosilicates [50] (abstract read, C-008), but its share varies 2.6-fold between films and its position is given as 527, 526 and 525 eV. Energy referencing uses C 1s after an Ar⁺ etch that removes adventitious carbon; Ar⁺ etching itself removes oxygen preferentially, a mechanism the paper raises for FIB (p. 3) but not for XPS. The temperature trend of the fitted share (B-02) is real in the fits shown, but what it measures is not established.
- **Link between annealing, oxygen and transport (D-05)** holds only as annealing → transport, with an accompanying change in the O 1s line shape.
- **Ic(B) "reproducible oscillations" (E-04):** one sweep, ~1 % shoulders.
- **Conclusions overstated (F-01, F-02, F-03).** "Comprehensive and self-consistent optimization … precise control over … oxygen stoichiometry" is not borne out (inconsistencies in Section 4; oxygen not measured); "reproducibly engineer" rests on one film per condition with no replicate runs or yields; "quantum device architectures" rests on E-07. The practical processing guidance itself is useful and stands in that narrower form.

## 4. Minor and cosmetic points

- "Narrowest transition among the investigated samples" (abstract): Table 1 gives the 4 h film a narrower ΔTc (6.148 K) than 3 h (6.554 K) (C-11).
- "Significant sharpening" from 30 min to 3 h: FWHM 0.2448° vs 0.2398° (A-06). Minimum FWHM is at 860 °C, not "850–860 °C" (A-03).
- c increase attributed to "tensile strain due to thermal expansion" without in-plane data or calibration; bulk c is 30.750 Å, above all film values [C-006] (A-04). The compressive/tensile strain statement is cited to a high-pressure equation-of-state study that does not address annealing [49] (A-07).
- Bi volatility as the cause of coarsening is not measured (A-05); quantitative phase percentages from intensity ratios in textured films, including "100 % amorphous Bi2O3", are not quantitative (A-10). A 2212 (319) reflection shows texture is incomplete (A-02).
- XPS duration series stops at 3 h, so the decrease at "prolonged annealing" is not measured (B-03); oxygen-ordering and CuO2-plane statements are not supported by XPS (B-04, B-05).
- "Lowest normal-state resistance" from normalized curves; geometry not given (C-04). Short/long-anneal mechanisms asserted (C-09). "Work the best for only 110 nm": differences of 2–3 K (C-12). Underdoping from R(T) shape alone (D-02).
- Air-stability advantage over exfoliated flakes is asserted without comparison data (E-10); storage conditions for the 60-day test are not stated (E-09).
- Internal inconsistencies: Table 1 FWHM at 840/870 °C vs "–" in Table S1; c(2201) and microstrain of the 860 °C/3 h film differ between Tables S1 and S2; 2 h lattice share 63.39 % (Fig. 3b) vs ~69 % (Fig. 3c-ii).
- References: [25] and [33] point to records with different titles (SrRuO3 papers); [23], [27], [34] could not be found as cited; [26] year 2001 not 2002; [38], [39], [45], [47] first authors differ from the records; [49] title lacks the compound; [24] title shortened.
- Cosmetic: "≈ 860◦" (p. 4) lacks the unit; STO (200) and (300) reflections labelled "STO(100)" in Figs. 1(a), 2(a); "30.46 Åto" spacing.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- **[11] Sterpetti et al. (full text, C-007): Supports in part.** Same Tc(p) relation, but the source anchors Tc(popt) on each gated device's own measured maximum, cross-checks with Hall data and states that disorder modifies the relation; popt = 0.16 was not found stated in its text.
- **[24] Eisaki et al. (full text, C-005): Supports** its background use; also the review's benchmark for Tc,max ≈ 89–91 K.
- **[49] Mark et al. (full text, C-006): Does not support** the annealing-strain statement; it is a high-pressure study.
- **[50] Nichols et al. (abstract, C-008): Could not access;** the abstract concerns band gaps of organosilicates from energy-loss onsets, which suggests it does not address X-ray satellites, but this was not settled.
- **[52] Presland et al. (C-003) and [31] Nane et al. (C-009): Could not access** (records only). The Presland relation as used was confirmed from C-007.
- Ad hoc benchmarks read as abstracts: Likharev (C-001), Rosenthal et al. (C-002; an erratum exists and was not read), Obertelli et al. (C-004), Major et al. (C-010).

## 7. Methods

- Sample preparation (Topic 1): recipe complete; one film per condition, no replicates or yields.
- XRD (Topic 2): phases identified; no calibration, uncertainties, texture measurement or in-plane parameters; phase fractions not quantitative; single-peak Williamson–Hall.
- XPS (Topic 3): the weakest link; satellite treatment, energy reference after etching, sputter reduction, multiphase sampling.
- Transport (Topic 4): four-terminal and dR/dT fits shown; Tc criterion not stated and two values inconsistent; currents and geometry not given.
- Hole concentration (Topic 5): estimated from Tc only; anchoring contradicts the SI's own underdoping conclusion.
- Devices (Topic 6): superconducting devices sound; weak-link evidence taken in a resistive state.
- Consistency (Topic 7): several table/figure mismatches; no duplicated panels found.
- Availability (Topic 8): no data or code statement.

## 8. What would settle the open questions

1. **(Resolves 3.1.1 and 3.1.2)** Hall coefficient or room-temperature thermopower on each film to give p independently of Tc, plotted against Tc and against the XPS share.
2. **(Resolves 3.1.3)** Ic(B) of D3 at a temperature with a clear zero-voltage state, both sweep directions and repeated, with the Ic criterion stated, plus Shapiro steps under microwaves; give the constriction width.
3. **(Resolves 3.1.2 in part)** O 1s fits with the satellite ratio fixed from a reference oxide on the same instrument, with uncertainties, on unetched and gently etched surfaces; a bulk-sensitive oxygen probe.
4. State the Tc criterion and recompute Table 1 and Fig. 4(b,d,f) from the plotted R(T) data; deposit the raw data.
5. Recompute p with Tc,max of optimally doped Bi-2212, or drop the Presland anchoring.
6. Two or three films per condition near the optimum; device yield per patterning route; storage conditions for the ageing test.
7. A reversible re-oxygenation test on the 880 °C film to separate oxygen loss from phase decomposition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-05: direct link between annealing, oxygen incorporation and transport | established in part |
| C-10: 860 °C/3 h gives the highest Tc | established |
| B-02: XPS shows non-monotonic lattice oxygen (temperature) | established in part |
| D-04: lattice oxygen governs hole doping | not established |
| D-03: Tc follows the dome in doping | not established |
| C-01: annealing spans insulating to superconducting | established |
| E-01: devices by lift-off and FIB; fabrication compatibility | established |
| E-07: planar Josephson junction / phase-coherent weak link | not established |
| E-09: air stability for 2 months | established |
| F-01: comprehensive, self-consistent optimization | established in part |
| F-03: practical guidelines for devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Deposition and annealing route | 1 | Supported | none | High |
| A-02 | Phase evolution with annealing temperature | 2 | Partially Supported | Minor | Medium |
| A-03 | Minimum FWHM 0.239° near 850–860 °C | 1 | Partially Supported | Minor | High |
| A-04 | c increase attributed to tensile strain from thermal expansion | 2 | Unsupported | Minor | Medium |
| A-05 | Coarsening due to bismuth volatility | 2 | Unsupported | Minor | High |
| A-06 | Sharpening of 2212 peaks from 30 min to 3 h | 1 | Contradicted | Minor | High |
| A-07 | Compressive stress in 2201, tensile strain in 2212 with time | 2 | Unsupported | Minor | High |
| A-08 | Structural optimum 860 °C for 3 h | 1 | Partially Supported | Minor | Medium |
| A-09 | Films are not single-phase; Bi2O3 secondary phase | 1 | Supported | none | High |
| A-10 | Quantitative phase percentages | 2 | Unsupported | Minor | Medium |
| B-01 | Assignment of the 527 eV component to an X-ray satellite | 2 | Unsupported | Major | Medium |
| B-02 | Lattice oxygen non-monotonic in annealing temperature, peaking near the optimum | 2 | Partially Supported | Major | Medium |
| B-03 | Lattice oxygen non-monotonic in duration; reduced at prolonged annealing | 2 | Unsupported | Minor | High |
| B-04 | Oxygen incorporation governs structural ordering | 2 | Unsupported | Minor | Medium |
| B-05 | Reduced defect oxygen means improved ordering within the CuO2 planes | 2 | Unsupported | Minor | High |
| B-06 | Oxygen stoichiometry governs hole concentration in cuprates | 1 | Supported | none | High |
| C-01 | Annealing spans insulating to superconducting behaviour | 1 | Supported | none | High |
| C-02 | Annealing varied the doping level | 2 | Unsupported | Major | High |
| C-03 | Highest Tc near 860 °C (temperature series) | 1 | Supported | none | High |
| C-04 | Lowest normal-state resistance at 860 °C | 1 | Partially Supported | Minor | Medium |
| C-05 | Tc falls and ΔTc rises above the optimum temperature | 1 | Supported | none | Medium |
| C-06 | Tc values in Table 1 for 880 °C and 1 h | 1 | Contradicted | Major | Medium |
| C-07 | Above the optimum, a shift toward underdoping from reduced oxygen | 2 | Unsupported | Major | High |
| C-08 | Intermediate durations give the highest Tc | 1 | Supported | none | Medium |
| C-09 | Short anneals under-crystallize; long anneals add disorder and compositional instability | 2 | Unsupported | Minor | Medium |
| C-10 | 860 °C for 3 h gives the highest Tc | 2 | Supported | none | Medium |
| C-11 | … and the narrowest transition among the samples | 1 | Contradicted | Minor | High |
| C-12 | Optimal conditions work best only for 110 nm | 1 | Partially Supported | Minor | Medium |
| D-01 | Tc,max = best film, taken as optimal doping p = 0.16 | 2 | Contradicted | Major | High |
| D-02 | Sub-linear R(T) confirms underdoping | 2 | Partially Supported | Minor | Medium |
| D-03 | Tc follows the dome-like dependence on hole concentration | 2 | Unsupported | Critical | High |
| D-04 | Lattice oxygen governs hole doping in the CuO2 planes | 2 | Unsupported | Critical | Medium |
| D-05 | A direct link between annealing, oxygen incorporation and transport | 2 | Partially Supported | Major | High |
| D-06 | The Tc maximum is a balanced processing window, not maximum oxygen | 1 | Supported | none | High |
| E-01 | Devices by lift-off and by FIB; fabrication compatibility | 2 | Supported | none | Medium |
| E-02 | Tc of lift-off and FIB devices differ by ~8 K | 1 | Supported | none | Medium |
| E-03 | Causes of the FIB suppression | 1 | Supported | none | High |
| E-04 | Reproducible Ic(B) oscillations with ΔB ≈ 4 mT | 2 | Partially Supported | Major | Medium |
| E-05 | Aeff ≈ 0.52 µm² from ΔB ≈ 4 mT | 1 | Supported | none | High |
| E-06 | The active weak-link area is smaller than the optical constriction area | 2 | Unsupported | Minor | Medium |
| E-07 | Phase-coherent weak-link (Josephson) transport at 55 K | 2 | Unsupported | Critical | Medium |
| E-08 | Tc nearly independent of bridge width; narrower bridges slightly lower | 1 | Supported | none | Medium |
| E-09 | Air stability over 60 days | 1 | Supported | none | Medium |
| E-10 | Advantage over exfoliated devices | 1 | Partially Supported | Minor | Low |
| F-01 | A comprehensive, self-consistent optimization with precise control of oxygen stoichiometry | 2 | Partially Supported | Major | High |
| F-02 | Reproducible engineering of superconducting films | 2 | Unsupported | Major | Medium |
| F-03 | Practical guidelines for integrating cuprate films into devices | 1 | Partially Supported | Major | High |

Counts: 15 Supported, 12 Partially Supported, 16 Unsupported, 4 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Likharev, Rev. Mod. Phys. 51, 101 (1979) | abstract | confirmed |
| C-002 | Rosenthal et al., Appl. Phys. Lett. 59, 3482 (1991) | abstract | corrected (author initials in the draft) |
| C-003 | Presland et al., Physica C 176, 95 (1991) | metadata | unverified |
| C-004 | Obertelli, Cooper and Tallon, Phys. Rev. B 46, 14928 (1992) | abstract | confirmed |
| C-005 | Eisaki et al., Phys. Rev. B 69, 064512 (2004) | full text | confirmed |
| C-006 | Mark et al., Phys. Rev. Materials 7, 064803 (2023) | full text | confirmed |
| C-007 | Sterpetti et al., Nat. Commun. 8, 2060 (2017) | full text | confirmed |
| C-008 | Nichols et al., J. Appl. Phys. 115, 094105 (2014) | abstract | confirmed |
| C-009 | Nane et al., J. Alloys Compd. 566, 175 (2013) | metadata | unverified |
| C-010 | Major et al., J. Vac. Sci. Technol. A 38, 061203 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data are not available; Tc, transition temperatures and XPS fractions were read from figures (±1–2 K; ±2 %), which limits the confidence of C-06 to Medium.
- References [52] (Presland) and [31] (Nane) were reached only as bibliographic records; [50] (Nichols), and the ad hoc benchmarks Likharev, Rosenthal (and its erratum, not read), Obertelli and Major, only as abstracts. Publisher pages for Elsevier, AIP and APS refused automated access from this session.
- The binding energies quoted in SI S9 (Bi 4f, Cu 2p) were not checked against reference data.
- The other references of the paper were checked for their bibliographic record only (Phase 1).
- The review was run by a single agent without sub-agents; Phase 7 was therefore not done in a fresh context.
- Supplementary Text was included in the PDF and read in full; no supplementary item was missing.
