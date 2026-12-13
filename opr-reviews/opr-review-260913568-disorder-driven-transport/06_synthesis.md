# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows 200 nm ZrN films by ion-beam-assisted sputtering and reports that nitrogen flow, power and deposition temperature tune them from superconducting (Tc up to ≈ 3.8 K) to strongly resistive. It says the low-temperature transport is 3D Mott variable-range hopping, that the Mott temperature T0 tracks sheet resistance while Tc does not, and that Hc2(T) departs from WHH and follows a power law giving µ0Hc2(0) ≈ 6.4 T and ξ ≈ 7 nm. The measurements shown hold up: the tuning with nitrogen (Fig. 1), the XRD and SEM trends (Figs. 2–3), the best linearisation in Fig. 5, the T0–R□ trend (Fig. 7), the lack of a Tc–T0 trend (Fig. 8), and the Hc2 fits (Fig. 4). The interpretation does not. The most important reason is in the paper's own numbers. Every fitted T0 (≈ 5 × 10⁻⁵ to ≈ 0.6 K) is orders of magnitude below the 15–50 K fitting window. Mott hopping requires the opposite (D-04), so the localization reading of T0 and the "decoupling" built on it are not established. Composition is never measured, so "disorder" cannot be separated from stoichiometry. The departure from WHH is not tested against Pauli limiting, which the data approach.

**In plain language.** The authors made thin films of a nitride superconductor and showed that adding nitrogen during growth makes them more resistive and eventually stops them superconducting. They interpret the resistance rise at low temperature as electrons hopping between trapped states. But the numbers they extract from that fit are far too small for hopping to be the explanation. The rise looks more like a small correction in a poor metal. Their explanation of why superconductivity ignores this parameter is a hypothesis, not a result.

## 2. What the paper establishes

- **Tuning by growth.** In the Fig. 1 series, more nitrogen lowers Tc from ≈ 2.9 K to below 0.05 K and strengthens the low-temperature upturn (B-01, F-01, narrower forms). Films are zero-resistance superconductors at low flow (C-01).
- **Structure.** All films shown are (111)-textured cubic ZrN with no other crystalline phase visible (B-03 narrower form, C-10). Column width falls from ≈ 34 to ≈ 21 nm as R□ rises from ≈ 50 to ≈ 1300 Ω/□ (B-07). The structure-zone reading of the SEM images is reasonable (B-09).
- **Empirical transport.** Over 15–50 K, ln R is closer to linear in T−1/4 than in T−1/2 or 1/T for the film of Fig. 5 (D-03). The fitted T0 rises steeply and consistently with R□ across 25 films (D-06). Tc of the superconducting films in Fig. 8 does not track T0 (E-01).
- **Hc2.** The Hc2(T) fits are reported accurately (C-03). The ξ arithmetic is correct (7.2, 5.5, 5.0 nm for the three extrapolations; C-07). The text discloses that the zero-temperature extrapolation depends on the model and is not anchored below 1.8 K. The 7 nm comparison with ref. 8 is accurately cited (C-08).
- **Background.** IBAS raised Tc in room-temperature TiN and NbN, as refs. 4 and 18 report (A-01).
- **Method description.** The growth process (chamber geometry, ion energy, current and power density, gas handling, pre-sputter steps) is described in enough detail to set up the same process.

## 3. Main problems

### 3.1 Critical

**The fitted T0 values contradict the Mott-VRH assignment (D-04, D-08 Critical; affects D-07, F-03).** From Fig. 5, Δ ln R / Δ T−1/4 ≈ 0.48 K^1/4, so T0 ≈ 0.05 K. Fig. 7 gives T0 ≈ 5 × 10⁻⁵ to ≈ 0.6 K, all fitted between 15 and 50 K. The Mott exponent (T0/T)^1/4 is then 0.03–0.45, and the hopping factor changes R by only ≈ 1–12 % across the window. Mott's derivation applies only where the hopping length exceeds the localization length, below the Mott temperature [C-009]. Here the implied hop is shorter than the localization length. The fitted T0 therefore cannot be read as a hopping energy or localization strength. Its rise with R□ is what any growing weak upturn gives. Disordered-metal quantum corrections (weak localization, electron–electron interaction) and granular-metal conduction give similar small upturns and are not tested. To resolve: a reduced-activation-energy analysis (d ln R/d ln T against T over 2–100 K), with quantum-correction fits and normal-state magnetoresistance.

