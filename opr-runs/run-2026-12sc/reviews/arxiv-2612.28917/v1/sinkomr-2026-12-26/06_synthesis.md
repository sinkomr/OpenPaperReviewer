# Review of "Nonreciprocal magnetotransport through unidimensional helical states in crystalline Bismuth Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2612.28917, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium (Phases 0–7) |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports, in one bismuth-nanowire device, a Josephson diode effect below the contacts' transition and a second-harmonic resistance above it, both depending on in-plane field angle, and reads them as one current-induced spin polarization carried by 50–100 ballistic helical channels. The diode effect and its anisotropy are clearly shown. The two anisotropies are similar, but the plotted curves change sign about 12° apart rather than at the same angle, and they come from different segments of the wire. The normal-state signal is not shown to scale with current or to be free of thermal voltages. The spin interpretation is not separated from orbital-flux effects, and the anisotropy of the field scale does not follow the proposed spin axis. No Critical finding was made: each headline claim survives in a narrower form.

**In plain language.** The wire lets superconducting current flow more easily one way than the other in a magnetic field, and above the superconducting temperature it shows a related one-way effect in its resistance. That much is largely visible in the figures. The explanation, that electron spins locked into thin edge channels cause both, is possible but not demonstrated.

## 2. What the paper establishes

