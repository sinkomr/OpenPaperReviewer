# Review of "Josephson dynamics in a continuously driven polariton molecule revealed by multiport homodyne detection"

| | |
|---|---|
| Paper | arXiv:2612.31064v1 (18 December 2026), with appended supplement |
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

The paper measures, with two-channel multiport homodyne detection, delayed correlations between the two pillars of a polariton molecule under chopped cw pumping. The central observation holds: the amplitude correlation and the relative-phase variance oscillate with delay at about h/ΔE at two pump settings and are flat when only one mode condenses. The negative, oscillating correlation excludes mode switching and thermal light, so the reading as a superposition of the two modes stands. One headline statement goes further than the evidence, and it is the most important point: the abstract says the decay of correlations measures the condensate's coherence time, but no coherence time is extracted. Smaller points concern calibration, unexplained scatter, the fitted model and closely related work that is not cited.

**In plain language.** Two tiny light-matter condensates sit side by side. By comparing their light with a small time offset, the authors see a regular back-and-forth that ordinary averaged pictures hide. That result is convincing. The data also show the signal weakening at long offsets, but the paper does not work out how long the coherence lasts.

## 2. What the paper establishes

- Two-mode condensation with about 370 and 280 µeV splitting and a single-mode setting (A-03, A-04, A-05), with standard threshold behaviour (A-02).
- Joint quadratures of both pillars by 16-port homodyne detection (B-01), with an offset-invariant phase measure (B-05).
- Delay oscillations of the amplitude correlation at peak-to-peak about 0.5 (C-01), periods within a few per cent of h/ΔE (C-02), in antiphase with the phase variance (C-04), visible to 100-200 ps in the correlation (D-01).
- A flat trace and well-locked phase in the single-mode setting, which serves as a control (C-03, C-06).
- Josephson oscillations in the sense of beating between two coupled, simultaneously and coherently occupied modes (F-02, F-03).
- Dynamics that time-averaged images do not show (F-04), tunable by the second pump (F-05).
- The statement that tunnel-junction oscillations had only been seen after pulses is consistent with the sources opened here (F-01; search not exhaustive).
- The noise-reduced estimate of the oscillation amplitude and the effect of additive noise are correct (E-05, E-06), and the model reproduces the correlation curves once fitted (E-01). The model also includes the detection noise, which helps the comparison.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No coherence time is extracted (D-03)

The abstract says the decay measures the condensate's coherence time, but no time, fit or uncertainty for the two-mode decay appears (abstract; Figs. 3, 4a). The fitted amplitude falls from about 0.22 at 0-50 ps to 0.04-0.09 at 100-200 ps, not monotonically. The "order of 200 ps" on p. 8 refers to the single-mode phase variance and is not fitted. What decays in ρ is the two-mode beat, which also loses contrast if the splitting drifts. A fitted envelope over a continuous delay range, compared with each mode's g(1), would settle it. Without it, the data support only that the delayed correlations weaken between tens and hundreds of picoseconds.

## 4. Minor and cosmetic points

- Eq. 10 and the text on p. 14 infer a superposition from the oscillation alone. Independent thermal fields also give an oscillating ρ; it is the negative values that exclude them (F-03 note; methods, Topic 3). No fixed or correlated phase between the two modes is shown, and "coherent superposition" should be read as both modes coherently present together.
- Töpfer et al. [C-002] observed, under quasi-cw non-resonant pumping, delay-resolved beating between two ballistically coupled polariton condensates and compared it with Josephson population transfer. It is not a tunnel junction, so the priority statement stands, but the work should be cited and distinguished (F-01 note).
- Correlation scatter at long delay (rms about 0.01-0.02, depending on smoothing) is far above the 4×10⁻⁴ expected from 7×10⁶ independent samples; samples per delay and chopper handling are not stated (B-02).
- Channel efficiencies and vacuum calibration are not given; the A_L − A_R offset in the single-mode state depends on them (B-04).
- The Husimi "width" is undefined and its formula does not follow from the variance used in Eq. 4 (B-06).
- The S parameter set is labelled ΔE = 0 µeV; J varies 1.7× and is called a slight variation (E-04).
- "Excellent" agreement is qualitative (E-02); statistical equivalence of simulated and measured points is not tested and histogram offsets differ (E-03).
- The 200 ps dephasing scales are not fitted or observed beyond 200 ps (C-07, D-02).
- The increase of J is not separable from δ (A-06); ϕr = 0 cannot be measured here (C-08).
- Reservoir confinement to the left pillar conflicts with the model's right-pillar reservoir (A-01).
- "Unprecedented resolution" has no metric (F-06).
- Data link is a placeholder (F-08).
- Reference [8] does not concern Josephson oscillations (F-07, Cosmetic). Reference [4] is a pulsed experiment cited among cw ones.
- Periods are quoted without uncertainties; single cycles range about 9.6-13.3 ps (C-02). Supplementary Note 2 and the captions of Supplementary Figs. 1-2 put the delay on different pillars (C-05).

## 6. References

[2] and [36] (read as preprints), [39] (preprint) and [37] (published open text) report pulsed Josephson-type observations, as used. [5] (preprint) supports two-mode condensation and reservoir effects on coupling; its reduction of the coupling is shown for a centred pump. [4] (abstract) used pulsed pumping. [8] (abstract) is about laser transverse patterns. The other references were checked for record only; corrections exist on [35], [37] and [52], and no verdict depends on them.

## 7. Methods

