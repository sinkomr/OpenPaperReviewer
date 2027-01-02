# Review of "Tuning of anomalous magnetotransport properties in half-Heusler topological semimetal GdPtBi"

| | |
|---|---|
| Paper | arXiv:2603.10612v1 (listing gives a published version, doi:10.1039/D4MH01875C, not reviewed) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper irradiates GdPtBi with 2.5 MeV electrons to add holes and follows magnetoresistance and Hall effect with dose. The transport data show clearly that hole density rises about eightfold, mobility falls, and negative longitudinal magnetoresistance (LMR) shrinks. The anomalous Hall results do not hold as reported: the subtraction used assumes the 50 K Hall conductivity is the ordinary background at 10 K, but ρxx differs between those temperatures, and a reconstruction from the paper's own figures shows that this difference produces most of the reported signal. The 2.5 T and 5 T calculated curves are also identical, and the 100 meV Fermi-level shift is a model estimate.

**In plain language.** Electron bombardment changed how many charge carriers the crystal has, and an unusual drop in resistance in a magnetic field became weaker. A second effect, a sideways voltage said to come from the quantum geometry of the electrons, was extracted from the measurements in a way that exaggerates it several times. The link drawn between that effect and the theory is therefore not shown.

## 2. What the paper establishes

- Irradiation adds holes and scattering: A-02, A-03, A-04, B-01, B-02, B-03. nH recomputes correctly from the Hall data.
- So the Fermi level moves down, away from the band-touching region (E-01).
- Negative LMR is large in pristine pieces and shrinks with dose, with the 6 C/cm² sample out of line (C-03, C-05). Transverse MR also falls (C-04).
- Zero-field DOS is insensitive to field in the model (E-03); the comparisons with pressure and LuPdBi hold as far as read (F-03, F-04).
- Low-temperature irradiation is a well-chosen tool: it changes carrier density without new chemistry, and pieces of one crystal were used. Complete MR and Hall curves are plotted for all samples, which is what made the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The anomalous Hall subtraction keeps a temperature change of ρxx (D-01, E-06)

σxy = ρxy/(ρxx² + ρxy²). The paper subtracts σxy at 50 K from σxy at 10 K, arguing that ρxy hardly differs (p.S3). But ρxx at zero field is 4 % (pristine) to 18 % (irradiated) higher at 50 K (Fig. 1a), and the MR differs too (Fig. 3). With no Hall anomaly at all, this alone gives σxy(10 K) about 1.3–1.4 times σxy(50 K) at low field in irradiated samples.

Calculation: curves from Figs. 1–3 were digitised and σxy rebuilt. The paper's procedure is reproduced (peaks 81, 180, 182, 167, 153 against 77, 174, ≈168, ≈156, ≈157 Ω⁻¹cm⁻¹ for #1 and 1.5–6 C/cm²). Using one ρxx for both temperatures leaves about 4, 14, 23, 24 and 22 Ω⁻¹cm⁻¹. Digitisation uncertainty is of order 5–10 Ω⁻¹cm⁻¹ on these differences. A real deviation in ρxy remains and moves to higher field with dose, so a Hall anomaly exists; its reported size and dose dependence do not stand. The mechanism attributed in the abstract has no reliable quantity to explain, and the calculation does not track the reported trend in any case (E-06).

![Anomalous Hall conductivity rebuilt with and without the ρxx change](figures/ahe_subtraction.png)

*Red: the paper's subtraction, rebuilt. Black: same, with ρxx(B, 10 K) in both terms. Redrawn from digitised curves of Figs. 1–3 of Pavlosiuk et al., arXiv:2603.10612v1. The 6 C/cm² panel has digitisation steps where curves overlap (below about 7 T and near 12 T); read it only roughly. The 7 C/cm² red curve is what Figs. 1–3 imply, not what Fig. S2f and Fig. 5a show, which is about five times smaller (D-05).*

**Would resolve it:** subtract ρxy(50 K) from ρxy(10 K) in the raw data, convert with the 10 K ρxx, and quote the spread between background choices.

### 3.2 Major

#### I-2: Reported anomalous Hall magnitudes and dose trend (D-02, D-03, D-06, E-09)

These follow from I-1. The 77 and 69 Ω⁻¹cm⁻¹ pristine values, the rise to 174, and the "consistent with calculation" conclusion are not established. The upward movement of the anomaly in field survives in the ρxy difference (about 2.5 T pristine, about 10 T at 3–4.5 C/cm²).

#### I-3: Two calculated AHC panels are the same curve (E-05)

Fig. 7a (2.5 T) and 7b (5 T) coincide to 0.007 pt in the vector file, although Fig. 6 shows a splitting that grows with field. The peak is at −37 meV, not −50 meV.

![Vector curves of Fig. 7a, b and c](figures/fig7_overlay.png)

*The 2.5 T (grey) and 5 T (red dashed) curves overlie exactly. Redrawn from the vector paths of Fig. 7 of Pavlosiuk et al., arXiv:2603.10612v1; energy range cropped, y scale calibrated from the axis.*