- A clear field-odd difference between the two critical currents, with a shifted maximum (B-01, B-04), and an angle-dependent slope that is close to sinusoidal (B-05, in part).
- A field-odd, angle-dependent second-harmonic signal at 6.5 K (C-01, in part; C-04).
- Wire orientation from electron microscopy, done well (A-01), and an axis consistent with a two-fold crystal direction (F-04).
- A sound symmetry analysis of when channel interference can give a diode effect (E-02, E-03, E-04).
- Supercurrent geometry and earlier ballistic-edge results are correctly described (A-02, A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two responses are similar, not shown to coincide, and come from different segments (D-01)

Fig. 8 draws two sinusoids. A fit to its points puts the diode sign change at −19° ± 2° and the magnetoresistance one at −32° ± 2° (statistical only). The raw curves agree: at −20° the diode slope vanishes (Fig. 4b) while the magnetoresistance slope does not (Fig. 7a). The critical current is set by the short segment (p7); the magnetoresistance is dominated by the longer one (p11); in Fig. 2a current runs opposite ways along the wire in the two. The paper gives no sign convention or account of this. Separate phase fits with alignment uncertainties, and both measurements on one segment, would resolve it.

![Fig. 8 of the paper, cropped](figures/fig8_crop.png)

*What to look at: the two fitted curves cross zero at different angles. From Fig. 8 of Bard et al., arXiv:2612.28917v1; cropped.*

#### I-2: The spin-polarization origin is not separated from orbital effects (F-01, B-06, B-09)

The decay of Ic with field is slowest near the wire axis and fastest near 90–100° (Fig. 5c). That contradicts the statement that flux interference is excluded because its effect would be smallest along the wire and is not (p9), and the statement that 1/Bc² follows the cosine squared about the 65° spin axis (p8). For channels 0.2 µm apart over 1 µm, one flux quantum is about 10 mT, while a Zeeman phase π needs about 0.3 T. Orbital phases that large would suppress the critical current far faster than observed, so the effective areas must be smaller; the paper neither shows this nor models them. The paper's own appendix shows that unequal channels with skewed current-phase relations give a diode from either phase [C-013, C-014]. A mirror plane of ideal bismuth normal to the wire forbids a response to field along the wire [C-006], yet one is seen, so shape or contacts matter. The shifted maximum is explained by a self-induced phase whose strength is assumed, as the paper's "we surmise" indicates (E-05, Minor). Rotating the field in the plane normal to the wire, and a model with channel positions, would test this.

![Fig. 5 of the paper, cropped](figures/fig5_crop.png)

*What to look at: in panel (c) the green points peak near 90–100°, not at the 65° maximum of the diode slope. From Fig. 5 of Bard et al., arXiv:2612.28917v1; cropped.*

#### I-3: The normal-state signal is not established as bilinear magnetoresistance (C-01)

Only one current, 2.5 µA, is shown, so linearity in current is untested. Heating gives a second-harmonic Nernst voltage that is also odd in field, and bismuth's Nernst response is large [C-008, C-009]. The simplest such term (heat flow into the substrate) would vanish for field along the wire, where the signal is large, so it cannot be all of it. A zero-field second harmonic of about −0.095 Ω (Fig. 17a) is not discussed. Separately (C-02, Minor), γ is quoted as 0–200 and as 225 A⁻¹T⁻¹, and the conversion from the raw signal is not given; a one-resistor estimate gives 40–80. A current series, a thermal control and the circuit formula would settle it.

#### I-4: The channel number and the model's field scale do not follow from the stated numbers (F-02, E-01)

No derivation of 50–100 is given. The simulations use 60 to 300 channels without fixing the number. From about 9 µA, the single-channel current of earlier work (about 100 nA [C-001]) gives about 90, but the paper's own ETh = 2 K gives about 210 and its L/vF = 8 ps about 450. The quoted decay field of 0.6 T from ETh = 2 K and g = 30 evaluates to about 0.1 T. What stands is that many channels, of order 10², can reproduce the shape of the interference envelope.

#### I-5: Attribution of both effects to the same hinge states (F-03)

The paper's own estimates give the normal-state magnitude from surface states as well as from 1D states (p12–13). No measurement separates them. Hinge states may contribute to both; that they cause both is a hypothesis. A length or gate dependence of γ would discriminate.

## 4. Minor and cosmetic points

- A-03: sample S4 is announced but no data appear.
- C-02: the conversion from R2ω to γ is not given.
- C-03: only the field-dependent even part of R2ω is smaller than the odd part; the zero-field offset is several times larger.
- E-05: the current-induced phase that shifts the maximum is assumed.
- E-06: Eq. 27 omits the factor 3π/2 of its source [C-005]; with it the estimate is about 580 A⁻¹T⁻¹.
- B-02: η(0) ≈ −0.012 and a field offset of about 0.02–0.04 T are not discussed.
- B-03: Bc is defined two ways; 0.7 T is an extrapolation and Fig. 5c gives about 1.1 T at 0°.
- B-05: the diode data alone give a maximum near 71°, and any field-linear response is sinusoidal.
- B-07: Ic falls about 39%, not more than half; η(T) is not shown; the panel reference is wrong.
- B-08: μ0/πD is 2 T/A, not 3.
- B-10: the out-of-plane slope is about a quarter of the in-plane maximum, not half.
- D-03: the S2 slope is at least 3.5 T⁻¹, not 2.
- D-04, D-05: the S3 fit in Fig. 18c is not 360° periodic; S2 has too few angles for a sinusoid.
- E-07: agreement of the 1D estimate depends on free N and imbalance.
- E-08: the g factor comes from a Zeeman splitting in STM spectra, not quantum oscillations.
- F-05: the higher-order topology of bulk bismuth is supported but debated.
- F-06, F-07: the ab initio work and the novelty statement could not be evaluated.
- Wording: the Ic(B) formula on p8 lacks "1 −"; "citeDolcini" (p10); Fig. 13 calls an S2 image S1; "2 oxygen atoms per 3 bismuth" against Bi2O3 (p15); "Erdelsein", "halfed".

## 6. References

Deep-dives: [53] supports its use. [3], [8], [65], [68] and [10] support in part: [3] gives Eq. 27 with an extra factor 3π/2; [8] reports two edge paths and ETh = 4 K, [65] a different method and states. The abstract of [69] does not give the rate taken from it. [1] is unpublished. [10] has two publisher corrections on record whose content was not read.

## 7. Methods

Crystallography is sound, and the near-null diode response at −20° is a good internal control. Gaps: no uncertainties or fit procedures; no current series or thermal control for the second harmonic; two segments compared without a sign convention; orbital phases neglected; model parameters inconsistent between figures; no data or code statement.

## 8. What would settle the open questions

No Critical findings; in order of weight for the Major ones:

1. R2ω against current, with phase and a thermal-gradient control.
2. Separate phase fits of ηB(θ) and γ(θ) with alignment uncertainty, on the same segment.
3. Field rotation in the plane normal to the wire, and a model with channel positions (orbital phases).
4. A stated derivation of N and of the model field scale, with code.
5. Gate or length dependence to separate surface and hinge conduction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Josephson diode effect | established |
| C-01: bilinear magnetoresistance linear in I and B | established in part |
| D-01: matching angle dependence, same sign-change angle | established in part |
| F-01: common origin in a current-induced spin polarization | established in part |
| F-02: 50–100 ballistic helical channels | established in part |
| F-03: the same hinge states cause both | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Wire orientation from TEM | 1 | Supported | — | Medium |
| A-02 | Which segment sets the critical current | 1 | Supported | — | Medium |
| A-03 | Data for sample S4 | 1 | Contradicted | Minor | High |
| A-04 | Earlier evidence for ballistic channels | 1 | Supported | — | High |
| B-01 | Diode effect | 1 | Supported | — | High |
| B-02 | η is odd and linear at low field | 1 | Partially Supported | Minor | High |
| B-03 | Decay field of Ic | 1 | Partially Supported | Minor | High |
| B-04 | Shifted maximum of Ic | 2 | Supported | — | High |
| B-05 | Angle dependence of the diode slope | 2 | Partially Supported | Minor | Medium |
| B-06 | Field-scale anisotropy | 2 | Contradicted | Major | High |
| B-07 | Temperature independence | 2 | Partially Supported | Minor | High |
| B-08 | Self-field and inductance excluded | 2 | Partially Supported | Minor | Medium |
| B-09 | Flux interference excluded | 2 | Contradicted | Major | Medium |
| B-10 | Out-of-plane diode slope | 1 | Contradicted | Minor | Medium |
| C-01 | Bilinear magnetoresistance | 2 | Partially Supported | Major | High |
| C-02 | Size of γ | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Even-in-field part | 1 | Partially Supported | Minor | Medium |
| C-04 | Out-of-plane bilinear signal | 1 | Supported | — | Medium |
| D-01 | Matching angle dependence | 2 | Partially Supported | Major | High |
| D-02 | Both states of the same nanowire | 2 | Supported | — | High |
| D-03 | Size of the effect in S2 | 1 | Contradicted | Minor | Medium |
| D-04 | Spin axis in S3 | 2 | Partially Supported | Minor | Medium |
| D-05 | Three samples behave alike | 2 | Partially Supported | Minor | Medium |
| E-01 | Model field scale | 2 | Contradicted | Major | High |
| E-02 | Imbalance is needed for a diode | 1 | Supported | — | High |
| E-03 | Two-pair toy model conditions | 1 | Supported | — | High |
| E-04 | Single channel gives no diode | 1 | Supported | — | High |
| E-05 | Edelstein phase explains Bmax | 3 | Partially Supported | Minor | Medium |
| E-06 | 2D Rashba estimate | 1 | Partially Supported | Minor | Medium |
| E-07 | 1D helical estimate | 2 | Partially Supported | Minor | Medium |
| E-08 | Source of the g factor | 1 | Partially Supported | Minor | High |
| F-01 | Common origin in a spin polarization | 3 | Partially Supported | Major | Medium |
| F-02 | Number of channels | 3 | Partially Supported | Major | Medium |
| F-03 | Same hinge states for both | 3 | Partially Supported | Major | Medium |
| F-04 | Axis coincides with a binary axis | 1 | Supported | — | Medium |
| F-05 | Agreement with higher-order topology | 2 | Partially Supported | Minor | Medium |
| F-06 | Ab initio support | 2 | Cannot Evaluate | Minor | High |
| F-07 | New element in the model | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Murani et al., Nat. Commun. 8, 15941 (2017), doi:10.1038/ncomms15941 | full text | confirmed |
| C-002 | Du et al., Nat. Commun. 7, 10814 (2016), doi:10.1038/ncomms10814 | full text | confirmed |
| C-003 | Dolcini et al., Phys. Rev. B 92, 035428 (2015), doi:10.1103/PhysRevB.92.035428 | full text | confirmed |
| C-004 | Gorini et al., arXiv:2605.25774 (2026) | full text | confirmed |
| C-005 | Vaz et al., Phys. Rev. Materials 4, 071001 (2020), doi:10.1103/PhysRevMaterials.4.071001 | full text (preprint arXiv:2007.03354) | confirmed |
| C-006 | Schindler et al., Nat. Phys. 14, 918 (2018), doi:10.1038/s41567-018-0224-7 | full text (preprint arXiv:1802.02585) | confirmed |
| C-007 | Komnik et al., Low Temp. Phys. 31, 326 (2005), doi:10.1063/1.1884436 | abstract | confirmed |
| C-008 | Behnia et al., Phys. Rev. Lett. 98, 166602 (2007), doi:10.1103/PhysRevLett.98.166602 | abstract | confirmed |
| C-009 | Avci et al., Phys. Rev. B 90, 224427 (2014), doi:10.1103/PhysRevB.90.224427 | abstract | confirmed |
| C-010 | Aguilera et al., Phys. Rev. B 91, 125129 (2015), doi:10.1103/PhysRevB.91.125129 | abstract | confirmed |
| C-011 | Ito et al., Phys. Rev. Lett. 117, 236402 (2016), doi:10.1103/PhysRevLett.117.236402 | abstract | confirmed |
| C-013 | Souto et al., Phys. Rev. Lett. 129, 267702 (2022), doi:10.1103/PhysRevLett.129.267702 | abstract | confirmed |
| C-014 | Fominov and Mikhailov, Phys. Rev. B 106, 134514 (2022), doi:10.1103/PhysRevB.106.134514 | abstract | confirmed |
| C-015 | Guillet et al., Phys. Rev. Lett. 124, 027201 (2020), doi:10.1103/PhysRevLett.124.027201 | abstract | confirmed |

Quotations and URLs are in `citations.json`.


## Appendix C: Limits of this review

- No data or code; all fits and slopes are read from plotted figures (angles to about 3°, slopes to about 30%).
- Sample S4 data and the ab initio calculations [1] are absent.
- References [1], [7] and [9] and most background references were not opened; [69] and several other sources were read as abstracts only; corrections to [10] were not read.
- The fit uncertainties of I-1 are statistical and exclude field-alignment error.
- The thermal-voltage and orbital-phase points are alternatives not excluded, not demonstrated causes.
- Phase 7 confirmed the 14 outside sources, several at abstract level only.
