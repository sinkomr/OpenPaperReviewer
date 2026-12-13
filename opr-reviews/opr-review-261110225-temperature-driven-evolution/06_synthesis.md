# Review of "Temperature-Driven Evolution of Magnetization Dynamics in Cobalt-Doped Fe5GeTe2"

| | |
|---|---|
| Paper | arXiv:2611.10225, version v1 (6 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports broadband in-plane FMR (2-17 GHz, 25-350 K) on one bulk crystal of Fe5GeTe2 with about 28% Co, plus in-plane magnetometry. What holds: a single broad line above ~200 K whose resonance field falls on cooling; effective g ≈ 2.45 and effective α ≈ 0.15 at 300 K; a strongly growing effective easy-plane anisotropy on cooling to 200 K; the appearance below ~175-200 K of additional, frequency-dispersive resonance features with no matching anomaly in in-plane M(T). What does not hold as written: that this is a "two-mode" response (three or more features are visible), that it is a "dynamical crossover in CFGT" (one crystal of unknown geometry and homogeneity, and inhomogeneity or geometric explanations are not tested), and the quantitative temperature trends of g, Meff, KU and α below about 275 K, which rest on a Kittel fit in the regime where g and Meff cannot be separated. No Critical problem was found; four headline claims stand only in narrower form.

**In plain language.** The authors shook the magnetization of a cobalt-substituted magnetic crystal with microwaves and watched how its resonance changes as it cools. Above about 200 K they see one resonance and can extract standard magnetic parameters; below 200 K the resonance splits into several. That splitting is real in their data, but with one crystal and no tests of shape or uniformity it is not yet shown to be a property of the material rather than of this particular sample. Some of the temperature trends they report for the magnetic parameters come from a fit that cannot tell two of its parameters apart.

## 2. What the paper establishes

- **Sample context.** The crystal comes from the 28% Co batch of [15] (A-01); the imported facts that 28% Co is easy-plane with enhanced TC (A-04), that the parent's 120 K anomaly is suppressed (A-05), and that TC = 335 K exceeds the undoped value (B-01, B-02) are supported by [15] and [18].
- **High-temperature FMR.** At 300 K a single line whose field rises with frequency (C-01) is well described by the in-plane Kittel relation (C-02), giving an effective g ≈ 2.45 and 4πMeff ≈ 3.5 kOe (C-03) and an effective α ≈ 0.14-0.15 (C-04; recomputed from Fig. 2(d) as ≈ 0.137). Both are large compared with Permalloy (C-06). The paper correctly labels these as effective values.
- **Temperature dependence above 200 K.** The resonance field falls from ≈ 3200 to ≈ 2000 Oe between 350 and 200 K (D-01, D-02), and the effective easy-plane term grows strongly on cooling (D-07). This trend survives the fit degeneracy discussed in 3.2.1, and independent magnetometry on 20-28% Co crystals reports easy-plane anisotropy fields of order 2 T [15, 18].
- **Low-temperature features.** Additional structure appears between 200 and 175 K (E-01), is dispersive with frequency and therefore a magnetic resonance rather than a fixed-field artefact or a broadening artefact (E-02, E-06, E-12), and the two tracked branches have clearly different Hr(T) at 14 GHz (E-07). In-plane M(T) shows no comparable anomaly (E-09), so the paper's cautious statement that this should not simply be identified with a conventional bulk transition (E-10), and is distinct from the parent's 120 K anomaly (E-11), is supported.
- **What the paper shows well.** Raw spectra are shown alongside the normalized, interpolated map (Fig. S3 vs Fig. 3(a)), which lets the reader confirm that the low-temperature structure is not a processing artefact. The paper estimates fit-window bias by shifting window edges, states openly that linewidths below T* are not constrained, flags the g–Meff correlation, restricts Kittel analysis to T ≥ 200 K, and marks the above-TC points as effective.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### 3.2.1 Temperature trends of g, Meff and α below ~275 K rest on a degenerate fit (D-03, D-05, D-06, D-08)

At 200-275 K the resonance fields (≲ 2-3 kOe) are several times smaller than the fitted 4πMeff (6-17 kOe). In that regime the in-plane Kittel relation reduces to f ∝ g·√(Hr·Meff) and "it is no longer possible to extract g and Meff independently" [C-003]. The paper's own error bars widen accordingly, and it warns the trend "must be read with care", yet it reports g falling to 1.8 (below the free-electron value, and below every value for the parent, 2.05-2.23 [C-002]), 4πMeff rising to 17 kOe and KU to −2.5×10⁶ erg/cm³. Recomputing from Fig. 5: the constrained combination g²·4πMeff rises smoothly by about 2.7× from 300 to 200 K, so the growth of the easy-plane term and the sign of KU are robust (D-07 is Supported), but with g held at 2.2-2.45 the 200 K values would be 4πMeff ≈ 9.5-12 kOe and KU ≈ −0.9 to −1.4×10⁶ erg/cm³. Because α is computed as slope × g, the measured ΔH-vs-f slope falls by only about a third from 330 to 200 K; at fixed g, α(200 K) would be ≈ 0.12 rather than 0.091-0.096 (D-08, Major, since it is one of the paper's headline trends). No uncertainty is propagated to α or KU. *Would resolve it:* refit with g fixed, report the ΔH-f slope with its error at each temperature, and give hard-axis M(H) or out-of-plane FMR on the same crystal.

