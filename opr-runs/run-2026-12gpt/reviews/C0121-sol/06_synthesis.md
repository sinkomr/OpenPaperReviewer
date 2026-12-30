# Review of "Identifying Contributions to the Superconducting Diode Effect through Nonreciprocal Superconducting Properties"

| | |
|---|---|
| Paper | [arXiv:2611.10669v1](https://arxiv.org/abs/2611.10669v1), 7 November 2026 |
| Notices on the paper | none found on the version listing |
| Review | standard, 2026-12-30 UTC |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model for Phases 0–6 | gpt-6.2-sol (gpt-6.2-sol), effort: medium |
| Phase 7 | gpt-6.2-sol, effort: medium, separate context |
| Tool | Codex CLI 0.180.0 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The [Nb/V/Ta]₄₀ wire shows direction-dependent current, field and temperature thresholds under bias. A sharp difference between opposite critical currents moves with the high-field resistive boundary and shrinks with slight tilt. The most consequential inference concerns the **physical origin of the angular components**. Adding and subtracting signals at opposite tilts separates even and odd responses exactly. More than one physical process can contribute to each. The evidence supports a sensitive alignment test, while the abstract's separation of vortex and parallel responses, registration of all three measurements and specificity to unconventional states require further controls. The comparison to orbital pairing experiments holds at the level of qualitative resemblance. The paper explicitly leaves the high-field state open in its conclusion.

**In plain language.** This wire can carry more current in one direction than the other before its resistance rises. A very small change in the direction of the magnetic field can make the largest difference almost disappear. The experiment gives a practical way to check how much the angle matters. It still leaves several explanations for what moves inside the wire.

## 2. What the paper establishes

**Directional transport.** In a nominal 120 nm stack patterned into a 30 µm wire, the same nominal half-normal resistance rule defines each transition. This common choice makes a comparison possible. The polarity differences are visible on three types of sweep. Examples include about −12 mT in field at the chosen parallel angle, +8.6 kA/cm² at 3 K and 0.50 T in current density, and +38 mK at 0.40 T in temperature. These examples use different operating points. Graphical reading tolerances are about 1 mT, 0.4 kA/cm² and 2 mK, respectively. Figures 1d, 2c and 3b establish a finite-bias transport result. The smaller-drive S10 trace lies within a few mK of zero. The finite-bias qualification on p5 is important. (A-01–A-03, C-01–C-02, E-01, E-05–E-08)

**Two visible field scales.** Figure 2 separates a broad inner signal with a reversal on the order of 0.3 T from sharp outer peaks whose field moves rapidly with temperature. The positive peak at 3 K is roughly triple the inner contrast. The inner scale moves comparatively little where the two regimes can be resolved. Fig. S9 directly tests the effect of tilting the field on this current difference. A half-degree rotation at 0.50 T adds about 4.36 mT normal to the film. (D-01, D-03–D-04, D-09–D-12)

![Current surfaces and polarity contrast](figures/current.png)

*The narrow extrema in panel c move along the outer band in panel d. Compare the derivative units in b with a. From Fig. 2, Iijima et al., arXiv:2611.10669v1, cropped at 300 dpi with the caption removed. The preprint lists the arXiv distribution licence.*

**Angular structure.** The lower-bias field has a prominent parallel cusp. At high drive the even contrast concentrates near alignment and the odd one has long tails. The direct angle pairs reproduce the spline features. Shifting the assumed origin by 0.2° in either direction preserves the two shapes. Reversing current broadly exchanges signs. These cross-checks address smoothing and sign handling. (B-01, B-06, C-02–C-05, C-07–C-09, C-13)

**Layered comparison.** The sharp parallel enhancement and the sequence of current features have qualitative precedents in the angular data of Wan et al. and a layered calculation by Nakamura et al. The orbital pairing report exists. The observations leave the microscopic assignment open, as pp5–6 recognize. (F-06, F-07, F-18, C-045, C-047)

## 3. Main problems

### 3.1 Critical

No headline claim loses every defensible form.

### 3.2 Major

#### I-1: The transport maximum gives an operational zero (B-08)

At 1.8 K and 1.4 T the S2 scan peaks at a rotator reading of 99.59°. The flanks show a loss of roughly a quarter over about a tenth of a degree. That measures sensitivity. Establishing the distance of this maximum from the physical film plane requires an independent reference. A fixed normal offset can change the maximizing angle with field. So can different entry barriers for the two current directions. The opposing polarities in S3 help localize the peak but give no independent absolute calibration at the claimed precision.

The distinction matters in field units. At 0.50 T, 0.1° corresponds to 0.87 mT. Hou et al. observed apparent polarity reversal after a 0.01° change at 2 T. Supplemental Note 2 shows the reversal. Note 4 tracks a compensating field over multiple setpoints. That procedure can separate an angular offset from a residual additive field. Report the fit for this stack, with repeated approaches from either side and each relevant bias. Check it against an independent normal-field reading. [C-009, Methods Topic 3]

#### I-2: Tilt symmetry does not uniquely identify the source (C-10, C-11, C-12, D-13)

For D(θ) equal to the difference between positive and negative critical-field magnitudes at a fixed current, the even curve is the half-sum at opposite tilts. The odd curve is the half-difference. The average preserves everything invariant under reversal of the normal component. For example, at a fixed current, a term proportional to B∥ |B⊥| is even in tilt and odd under full field reversal. Normal vortices can therefore modify the even response. The odd channel can include a normal-field-dependent voltage admixture. Current reversal disfavors a simple current-independent offset but leaves nonlinear alternatives. The origin test in S6 changes the even center by roughly 2–3 mT while keeping its shape.

![Total, fit and parity components](figures/tilt.png)

![Direct point decomposition for two current directions](figures/pairs.png)

*The total trough near +1° in Fig. 1d and the red and orange odd extrema in S5 are different quantities. The latter are about 3° and 2° from the chosen origin. From Figs. 1d and S5, Iijima et al., arXiv:2611.10669v1, cropped at 300 dpi. Colors and axes retained.*

There is a second step from a **field** asymmetry at 1.8 K and 0.95Jc to a **current** asymmetry near 3 K. At nominal zero tilt, a response strictly odd in a perfectly nulled perpendicular field would vanish. The observed residual challenges that simple scenario. A model with residual perpendicular flux, a nonmonotonic barrier response and a moving resistive edge can also be sensitive to tilt. The few-oersted comparison uses the normal projection in the example of Hou et al. At 0.30 T the normal projection for just 0.1° is already about 5.2 Oe in vacuum. Transferring a normal-field benchmark directly to the full applied field obscures that comparison. Distinct transport features also need not come from distinct physical sources. (F-03, F-04, F-16, C-009, C-046)

![Tilted scans compared with nominal alignment](figures/rotation.png)

*At the outer black peaks both signs of a half-degree tilt give much smaller sampled values. The inner contrast also changes. From Fig. S9, Iijima et al., arXiv:2611.10669v1, cropped at 300 dpi.*

Repeat the tilt series for current and field at matched bias and temperature, with independent normal-field compensation. Track the boundary of each branch under tilt. Compare the measured even and odd pieces with the predicted voltage or threshold change from a separate vortex diagnostic. Until then, report the protocol as a check on tilt sensitivity and give the residual at nominal alignment.

#### I-3: The three sweeps sample different parts of the boundary (E-03, E-04)

Page 5 compares Fig. 3 with the full map in Fig. 2d. Its inner and outer bands support a qualitative correspondence with Fig. 3. The weak-drive check in S10 supports a bias-dependent shift. The stronger inference on p5 that both sweeps capture the same response needs a comparison along the fixed-current path. The positive temperature difference is largest near +0.4 T. The 3 K current difference peaks near +0.5 T. The peak separation alone cannot decide how closely these sweeps track one another. Fig. 3 follows a variable temperature at fixed current. A single horizontal row of Fig. 2d cannot test that path. The field scan at 1.8 K and 0.95Jc gives a different slice again. If the reference is the zero-field critical density, its drive is about 266 kA/cm² against 55.6 kA/cm² for Fig. 3. The field measurement varies angle and reverses field. A repeated field sequence of sign changes in the critical-field contrast at the other two probes’ coordinates remains unshown.

![Temperature crossings and their difference](figures/temperature.png)

*Follow the changing temperature in a when comparing b with the map in Fig. 2d. From Fig. 3, Iijima et al., arXiv:2611.10669v1, cropped at 300 dpi.*

A common boundary predicts a local relation wherever the slope is nonzero. At matched B and drive, ΔT ≈ −ΔJ/(∂Javg/∂T). Its sign can agree by construction, and its amplitude depends on slope. Interpolate both current branches to predict the measured temperature crossings, with finite-step bounds. Measure the corresponding field branches with the same drive and test the joint field and current reversal relation. A joint surface would give the claimed correspondence a quantitative test. (Methods Topics 1–2, C-034)

#### I-4: The midpoint lacks specificity to unconventional pairing (F-09)

All three observables measure a resistive crossing. A directional correction to resistance proportional to JxBy with a field-dependent coefficient can shift the crossing in all three directions. Transport asymmetry alone therefore supplies limited discrimination among mechanisms. A conventional screening response in C-009 and the through-thickness orbital mechanism in C-046 illustrate the ambiguity. The cusp at 1.8 K is an informative comparison to C-047, where other angular symmetry and phase information accompanies the cusp. C-049 adds a thermodynamic comparison in bulk. The present paper's p6 caution about the high-field state accurately reflects the available evidence. Extend that qualification to the abstract. A direct test would register the contrasts against an independently identified superconducting state and a control region of the same device.

## 4. Minor and cosmetic points

- On p4, use the restriction to resolved temperatures from the conclusion on p5. At 3.4 K the current reaches zero near 0.3 T in Figs. 2a and S7. The S8 legend ends at 3.2 K. Opposite signs before the loss of current would establish the warmest reversal. (D-06, D-09)
- Specify the model challenged by S9. Both tilt signs suppress the peak, which challenges simple odd rectification at exact alignment. A residual field could place the central reading near the maximum of a peaked vortex response. The authors acknowledge vortex alternatives on pp5–6. (F-05)

- Specify the perpendicular slope and temperature window for ξ. The extrapolation gives about 13 nm. Use an absolute value for the linear normal term over signed angles. Show residuals and joint constraints for x and both intercepts. (A-07, A-09–A-11)
- Compare normalized curves across temperatures with common endpoints. The gray extrapolation highlights a central excess. Increased confinement requires an independent test, since competing pair-breaking limits can also modify angular curvature. (B-02, B-03, B-05, C-041)
- Give the two losses in S2 separately. Correct the odd peak on p4 to match S5 and the SM discussion around 2–3°. (B-07, C-06)
- Show the reverse-current derivative and the scatter of inner amplitudes. Quote paired reversal and slope locations with uncertainties. S8 needs its upper-temperature label clarified. (D-02, D-05, D-08, D-14)
- Check Fig. 2b's area unit. The 3 K drop of about 190 kA/cm² over 0.75 T implies a mean slope magnitude of about 2.5 GA/m²/T. Values of a few on the axis labeled GA/cm²/T miss that scale by a factor of 10,000. The locations of extrema survive a constant rescaling. (D-15)
- The 55.6 kA/cm² path intersects the sharp feature at some fields. Give its whole trajectory. A stationary current-dependent branch is sufficient for a skewed boundary in the cited theory. Kinetic disequilibrium would require further evidence. (E-02, F-15)
- A periodic design does not constrain the entire superfluid density profile. The sign argument for a fixed barrier is useful within its assumptions. (F-02, F-04)
- Pair momentum remains a possible interpretation. The repeat distance is 3 nm and nominal stack thickness is 120 nm. Substituting one for the other changes the thin-film estimate fortyfold. Neither substitution derives the 0.3 T crossing. (F-08, F-13)

## 6. References

The strongest direct precedents are the compensation measurements of Hou et al. (C-009), the angular interpolation of Matsuoka et al. (C-041) and the layered comparison of Wan et al. (C-047). The first supports a calibration principle. The second also allows competing limiting processes. The third concerns an angular field enhancement in a different material with additional state diagnostics. C-042 supplies the discrete parity check.

C-004 confirms a previous sign reversal at abstract level. C-033 and C-034 establish intrinsic possibilities under their model conditions. C-045 predicts distinct regimes even in a bilayer. C-046 illustrates a depth-dependent orbital response. The historical exchange theory C-043 supplies a precedent for finite momentum, with a different physical driver. C-048 independently supports the spacing estimate and C-049 gives a later thermodynamic comparison. C-026 is a background review of superconducting logic and memory. The publisher’s abstract confirms the subject. The source table now gives the complete journal name. The specific textbook passages in C-001 and historical text in C-044 remain unverified. The record batch flagged corrections for background references 11, 23 and 24. No verdict depends on their content.

## 7. Methods

1. Nominal layer sequence and geometry support polarity and unit conversion. A device map and current reference would clarify matching. (Topic 1)
2. A common resistance criterion, both temperature polarities and a low-drive comparison help distinguish transport shifts. Different crossing rules and unknown sweep grids limit comparisons. (Topic 2)
3. Direct mirrored pairs and shifted origins make the angular result robust to two processing choices. Absolute alignment needs a separate calibration. (Topic 3)
4. Restricted fit windows expose a shape change while leaving the weights correlated with extrapolated endpoints. (Topic 4)
5. Positive and negative series and a temperature map expose the moving peak. At 4 GA m⁻² T⁻¹, shifting a threshold by 20 mT gives 8 kA/cm², comparable to the peak. This sets a useful registration scale. (Topic 5)
6. The supplement covers all named figures. Replots share input sweeps. Independent sample counts and paired errors remain unspecified. (Topic 6)

## 8. What would settle the open questions

1. Independently null the perpendicular field at each working point. Measure the actual vortex response during matched sign and tilt scans. Test whether that measurement predicts both components, including the remaining central signal. This would resolve the main ambiguity in the title and abstract. (I-1, I-2)
2. Release the paired raw transitions, normalizations, time order and threshold grids. Reconstruct signed current, field and temperature contours. Repeat the warmest sweeps and resolve the edge peaks with a finer grid under both tilt signs. (I-3, D-06)
3. Test any high-field state assignment with an independent phase-sensitive or thermodynamic observable. Compare controlled period and total-thickness series under matched conditions. (I-4)

There is no Critical finding requiring a minimum corrective experiment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-08: Directional differences in all three midpoint measurements | established |
| C-11: Separation of misalignment-induced vortex and parallel responses | established in part |
| D-10: Sharp enhancement by the finite-drive critical field | established |
| C-12: Protocol for evaluating vortex contributions | established in part |
| F-09: Complementary probes of unconventional states | established in part |
| F-06: Similar phenomenology in layered systems | established |
| E-04: Common region probed by all three cuts | established in part |
| D-09: Weak temperature dependence where resolved | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nominal fabrication | 1 | Supported | none | Medium |
| A-02 | Stack inversion | 1 | Supported | none | High |
| A-03 | Operational midpoint | 1 | Supported | none | High |
| A-04 | Local square root | 1 | Supported | none | High |
| A-05 | Departure on cooling | 2 | Supported | none | High |
| A-06 | Zero intercept | 2 | Supported | none | Medium |
| A-07 | Coherence scale | 2 | Partially Supported | Minor | Medium |
| A-08 | Smooth anisotropic limit | 1 | Supported | none | High |
| A-09 | Signed angular variable | 1 | Partially Supported | Minor | High |
| A-10 | Inner weight | 2 | Partially Supported | Minor | Medium |
| A-11 | Outer weight | 2 | Partially Supported | Minor | Medium |
| A-12 | Field convention | 1 | Supported | none | High |
| B-01 | Angular maximum | 1 | Supported | none | High |
| B-02 | Reference for sharpness | 2 | Partially Supported | Minor | Medium |
| B-03 | Temperature comparison | 1 | Partially Supported | Minor | Medium |
| B-04 | Near-transition description | 2 | Supported | none | Medium |
| B-05 | Enhanced confinement | 2 | Unsupported | Minor | Medium |
| B-06 | Current maximum | 1 | Supported | none | High |
| B-07 | Loss either side | 2 | Partially Supported | Minor | High |
| B-08 | Absolute plane calibration | 2 | Unsupported | Major | High |
| B-09 | Alignment precedent | 2 | Supported | none | High |
| C-01 | Sign-dependent crossings | 2 | Supported | none | High |
| C-02 | Overall inversion | 2 | Supported | none | High |
| C-03 | Parity identity | 1 | Supported | none | High |
| C-04 | Even extremum | 2 | Supported | none | High |
| C-05 | Comparable angular ranges | 2 | Supported | none | Medium |
| C-06 | Odd extremum | 2 | Contradicted | Minor | High |
| C-07 | Odd tails | 2 | Supported | none | High |
| C-08 | Origin stress test | 2 | Supported | none | High |
| C-09 | Conditional evenness | 2 | Supported | none | High |
| C-10 | Odd origin | 2 | Partially Supported | Major | High |
| C-11 | Separation of sources | 2 | Partially Supported | Major | High |
| C-12 | Protocol scope | 2 | Partially Supported | Major | High |
| C-13 | Direct pairs | 2 | Supported | none | High |
| D-01 | Slope change | 2 | Supported | none | High |
| D-02 | Reverse branch | 2 | Partially Supported | Minor | Medium |
| D-03 | Outer derivative | 2 | Supported | none | High |
| D-04 | Broad contrast | 2 | Supported | none | High |
| D-05 | Amplitude range | 2 | Partially Supported | Minor | Medium |
| D-06 | Universal reversal | 2 | Partially Supported | Minor | High |
| D-07 | Earlier observation | 2 | Supported | none | Medium |
| D-08 | Coincidence | 2 | Partially Supported | Minor | Medium |
| D-09 | Resolved scale | 2 | Supported | none | Medium |
| D-10 | Narrow outer contrast | 2 | Supported | none | High |
| D-11 | Tilt suppression | 2 | Supported | none | Medium |
| D-12 | Field projection | 1 | Supported | none | High |
| D-13 | Distinct mechanisms | 2 | Unsupported | Major | High |
| D-14 | Temperature legend | 1 | Contradicted | Cosmetic | High |
| D-15 | Derivative units | 2 | Contradicted | Minor | High |
| E-01 | Temperature polarity signal | 2 | Supported | none | High |
| E-02 | Location of fixed drive | 2 | Partially Supported | Minor | Medium |
| E-03 | Sign sequence versus shape | 2 | Partially Supported | Major | High |
| E-04 | Registration of all probes | 2 | Partially Supported | Major | High |
| E-05 | Low-current control | 2 | Supported | none | High |
| E-06 | Continuity limit | 1 | Supported | none | High |
| E-07 | Operational transition | 2 | Supported | none | High |
| E-08 | Three midpoint contrasts | 2 | Supported | none | High |
| F-01 | Tilt precedent | 1 | Supported | none | High |
| F-02 | Thickness and superfluid profile | 2 | Partially Supported | Minor | Medium |
| F-03 | Entry and screening | 1 | Supported | none | High |
| F-04 | Test of fixed barriers | 2 | Partially Supported | Minor | Medium |
| F-05 | Normal vortex alternative | 2 | Partially Supported | Minor | High |
| F-06 | Qualitative resemblance | 2 | Supported | none | Medium |
| F-07 | Existence of a report | 1 | Supported | none | High |
| F-08 | Pairing hypothesis | 2 | Partially Supported | Minor | Medium |
| F-09 | State specificity | 2 | Partially Supported | Major | High |
| F-10 | Absolute hierarchy | 2 | Supported | none | Medium |
| F-11 | Fixed-length scaling | 1 | Supported | none | High |
| F-12 | Repeat length | 2 | Supported | none | Medium |
| F-13 | Period as orbital length | 2 | Partially Supported | Minor | Medium |
| F-14 | Possible intrinsic asymmetry | 1 | Supported | none | High |
| F-15 | Boundary theory | 1 | Partially Supported | Minor | High |
| F-16 | Small normal scale | 2 | Supported | none | High |
| F-17 | Low-field shape | 2 | Supported | none | Medium |
| F-18 | Open state assignment | 2 | Supported | none | High |

## Appendix B: Sources

The independent check is complete. Verification is partial. C-001 and C-044 remain unverified for the cited passages. The metadata rows identify background publications and linked notices. C-042 is the supplement embedded in the reviewed PDF.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [M. Tinkham, Introduction to Superconductivity (2004)](https://books.google.com/books?id=k6AO9nRYbioC) | metadata | unverified |
| C-004 | [Kawarazaki et al., Magnetic-field-induced polarity oscillation of superconducting diode effect, APEX 15 113001 (2022)](https://doi.org/10.35848/1882-0786/ac99b9) | abstract | confirmed |
| C-009 | [Hou et al., Ubiquitous Superconducting Diode Effect in Superconductor Thin Films, PRL 131 027001 (2023)](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.131.027001/fulltext) | full_text | confirmed |
| C-026 | [He et al., Advanced Devices & Instrumentation (2023)](https://spj.science.org/doi/10.34133/adi.0035) | abstract | corrected |
| C-033 | [Daido, Ikeda and Yanase, Intrinsic Superconducting Diode Effect, PRL 128 037001 (2022)](https://arxiv.org/pdf/2106.03326v2) | full_text | confirmed |
| C-034 | [Yuan and Fu, Supercurrent diode effect and finite-momentum superconductors, PNAS 119 e2119548119 (2022)](https://arxiv.org/pdf/2106.01909v3) | full_text | confirmed |
| C-041 | [Matsuoka et al., Angle dependence of Hc2 with a crossover between the orbital and paramagnetic limits, PRR 2 012064(R) (2020)](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevResearch.2.012064/fulltext) | full_text | confirmed |
| C-042 | [Iijima et al., Identifying Contributions to the Superconducting Diode Effect through Nonreciprocal Superconducting Properties, arXiv (2026), embedded Supplemental Material](https://arxiv.org/pdf/2611.10669v1) | full_text | confirmed |
| C-043 | [Fulde and Ferrell, Superconductivity in a Strong Spin-Exchange Field, Phys. Rev. 135 A550 (1964)](https://www.osti.gov/servlets/purl/5017462) | full_text | confirmed |
| C-044 | [Larkin and Ovchinnikov, Nonuniform state of superconductors, ZhETF 47 (1964)](https://inspirehep.net/literature/47905) | metadata | unverified |
| C-045 | [Nakamura, Daido and Yanase, Orbital effect on the intrinsic superconducting diode effect, PRB 109 094501 (2024)](https://arxiv.org/pdf/2305.19317v1) | full_text | confirmed |
| C-046 | [Levichev et al., Finite momentum superconductivity in superconducting hybrids: Orbital mechanism, PRB 108 094517 (2023)](https://arxiv.org/pdf/2307.07996v2) | full_text | confirmed |
| C-047 | [Wan et al., Orbital Fulde–Ferrell–Larkin–Ovchinnikov state in an Ising superconductor, Nature 619 46 (2023)](https://www.nature.com/articles/s41586-023-05967-z) | full_text | confirmed |
| C-048 | [Kolokoto et al., The effect of the metal and selenium precursors on the properties of NbSe2 and Nb2Se9 nanostructures and their application in dye-sensitized solar cells, RSC Adv. 11, 31159 (2021), doi:10.1039/d0ra10894d](https://pmc.ncbi.nlm.nih.gov/articles/PMC9041314/) | full_text | confirmed |
| C-049 | [Cho et al., Evidence for orbital Fulde-Ferrell-Larkin-Ovchinnikov state in the bulk limit of 2H-NbSe2, Nature Communications (2025), doi:10.1038/s41467-025-62223-w](https://www.nature.com/articles/s41467-025-62223-w) | full_text | confirmed |

Background records use the numerical key with leading zeros from the target. These entries are listed for identification. The review draws no physical conclusion from their metadata. C-050 through C-052 identify the correction records linked to C-011, C-023 and C-024 respectively.

| Citation id | Background source | Access | Status |
|---|---|---|---|
| C-002 | [Nadeem et al., Nature Reviews Physics (2023)](https://doi.org/10.1038/s42254-023-00632-w) | metadata | unverified |
| C-003 | [Ando et al., Nature (2020)](https://doi.org/10.1038/s41586-020-2590-4) | metadata | unverified |
| C-005 | [Kawarazaki et al., Journal of the Magnetics Society of Japan (2023)](https://doi.org/10.3379/msjmag.2309R001) | metadata | unverified |
| C-006 | [Miyasaka et al., Applied Physics Express (2021)](https://doi.org/10.35848/1882-0786/ac03c0) | metadata | unverified |
| C-007 | [Suri et al., Applied Physics Letters (2022)](https://doi.org/10.1063/5.0109753) | metadata | unverified |
| C-008 | [Gutfreund et al., Nature Communications (2023)](https://doi.org/10.1038/s41467-023-37294-2) | metadata | unverified |
| C-010 | [Narita et al., Nature Nanotechnology (2022)](https://doi.org/10.1038/s41565-022-01159-4) | metadata | unverified |
| C-011 | [Narita et al., Advanced Materials (2023)](https://doi.org/10.1002/adma.202304083) | metadata | unverified |
| C-012 | [Tokoro et al., Journal of the Magnetics Society of Japan (2025)](https://doi.org/10.3379/msjmag.2511R001) | metadata | unverified |
| C-013 | [Li et al., Advanced Materials (2026/2025)](https://doi.org/10.1002/adma.202511414) | metadata | unverified |
| C-014 | [Bauriedl et al., Nature Communications (2022)](https://doi.org/10.1038/s41467-022-31954-5) | metadata | unverified |
| C-015 | [Wu et al., Nature (2022)](https://doi.org/10.1038/s41586-022-04504-8) | metadata | unverified |
| C-016 | [Nagata et al., Physical Review Letters (2025)](https://doi.org/10.1103/physrevlett.134.236703) | metadata | unverified |
| C-017 | [Jiang et al., Physical Review B (2025)](https://doi.org/10.1103/7knf-fm7x) | metadata | unverified |
| C-018 | [Han et al., Nano Research (2026)](https://doi.org/10.26599/NR.2026.94908621) | metadata | unverified |
| C-019 | [Hu et al., Advanced Materials (2026/2025)](https://doi.org/10.1002/adma.202513434) | metadata | unverified |
| C-020 | [Nagata et al., Journal of the Magnetics Society of Japan (2026)](https://doi.org/10.3379/msjmag.2603R002) | metadata | unverified |
| C-021 | [Nagahama et al., Physical Review Letters (2025)](https://doi.org/10.1103/tyxq-t1bc) | metadata | unverified |
| C-022 | [Le et al., Nature (2024)](https://doi.org/10.1038/s41586-024-07431-y) | metadata | unverified |
| C-023 | [Davydova et al., Science Advances (2022)](https://doi.org/10.1126/sciadv.abo0309) | metadata | unverified |
| C-024 | [Jeon et al., Nature Materials (2022)](https://doi.org/10.1038/s41563-022-01300-7) | metadata | unverified |
| C-025 | [Pal et al., Nature Physics (2022)](https://doi.org/10.1038/s41567-022-01699-5) | metadata | unverified |
| C-027 | [Matsuo et al., Nature Physics (2023)](https://doi.org/10.1038/s41567-023-02144-x) | metadata | unverified |
| C-028 | [Ghosh et al., Nature Materials (2024)](https://doi.org/10.1038/s41563-024-01804-4) | metadata | unverified |
| C-029 | [Kim et al., Nature Communications (2024)](https://doi.org/10.1038/s41467-024-45298-9) | metadata | unverified |
| C-030 | [Jeon et al., ACS Nano (2026)](https://doi.org/10.1021/acsnano.5c17979) | metadata | unverified |
| C-031 | [Ren et al., Physical Review Applied (2026)](https://doi.org/10.1103/r5v6-75zk) | metadata | unverified |
| C-032 | [Bardeen et al., Physical Review (1957)](https://doi.org/10.1103/PhysRev.108.1175) | metadata | unverified |
| C-035 | [Morrison et al., Physical Review Letters (1970)](https://doi.org/10.1103/PhysRevLett.25.356) | metadata | unverified |
| C-036 | [Ilin et al., Physical Review B (2014)](https://doi.org/10.1103/PhysRevB.89.184511) | metadata | unverified |
| C-037 | [Chahid et al., Physical Review B (2023)](https://doi.org/10.1103/PhysRevB.107.054506) | metadata | unverified |
| C-038 | [He et al., Advanced Functional Materials (2025)](https://doi.org/10.1002/adfm.202505766) | metadata | unverified |
| C-039 | [Swartz et al., Physical Review (1967)](https://doi.org/10.1103/PhysRev.156.412) | metadata | unverified |
| C-040 | [Swartz et al., Physical Review (1965)](https://doi.org/10.1103/PhysRev.137.A818) | metadata | unverified |
| C-050 | [Correction to C-011, Advanced Materials (2023)](https://doi.org/10.1002/adma.202312070) | metadata | unverified |
| C-051 | [Correction to C-023, Science Advances (2023)](https://doi.org/10.1126/sciadv.adk3281) | metadata | unverified |
| C-052 | [Correction to C-024, Nature Materials (2022)](https://doi.org/10.1038/s41563-022-01340-z) | metadata | unverified |

## Appendix C: Limits of this review

The supplied 19-page PDF includes all ten supplementary figures. The versioned arXiv download matched the local file. Author spellings differ between the public listing and supplied PDF. The review follows the PDF. Numerical readings use 300 dpi crops. Reading ranges reflect point size and axis spacing. The target makes data available on request. The review had no individual sweep files, scripts, instrument logs or independent devices to test. Shared replots were counted as checks of processing or presentation.

All phases here had network access. C-001 was available as a book record after catalogue and preview searches. C-044 was identifiable through indexes and OSTI. Publisher archive routes, title, arXiv and repository searches did not provide the article. Both are unverified for content. The IOP PDF for C-004 required access. OpenAlex, arXiv title and university searches yielded no verified open full copy. Its abstract settles only the broad comparison. C-033, C-034, C-045 and C-046 were read as the linked preprints, and C-043 through an OSTI manuscript. C-009's Note 4 was checked against the published supplement. The preprint results are used within the regimes and versions recorded in the reference files.

Phase 7 was completed in a separate context. The verification log records the corrections and limits. Human assessment remains outstanding.