#### I-4: The 100 meV shift and what survives at it (E-02, C-09, C-11, C-12)

The shift comes from one calculated spherical pocket. Hirschberger et al. infer a far smaller EF (3.1 meV at nH ≈ 1.8×10¹⁸ cm⁻³) from thermopower [C-001]; scaling with their zero-field mass would give a shift near 12 meV. Their 0.23 m0 cyclotron mass, measured in field, would give about 100 meV and reproduces the paper's values, so the estimate may be right but is not tested here. At the Hall density of the sample labelled 100 meV, negative LMR does persist at 10 K, but it ranges from −3.5 % (7 C/cm²) to −24 % and −43 % (4.5 and 6 C/cm², same density within about 10 %); at 50 K the 7 C/cm² sample has none. Disorder rises together with EF, so the weakening cannot be assigned to distance from the nodes alone, and "irrespective of the Fermi level position" overreaches.

#### I-5: Negative LMR as "definitive" proof of the anomaly (C-10)

Current jetting and misalignment can produce negative LMR [C-004]. The paper's own Introduction to the MR section names jetting as an alternative.

## 4. Minor and cosmetic points

- At 14 T and 10 K, Figs. 1–3 give σxy ≈ 50 kS/m for 7 C/cm², but Fig. S2f shows about 9.5; panels a–e agree with the same recipe, and no conclusion rests on this magnitude (D-05).
- Bmax rising to about 10 T holds at 3–4.5 C/cm²; 6 C/cm² cannot be confirmed here, and the 1.5 C/cm² position is nearer 5.5 T than 6.9 T (D-04).
- Neither stated law holds: MR/µ² varies about eightfold (fitted exponent near 1), and negative LMR is largest where nH is smallest, so it is not "proportional" to nH. The monotonic trends do hold (C-06, C-08).
- Pristine mobility is about 2280, not 2600 cm²/Vs (B-05, cosmetic).
- Fig. 4a puts the 7 C/cm² sample at about 150 cm²/Vs; Fig. 2d says 345 (B-06).
- Fig. S1 contains only transverse data, so the LMR behaviour up to 100 K and above cannot be checked (C-01).
- "LMR positive in weak fields" does not apply to the pristine curves (C-13).
- Only #1 and #2 were measured before irradiation (A-01); sample thickness is not given (A-05).
- The saturation mechanism is a hypothesis (B-04). LMR against nH is a trend with an offset (C-07).
- Current jetting was excluded on other crystals (C-02).
- Weyl-node count and gapping are not shown (E-04); avoided-crossing dominance is not decomposed (E-07); order-of-magnitude agreement is weak (E-08).
- Negative LMR against Fermi level has been studied before [C-001] (F-01). Extension to other half-Heuslers is untested (F-02).

## 6. References

[9], [27] support jetting exclusion for their own samples only; [9] also undercuts the novelty statement. [10] supports the node count for one moment direction, which this paper does not state. [35] is followed as cited but does not validate the method here. [21] supports its uses. [20] was read as an abstract; its carrier densities were not checked. [12] could not be read. Full notes are in `04_references/`.

## 7. Methods

Sound: low-temperature irradiation, one parent crystal, full curves at two temperatures. Gaps: one sample per dose and no dimensions; no jetting or angle tests; the Hall background (the main gap); no independent Fermi-level probe; calculation parameters for the field term and AHC not given; no uncertainties; no data statement. Details in `05_methods.md`.

## 8. What would settle the open questions