#### 3.2.2 "Dynamical crossover in CFGT" is not separated from sample-specific explanations (F-01, G-01)

The evidence is one crystal, one in-plane orientation (direction relative to the crystal axes not stated), one mounting, with no stated dimensions and no characterization of the measured piece (A-01, E-05). Crystals from the same batch show "a large degree of stacking disorder" [C-001]; in Co-doped Fe3GeTe2, randomly distributed Co produces "multiple spatially separated magnetic regions" [C-007]; in a bulk metal the microwave field probes only ≈ 0.5 µm [C-005]. Regions with different anisotropy, a tilted or intergrown grain, or magnetostatic and edge modes in a non-ellipsoidal crystal would all give additional lines that separate as the easy-plane anisotropy grows, which is what the data show (separation increasing on cooling and with frequency, Fig. S5(a); onset where the anisotropy term becomes large, Fig. 5). The paper itself says domains, inhomogeneity or non-uniform spin waves "cannot be excluded", but the abstract and conclusion present the result as a property of CFGT. What stands: in this crystal the FMR response changes below ~175-200 K without a matching in-plane M(T) anomaly. *Would resolve it:* angle-dependent FMR (in-plane and out-of-plane rotation) at 50-200 K, and the same measurement on a second crystal of different thickness or on a thin flake.

#### 3.2.3 "Two-mode response that persists to 25 K" overstates what is shown (E-03, E-04)

Each feature is fitted separately in its own window, with no model comparison or residuals. The 50 K spectra (Fig. 3(b), Fig. 4(a)) show a third weaker feature near 2500-3000 Oe that the fits omit, and Fig. S3(b) shows several kinks at 75-125 K; at 175 K and 15 GHz the fitted separation is ≈ 0 (Fig. S5(a)). The branches are tracked only to 50 K; at 25 K there is one 14 GHz spectrum, of a different shape. What stands: multiple dispersive features below ~175-200 K, two of them tracked to 50 K, with a weak second feature still visible at 25 K. *Would resolve it:* a global multi-component fit with an information criterion, and frequency-dependent data at 25 K.

#### 3.2.4 Large α attributed to the Co-doped crystal without separating eddy-current damping (F-06)

The comparison with parent Fe5GeTe2 (α_eff 0.007-0.032 [C-002], α < 0.02 in films [C-004]) shows that α_eff ≈ 0.1-0.19 is not a generic vdW property (F-04 Supported). But in a ~30 µm bulk Fe5GeTe2 crystal eddy currents alone account for α ≈ 0.048 of a measured ≈ 0.06 [C-005], and that term grows with thickness; CVT crystals of this family are typically ~0.1 mm thick [C-006], and this crystal's thickness and resistivity are not given. That the large α is "characteristic of ... the Co-doped crystal", rather than of this specimen's geometry, is not shown. *Would resolve it:* FMR on a thinned flake or on crystals of different thickness.

## 4. Minor and cosmetic points

