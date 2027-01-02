# Review of "Evidence of anomalous Hall crystals in moiré rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2611.14067v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports hysteretic Chern insulators near two holes per moiré cell in pentalayer rhombohedral graphene, with current-induced noise and memory, and concludes that they are anomalous Hall crystals (AHCs): electron crystals whose own periodicity creates the Chern band. The transport and noise observations are largely established: a clean C = 2 quantized anomalous Hall loop, gate hysteresis, telegraph and broadband noise above a current threshold, and repetition of these in a second device. The step from these to an AHC is not. The central argument, that noise and hysteresis survive to higher temperature than quantization so charge order is the parent, does not follow: the paper's own anomalous Hall signal (at ±50 mT) is still about half its base value at 0.8 K, where the noise has nearly vanished (Fig. 4C-D), and loss of quantization does not mark the onset of any order. The data are consistent with an AHC but do not separate it from a Chern insulator that merely coexists with a pinned or switching texture.

**In plain language.** The experiment sees a material that conducts along its edges in a quantized way and that becomes noisy when pushed with enough current. The authors argue that the electrons have formed a crystal that causes the quantized behaviour. The noise shows that something in the sample is stuck in several possible arrangements, but it does not show that this is a crystal, or that it causes the quantization.

## 2. What the paper establishes

- Pronounced gate hysteresis near ν = -2.4, with either gate axis scanned fast (A-02).
- Chern states labelled C = 2, -1 and -2, the first two with field loops, the last from maps only (B-01); a clean quantized loop at C = 2 (B-02), with sign and size of the Hall response changing across a small range of ν and D (B-04).
- No Chern insulator at a neighbouring integer filling that these states could descend from (B-05).
- Telegraph and broadband noise above a current threshold, persisting to fields well above coercivity (C-01, C-03, C-05), and scan-to-scan memory below it (C-11).
- Loss of quantization at small current and temperature (D-01).

