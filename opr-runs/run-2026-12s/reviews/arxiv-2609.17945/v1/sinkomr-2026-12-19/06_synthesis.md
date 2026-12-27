# Review of "Magnetically coupled charge-transport crossover and giant negative magnetoresistance in iodine-incorporated Cr2Se3"

| | |
|---|---|
| Paper | arXiv:2609.17945v1 (16 Sep 2026), cond-mat.mtrl-sci |
| Notices on the paper | none found (the arXiv listing shows no journal reference, comment, withdrawal or replacement) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6); Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5), effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports one composition of CVT-grown Cr2Se3 crystals that contain iodine (EDS Cr:Se:I = 40:55:5), and measures its magnetization, resistivity, Hall effect, magnetoresistance, heat capacity, Raman spectra and ARPES, with a DFT calculation for the pristine host. The measurements that stand are plain observations: magnetic order below roughly 40-62 K with an easy c axis, a ≈ 1% susceptibility kink near 150-156 K, a broad resistivity minimum (a plateau from ≈ 125 to 215 K) followed by an 85% upturn on cooling, a large negative MR (−78 ± 2% at 25 K and 120 kOe, not saturated), a positive Hall slope at 150-200 K, and Raman and ARPES spectra that do not change visibly between 87/120 K and 250/230 K. What does not stand is the attribution to iodine and the stated significance: no pristine crystal and no iodine series are measured, T_N and the c-axis easy axis are those reported for pristine Cr2Se3, and the headline "tuning" claim (G-01) is not shown. The combined interpretation of the T* crossover (short-range correlations, disorder and channel redistribution) is worded more strongly in the abstract than the data and the paper's own text allow, and the third-harmonic evidence is not separated from Joule heating. The single most important reason is the missing control.

**In plain language.** The authors grew crystals of a chromium-selenium compound with some iodine in it and measured how it behaves magnetically and electrically. The measurements show a very large drop in electrical resistance when a strong magnetic field is applied at low temperature, and a gentle change in behaviour around 150 K. But they did not make the same crystals without iodine, so the paper cannot show that iodine caused anything it reports. Several of the explanations offered, such as patchy current flow and several kinds of carriers, are suggested rather than shown.

## 2. What the paper establishes