- A-03 (Contradicted, Minor): the paper says Co "has been reported to stabilize a rhombohedral structure with ABC stacking" [15]; [15] reports a Co-driven change from the parent's rhombohedral cell toward a primitive cell, with strong stacking disorder at 28% Co [C-001].
- A-02 (Partially Supported, Minor): Co preference for Fe1 is a DFT prediction in [15], not a measured occupation.
- A-06: the two statements on p. 3 attributed to [16] are not in [16] (a DMI study of undoped films [C-004]); they are supported by [15] and [18] (citation error, Cosmetic).
- C-05 (Partially Supported, Minor): reading g_eff = 2.45 as evidence of a sizable orbital moment is undercut by the same analysis giving g_eff = 1.8 at 200 K.
- D-04 (Unsupported, Minor): "effective gyromagnetic response evolves with the magnetic environment" rests on the undetermined g trend.
- D-10 (Unsupported, Minor): uniform precession of a "field-polarized state" above TC is asserted; M still rises steeply with field at 350 K (Fig. S1(b)).
- E-05 (Unsupported, Minor): reproducibility over thermal cycles stated without data.
- E-08 (Unsupported, Minor): the abstract says the branches have different linewidth temperature dependences; the body (p. 13, Fig. S5(b)) says the low-T linewidths carry no physical meaning.
- F-02, F-03 (Unsupported, Minor): Fe/Co site inequivalence as the origin, and a causal link between anisotropy and the multimode onset, are offered without a test; the parent has the same sites and a single line [C-002, C-005].
- F-05 (Partially Supported, Cosmetic): parent α at 300 K is 0.032 in [8], not 0.035.
- Units and consistency (Topic 7): 4πMeff "2.7 ± 0.3 Oe ... 17 ± 3 Oe" should be kOe; α(200 K) 0.096 in the text vs ≈ 0.091 in Fig. 5(b); Fig. S5 caption values (750-1800 Oe, 12-17.5 GHz) differ from the plot (≈ 860-1400 Oe, 13-17 GHz); Fig. 4(c) single-mode ΔH at 300 K (≈ 1480 Oe) differs from Fig. 2(d) (≈ 1150-1200 Oe at 13-14 GHz); Fig. 4 caption omits the frequency and no error bars are visible although window-shift spreads are said to be included; "SI Fig. S4" is cited for the ΔH-f fit that is Fig. 2(d); Fig. 3(b) first tick reads "200"; 4πMs "± 0.0006 kOe" ignores mass/density uncertainty.
- KU at 300-350 K is within its own uncertainty of zero, so "a negative sign at room temperature" is not resolved (D-06).
- Spectra at 14-17 GHz are shown but excluded from the 300 K linewidth fit without comment; α has no uncertainty (C-04).
- Microwave power and modulation amplitude are not stated; no field calibration or g standard (Topic 2).
- No data or code availability statement (Topic 8).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [15] May et al. 2020 (full text): supports the batch, composition, easy-plane anisotropy (~2 T at 2 K for 28% Co), TC enhancement and suppression of the 120 K anomaly; supports Fe1 site preference only as a DFT prediction; contradicts the "rhombohedral ABC stacking" statement. Verdict: Supports in part.
- [8] Alahmed et al. 2021 (full text): supports the parent-compound damping comparison; 0.032, not 0.035, at 300 K. Supports in part.
- [25] Shaw et al. 2013 (full text): supports the g–Meff correlation caveat, and shows the degeneracy condition met by the paper's 200-275 K data. Supports.
- [16] Sampaio et al. 2025 (full text): does not contain the statements on Co-doped Fe5GeTe2 it is cited for. Does not support.
- [17] Bera et al. 2024 (full text): cited only as background; its bulk Fe5GeTe2 FMR shows eddy-current-dominated damping, relevant to C-04, D-08 and F-06. Supports in part.
- [18] Tian et al. 2020 (full text, arXiv): supports TC enhancement by Co; also corroborates a large easy-plane anisotropy field at 250 K for x = 0.20. Supports.
- [30] (abstract only): a Hall-transport study with no damping value in its abstract, cited for a damping comparison; could not be judged from the abstract for that use. [29] (abstract only): concerns CrX3 insulators.
- Not opened: [6], [26], [27], [28], [31], [32]-[35], [39]. None is the basis of a verdict.
- All 38 references with DOIs have records matching the citation; no corrections or retractions were found.

## 7. Methods

Sound: detection of resonances and their frequency dependence; lineshape fitting at T ≥ 200 K; showing raw spectra next to the processed map; estimating window-shift bias; TC definition stated. Gaps: no characterization, dimensions or orientation of the measured crystal (Topic 1); no power, modulation or field calibration, and a thin-film Kittel form for a bulk metallic crystal (Topic 2); separate-window fits and unjustified component count below T* (Topic 3); correlated g–Meff fits reported as individual trends, with no propagated uncertainty on α and KU (Topic 4, the gap with the widest reach); only in-plane low-field magnetometry and an understated Ms uncertainty (Topic 5); one crystal, no controls distinguishing intrinsic from geometric or inhomogeneity origins (Topic 6); several value and unit inconsistencies (Topic 7); no data availability (Topic 8).