**The Tc–T0 "decoupling" and its columnar explanation are not established (E-02, E-03 Critical; C-09 Major; E-04).** The null correlation in Fig. 8 is real as a description (E-01). But T0 is not a localization measure here (above). Tc clusters by power density, an uncontrolled covariate. And Fig. 1 shows Tc responding to the nitrogen flow that drives the upturn. The explanation is that pairing sits inside ≈ 25 nm columns because ξ ≈ 7 nm, while hopping is set by boundaries. No measurement supports it. ξ being shorter than a grain is a condition, not evidence of confinement. The film reaches zero resistance, so supercurrent crosses the boundaries. Field broadening (Fig. 4a) is generic to type-II films. To resolve: boundary-sensitive or local measurements (critical current against field and angle, local spectroscopy or composition across boundaries) on films with different column widths.

**"Disorder" is not separated from composition (F-02 Critical; B-12 Major; B-05).** Disorder is proxied by R□ (p. 2), and no N/Zr or O content is measured on any film. The main tuning parameter is the nitrogen supply to a reactive nitride, which is expected to change stoichiometry. The one cited ZrNx study read (ref. 19, abstract) reports mixed ZrN and α-ZrNx phases at high nitrogen fraction [C-008]. The claim that disorder is engineered "without chemical substitution" is therefore untested. To resolve: RBS/ERDA or calibrated XPS depth profiles across the series.

### 3.2 Major

**The departure from WHH is not tested against Pauli limiting; Hc2(0) and ξ are model-dependent (C-04, C-05, C-07).** Eq. 2 is the orbital-only WHH form. At 2.0 K the measured Hc2 is already ≈ 5 T. The weak-coupling Pauli limit for Tc ≈ 3.1 K is ≈ 5.7 T [C-010]. The orbital WHH extrapolation (10.9 T) is nearly twice that, and even 6.4 T exceeds it. Flattening below the orbital curve near Hp is what spin paramagnetism produces, and the WHH paper the authors cite (ref. 26) is, by its title, the one that adds spin and spin–orbit terms (full text not reached [C-004]). The abstract gives 6.4 T and 7 nm without the model caveat stated in the text; the values come from one film, with data only down to T/Tc ≈ 0.65, and the 9.8 T data are not shown (C-06). To resolve: a WHH fit with Maki α and λso, and Hc2(T) to T/Tc ≲ 0.3 on more than one film.

**Structural and resistance statements are stronger than the data (B-01, B-03).** The abstract says XRD shows "no measurable change", yet the text reports a (111) shift and a (200) intensity change, and nothing is quantified (B-03). No absolute R□ is given for the Fig. 1 films. Across power series, the highest-R□ films (2.41 W cm−2) have the highest Tc (Figs. 7–8), so "higher R□, lower Tc" holds only within a series (B-01).

**The localization regime and platform claims are narrower than stated (D-07, D-08, F-01, F-03).** Tuning from superconducting to strongly resistive is shown. A diverging insulating state is not: the 6 sccm film flattens below ≈ 0.05 K, with no excitation check. "Confirms disorder-driven localization" and "establish" overstate what Figs. 5–7 can carry.

## 4. Minor and cosmetic points