- **Iodine is present in the crystals** (A-04; EDS and XPS), at the level of a few atomic percent (A-05, composition semi-quantitative); the crystals are single-phase by laboratory XRD (A-02).
- **Magnetic order and anisotropy.** An ordered state with net antiferromagnetic interactions (θp = −92 ± 7 K for H//c, −66.4 ± 7 K for H//ab, giving μeff ≈ 4.2 μB per Cr by the review's calculation, B-04) and a c-axis easy axis (B-02) sets in between roughly 40 and 62 K (B-01 in the narrower form). A weak kink in χ(T) at 150 K (H//c) and 156 K (H//ab) is present in both directions (B-03).
- **Magnetoresistance.** A negative transverse MR of −78 ± 2% at 25 K and 120 kOe (H//c), still increasing in magnitude at the highest field (C-01), falling to −0.6% at 200 K (C-02), quadratic in field above T_N (F-02), and consistent with a strong coupling of the resistivity to the magnetic state (C-06). This is the paper's best-supported result, and it is a clean ratio measurement that does not depend on sample geometry.
- **Hall effect.** A positive, linear Hall slope at 150 and 200 K (C-07) and a clearly sublinear curve at 100 K (C-09).
- **Resistivity.** A broad minimum with an upturn of 85% from the plateau to 3 K (D-02).
- **Null results with stated limits.** No new or split Raman modes between ≈ 125 and 230 K (E-01) and no change of the occupied valence band between 87 and 250 K beyond broadening (E-02); the authors state what these cannot exclude.
- **Methods done well.** A directly defined MR (Eq. 3), antisymmetrised Hall data (Eq. 7), three thermal protocols and two orientations in the dc magnetization, hedged wording in the body, explicit statements of what Joule heating and the pristine-host DFT cannot show, and the iodine site being stated as unknown.

## 3. Main problems

### 3.1 Critical

#### I-1: The attribution of the properties to iodine, and the "tuning" claim, are untested (G-01, A-08, E-06)

All data come from one iodine-containing composition grown by CVT. No pristine crystal grown by the same route and no iodine series are measured (Methods, p. 2); the comparisons are with other laboratories' crystals. The properties that could signal a magnetic change are those of pristine Cr2Se3: T_N is stated to be "in close agreement with those reported for pristine Cr2Se3" (p. 4; [33] gives ≈ 60 K against the paper's 52 K), and the c-axis easy axis, which the paper credits to iodine ("iodine incorporation ... leading to out-of-plane magnetic anisotropy", E-06), is described in the abstract of [16] as the strong c-axis anisotropy of stoichiometric pristine crystals (C-003; contradicting E-06). The sources opened show a host that is very sensitive to composition: 1.5 at% Ti turns it from a bad metal into a semiconductor [C-001], and EDS cannot separate a Cr excess of the relevant size (A-05). Whether a kink near 150 K or a resistivity upturn exists in pristine crystals is not settled by the sources reached. The claim that the findings "demonstrate that anion incorporation provides an effective route to tuning" (G-01) needs a controlled variable, and none is varied; A-08 (the Discussion form of the same attribution) is Unsupported and E-06 (the specific anisotropy statement) is Contradicted by C-003. What would resolve it: the same measurements on a pristine crystal and on at least two iodine contents grown by the same route, with composition (EDS/WDS maps or ICP) and refined lattice parameters on each.

### 3.2 Major

#### I-2: The combined interpretation of the T* crossover outruns the data (F-01)

The resistivity "minimum" is a plateau about 90 K wide (0.54 ± 0.01 of ρ(3 K), 125-215 K; Fig. 5a), most of the upturn is below 100 K, and the temperatures the paper attributes to T* across probes span 135-162 K without a stated criterion or uncertainty (χ: 150/156 K; C_p: 156 K, which is not visible in Fig. 5b; ρ: 162 K; 3ω: ≈ 135 K). That supports a broad window in which several features lie, not a sharp coincidence; the coincidence the paper states (D-01) holds in that loose sense, and the paper says so ("the broad nature of both features", p. 6), but it cannot by itself carry the inference to a common magnetic cause. The abstract then states that the results "identify" the anomaly as a "magnetically coupled transport crossover arising from the interplay of short-range magnetic correlations, chemical disorder, and redistribution among competing conduction channels" (F-01); the text offers these as possible contributors, lists no measurement of short-range correlations (the paper says µSR and neutron scattering "will be required"), and does not distinguish disorder from magnetic scattering or channel redistribution. A magnetic origin of the upturn is plausible; the three-part interplay is not established. What would resolve it: neutron or µSR evidence above T_N, ρ(T) at 0 and 12 T, a stated criterion for T* with uncertainties from dρ/dT and d(χT)/dT, and a pristine control (I-1).

#### I-3: The third-harmonic and Hall evidence for multichannel, inhomogeneous transport is not separated from artefacts (C-10, D-04)

The third-harmonic voltage is shown in arbitrary units with no current dependence, phase or excitation amplitude; its minimum near 135 K lies where ρ(T) is flat (dρ/dT ≈ 0), which is where a Joule-heating signal is expected to have its minimum (the review's reasoning from the 3ω principle in [C-011]), and rises on both sides. The paper's own text says that Joule heating and contact nonlinearity "cannot be excluded" (p. 6); the abstract and the Discussion nevertheless use the signal as evidence for "spatially inhomogeneous transport" (D-04, C-10). The Hall nonlinearity is shown at one temperature below T* (100 K), with linear curves at 150 and 200 K and no two-band fit (C-09). What would resolve it: V(3ω) against current (I³ scaling) and phase at several temperatures, and a joint two-band fit of ρxx(H) and ρxy(H) at six or more temperatures.

## 4. Minor and cosmetic points

- **Structure and composition (A-03, A-05, A-06, A-07).** The cell a = 6.33 Å, c = 17.66 Å and R-3 are cited to a Cr2Te3 thin-film paper that contains no Cr2Se3 structure (C-002). EDS is quoted as 40:55:5 without an uncertainty. With the paper's own cell the (021) spacing is 0.271 nm, not the 0.31 ± 0.01 nm assigned (the (110) plane is 0.317 nm), and the three deviations (+1%, +4.7%, +14%) are not a uniform iodine-induced expansion. No refined lattice parameters are given.
- **Magnetism (B-01, B-05, B-06, B-07).** T_N is 52 K from dχ/dT, ≈ 55-62 K from ac susceptibility and ≈ 40 K from the heat capacity feature marked T_N (D-06); ESR (abstract) and the field dependence of T* are in an unsupplied supplement. The ac test excludes a spin glass at 55-62 K but does not cover the ZFC cusp at 31 K (H//c); S in the IRM fit is dimensionless and mislabelled in emu g^-1.
- **Transport (C-03, C-04, C-05, C-08, D-03).** The 5 K MR (−53%) is not explained by a 3-6% higher ρ(0) than at 25 K; the MR fit parameters and uncertainties are not reported and the model is outside its derived regime (C-006); weak localization is excluded by size, the chiral-anomaly test (current parallel to field) is described but not shown. The Hall carrier density quoted (1.43 × 10^22 cm^-3 at 200 K) differs from the plotted slope (2.4 × 10^22 cm^-3), and both are of order one carrier per Cr atom (C-08). The absolute resistivity "≈ 1 µΩ cm" is asserted without geometry or data and implies a mean free path of ≈ 150 nm (D-03). Fig. 5a is labelled ρ/ρ_min but normalised to ρ(3 K).
- **Heat capacity (D-05, D-06, D-07).** C_p is in arbitrary units to ≈ 180 K, the T* slope change is not visible, and the 1-2% field difference cannot yield a magnetic entropy.
- **Spectroscopy and calculation (E-03, E-04, E-05, E-07).** The DFT work is for pristine Cr2Se3 with a rigid shift and a non-magnetic "paramagnetic" state; it gives a semiconducting AFM state where the paper's own transport finds no insulating regime, and the nodal-line origin of the MR is proposed for a ferromagnetic configuration the sample does not have. The Elettra/second-crystal ARPES is not shown.
- **Interpretation and significance (F-03, F-04, F-05, G-02, G-03).** Short-range correlations are supported by χ and M(H) but not by the C_p or the unseen ESR. The CrSiTe3 neutron result is an analogy. The polaron scenario is untested, as the paper says. "Promising platform" has no tested function. The −78% is compared with "the initially reported" GMR material, cited to a 1992 paper (the original report is Baibich et al. 1988, [C-004]); in the paper's own definition the original report is about −50% at 2 T and 4.2 K, so the comparison is at six times the field.
- **Cosmetic.** The Raman range is 100-340 K in the text and 120-230 K in the caption; the MR fit range differs between text (5-100 K) and caption ("above 100 K"); no data or code availability statement.

## 5. Concerns raised at intake

Not applicable: no concerns were given (a standard review).

## 6. References

Opened in full: [33] (Ti-doped Cr2Se3, which reports the pristine host's T_N ≈ 60 K, bad-metal conduction and c-axis easy axis, and the MR conventions) and [28] (a Cr2Te3 thin-film study that does not contain the Cr2Se3 lattice parameters it is cited for). Opened at abstract level: [16], [21] with Baibich et al. (the original GMR report, not cited by the paper), [43], [15], [1], [45], [46] and the review's own benchmark sources. [16] supports the c-axis easy axis of pristine crystals; [15] reports a half-metal for the configuration where the paper's HSE06 result is semiconducting; [45] predicts positive MR below T_N in antiferromagnetic metals; [21] could not be checked for the claim it is cited for. Two of the 64 references were not found as printed ([4], [62]); one record ([25], HSE06) carries a correction notice whose reason was not read. Background references were checked at record level only.

## 7. Methods

Sound: four independent structural/chemical probes of the sample; a clean MR measurement with a clear definition; antisymmetrised Hall data; several thermal protocols and orientations in magnetometry; stated limits for the Raman, ARPES and Joule-heating statements. Gaps: no control crystal; geometry, thickness and absolute ρ missing; Hall analysis on three temperatures and one band; third harmonic without current dependence; heat capacity in arbitrary units; DFT of the wrong system for the claims drawn; no data availability statement; the supplement not supplied. Cross-technique tensions: the T_N and T* values differ between probes, and a hole density of ≈ 10^22 cm^-3 with ρ ≈ 1 µΩ cm sits next to ARPES spectra with no band at E_F (the paper notes the last point).

## 8. What would settle the open questions

1. **A pristine crystal and an iodine series grown the same way, measured with the same protocols, with composition and lattice parameters on each** (resolves I-1, and the pristine-comparison part of I-2). This is the smallest set that resolves the Critical finding.
2. Neutron/µSR evidence of short-range order above T_N; ρ(T) at 0 and 12 T; a stated criterion for T* with uncertainties (I-2).
3. V(3ω) against current and phase; a joint two-band fit with Hall data at six or more temperatures (I-3).
4. Absolute ρ(T) with geometry, thickness and contact layout on several crystals; C_p in absolute units (D-03, C-08, D-05).
5. The supplementary figures (ESR, T* field dependence, Raman fits) and the second-crystal ARPES.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: a second, broader anomaly near T* ≈ 150 K | established |
| C-01: −78% non-saturating negative MR at 25 K and 12 T | established |
| C-06: the MR shows strong coupling between transport and magnetic state | established |
| C-07: hole-like conduction at ≥ 150 K | established |
| C-10: nonlinear Hall plus third harmonic suggest multichannel, inhomogeneous transport | established in part |
| D-01: T* coincides with a shallow resistivity minimum | established (loose coincidence, as worded) |
| E-01: no symmetry-changing structural transition (Raman) | established |
| E-02: no major reconstruction of the occupied bands (ARPES) | established |
| F-01: a magnetically coupled crossover from short-range correlations, disorder and channel redistribution | established in part |
| G-01: anion incorporation is an effective route to tuning the properties | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single crystals of iodine-incorporated Cr2 Se3 were grown using standard CVT technique. | 1 | Supported | none | Medium |
| A-02 | The observed reflections can be indexed using the rhombohedral Cr2 Se3 structure, … | 1 | Supported | none | Medium |
| A-03 | crystallises in rhombohedral R-3 space group with lattice parameters a = 6.33 … | 1 | Partially Supported | Minor | Medium |
| A-04 | The XPS results confirm the presence of iodine in the sample. | 1 | Supported | none | Medium |
| A-05 | The observed atomic ratio was Cr : Se : I = 40 … | 2 | Partially Supported | Minor | Medium |
| A-06 | The measured lattice spacings are 0.30 ± 0.01, 0.31±0.01, and 0.36±0.01 nm … | 1 | Contradicted | Minor | Medium |
| A-07 | The estimated lattice spacing are slightly higher than the theoretical values which … | 2 | Unsupported | Minor | Medium |
| A-08 | Iodine incorporation into Cr2 Se3 modifies the coupled magnetic and electronic response … | 2 | Unsupported | Major | Medium |
| B-01 | Magnetization and electron spin resonance measurements reveal an antiferromagnetically ordered state below … | 1 | Partially Supported | Minor | Medium |
| B-02 | a higher χ value for H//c compared to H//ab confirms the sample … | 1 | Supported | none | High |
| B-03 | a second, broader anomaly emerges near T ∗ ≈ 150 K | 2 | Supported | none | Medium |
| B-04 | The extracted negative values (-92 ± 7 K for H//c and -66.4 … | 1 | Supported | none | Medium |
| B-05 | The absence of a change in the long-range transition temperature (TN ) … | 2 | Partially Supported | Minor | Medium |
| B-06 | the T ∗ anomaly is strongly suppressed under high magnetic fields (H … | 1 | Cannot Evaluate | Minor | High |
| B-07 | A relatively strong and broad peak with temperature-dependent position and intensity is … | 1 | Cannot Evaluate | Minor | High |
| C-01 | We observed a giant non-saturating negative magnetoresistance of −78% at 25 K … | 2 | Supported | none | High |
| C-02 | Above 25 K, the MR signal decreases as the temperature increases, reaching … | 1 | Supported | none | High |
| C-03 | At 5 K, this negative MR value reduces to −53% due to … | 1 | Unsupported | Minor | Medium |
| C-04 | We fitted our low-temperature data (5 - 100 K, excluding 50 K) … | 2 | Partially Supported | Minor | Medium |
| C-05 | Other possible mechanisms such as weak localization [47], chiral anomaly [48] or … | 2 | Partially Supported | Minor | Medium |
| C-06 | A large, non-saturating negative magnetoresistance reaching approximately -78% at 25 K and … | 2 | Supported | none | Medium |
| C-07 | Positive Hall slope at high temperatures (150 K - 200 K) suggests … | 2 | Supported | none | Medium |
| C-08 | At 200 K, the linear slope of the ρxy vs. H curve … | 2 | Contradicted | Minor | High |
| C-09 | At 100 K, ρxy exhibits sublinear character, with a change in slope … | 2 | Supported | none | Medium |
| C-10 | the nonlinear Hall response below T*, together with an anomaly in the … | 2 | Partially Supported | Major | Medium |
| D-01 | coinciding with a shallow minimum in the temperature-dependent resistivity that resembles a … | 2 | Supported | none | Medium |
| D-02 | below 162 K, it starts to increase with decreasing temperature, producing a … | 1 | Supported | none | High |
| D-03 | the absolute resistivity remains of the order of ≈ 1 µΩ cm, … | 2 | Unsupported | Minor | Medium |
| D-04 | A similar anomaly in the third-harmonic signal is consistent with the development … | 2 | Unsupported | Major | Medium |
| D-05 | a weaker change in the slope of the Cp (T ) curve … | 1 | Unsupported | Minor | Medium |
| D-06 | At 0 kOe, a distinct peak is observed near TN , confirming … | 1 | Partially Supported | Minor | Medium |
| D-07 | This reduction in heat capacity may indicate a ... suppression of magnetic … | 1 | Unsupported | Minor | Medium |
| E-01 | Temperature-dependent Raman spectroscopy reveals no symmetry-changing structural transition near T* | 1 | Supported | none | Medium |
| E-02 | angle resolved photoemission spectroscopy (ARPES) measurements show no major reconstruction of the … | 2 | Supported | none | Medium |
| E-03 | The AFM calculation reproduces the overall shape of the dominant dispersive feature … | 2 | Partially Supported | Minor | Medium |
| E-04 | Our DFT calculations reveal that the cAFM, FM, and PM phases of … | 2 | Unsupported | Minor | Medium |
| E-05 | the Dirac nodal line- like topological feature along the Γ − A … | 2 | Unsupported | Minor | Medium |
| E-06 | In our study, iodine incorporation induces lattice expansion and electronic doping, leading … | 2 | Contradicted | Major | Medium |
| E-07 | independent ARPES measurements performed at the DESY and Elettra beamlines on two … | 1 | Cannot Evaluate | Minor | High |
| F-01 | these results identify the high-temperature anomaly as a broad magnetically coupled transport … | 2 | Partially Supported | Major | Medium |
| F-02 | In the correlated paramagnetic regime, the approximately quadratic negative MR is consistent … | 1 | Supported | none | Medium |
| F-03 | This interpretation is supported by the nonlinear magnetic response above TN , … | 2 | Partially Supported | Minor | Medium |
| F-04 | The negative MR observed significantly above the long range magnetic transition temperature … | 1 | Partially Supported | Minor | Medium |
| F-05 | A magnetic-polaron scenario provides one possible microscopic connection between these short-range magnetic … | 2 | Unsupported | Minor | Medium |
| G-01 | These findings demonstrate that anion incorporation provides an effective route to tuning … | 3 | Unsupported | Critical | Medium |
| G-02 | establishing this system as a promising platform for investigating correlated transport and … | 1 | Unsupported | Minor | Medium |
| G-03 | which surpasses the magnitude observed in the initially reported giant magnetoresistance (GMR) … | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S.-J. Zhang et al. / doi:10.1021/acsami.1c18848 | full_text | confirmed |
| C-002 | D. M. Burn et al. / doi:10.1038/s41598-019-47265-7 | full_text | confirmed |
| C-003 | J. Wu et al. / doi:10.1088/1361-648x/abaeab | abstract | confirmed |
| C-004 | M. N. Baibich et al. / doi:10.1103/PhysRevLett.61.2472 | abstract | confirmed |
| C-005 | M. A. M. Gijs and M. Okada et al. / doi:10.1103/PhysRevB.46.2908 | abstract | confirmed |
| C-006 | R. P. Khosla and J. R. Fischer et al. / doi:10.1103/PhysRevB.2.4084 | abstract | confirmed |
| C-007 | Y. Guo et al. / doi:10.1103/PhysRevLett.113.157202 | abstract | confirmed |
| C-008 | Y. Gebredingle et al. / doi:10.1021/acsanm.2c01713 | abstract | confirmed |
| C-009 | H. Yamada and S. Takada et al. / doi:10.1143/JPSJ.34.51 | abstract | confirmed |
| C-010 | T. J. Williams et al. / doi:10.1103/PhysRevB.92.144404 | abstract | confirmed |
| C-011 | L. Lu et al. / doi:10.1063/1.1378340 | abstract | confirmed |
| C-012 | K. Binder and A. P. Young et al. / doi:10.1103/RevModPhys.58.801 | abstract | confirmed |
| C-013 | N. Nagaosa et al. / doi:10.1103/RevModPhys.82.1539 | abstract | confirmed |
| C-014 | P. Das et al. / doi:10.1103/PhysRevB.86.184425 | abstract | confirmed |
| C-015 | H. Shang et al. / doi:10.1103/physrevlett.134.066401 | metadata | unverified |
| C-016 | F. Zheng et al. / no identifier | none | unverified |
| C-017 | Y. Adachi et al. / doi:10.1016/j.jmmm.2006.10.637 | metadata | unverified |
| C-018 | J. Heyd et al. / doi:10.1063/1.1564060 | metadata | unverified |
| C-019 | Majumdar et al. / no identifier | metadata | unverified |
| C-020 | S. Foner et al. / no identifier | metadata | unverified |
| C-021 | Yosida (1957) (reference [41] et al. / no identifier | metadata | unverified |
| C-022 | Toyozawa (1962) (reference [42] et al. / no identifier | metadata | unverified |
| C-023 | C. Zapata et al. / doi:10.1088/1361-648x/ab2314 | metadata | unverified |
| C-024 | T. Kasuya and A. Yanase et al. / no identifier | none | unverified |

## Appendix C: Limits of this review

- The Supporting Information (Figs. S1-S3: field dependence of T*, ESR spectra, Raman fits) was not supplied and is not in the arXiv ancillary files; B-06 and B-07 are Cannot Evaluate and B-01, E-01 and F-03 are judged without it.
- Sources reached only at abstract level: [16], [21], Baibich et al., [43], [15], [1], [45], [46] and the benchmark sources C-011 to C-014. Ten further references named in the review (C-015 to C-024: [3], [4], [17], [25], [39], [40], [41], [42], [44], [62]) were checked at record level only or not found, and stay unverified. Statements that rest on them are marked Medium confidence at most. The full text of [16], needed to compare the pristine resistivity values and the presence or absence of a 150 K feature, could not be opened.
- References [4] and [62] could not be found as printed; the correction notice on [25] was not read. Background references were checked at record level only.
- Values read from plots (MR, Hall, ρ ratios, C_p, ac susceptibility, ARPES band top) carry the reading uncertainties given in `00_extraction.md`; the review's own calculations (d-spacings, carrier density, μeff, mean free path) are in the claim blocks.
- The review has no access to the authors' data; it cannot judge the number of crystals behind each measurement.