The field dependence of the noise (Fig. 3A) is a well-chosen control against magnetic domains, the noise maps show the signal tied to one region of the phase diagram, and a second aligned device repeats the main transport and noise features (with the limits in A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The temperature and current hierarchy does not make charge order the parent (D-03, D-04)

Fig. 4C gives zero-bias anti-symmetrized Rxy of about 0.48, 0.26 and 0.19 h/e² at base temperature, 0.8 K and 1.0 K. At 0.8 K the noise peak is about 3 % of its low-temperature value and the hysteresis about 15 %. Rxy there is about 54 % of base, and the ordinary Hall contribution at 50 mT (about 7e-4 h/e²) is negligible. No loop is shown at that temperature, so the signal may be field-induced there; either way the onset of the Hall response is not located below that of charge order. The paper compares noise instead with the temperature at which quantization is lost (about 150 mK), but that is an activation scale which lies below the ordering temperature of any quantum anomalous Hall insulator. The same holds for currents: a noise threshold above the QAH breakdown current orders two thresholds, not two phases (D-04). Noise at breakdown is known for crystals that only coexist with a Hall insulator [C-001]. To resolve: onset temperatures of both orders, by comparable criteria at one (ν, D), with a probe of charge order that does not rely on depinning.

### 3.2 Major

#### I-2: The AHC identification is consistent with the data but not selected by them (E-01, C-09)

Charge order is inferred by excluding magnetic and Chern domains and heating; only the first exclusion holds. No signature specific to a sliding lattice is shown. Sliding solids can show washboard peaks at frequencies proportional to current [C-002]; only broadband and telegraph noise appear here, which also arise without sliding, from interacting fluctuators and at a phase transition [C-003]. What stands is a collective state with metastable, pinned configurations overlapping the Chern states. To resolve: washboard peaks or imaging of a crystal in this pocket, tied to the onset of the Hall response.

#### I-3: Heating and domain switching are not excluded (C-04, C-07)

Page 5 says heating is unlikely and promises further discussion that does not appear. In Fig. 4B the noise ridge moves from about 21 nA at base to about 9 nA at 0.8 K, which heating across a fixed temperature could produce, as could a temperature-dependent depinning threshold. At 14 nA the noise is strongest in a compact spot near ν ≈ -2.38, D ≈ 0.056 V/nm (Fig. S8A), in the resistive region between the C = +2 and negative-C states, where the argument says Chern-domain noise should appear. To resolve: electron thermometry against current, and onset-current maps compared with the transition boundaries.

![Noise maps at five bias currents](figures/figS8.png)

*What to look at: panel A (14 nA), the bright spot between the positive and negative Hall regions of Fig. 1H. From Fig. S8 of H. Li et al., arXiv:2611.14067v2; cropped from the page, caption removed.*

#### I-4: Valley switching is not ruled out as the source of the memory (A-05)

The paper calls its hysteresis distinct from valley or Chern switching, but its Hall signal depends on sweep direction (Figs. S3D-F, S5C-D). Hysteretic Hall sign changes from magnetic switching are reported in pentalayer mRG in this filling region [C-005]. To resolve: gate-sweep hysteresis at fields well above coercivity.

#### I-5: Incommensurability needs a density calibration and a Středa test (B-03)

The C = 2 and C = -1 states shown quantitatively lie near -5/2 and -7/3 within their widths. No Středa slope or fan is shown, and the ν axis carries a 2 % inconsistency (a = 12.7 nm gives n_M = 0.716e12 cm⁻², not 0.73e12), worth 0.05 in ν. Applying a = 12.7 nm would move both states away from those fractions, so the calibration decides the point and is not given. To resolve: fan diagrams and density calibration.

## 4. Minor and cosmetic points

- B-01: C = -2 has no loop or line cut; the maps read near -0.5 h/e² (no severity; verdict Supported).
- E-05: extended QAH states are called non-topological crystals, but the main source cited leaves that and an anomalous Hall crystal as two open pictures [C-004].
- E-06: "only emerge" at small twist angle rests on an Rxx map of one misaligned device (Fig. S10B).
- A-01: Device 2 does not repeat the field or temperature tests.
- A-03: Fig. 1C also shows hysteresis near ν = 0 and ν = -2, contrary to the text.
- A-04: confinement of hysteresis does not exclude every contact effect.
- A-06: the bias pulse is not shown to reach a ground state.
- C-02: corner frequencies of 0.6 and 1.1 Hz are below the measured band shown.
- C-06 (cosmetic): guide curves sit at 13-17 nA, not 20 nA.
- C-08: noise maps stop at ν ≈ -2.61, not -2.7.
- C-10: metastability is shown, its charge-order origin is not.
- C-12: the STM comparison is to hexalayer graphene with metallic crystals [C-007].
- C-13: noise, hysteresis and quantized regions overlap broadly but do not coincide.
- D-02: hysteresis persists to about 1 K and was measured at D = 75 mV/nm, not 56.
- E-02: the priority claim was not checked by a systematic search.
- E-03: one cited source reports fractional, not incommensurate, fillings [C-006].
- Reference [17] lacks its journal details.
- dVxy/dI at -50 mT has opposite signs in Figs. 2A and S7A; the magnetic history should be stated.

## 6. References

The 43 records checked match. [18], [39] support their uses; [36] supports the sliding analogy in part, and also shows noise at a phase transition. [21] supports incommensurate extended QAH states but not a settled non-topological reading. [30] describes fractional fillings. [46] reports magnetic-switching hysteresis in the same filling region, which the paper cites only for the resistive feature. [47] is a loose analogy. [32], [33] and [5] support their uses. [20], [22], [29], [34], [35] were not opened.

## 7. Methods

Transport loops at C = 2 and C = -1 and position and field controls on the noise are sound. Gaps: no fan diagrams or density calibration; noise record length, fit ranges and uncertainties unstated; no test separating heating, switching and depinning; field history for the ±50 mT maps unstated; data not deposited.

## 8. What would settle the open questions

Smallest set for the Critical finding: item 1.

1. Charge-order onset, by a probe independent of depinning (local imaging, washboard peaks), against the anomalous Hall onset at one (ν, D).
2. Electron thermometry under bias and onset-current maps.
3. Landau fans for each Chern state.
4. Gate hysteresis above the coercive field.
5. A C = -2 loop, and noise and Hall data on misaligned devices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: experimental evidence of AHCs | established in part (consistent with, not selective) |
| B-01: series of distinct Chern insulators | established |
| B-03: incommensurate, continuous filling range | established in part |
| C-03: current-induced noise and memory | established |
| A-02: pronounced gate hysteresis | established |
| C-09: noise from a charge-ordered state | established in part |
| D-03: charge order is the parent state | not established |
| B-05: no Chern insulator at nearby integers | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Second device | observation | Partially Supported | Minor | High |
| A-02 | Gate hysteresis | observation | Supported |  | High |
| A-03 | Hysteresis only near one place | observation | Contradicted | Minor | High |
| A-04 | Confinement excludes contact artefacts | interpretation | Partially Supported | Minor | Medium |
| A-05 | Memory effect distinct from valley/Chern switching | interpretation | Unsupported | Major | Medium |
| A-06 | Bias-annealed protocol | method | Partially Supported | Minor | Medium |
| B-01 | Chern insulators with C = -2, -1, 2 | observation | Supported |  | Medium |
| B-02 | QAH loop at C = 2 | observation | Supported |  | High |
| B-03 | No commensurability; continuous filling range | interpretation | Partially Supported | Major | Medium |
| B-04 | Chern number changes sign and size | observation | Supported |  | Medium |
| B-05 | No Chern insulators at nearby integer fillings | comparison | Supported |  | Medium |
| C-01 | Telegraph noise | observation | Supported |  | High |
| C-02 | Lorentzian fits | model | Partially Supported | Minor | High |
| C-03 | Current-induced broadband noise and memory | observation | Supported |  | High |
| C-04 | Heating is unlikely | interpretation | Unsupported | Major | Medium |
| C-05 | Magnetic domains excluded | interpretation | Supported |  | Medium |
| C-06 | Onset current in the line cuts | quantity | Contradicted | Cosmetic | High |
| C-07 | Chern-number domain fluctuations excluded | interpretation | Unsupported | Major | Medium |
| C-08 | Extent of the noisy region | quantity | Partially Supported | Minor | High |
| C-09 | Noise arises from charge-ordered domains | interpretation | Partially Supported | Major | Medium |
| C-10 | Hysteresis from degenerate domain configurations | interpretation | Partially Supported | Minor | Medium |
| C-11 | Scan-to-scan variation below threshold | observation | Supported |  | High |
| C-12 | Similar fluctuations in STM | citation | Partially Supported | Minor | High |
| C-13 | Overlap of noise, QAH and hysteresis | observation | Partially Supported | Minor | Medium |
| D-01 | Quantization lost early | quantity | Supported |  | High |
| D-02 | Noise and hysteresis vanish at 800 mK | quantity | Partially Supported | Minor | High |
| D-03 | Charge order is the parent of the Chern insulator | interpretation | Unsupported | Critical | High |
| D-04 | Higher onset current and insensitivity corroborate the hierarchy | interpretation | Unsupported | Major | High |
| E-01 | Experimental evidence of AHCs | interpretation | Partially Supported | Major | Medium |
| E-02 | Direct evidence was missing | significance | Cannot Evaluate | Minor | Medium |
| E-03 | Chern insulators at incommensurate fillings | citation | Partially Supported | Minor | Medium |
| E-04 | Moiré role in STM and twist-angle work | citation | Supported |  | High |
| E-05 | Reentrant and extended QAH states have non-topological crystals | citation | Partially Supported | Minor | Medium |
| E-06 | States emerge only at small twist angle | comparison | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cooper et al., PRL 90, 226803 (2003) | full_text | confirmed |
| C-002 | Madathil et al., PRL 131, 236501 (2023) | full_text | confirmed |
| C-003 | Liu et al., Nano Lett. 18, 3630 (2018) | full_text | confirmed |
| C-004 | Lu et al., Nature 637, 1090 (2025) | full_text | confirmed |
| C-005 | Waters et al., arXiv:2408.10133 | full_text | confirmed |
| C-006 | Zheng et al., arXiv:2604.26643 | full_text | confirmed |
| C-007 | Sun et al., arXiv:2609.12057 | full_text | confirmed |
| C-008 | Huo et al., arXiv:2510.15309 | full_text | confirmed |
| C-009 | Wang et al., arXiv:2608.12478 | full_text | confirmed |
| C-010 | Dong et al., PRL 133, 206503 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Values from colour maps were read from 300 dpi renderings; allow about ±0.05 to ±0.1 h/e² and ±0.02 in ν.
- No raw data were available.
- [21], [39], [36], [5], [18] were read as arXiv versions; published versions were not opened. Sources were read by search for the relevant passages, not cover to cover.
- Citation verification covers the sources this review relies on (Appendix B). The paper's references [20], [22], [29], [34], [35] and its background references were not opened, and [8, 11, 13, 14, 24, 26, 29, 37] had no identifier checked; the review draws no conclusion about what they say.
- No systematic literature search was made for the priority claim.