- Power density: 3.18–4.82 W cm−2 in the text, 2.41–4.82 in Table I, and a 4.39 W cm−2 series only in Fig. 8 (A-03).
- Deposition temperature: Table I says 300–500 °C, but the text uses room temperature and 250 °C (A-05). Fig. 6 panels are unlabelled and "ZrN15" is undefined (B-10, D-05).
- "Almost three orders of magnitude in sheet resistance" against ≈ 1.4 decades in the figures (B-06).
- Fit window 15–50 K (text) vs 5–50 K (Fig. 7 caption). T0 endpoints 10⁻⁵–10⁻¹ K (text) vs ≈ 5 × 10⁻⁵–0.6 K (Fig. 7) (D-07).
- Figs. 7 and 8 cannot be matched sample by sample, and Fig. 7 does not mark superconducting films (D-09, E-05).
- The boundary-scattering reading of Fig. 3d does not account for a 25-fold R□ change from a 1.6-fold width change (B-08). The lattice-spacing increase is not shown to come from disorder (B-04, B-05).
- The type-I inference from the poor parabolic fit is a non sequitur (C-02).
- The IBAS texture claim is not supported by ref. 4, which finds no structural difference for TiN at the same ion settings (A-02).
- High-temperature and crossover regimes are described without data (D-01, D-02). The application prospect is unsupported (F-04).
- No uncertainties anywhere; no Tc criterion; no R□ conversion, contact or excitation details; no data statement.
- References: refs. 30–36 are listed but never cited; refs. 1/22 and 19/20 are duplicates; "Anders, 2009" vs 2010 in the list, and ref. 23's record carries an erratum the paper does not mention; "l1 ocalization" typo (p. 5).

## 6. References

All 34 distinct references match their bibliographic records (scripts/verify_citations.py). No retraction or expression of concern was found; ref. 23 has an erratum on its record.

- Ref. 4 (full text): supports the Tc increase for room-temperature IBAS TiN, but reports no structural difference between IBAS and conventional sputtering at the same ion settings. It supports in part (ref_4.md).
- Ref. 18 (full text, arXiv version): supports the NbN Tc increase; it mentions texture only in passing. It supports in part (ref_18.md).
- Ref. 8 (abstract): supports the 7 nm comparison. It reports the same 6.40 T critical field for ZrN with Tc up to 7.32 K (ref_8.md).
- Ref. 28 (abstract): supports in part the deposition-temperature trend, in MBE ZrN and via optical response (ref_28.md).
- Ref. 19 (abstract): supports in part nitrogen-rich, less crystalline ZrNx. It attributes the change to mixed phases, which bears on the "no chemical substitution" reading (ref_19.md).
- Could not be read beyond the record: refs. 26 and 27 (WHH, APS paywall), ref. 29 (closed), ref. 23, refs. 1 and 21.

## 7. Methods

- Growth (Topic 1): described in useful detail, but the varied parameters are reported inconsistently, and there is no per-film table.
- Structure and composition (Topic 2): clear qualitative XRD and SEM. Nothing is quantified and composition is not measured.
- Transport (Topic 3): contact, R□ conversion and excitation are not reported. Zero resistance is shown.
- Hopping analysis (Topic 4): the empirical linearisation is fine. The T0 values place every film outside the Mott regime (decisive gap).
- Hc2 analysis (Topic 5): the fits are shown and the model dependence is disclosed in the text. There is no Pauli-limit comparison, only one film, and no low-T anchoring.
- Consistency and statistics (Topic 6): the Fig. 7 and Fig. 8 sample sets do not match. Range statements are inflated, and no uncertainties or correlation statistics are given.
- Availability (Topic 7): no data statement, and the 9.8 T data are not shown.

## 8. What would settle the open questions

1. A reduced-activation-energy analysis, w = d ln R/d ln T over 2–100 K, of representative films, with weak-localization and interaction fits and normal-state magnetoresistance. This decides whether any film is in a hopping regime (D-04, D-07, D-08, E-02).
2. N/Zr and O composition across the series (RBS/ERDA or calibrated XPS). This decides whether "disorder" or chemistry is the control parameter (B-12, F-02, B-05).
3. Hc2(T) down to T/Tc ≲ 0.3 (dilution refrigerator) on two or more films, fitted with WHH including Maki α and λso, and the 9.8 T data (C-04, C-05, C-07, C-06).
4. A per-film table of power, flow (with units), deposition temperature, R□ (with temperature and conversion), Tc (with criterion), T0 (with window) and column width, linking Figs. 1–8 (A-03, A-05, B-06, D-09, E-05).
5. A boundary-sensitive test of the columnar picture: Jc(H, angle), or local spectroscopy or composition at boundaries, on films with different column widths (C-09, E-03).
6. Quantified XRD (peak positions against an internal standard, FWHM, rocking curves) (B-03, B-04).