The homodyne scheme and the choice of delay correlations are sound (Topics 1, 2). The delayed correlations distinguish a superposition from switching and thermal light (Topic 3). The gaps are calibration and sample accounting, fitted model parameters (Topic 4), no coherence-time extraction (Topic 5) and no data (Topic 6).

## 8. What would settle the open questions

1. Envelope fit of ρ(τ) to several hundred ps with uncertainties, beside g(1)(τ) of each mode (I-1). This alone settles the one Major finding.
2. Samples per delay, chopper selection, vacuum calibration, channel efficiencies, repeated scans.
3. Raw quadratures and code.
4. State what the exclusion of thermal light rests on; cite and distinguish [C-002].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: both molecular states condense | established |
| C-01: ρ(τ) oscillates | established |
| C-02: periods match ΔE | established |
| C-03: no oscillation in single-mode state | established |
| D-03: decay measures coherence time | established in part |
| F-01: previously only pulsed | established |
| F-02: Josephson oscillations of amplitude and phase | established |
| F-03: coherent superposition | established |
| F-04: hidden correlations revealed | established |
| F-05: optical control of period and suppression | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | pump confined to the left site | 1 | Partially Supported | Minor | Medium |
| A-02 | linewidth narrowing and condensation | 1 | Supported | none | High |
| A-03 | two-mode emission at P_R = 0 | 1 | Supported | none | High |
| A-04 | splitting reduced to 280 µeV | 1 | Supported | none | High |
| A-05 | single-mode regime | 1 | Supported | none | Medium |
| A-06 | tunneling increased by the reservoir | 2 | Unsupported | Minor | Medium |
| B-01 | 16-port homodyne reconstruction | 1 | Supported | none | Medium |
| B-02 | 7 million points, sufficient statistics | 1 | Partially Supported | Minor | Medium |
| B-03 | rings from phase averaging | 1 | Supported | none | High |
| B-04 | larger amplitude in the left condensate | 1 | Partially Supported | Minor | Medium |
| B-05 | circular variance as a measure | 1 | Supported | none | High |
| B-06 | Husimi width formula | 1 | Unsupported | Minor | Medium |
| C-01 | ρ(τ) oscillates with contrast about 0.5 | 2 | Supported | none | High |
| C-02 | periods match the splittings | 2 | Supported | none | Medium |
| C-03 | no oscillation in the ground-state regime | 1 | Supported | none | High |
| C-04 | variance in antiphase with ρ | 2 | Supported | none | High |
| C-05 | larger variance at larger splitting | 2 | Supported | none | Medium |
| C-06 | variance near zero at τ = 0 | 1 | Supported | none | High |
| C-07 | monotonic rise, 200 ps dephasing | 2 | Partially Supported | Minor | Medium |
| C-08 | running, oscillating and locked phase at zero | 2 | Partially Supported | Minor | Medium |
| D-01 | oscillation survives to 100-200 ps in ρ | 2 | Supported | none | Medium |
| D-02 | complete dephasing only beyond 200 ps | 2 | Unsupported | Minor | Medium |
| D-03 | decay measures the coherence time | 2 | Partially Supported | Major | High |
| E-01 | model ρ agrees with data | 2 | Supported | none | Medium |
| E-02 | excellent agreement of theory and experiment | 2 | Partially Supported | Minor | High |
| E-03 | statistical equivalence of simulated points | 2 | Unsupported | Minor | Medium |
| E-04 | slight variation of J | 1 | Partially Supported | Minor | High |
| E-05 | estimate ρ ≃ −0.25 cos ω0τ | 1 | Supported | none | High |
| E-06 | additive noise lowers amplitude only | 1 | Supported | none | High |
| F-01 | oscillations only seen after pulses | 2 | Supported | none | Medium |
| F-02 | Josephson oscillations of amplitude and phase seen | 2 | Supported | none | Medium |
| F-03 | coherent superposition demonstrated | 2 | Supported | none | Medium |
| F-04 | delay reveals hidden correlations | 2 | Supported | none | High |
| F-05 | optical tuning of period and suppression | 1 | Supported | none | High |
| F-06 | unprecedented resolution | 2 | Unsupported | Minor | Medium |
| F-07 | reference 8 for hidden Josephson oscillations | 1 | Unsupported | Cosmetic | Medium |
| F-08 | data availability link | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lvovsky and Raymer, Rev. Mod. Phys. 81, 299 (2009) | full_text | confirmed |
| C-002 | Töpfer et al., Commun. Phys. 3, 2 (2020) | full_text | confirmed |
| C-003 | Abbarchi et al., Nat. Phys. 9, 275 (2013) | full_text | confirmed |
| C-004 | Lagoudakis et al., PRL 105, 120403 (2010) | full_text | confirmed |
| C-005 | Adiyatullin et al., Nat. Commun. 8, 1329 (2017) | full_text | confirmed |
| C-006 | Galbiati et al., PRL 108, 126403 (2012) | full_text | confirmed |
| C-007 | Christopoulos et al., PRL 98, 126405 (2007) | abstract | confirmed |
| C-008 | Coates et al., PRA 49, 1452 (1994) | abstract | confirmed |
| C-009 | Tanese et al., Nat. Commun. 4, 1749 (2013) | full_text | confirmed |

## Appendix C: Limits of this review

Numbers from figures were digitized from the embedded images. C-001 to C-006 were read as arXiv versions; C-007 and C-008 only as abstracts; C-009 as the published open text. "Citation verification: all" covers the sources in Appendix B, on which the review relies. Most of the paper's references were checked for bibliographic record only. The literature search for earlier stationary-state Josephson observations was not exhaustive. No raw data were available. The Monte Carlo is an idealized two-mode test, not a model of this device.