1. Redo the anomalous Hall extraction from raw data with the 10 K ρxx; recompute Fig. S2f. (The first part resolves the Critical findings.)
2. Rerun Fig. 7a, b and state field direction, Zeeman magnitude, AHC formula and k mesh. (Also needed for I-1's mechanism claim, once item 1 gives a quantity to compare with.)
3. Quantum oscillations or thermopower on pristine and irradiated pieces.
4. LMR against field angle and with spine and edge contacts.
5. A repeat 7 C/cm² sample and higher field; an annealing series to separate disorder from density.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: irradiation moves EF away from the Weyl nodes | established |
| E-02: the shift is 100 meV | established in part |
| C-09: negative LMR persists at that shift | established in part |
| D-06: AHE varies in a complex way with EF | established in part |
| E-06: variations due to energy-dependent Berry curvature | not established |
| C-11: Weyl-node influence robust irrespective of EF | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | all pristine samples, #1−#5, have the same electron transport … | 1 | Partially Supported | Minor | High |
| A-02 | Interestingly, the electron-irradiated samples do not exhibit this valley … | 1 | Supported | none | High |
| A-03 | For all irradiated samples, the maxima in ρ(T ) … | 1 | Supported | none | High |
| A-04 | irradiation not only provides the additional carriers, but also … | 1 | Supported | none | High |
| A-05 | Penetration range of 2.5 MeV electrons is over 1 … | 1 | Partially Supported | Minor | Medium |
| B-01 | for all studied samples, hole-type carriers dominate the electron … | 1 | Supported | none | High |
| B-02 | the irradiation leads to an increase of nH by … | 1 | Supported | none | High |
| B-03 | at lower ϕ, nH increases with increasing irradiation dose … | 2 | Supported | none | High |
| B-04 | The variation of hole concentration with dose will saturate … | 2 | Unsupported | Minor | Medium |
| B-05 | In the pristine samples, the mobility is close to … | 1 | Contradicted | Cosmetic | High |
| B-06 | At ϕ ≥ 3 C/cm2 , µH is hardly … | 1 | Partially Supported | Minor | High |
| C-01 | for both pristine samples LMR is negative up to … | 1 | Cannot Evaluate | Minor | High |
| C-02 | According to several studies, the latter effect can be … | 2 | Partially Supported | Minor | High |
| C-03 | At both T values, magnitudes of TMR and negative … | 1 | Supported | none | High |
| C-04 | in a strong magnetic field at T = 10 … | 1 | Supported | none | High |
| C-05 | For both pristine samples in B = 14 T, … | 2 | Supported | none | High |
| C-06 | transverse MR increases with increasing carrier mobility … Transverse … | 2 | Contradicted | Minor | High |
| C-07 | In turn, LMR is found to depend on nH … | 2 | Partially Supported | Minor | High |
| C-08 | We observed that negative LMR is proportional to the … | 2 | Contradicted | Minor | High |
| C-09 | the negative longitudinal magnetoresistance … persists even when the … | 2 | Partially Supported | Major | High |
| C-10 | negative longitudinal magnetoresistance, which is a definitive indicator of … | 2 | Contradicted | Major | High |
| C-11 | Our findings show the robust influence of Weyl nodes … | 3 | Partially Supported | Major | Medium |
| C-12 | The downward shift of Fermi level indicates that the … | 2 | Partially Supported | Major | High |
| C-13 | At T = 10 K in the entire range … | 1 | Partially Supported | Minor | High |
| D-01 | it is a good assumption that σxy (B) at … | 2 | Contradicted | Critical | High |
| D-02 | ∆σAxy achieves the maximum values of 77.1 Ω−1 cm−1 … | 2 | Unsupported | Major | High |
| D-03 | the magnitude of ∆σAxy increases to the value of … | 2 | Unsupported | Major | High |
| D-04 | As the irradiation dose is increased further, Bmax increases … | 2 | Partially Supported | Minor | Medium |
| D-05 | Magnetic field dependence of Hall conductivity measured at T … | 1 | Contradicted | Minor | High |
| D-06 | Additionally, the anomalous Hall effect shows complex variations as … | 2 | Partially Supported | Major | Medium |
| E-01 | tune the Fermi level of the archetypal half-Heusler Weyl … | 2 | Supported | none | High |
| E-02 | For pristine samples, the Fermi level is situated at … | 2 | Partially Supported | Major | Medium |
| E-03 | There is slight difference in the density of states … | 1 | Supported | none | High |
| E-04 | six pairs of Weyl nodes exist in the vicinity … | 2 | Unsupported | Minor | Medium |
| E-05 | There is a pronounced peak with the maximum close … | 2 | Unsupported | Major | High |
| E-06 | attributed to the energy-dependent nature of the Berry curvature, … | 2 | Unsupported | Critical | High |
| E-07 | Hence, the AHE may be mainly dominated by avoided … | 2 | Unsupported | Minor | Medium |
| E-08 | In general, the values of AHC obtained from theoretical … | 1 | Partially Supported | Minor | High |
| E-09 | The magnitude of AHE and the magnetic field values … | 2 | Unsupported | Major | High |
| F-01 | there are no systematic studies on how the magnitude … | 2 | Contradicted | Minor | High |
| F-02 | This finding is applicable to other half-Heusler Weyl semimetals … | 2 | Unsupported | Minor | High |
| F-03 | They found that the AHE disappears at sufficiently high … | 1 | Supported | none | Medium |
| F-04 | However, in contrast to LuPdBi, ρxy of GdPtBi saturates … | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hirschberger et al. 2016 | full_text | confirmed |
| C-002 | Shekhar et al. 2018 | full_text | confirmed |
| C-003 | Liang et al. 2018 | full_text | confirmed |
| C-004 | dos Reis et al. 2016 | full_text | confirmed |
| C-005 | Zhu et al. 2020 | full_text | confirmed |
| C-006 | Ishihara et al. 2021 | full_text | confirmed |
| C-007 | Sun et al. 2021 | abstract | confirmed |
| C-008 | Son and Spivak 2013 | abstract | confirmed |
| C-009 | Suzuki et al. 2016 | metadata | unverified |

## Appendix C: Limits of this review

- Numbers rebuilt from figures carry digitisation error; raw data are not available.
- Published versions of the paper and of its sources were not opened; sources were read as arXiv preprints, except abstracts for [18], [20].
- Suzuki et al. [12] not read; carrier densities quoted from [20] not checked.
- No first-principles calculation was rerun. The electron range and effective-g estimates are rough.