Smallest set that would resolve the Critical findings: items 1, 2 and 5 (item 1 for D-04, D-08 and the localization half of E-02; item 5 for E-03; item 2 for F-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: N2 flow raises R□, suppresses Tc, non-metallic conduction | established in part |
| B-03: XRD shows no measurable change | established in part |
| B-07: Column width falls with R□ | established |
| C-03: Fit qualities and n = 3.47 | established |
| C-04: Hc2 not described by BCS nor WHH | established in part |
| C-05: Free-exponent law, µ0Hc2(0) ≈ 6.4 T | established in part |
| C-07: ξ(0) ≈ 7 nm | established in part |
| D-04: Low-T transport is 3D Mott VRH | contradicted |
| D-06: T0 rises monotonically with R□ | established |
| D-07: T0 spans four decades, tunable localization | established in part |
| D-08: T0 scaling confirms disorder-driven localization | not established |
| E-01: No dependence of Tc on T0 | established |
| E-02: Superconductivity decoupled from localization | not established |
| E-03: Pairing in columns, hopping at boundaries | not established |
| F-01: Tuning from metallic/superconducting to insulating | established in part |
| F-02: Disorder engineered without chemical substitution | not established |
| F-03: Broadly tunable platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IBAS raised Tc of RT NbN and TiN | 1 | Supported | none | High |
| A-02 | IBAS enhances texture in NbN and TiN | 1 | Partially Supported | Minor | High |
| A-03 | Power density 3.18–4.82 W cm−2 | 1 | Contradicted | Minor | High |
| A-04 | All films 200 nm thick | 1 | Supported | none | Medium |
| A-05 | Deposition temperatures | 1 | Contradicted | Minor | High |
| B-01 | N2 flow raises R□, lowers Tc, non-metallic | 1 | Partially Supported | Major | Medium |
| B-02 | Consistent with nitride literature | 1 | Cannot Evaluate | Minor | Low |
| B-03 | XRD: no measurable change | 1 | Partially Supported | Major | High |
| B-04 | (111) shift; (200) intensity | 1 | Partially Supported | Minor | Medium |
| B-05 | Larger spacing = structural disorder | 1 | Partially Supported | Minor | Medium |
| B-06 | Almost three decades in R□ | 1 | Contradicted | Minor | High |
| B-07 | Column width falls linearly with R□ | 2 | Supported | none | Medium |
| B-08 | Grain-boundary-limited scattering | 2 | Unsupported | Minor | Medium |
| B-09 | Structure-zone classification | 1 | Supported | none | Medium |
| B-10 | VRH window vs deposition temperature | 1 | Unsupported | Minor | Medium |
| B-11 | Heating reduces disorder | 1 | Partially Supported | Minor | Medium |
| B-12 | Disorder is the control parameter | 2 | Unsupported | Major | Medium |
| C-01 | Field suppresses and broadens transition | 1 | Supported | none | High |
| C-02 | Parabolic failure → not type-I | 1 | Partially Supported | Minor | High |
| C-03 | R² values and n = 3.47 | 2 | Supported | none | Medium |
| C-04 | Not described by BCS nor WHH | 2 | Partially Supported | Major | Medium |
| C-05 | Free exponent, Hc2(0) ≈ 6.4 T | 2 | Partially Supported | Major | High |
| C-06 | 9.8 T repeat similar | 1 | Unsupported | Minor | High |
| C-07 | ξ(0) ≈ 7 nm | 1 | Partially Supported | Major | High |
| C-08 | Agrees with 7 nm in ref. 8 | 1 | Supported | none | Medium |
| C-09 | ξ ≪ column width → SC within columns | 2 | Unsupported | Major | Medium |
| C-10 | (111) texture and type-II behaviour | 1 | Supported | none | Medium |
| D-01 | Disordered metal at 150–250 K | 1 | Unsupported | Minor | Medium |
| D-02 | Crossover 150–50 K | 2 | Unsupported | Minor | Medium |
| D-03 | Most linear in T−1/4 | 1 | Supported | none | Medium |
| D-04 | 3D Mott VRH below 50 K | 2 | Contradicted | Critical | High |
| D-05 | VRH most pronounced at RT growth | 1 | Unsupported | Minor | Medium |
| D-06 | T0 rises monotonically with R□ | 1 | Supported | none | Medium |
| D-07 | T0 spans four decades | 2 | Partially Supported | Major | High |
| D-08 | Confirms disorder-driven localization | 2 | Unsupported | Critical | High |
| D-09 | SC samples on the same trend | 2 | Unsupported | Minor | High |
| E-01 | No Tc dependence on T0 | 1 | Supported | none | Medium |
| E-02 | Decoupling of SC and localization | 2 | Unsupported | Critical | Medium |
| E-03 | Pairing in columns, hopping at boundaries | 2 | Unsupported | Critical | Medium |
| E-04 | Field broadening fits granular picture | 2 | Unsupported | Minor | Medium |
| E-05 | T0–disorder correlation vs Tc | 1 | Partially Supported | Minor | High |
| F-01 | Tuning metallic/SC to insulating | 2 | Partially Supported | Major | Medium |
| F-02 | Disorder without chemical substitution | 2 | Unsupported | Critical | Medium |
| F-03 | Broadly tunable platform | 2 | Partially Supported | Major | Medium |
| F-04 | CMOS-compatible applications | 1 | Unsupported | Minor | High |
| F-05 | Insight into the role of disorder | 1 | Partially Supported | Minor | Medium |

Counts: 11 Supported, 15 Partially Supported, 15 Unsupported, 4 Contradicted, 1 Cannot Evaluate (46 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Draher et al., Sci. Rep. 13, 6315 (2023) (paper ref. 4) | full_text | confirmed |
| C-002 | Polakovic et al., APL Mater. 6, 076107 (2018) (ref. 18) | full_text | confirmed |
| C-003 | Potjan et al., APL 123, 172602 (2023) (ref. 8) | abstract | confirmed |
| C-004 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) (ref. 26) | metadata | unverified |
| C-005 | Helfand, Werthamer, Phys. Rev. 147, 288 (1966) (ref. 27) | metadata | unverified |
| C-006 | May et al., AIP Adv. 14, 125327 (2024) (ref. 28) | abstract | confirmed |
| C-007 | Chen et al., Sci. Bull. 68, 674 (2023) (ref. 29) | metadata | unverified |
| C-008 | Liang and Dai, Scanning 2023, 3604077 (ref. 19) | abstract | confirmed |
| C-009 | Bosisio et al., arXiv:1403.7475 (VRH regime) | full_text | confirmed |
| C-010 | Chow et al., arXiv:2204.12606 (Pauli limit) | full_text | confirmed |
| C-011 | Anders, Thin Solid Films 518, 4087 (2010) (ref. 23) | metadata | unverified |
| C-012 | Pilloud et al., Surf. Coat. Technol. 174–175, 338 (2003) (ref. 1) | metadata | unverified |
| C-013 | Patsalas and Logothetidis, JAP 90, 4725 (2001) (ref. 21) | metadata | unverified |

## Citation verification

Partial. Seven sources were opened and confirmed (four in full text, three from abstracts only). Six remain unverified at metadata level: refs. 26 and 27 (the WHH papers), ref. 29, ref. 23 and refs. 1 and 21. No verdict of Contradicted rests on an unverified source. The statements resting on unverified sources are these: the remark that ref. 26 is, by its title, the WHH paper with spin terms (C-04; supporting only); B-02 (Cannot Evaluate); B-09 (Supported on the images); B-11 (ref. 29 part).

## Appendix C: Limits of this review

- No supplementary material exists or was supplied. There is no data statement, and the 9.8 T measurements and full-range R(T) curves are not shown.
- The APS full texts of the WHH papers (refs. 26, 27) returned HTTP 403. Ref. 29 is closed access. Ref. 8, ref. 19 and ref. 28 were read as abstracts only, because publisher PDFs returned bot-challenge pages and repository hosts (OSTI, PMC, Hindawi) were not reachable from this session.
- Values read from figures (Tc, T0, slopes, column widths) are estimates from 100–250 dpi renderings.
- The ad hoc checklist items P-43, P-44 and P-46 rest on unverified judgement (no benchmark source opened).
- The run used a single agent; no sub-agent tool was available, so Phase 7 was not done in a fresh context.
