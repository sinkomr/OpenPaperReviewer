# Review of "Spin pumping reveals vortex-mediated angular-momentum dissipation at the superconducting transition"

| | |
|---|---|
| Paper | arXiv:2609.32947, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports extra ferromagnetic-resonance damping in Nb/Py/Nb stacks just below the superconducting transition and attributes it to mobile vortices. An excess of about 10 % is visible at two temperatures in the 70 nm sample; in the other two it rests on one point each with errors nearly as large as the effect. The attribution to vortices is not established. The main reason is that the overlap with the resistive vortex-creep tail appears only after each data set is divided by its own transition temperature: in kelvin the damping peaks lie outside the 0.5 T tails of all three samples. The proposed mechanism also does not follow from the paper's own vortex criterion or from a small-angle drive, and the model curve has no peak. The paper's case against a coherence peak, its width, is borne out by the sources opened, but it does not make vortex motion necessary.

**In plain language.** The authors see a magnet lose energy a little faster when the neighbouring metal is just becoming superconducting. They say moving magnetic whirlpools in that metal cause it. The measurements do not show this: the whirlpool signal and the extra loss are not shown to occur at the same temperature, and other explanations remain.

## 2. What the paper establishes

- Resonance line shapes are well fitted, and above Tc the damping is flat (A-02, B-03).
- The fitted linewidth slope falls on cooling, more for thicker Nb (B-04).
- The transport measurements are clear and well controlled in current density: resistive tails widen with field and reach 0.88, 0.92 and 0.95 Tc at 0.5 T (C-01, C-02).
- A damping excess just below the FMR-defined transition is resolved in the 70 nm sample and is compatible with the data for the other two (B-01, narrowed).
- The cited theory does provide a force from a spin accumulation gradient on suitably oriented vortices (E-03); magnetic-impurity scattering gives only a small enhancement (D-03).
- The excess is much narrower than the coherence-peak and bound-state features in the sources opened (D-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The coincidence with vortex creep is not established (C-04, C-03, C-05, A-04, B-05)

Damping is plotted against T/Tc with Tc from the FMR anisotropy onset; resistance against T/Tc with Tc from transport at 0.5 T. In kelvin:

| Nb | Damping peak (FMR) | Resistive tail at 0.5 T | Transport at the peak temperature |
|---|---|---|---|
| 30 nm | about 5.2 K | about 5.48-6.22 K | zero resistance at all measured fields |
| 45 nm | about 7.0 K | about 6.05-6.58 K | normal at all measured fields (highest Tc 6.92 K) |
| 70 nm | about 7.7 K | about 6.71-7.06 K | normal above about 0.22 T; resistive tail at about 0.1-0.22 T; at or near zero below |

Peak temperatures are T/Tc from Fig. 3 times the FMR Tc of Fig. S2 (reading ±0.1 K; an error in that Tc cancels in the product). A difference between the two setups' thermometers or samples could explain the offsets, but they change sign between samples (FMR Tc below the transport value for 30 nm, above the zero-field value for 45 nm), and the paper gives no calibration. The 0.5 T window is also the widest one, while the resonances occur at about 0.04-0.36 T (C-03). For 70 nm, overlap at some of those fields is possible. The excess does vanish on cooling and does lie below the FMR onset (C-05, B-05). Simultaneous resistance and FMR on one chip would settle it.

![Resistance against temperature in kelvin for three samples at fields from 0 to 0.5 T](figures/figS3_abc.png)

*Compare the temperatures of the transitions with the damping peaks near 5.2, 7.0 and 7.7 K. From Fig. S3(a-c) of Mangold et al., arXiv:2609.32947v1; CC BY 4.0; cropped.*

#### I-2: The vortex mechanism is not shown and faces geometric obstacles (E-10, E-02, E-04, F-03)

By the paper's own criterion an in-plane vortex needs a film thicker than √5 ξ(T), about 120 nm at 0.9 Tc; no layer is thicker than 70 nm, and the appeal to tilted vortices comes with no estimate. The proposed force needs spin polarized along the vortex axis, which in pumping is the static component of order θ². Power dissipated by vortices so driven is of order θ⁴, and an extra sink for that spin component changes the damping only by a relative amount of order θ², so it cannot change a small-angle linewidth at leading order (argument and its assumptions in E-04; the paper does not state the precession angle). No control switches vortices on and off. Enhanced pumping through Nb into Pt sinks, ascribed to triplet currents in stacks of this kind [C-002], is not discussed, although the reported enhancements are not narrow peaks [C-005]. Vortices may still contribute through other routes; that is a hypothesis. Because the attribution is open, the claim that FMR is established as a vortex probe falls with it.

### 3.2 Major

#### I-3: The model does not reproduce a peak (E-09)

In Fig. S6(a) the calculated curve is flat below Tc; the fall at lower temperature is a drawn, dashed expectation. Eq. (S9) makes the vortex term proportional to µs², so it vanishes in linear response. The curve uses µs = 2 Tc0 (about 1.4 meV for 7.9 K), while pumping cannot exceed about ħω (83 µeV at 20 GHz): even that bound reduces the 12 % to below 0.1 %. The cited framework [C-007] states that the diagonal spin conductivity can be set to its normal value. With ħ = kB = Tc0 = 1 I also could not reproduce the plotted amplitude.

![Model spin conductivity and resistivity against temperature](figures/figS6_model.png)

*The solid curve in (a) has no maximum; the dashed segment is not calculated. From Fig. S6 of Mangold et al., arXiv:2609.32947v1; CC BY 4.0; cropped.*

#### I-4: Excess above normal does not by itself point to vortices (D-01, D-06)

The abstract infers from the sign that quasiparticles cannot explain the excess, and p. 4 states that surpassing αn requires vortex motion. Coherence-factor theory without vortices also gives damping above the normal value [C-004; C-005]. What disfavours it is the width (p. 3, D-02), shown by published calculations for other parameters, not for these films.

#### I-5: Size and significance of the excess (B-01, B-02)

Peaks are +17 ± 15, +17 ± 15 and +12 ± 4 %. The error bars are undefined and no repeat is reported. Normal-state points scatter by up to 6 %.

#### I-6: Damping extraction and alternative artifacts below Tc (A-03, D-04, D-05)

Each frequency in one linear fit is measured at a different field, hence a different vortex and possibly superconducting state. Field-dependent broadening is documented for thicker Nb/Py/Nb, though the same source sees narrowing for films of 60 nm or less [C-010]. The Tc(H) argument uses the 4 K linewidth behaviour, while at 7.7 K the intercept is lower than at 9 K. Lateral nucleation is dismissed on the sharpness of the onset, which does not exclude a spread of local transitions.

#### I-7: Magnitude does not follow transport (C-06, E-07, E-08)

The excess returns to zero or below where R/Rn is still rising. The flux-flow formula is not a creep fraction and diverges at Tc. The consistency of size is asserted without numbers.

#### I-8: Isolation of the Nb contribution (A-01)

No reference film separates Nb from the Pt sinks behind it.

## 4. Minor and cosmetic points

- B-05: for 30 and 45 nm the peaks lie within the scatter of the H_an onset.
- E-06: Ref. 30 attributes its spin Seebeck peak to the coherence effect, not vortex coupling [C-008]; Ref. 31 does report coupling [C-009].
- F-01: Ref. 8 reports a coherence peak [C-003], and Ref. 6's own result is an enhancement [C-002]; both sit among citations for reduced damping.
- A-05: Tc(0) − Tc(0.5 T) is 0.16, 0.27 and 0.94 K, not 0.5-1 K for all.
- E-05: vortex-glass temperatures 0.1-1 K below Tc hold only at low fields [C-011, C-013].
- F-04: the data availability sentence names no location.
- Ref. [21] reads "at link" with no link.

## 6. References

Support their use: Refs. 11, 13 (width, C-004, C-005), 19, 23, 27, 31 (C-012, C-010, C-006, C-009). Support in part: Refs. 6 (abstract only), 8, 25, 26. Do not support the use made: Ref. 18 for the model, Ref. 30. Bell et al. (Ref. 5) does report reduced damping.

## 7. Methods

Line-shape fitting, the thickness series and the equal-current-density transport design are sound. Gaps: no common temperature scale; fits across changing field states; no angle, power, history or Pt-free control; undefined errors and no repeats; a model that does not compute the measured quantity; no data location.

## 8. What would settle the open questions

Items 1 and 2 address the Critical findings; item 3 the Major ones on quasiparticles.

1. Resistance and FMR on the same chip with one thermometer, at the resonance fields and field history.
2. Excess damping at the peak temperature against field angle, field history and rf power, with and without the Pt layers.
3. A linear-response calculation of α(T), including the coherence peak, for the measured Nb parameters.
4. Dense temperature steps and repeat cooldowns for all three samples, with errors defined.
5. All ΔH(f) data with intercepts, deposited.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: damping excess just below Tc | established in part |
| D-01: excess not explicable by quasiparticles | established in part |
| C-04: coincides with vortex-creep regime | not established |
| C-05: disappears into the pinned state | established in part |
| E-10: mobile vortices give a new channel | not established |
| F-03: FMR established as a vortex probe | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | This symmetric sample design minimizes spin-backflow asymmetries… | 2 | Partially Supported | Major | Medium |
| A-02 | The resonance field Hr and linewidth ∆H are extracted from a… | 1 | Supported | — | High |
| A-03 | The effective Gilbert damping parameter αeff is extracted using… | 2 | Partially Supported | Major | Medium |
| A-04 | from which the critical temperature Tc = 7.9 (7.2, 5.5) K is… | 2 | Partially Supported | Major | High |
| A-05 | Tc (H) is reduced by 0.5–1 K for H = 0.5 T compared to the… | 1 | Contradicted | Minor | High |
| A-06 | µ0 Hc2 = 1.15 T is determined for the sample with tNb = 30 nm in… | 1 | Supported | — | Medium |
| B-01 | We observe a distinct enhancement of the effective Gilbert damping… | 2 | Partially Supported | Major | Medium |
| B-02 | All samples exhibit the same characteristic enhancement of 12–17 %… | 2 | Unsupported | Major | High |
| B-03 | Above Tc , the damping remains essentially constant at the… | 1 | Supported | — | High |
| B-04 | Upon further cooling, a gradual decrease is observed which is more… | 1 | Supported | — | High |
| B-05 | First, the damping enhancement appears exclusively below the… | 2 | Partially Supported | Minor | Medium |
| C-01 | Below the sharp superconducting transition at Tc , a… | 1 | Supported | — | Medium |
| C-02 | At H = 0.5 T, the vortex-creep regime extends to 0.88 (0.92, 0.95)… | 1 | Supported | — | High |
| C-03 | Since the vortex state is highly hysteretic, it is justified to… | 2 | Unsupported | Major | High |
| C-04 | The enhancement coincides with the finite-resistance vortex-creep… | 2 | Unsupported | Critical | Medium |
| C-05 | and disappears upon cooling into the pinned vortex state | 2 | Partially Supported | Major | Medium |
| C-06 | Third, its magnitude follows the dissipative transport properties… | 2 | Contradicted | Major | High |
| D-01 | The damping exceeds its normal-state value and therefore cannot be… | 3 | Partially Supported | Major | Medium |
| D-02 | all predict damping enhancements that extend over a temperature… | 2 | Supported | — | Medium |
| D-03 | Magnetic impurity scattering is predicted to enhance the damping… | 1 | Supported | — | Medium |
| D-04 | this artifact would produce an apparent reduction of αeff near Tc… | 2 | Unsupported | Major | Medium |
| D-05 | Finally, an inhomogeneous, lateral nucleation of superconductivity… | 2 | Unsupported | Major | Medium |
| D-06 | Surpassing αn requires vortex motion | 3 | Contradicted | Major | High |
| E-01 | With √ 5 ξ = 37.8 nm, the criterion for the existence of in-plane… | 1 | Supported | — | Medium |
| E-02 | Therefore, this concept is applicable to all presented samples. | 3 | Contradicted | Critical | Medium |
| E-03 | a spin accumulation gradient can exert a force on vortices which… | 1 | Supported | — | Medium |
| E-04 | These mobile vortices, driven by an orthogonal gradient in the… | 3 | Unsupported | Critical | Medium |
| E-05 | the vortex-glass transition occurs 0.1–1 K below Tc [25, 26], in… | 2 | Partially Supported | Minor | Medium |
| E-06 | spin Seebeck experiments near Tc , which detected a coupling… | 2 | Partially Supported | Minor | High |
| E-07 | The fraction of the film driven into the vortex-creep regime, ρf… | 2 | Unsupported | Major | Medium |
| E-08 | The observed excess damping of 12–17 % is thus consistent with a… | 2 | Unsupported | Major | Medium |
| E-09 | we find that the temperature dependence of the spin conductivity… | 3 | Contradicted | Major | High |
| E-10 | indicating that mobile Abrikosov vortices provide an additional… | 3 | Unsupported | Critical | Medium |
| F-01 | the opening of the superconducting gap below the critical… | 1 | Partially Supported | Minor | Medium |
| F-02 | To date, experimental evidence for such a dissipation channel has… | 2 | Supported | — | Low |
| F-03 | These results establish ferromagnetic resonance as a sensitive… | 3 | Unsupported | Critical | Medium |
| F-04 | The data that support the findings of this article are openly… | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Bell, S. Milikisyants, M. Huber, J. Aarts, Spin dynamics in a superconductor-ferromagnet proximity system, Phys. Rev. Lett. 100, 047002 (2008) | full_text | confirmed |
| C-002 | K.-R. Jeon et al., Enhanced spin pumping into superconductors provides evidence for superconducting pure spin currents, Nature Materials 17, 499 (2018) | abstract | confirmed |
| C-003 | Y. Yao et al., Probe of spin dynamics in superconducting NbN thin films via spin pumping, Phys. Rev. B 97, 224414 (2018) | full_text | confirmed |
| C-004 | M. Inoue, M. Ichioka, H. Adachi, Spin pumping into superconductors: A new probe of spin dynamics in a superconducting thin film, Phys. Rev. B 96, 024414 (2017) | full_text | confirmed |
| C-005 | M. Silaev, Large enhancement of spin pumping due to the surface bound states in normal metal-superconductor structures, Phys. Rev. B 102, 180502 (2020) | full_text | confirmed |
| C-006 | J. P. Morten, A. Brataas, G. E. Bauer, W. Belzig, Y. Tserkovnyak, Proximity-effect-assisted decay of spin currents in superconductors, EPL 84, 57008 (2008) | full_text | confirmed |
| C-007 | T. Taira, Y. Kato, M. Ichioka, H. Adachi, Spin Hall effect generated by fluctuating vortices in type-II superconductors, Phys. Rev. B 103, 134417 (2021) | full_text | confirmed |
| C-008 | M. Umeda et al., Spin-current coherence peak in superconductor/magnet junctions, Appl. Phys. Lett. 112, 232601 (2018) | full_text | confirmed |
| C-009 | H. Sharma, Z. Wen, M. Mizuguchi, Spin Seebeck effect mediated reversal of vortex-Nernst effect in superconductor-ferromagnet bilayers, Sci. Rep. 13, 4425 (2023) | full_text | confirmed |
| C-010 | K.-R. Jeon et al., Effect of Meissner screening and trapped magnetic flux on magnetization dynamics in thick Nb/Ni80Fe20/Nb trilayers, Phys. Rev. Applied 11, 014061 (2019) | full_text | confirmed |
| C-011 | J. E. Villegas, J. L. Vicent, Vortex-glass transitions in low-Tc superconducting Nb thin films and Nb/Cu superlattices, Phys. Rev. B 71, 144522 (2005) | full_text | confirmed |
| C-012 | H. Adachi, Y. Kato, J.-I. Ohe, M. Ichioka, Time-dependent Ginzburg-Landau theory of the vortex spin Hall effect, Phys. Rev. B 109, 174503 (2024) | full_text | confirmed |
| C-013 | S. M. Altanany, I. Zajcewa, T. Zajarniuk, A. Szewczyk, M. Z. Cieplak, Vortex dynamics in disordered niobium thin films, Phys. Rev. B 109, 214504 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. 6 was read only as an abstract; its full text was not reachable (repository host refused by this session's network; no arXiv copy found).
- Other sources were read as arXiv preprints where so noted; Ref. 31 as the Europe PMC full text.
- Refs. 1-4, 7, 9, 10, 12, 14-17, 20-22, 24, 28, 29 and 32-36 were not opened; Ref. 28 (Tinkham) criterion is taken as the paper states it.
- Core checklist benchmark sources were not opened; the checklist uses them only as prompts.
- One web search for prior work; its result list included a third-party page about this paper, which was not opened.
- Raw data are not available. Plot values were read from rendered figures.
- Peak widths in the cited calculations were read from their figures.
- The order-of-magnitude arguments in E-04 and E-09 are the reviewer's own and should be checked by a specialist.
