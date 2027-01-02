# Review of "Modulation of anomalous Hall angle in a magnetic topological semimetal"

| | |
|---|---|
| Paper | arXiv:2607.00396v1 (journal reference: Nature Electronics 8, 386-393, 2025) |
| Notices on the paper | none found (arXiv listing, Crossref, publisher page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews the arXiv v1 manuscript. The journal version and its supplementary material and source data were not read.

## 1. Summary

The paper rewrites the anomalous Hall angle as a function of the product ρxx σAH, tunes that product in Co3Sn2S2 by temperature, thickness and Fe doping, reports tanθ = 0.46 (about 25°) in Fe-doped flakes, and reports a flake Hall sensor with 7028 μΩ·cm/T and 23.5 nT/Hz^0.5 at 1 Hz. The algebra is right, and the measured angles follow from the plotted resistivities and conductivities. The main weak points concern sensing and framing. The sensor figures are for one device at 173.3 K, just below its Curie temperature, where the anomalous Hall angle is not reported and is probably much smaller than 25°; the sensor therefore does not demonstrate what a large angle does for sensing. The size of the advance over earlier angles and sensors is overstated. A lesser point is that agreement of the data with the proposed curve holds by construction. The most important of these is the first: the link between the two halves of the paper is asserted, not measured.

**In plain language.** Some magnetic materials turn part of an electric current sideways, and this paper makes that sideways fraction unusually large in a thin crystal by adding a little iron and making it thin. That measurement looks sound. The paper also shows a sensitive magnetic-field detector made from a related flake, but that detector runs at about −100 °C, and the paper does not show that the large sideways fraction is why it works.

## 2. What the paper establishes

- The tensor relation between tanθ and ρxxσAH, and its two branches (A-01, A-02), and the model result that the angle peaks where the intrinsic conductivity begins to decay (A-07, within the assumed scaling law).
- σAH in bulk Co3Sn2S2 is constant to a few percent below 90 K while ρxx more than doubles, and the angle rises from about 0.087 to 0.197 (B-02, B-04). This is the cleanest demonstration in the paper of tuning one variable.
- Pristine flakes reach tanθ of about 0.28 (B-05), and the flakes order near 175 K (B-01).
- Fe-doped flakes have ρxx of about 232 to 285 μΩ cm, σAH of 1300 to 1640 Ω⁻¹cm⁻¹ and tanθ of 0.39 to 0.46 (C-01, C-04), well above typical magnets (C-06, D-01). The value of 0.46 recomputes exactly from the plotted point.
- At a given ρxx the Fe-doped flakes lie above the pristine flakes (0.39 to 0.46 against about 0.28, Figs. 3d and 3e, reached at different temperatures), so doping adds to what thinning gives (C-03).
- One flake device shows a low noise floor, about 23 nT/Hz^0.5 at 1 Hz, at 173.3 K (part of E-02).
- The design approaches based on the relation were carried out (C-05). The agreement of the points with the tanθ(ρxxσAH) curve (Fig. 3e inset) holds by construction, since σAH is computed from the same ρxx and ρyx: it organises the data and does not test the scheme, and no forward prediction is shown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Sensor figures hold for one device, one temperature and one bias (E-01, E-02)

Both abstract numbers come from one Co2.98Fe0.02Sn2S2 flake at 173.3 K, which is stated in the Fig. 4 caption but not in the abstract or conclusions. A second bias point about 0.4 Ω away on the same loop gives a slope of about 11,000 μΩ·cm/T and a noise floor of 57 nT/Hz^0.5. The steep part of the loop is of order 1 mT wide. The main text and captions give no thickness, linear range, temperature drift or test-field measurement; the supplement was not read. The numbers themselves are plausible: the inset slope (about 2000 to 2600 Ω/T from the figure's vector data) implies a thickness of about 27 to 35 nm for 7028 μΩ·cm/T, within the stated 10 to 100 nm.

*Would resolve:* temperature and bias dependence on several devices, linear range, and detection of a known AC field.

#### I-2: The sensor does not demonstrate the benefit of a large angle (E-04)

The Fig. 4 caption says the advantage of large-θ materials is demonstrated near TC. The sensor's θ is not reported; its composition (x = 0.02) is not that of the 25° flakes (x = 0.059, 0.094). The estimate below is mine, not the paper's.

tanθ = ρAH/ρxx, with ρAH = R_AH × t. The inset half-swing gives R_AH ≈ 4.8 Ω (still rising at ±20 mT).

| Thickness t (nm) | ρAH (μΩ cm) | tanθ, ρxx = 150 | tanθ, ρxx = 300 | tanθ, ρxx = 500 μΩ cm |
|---|---|---|---|---|
| 10 | 4.8 | 0.032 | 0.016 | 0.010 |
| 20 | 9.5 | 0.063 | 0.032 | 0.019 |
| 35 | 16.6 | 0.111 | 0.055 | 0.033 |
| 60 | 28.5 | 0.190 | 0.095 | 0.057 |
| 100 | 47.5 | 0.317 | 0.158 | 0.095 |

The result depends linearly on t and inversely on ρxx, neither of which the main text gives. With t ≈ 35 nm, as the quoted slope implies, tanθ is of order 0.03 to 0.11; ρxx already reaches about 150 μΩ cm or more by 90 K (Figs. 3b, 3d). Bulk data agree in direction: the angle in x = 0.025 crystals falls steeply near TC [C-003] and the pristine σAH falls to about 150 Ω⁻¹cm⁻¹ at 175 K [C-007]. A steep slope also arises from a small saturation field near TC, whatever the angle.

*Would resolve:* θ, t and ρxx of the sensor at 173.3 K, and matched sensors with different θ. A θ near 0.4 at the operating point would overturn this finding.

#### I-3: The comparisons that frame the advance leave out the closest prior values (D-05, E-03)

The "second and giant jump" in Fig. 4a is drawn from about 11 to 13° up to 25°. The paper's own reference [14] reports 33% (18.3°) at zero field in Fe-doped bulk crystals [C-003], so the step over that work is about 6° (a factor 1.4 in tanθ). Fig. 1a appears to include a point near that value, but Fig. 4a does not. For sensors, Fig. 4c omits a room-temperature CoFeB/Ti/CoFeB anomalous Hall sensor reporting 4.6 nT/Hz^0.5 at 1 Hz (2024, abstract read) [C-012], about five times lower than this work, and compares a 173 K device with room-temperature ones.

*Would resolve:* both compilations redrawn with the doped-crystal values, the 2024 sensor and an operating-temperature column.

## 4. Minor and cosmetic points

- C-03: against the 81.7 nm pristine flake, three of six Fe-doped flakes show no rise in σAH (within 2%). Against pristine flakes at the same ρxx, σAH is about 1.3 to 1.55 times higher (my reading).
- C-02 (cannot evaluate): the extrinsic origin of the extra σAH rests on a model trend and on Figs. S17 and S18, not read; bulk work is consistent with it [C-003].
- A-03 (cosmetic): "tanθA1 exceeds 1" should read tanθA2.
- A-04: independent control of σAH and ρxx is shown for temperature only.
- A-06: Table 1 cases I and IV raise the product only if the rising factor outweighs the falling one.
- B-06: the pristine flake data show no maximum; "universal" rests on one parent compound.
- B-03 (cannot evaluate): the fit attributing ρxx(T) to electron-magnon scattering is in the unread supplement; [14] attributes it to electron-phonon scattering.
- D-02 (cosmetic): the cited source gives CoFeB as 0.7%, not 0.0077.
- D-03: earlier doping studies already addressed angle modulation.
- D-04 (cosmetic): the extrapolation claim was not found in the preprint of [16]; [19] supports the prospect.
- D-06: spin Hall and device applications are outlook without evidence.
- E-05: a larger angle gives a larger signal at fixed drive voltage; better signal-to-noise also needs equal noise.
- The sensing loop in the Fig. 4b inset is offset by about 2 Ω. The antisymmetrization stated in Methods (E-06) is for the transport data; the sensing curve should say how it was processed.
- Fields differ between panels (0.4 T, 0.1 T, unstated) although Fig. 4a calls its values zero-field.

## 6. References

All 41 reference records match Crossref; two carry publisher corrections ([10], [31]). [9], [14], [22], [31], [32] support their use. [6] supports the FePt value and gives CoFeB as 0.7%. [16] supports the scaling but the angle statement was not found in its preprint. [19] supports in part. [15] and [35] were read only as abstracts, which do not settle the specific uses (a maximum; the dominant scattering channel). The sensor comparisons [6] and [C-011] agree with the plotted values.

## 7. Methods

- Transport: symmetrized and antisymmetrized Hall-bar data are standard; tanθ does not depend on thickness. The main text gives no dimensions or uncertainties.
- Model: the tensor inversion is correct; the bands and crossover law need their parameters.
- Samples: six Fe-doped flakes show a consistent range; the main text states no thickness or composition method for them.
- Sensor noise: the definition S_T^0.5 = S_V^0.5/(I s) is standard; conditions are incomplete.
- Data: available on request; source data and supplement are with the journal version and were not read.

## 8. What would settle the open questions

1. θ, thickness and ρxx of the sensor at its operating point (with item 2, resolves I-2).
2. Sensors with different θ, otherwise matched.
3. Temperature, bias and test-field characterisation on several sensors (I-1).
4. Updated comparison figures (I-3).
5. Thickness and x for each Fe-doped flake, and a forward prediction of tanθ for new devices (C-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: tanθ as a function of ρxxσAH | established (an algebraic identity) |
| B-05: flakes reach nearly 0.3 | established |
| C-04: tanθ up to 0.46 | established (no uncertainty given) |
| C-05: modulation scheme demonstrated | established (as a demonstration of tuning; the curve is not a test) |
| D-01: typical magnets 0.1 to 3° | established |
| E-01: sensitivity 7028 μΩ·cm/T | established in part |
| E-02: detectability 23.5 nT/Hz^0.5 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | tanθ as a function of ρxx σAH | 1 | Supported | — | High |
| A-02 | roots and monotonicity | 1 | Supported | — | High |
| A-03 | which root exceeds 1 | 1 | Partially Supported | Cosmetic | High |
| A-04 | independent control of σAH and ρxx | 2 | Partially Supported | Minor | High |
| A-05 | most efficient path | 1 | Supported | — | High |
| A-06 | arrows in Table 1 | 1 | Partially Supported | Minor | High |
| A-07 | maximum at the transition region | 2 | Supported | — | Medium |
| B-01 | magnetic order in flakes | 1 | Supported | — | Medium |
| B-02 | σAH independent of T below 90 K | 1 | Supported | — | High |
| B-03 | cause of the ρxx rise | 2 | Cannot Evaluate | Minor | Medium |
| B-04 | tanθ rises with ρxx in bulk | 1 | Supported | — | High |
| B-05 | flakes reach nearly 0.3 | 2 | Supported | — | Medium |
| B-06 | a maximum, and a universal approach | 2 | Partially Supported | Minor | Medium |
| C-01 | ρxx and σAH of the Fe-doped flakes | 2 | Supported | — | Medium |
| C-02 | an extrinsic contribution from impurity scattering | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | "simultaneous increase" drives the angle | 2 | Partially Supported | Minor | Medium |
| C-04 | tanθ up to 0.46 | 2 | Supported | — | Medium |
| C-05 | the scheme and its demonstration | 2 | Supported | — | Medium |
| C-06 | an order of magnitude above many magnets | 2 | Supported | — | Medium |
| D-01 | typical angles of 0.1 to 3° | 1 | Supported | — | Medium |
| D-02 | CoFeB 0.0077 and FePt 0.020 | 1 | Partially Supported | Cosmetic | High |
| D-03 | no systematic study of tanθ rules | 2 | Partially Supported | Minor | Medium |
| D-04 | prior claim of extrapolating with TYJ | 1 | Partially Supported | Cosmetic | Low |
| D-05 | a second giant jump | 3 | Partially Supported | Major | High |
| D-06 | spin Hall currents and applications | 2 | Unsupported | Minor | Medium |
| E-01 | sensitivity 7028 ± 341 μΩ·cm/T | 2 | Partially Supported | Major | Medium |
| E-02 | detectability 23.5 ± 1.7 nT/Hz^0.5 | 2 | Partially Supported | Major | Medium |
| E-03 | competitive with current sensor materials | 2 | Partially Supported | Major | Medium |
| E-04 | large angle demonstrated to help sensing | 2 | Unsupported | Major | High |
| E-05 | large angle raises signal-to-noise | 2 | Partially Supported | Minor | High |
| E-06 | antisymmetrization of transverse data | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tian, Y., Ye, L. & Jin, X. Proper scaling of the anomalous Hall effect. Phys. Rev. Lett. 103, 087206 (2009) | full_text | confirmed |
| C-002 | Onoda, S., Sugimoto, N. & Nagaosa, N. Intrinsic versus extrinsic anomalous Hall effect in ferromagnets. Phys. Rev. Lett. 97, 126602 (2006) | full_text | confirmed |
| C-003 | Shen, J. et al. 33% giant anomalous Hall current driven by both intrinsic and extrinsic contributions in magnetic Weyl semimetal Co3Sn2S2. Adv. Funct. Mater. 30, 2000830 (2020) | full_text | confirmed |
| C-004 | Shen, J. et al. Intrinsically enhanced anomalous Hall conductivity and Hall angle in Sb-doped magnetic Weyl semimetal Co3Sn2S2. APL Mater. 10, 090705 (2022) | abstract | confirmed |
| C-005 | Liu, E. et al. Giant anomalous Hall effect in a ferromagnetic kagome-lattice semimetal. Nat. Phys. 14, 1125 (2018) | full_text | confirmed |
| C-006 | Guguchia, Z. et al. Tunable anomalous Hall conductivity through volume-wise magnetic competition in a topological kagome magnet. Nat. Commun. 11, 559 (2020) | full_text | confirmed |
| C-007 | Wang, Q. et al. Large intrinsic anomalous Hall effect in half-metallic ferromagnet Co3Sn2S2 with magnetic Weyl fermions. Nat. Commun. 9, 3681 (2018) | full_text | confirmed |
| C-008 | Rathod, S., Malasi, M., Lakhani, A. & Kumar, D. Electron-magnon scattering in an anisotropic half-metallic ferromagnetic Weyl semimetal Co3Sn2S2. Phys. Rev. Materials 6, 084202 (2022) | abstract | confirmed |
| C-009 | Wang, K., Zhang, Y., Zhou, S. & Xiao, G. Micron-scale anomalous Hall sensors based on FexPt1-x thin films. Nanomaterials 11, 854 (2021) | full_text | confirmed |
| C-010 | Wang, K., Zhang, Y. & Xiao, G. Anomalous Hall sensors with high sensitivity and stability based on interlayer exchange-coupled magnetic thin films. Phys. Rev. Applied 13, 064009 (2020) | abstract | confirmed |
| C-011 | Zhang, Y., Wang, K. & Xiao, G. Noise characterization of ultrasensitive anomalous Hall effect sensors based on Co40Fe40B20 thin films with compensated in-plane and perpendicular magnetic anisotropies. Appl. Phys. Lett. (2020) | abstract | confirmed |
| C-012 | Liu, X., Meng, F., Du, M., Li, Y., Li, P., Zhang, T., Feng, Y. & Wang, Y. High sensitivity and detectivity of anomalous Hall sensor based on coupled magnetic bilayers. AIP Advances 14, 105210 (2024) | abstract | confirmed |
| C-013 | Yang, S.-Y. et al. Giant, unconventional anomalous Hall effect in the metallic frustrated magnet candidate, KV3Sb5. Sci. Adv. 6, eabb6003 (2020) | abstract | confirmed |
| C-014 | Sinova, J. et al. Spin Hall effects. Rev. Mod. Phys. 87, 1213 (2015); Derunova, E. et al. Giant intrinsic spin Hall effect in W3Ta and other A15 superconductors. Sci. Adv. 5, eaav8575 (2019) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary information (Figs. S1-S21, Eqs. S1-S9, Table S1) and the journal's source data were not read: static-content.springer.com was refused by this session's network policy. Device thicknesses, Fe contents, model-band construction, the intrinsic/extrinsic comparison, the electron-magnon fit, sensor details and the literature table are therefore unchecked.
- The typeset journal article was not read; it may differ from arXiv v1 (its reference list has two more entries).
- Several sources were read as preprints or abstracts, as marked in citations.json. [C-012], on which part of I-3 rests, was read as an abstract only.
- The search for prior anomalous Hall angle records and for better sensors was limited; it is not a systematic survey.
- Values read from figures carry the reading uncertainties stated in 00_extraction.md.