## 8. What would settle the open questions

1. Angle-dependent FMR (in-plane and out-of-plane rotation) at 50-200 K and the same measurement on a second crystal of different thickness or a thin flake: decides whether the multimode response is intrinsic (F-01, G-01) and separates eddy-current damping (F-06).
2. Refit of the 200-275 K Kittel data with g fixed, with joint (g, Meff) confidence regions, and the ΔH-f slope reported directly with uncertainties: settles D-03, D-05, D-06, D-08.
3. Hard-axis (H ∥ c) M(H) on the same crystal at 50-300 K: an independent anisotropy field, above and below T* (D-06, D-07, F-03).
4. A global multi-component lineshape fit with residuals and a model-comparison criterion, and frequency-dependent spectra at 25 K (E-03, E-04, E-08).
5. Disclosures: sample dimensions, mass, density and orientation; microwave power and modulation amplitude; frequencies used per fit; overlaid repeat spectra; data deposit.

No Critical finding needs resolving.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: single broad resonance shifting to lower field on cooling | established |
| C-03: g_eff ≈ 2.45 at room temperature | established |
| C-04: effective α ≈ 0.15 at room temperature | established |
| D-07: increasingly pronounced easy-plane contribution toward 200 K | established |
| D-08: α decreases from ~0.18-0.19 to ~0.096 at 200 K | established in part |
| E-01: additional resonance structure below T* ≈ 200 K | established |
| E-04: distinct two-mode response persisting to 25 K | established in part |
| E-07: branches with different Hr(T) | established |
| E-09: no comparably pronounced anomaly in static magnetization | established |
| E-12: genuine dynamical excitation, not broadening artefact | established |
| F-01: dynamical crossover in CFGT not apparent from magnetometry | established in part |
| F-06: large α characteristic of the Co-doped crystal | established in part |
| G-01: richer dynamical response; FMR a sensitive probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal from ref. 15 batch, ~28% Co | 1 | Supported | none | Medium |
| A-02 | Co preferentially on Fe1 | 1 | Partially Supported | Minor | High |
| A-03 | Co stabilizes rhombohedral ABC stacking | 1 | Contradicted | Minor | High |
| A-04 | x ≈ 0.28 easy-plane, TC enhanced | 1 | Supported | none | High |
| A-05 | 120 K anomaly suppressed | 1 | Supported | none | High |
| A-06 | static-M statements attributed to [16] | 1 | Supported | none | High |
| B-01 | TC = 335 K | 1 | Supported | none | High |
| B-02 | TC above undoped 310 K | 1 | Supported | none | High |
| C-01 | single resonance at 300 K | 1 | Supported | none | High |
| C-02 | Kittel relation describes f(Hr) | 1 | Supported | none | High |
| C-03 | g_eff = 2.45 ± 0.03, 4πMeff = 3515 Oe | 2 | Supported | none | Medium |
| C-04 | α = 0.15, ΔH0 = 63 Oe | 2 | Supported | none | Medium |
| C-05 | g > 2 implies orbital contribution | 2 | Partially Supported | Minor | Medium |
| C-06 | g, α large vs 3d ferromagnets | 1 | Supported | none | Medium |
| D-01 | Hr falls 3200 → 2000 Oe on cooling | 1 | Supported | none | High |
| D-02 | consistent with growing internal field | 1 | Supported | none | High |
| D-03 | g_eff 2.3 → 2.45 → 1.8 | 2 | Partially Supported | Minor | High |
| D-04 | gyromagnetic response evolves with environment | 2 | Unsupported | Minor | Medium |
| D-05 | 4πMeff 2.7 → 17 (k)Oe | 2 | Partially Supported | Minor | Medium |
| D-06 | KU negative, −2.5×10⁶ erg/cm³ at 200 K | 2 | Partially Supported | Minor | Medium |
| D-07 | easy-plane contribution grows toward 200 K | 2 | Supported | none | Medium |
| D-08 | α 0.18-0.19 → 0.096 | 2 | Partially Supported | Major | Medium |
| D-09 | Kittel fits unreliable below 200 K | 1 | Supported | none | High |
| D-10 | uniform precession above TC | 2 | Unsupported | Minor | Medium |
| E-01 | additional structure below T* | 2 | Supported | none | High |
| E-02 | features dispersive | 2 | Supported | none | High |
| E-03 | exactly two components required | 2 | Partially Supported | Major | High |
| E-04 | two-mode response persists to 25 K | 2 | Partially Supported | Major | Medium |
| E-05 | reproduced over thermal cycles | 1 | Unsupported | Minor | Medium |
| E-06 | low-field mode not noise or fit artefact | 2 | Supported | none | High |
| E-07 | branches with different Hr(T) | 2 | Supported | none | Medium |
| E-08 | branches with different linewidth(T) | 2 | Unsupported | Minor | High |
| E-09 | no comparable static-M anomaly | 1 | Supported | none | Medium |
| E-10 | not simply a bulk transition | 2 | Supported | none | Medium |
| E-11 | distinct from parent 120 K anomaly | 1 | Supported | none | High |
| E-12 | genuine dynamical excitation | 2 | Supported | none | Medium |
| F-01 | dynamical crossover in CFGT | 2 | Partially Supported | Major | Medium |
| F-02 | Fe/Co inequivalent sites as setting | 2 | Unsupported | Minor | Medium |
| F-03 | anisotropy and multimode concurrent | 2 | Unsupported | Minor | Medium |
| F-04 | damping large vs other materials | 1 | Supported | none | Medium |
| F-05 | parent α 0.035 → 0.007 [8] | 1 | Partially Supported | Cosmetic | High |
| F-06 | large α characteristic of Co-doped crystal | 2 | Partially Supported | Major | Medium |
| G-01 | richer dynamics; FMR sensitive probe | 2 | Partially Supported | Major | Medium |
| G-02 | CFGT spin dynamics unexplored | 1 | Supported | none | Low |

Counts: 25 Supported, 12 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | May et al., Phys. Rev. Materials 4, 074008 (2020) [ref. 15] | full_text | confirmed |
| C-002 | Alahmed et al., 2D Mater. 8, 045030 (2021) [ref. 8] | full_text | confirmed |
| C-003 | Shaw et al., J. Appl. Phys. 114, 243906 (2013) [ref. 25] | full_text | confirmed |
| C-004 | Sampaio et al., Nano Lett. 25, 14341 (2025) [ref. 16] | full_text | confirmed |
| C-005 | Bera et al., Phys. Rev. B 110, 224401 (2024) [ref. 17] | full_text | confirmed |
| C-006 | Tian et al., Appl. Phys. Lett. 116, 202402 (2020) [ref. 18] | full_text | confirmed |
| C-007 | Wu et al., Appl. Phys. Lett. 123, 192403 (2023) [ref. 30] | abstract | confirmed |
| C-008 | Jiang et al., Phys. Rev. B 113, 184437 (2026) [ref. 29] | abstract | confirmed |
| C-009 | May et al., ACS Nano 13, 4436 (2019) [ref. 6] | metadata | unverified |
| C-010 | Kittel, Phys. Rev. 76, 743 (1949) [ref. 26] | metadata | unverified |
| C-011 | McMichael et al., Phys. Rev. Lett. 90, 227601 (2003) [ref. 27] | metadata | unverified |
| C-012 | Dąbrowski et al., New J. Phys. 23, 023017 (2021) [ref. 28] | metadata | unverified |
| C-013 | Shen et al., J. Magn. Magn. Mater. 528, 167772 (2021) [ref. 31] | metadata | unverified |
| C-014 | Ni et al., Adv. Mater. 38, e15150 (2026) [ref. 39] | metadata | unverified |
| C-015 | Pal et al., Rev. Sci. Instrum. 93, 083909 (2022) [ref. 32] | metadata | unverified |
| C-016 | Zhao et al., Sci. Rep. 6, 22890 (2016) [ref. 33] | metadata | unverified |
| C-017 | Liu et al., J. Appl. Phys. 110, 033910 (2011) [ref. 34] | metadata | unverified |
| C-018 | Conca et al., J. Appl. Phys. 113, 213909 (2013) [ref. 35] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material was supplied in the PDF; no item referred to was missing. No raw data or fit tables exist publicly, so the Kittel and linewidth fits could not be re-run; recomputations used values read from the figures.
- References not opened beyond their bibliographic record, listed as unverified (C-009 to C-018): [6], [26], [27], [28], [31], [39], and [32]-[35] (damping benchmarks for Permalloy and CoFeB). No verdict rests on any of them. [29] and [30] were read at abstract level only.
- No sub-agent tool was available; all phases were run in one agent, so the Phase 7 check is not independent of the reasoning behind the review.
- Figures were inspected as rendered images at 100-250 dpi; values read from plots carry reading uncertainty of a few percent.
