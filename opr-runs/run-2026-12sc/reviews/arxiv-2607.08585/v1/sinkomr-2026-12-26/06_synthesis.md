# Review of "Vortex Dynamics in Magic-Angle Twisted Graphene"

| | |
|---|---|
| Paper | arXiv:2607.08585v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses a gate-defined Josephson junction in magic-angle four-layer graphene to watch vortices enter and leave the leads, and extracts switching rates from 7 to about 115 mK. The sensing and the two-timescale telegraph noise are well shown. Two headline interpretations are stronger than the analysis: the slow state is not shown independently to be a trapped vortex, and thermal activation rests on a few points and mainly on the exit rates. The saturation of rates and the hedged tunneling reading stand, although noise-driven switching is not tested.

**In plain language.** The experiment can detect tiny magnetic whirls entering and leaving a superconducting strip. That part holds up. The explanation of how they move at the lowest temperatures, by quantum tunneling, is plausible but not yet proven. A few numbers and labels need correcting.

## 2. What the paper establishes

- The junction responds to vortex events in the leads (A-01), with Fraunhofer behaviour of a weak-screening film (A-02) and an estimate placing it in the short-junction limit (A-04, recomputed).
- With weak leads, V(t) shows telegraph switching with two well-separated sets of timescales that can be analysed separately (C-01, C-07).
- The reversal of the voltage-level assignment near 45 mK leaves the rates continuous, a good internal check (C-04).
- The first Fraunhofer zero moves down with temperature (B-05).
- The pristine exit rate is nearly flat at low temperature and rises steeply above about 100 mK, following an Arrhenius form with barrier near 2.6 K if ν0 = 2×10^11 Hz.
- The rates vary weakly up to 75–80 mK (at most about threefold to 75 mK) and rise steeply above (D-03).
- The junction critical current still varies between 7 and 70 mK (Fig. 2), which argues against simple electron overheating as the cause of the flat rates. With the size of S, this makes tunneling a fair suggestion (D-04), not a demonstration.

Ref. [47] (arXiv:2601.21735, cited) already reports the pristine-channel rates, barrier, attempt frequency, action range and tunneling reading [C-002]. New here are the distant-state rates, the temperature dependence of the Fraunhofer pattern, and the junction-vortex discussion.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Identity of the slow "trapped vortex" state (C-03)

Two slow states with different fast rates and voltages are shown (Figs. 3, 5). No measurement ties the slow state to a vortex at a position: a charge or gate fluctuator or a disorder rearrangement could also give two states; junction metastability is argued against (C-06). A trapped vortex is plausible, and the abstract words it as an interpretation, but Sec. VI states without that hedge that the slow vortices control the fast ones. A field-history or cooldown test, or a fitted position reproducing both the voltage step and the rate change, would decide.

#### I-2: Thermal activation above 100 mK (D-01)

The exit data agree with the paper's numbers: with ν0 = 2×10^11 Hz the pristine exit rate gives U = 2.61–2.65 K at 100–115 mK, and a free fit over the same points gives 2.5 K and 6×10^10 Hz (both recomputed from the figure). The test is weak, though: four points spanning 15 per cent in 1/T fix two parameters, no plot or uncertainty is shown, and B0 changes with temperature, so U may not be constant. Entry rates give ν0 near 10^6 Hz or no rise at all; Sec. V says so, the abstract does not. The claim holds for exit rates, as consistency. An ln Γ against 1/T plot with ranges and uncertainties would settle it.

## 4. Minor and cosmetic points

- D-06 (Contradicted): Fig. 6(c,d) use ν0 = 1.0×10^11 Hz, not the 2×10^11 Hz in the caption (Γ e^S = 1.00×10^11 Hz at every plotted temperature). All S values shift by 0.69 with the stated value.
- D-05 (Contradicted): the cyan channel saturates near S/ħ = 29, outside "24–27".
- E-03 (Contradicted): the data DOI did not resolve on 2026-12-26 [C-007].
- D-03, D-04 (Supported, with caveats): the distant-state exit rate roughly doubles by 65 mK and reaches five times its 10 mK value at 80 mK; no dependence on current or field excludes noise-driven switching. The introduction states tunneling without the abstract's hedge.
- D-02: U and ν0 have no ranges or uncertainties; the 2.0 K fit uses data below 100 mK.
- C-08: the correction formula inverts mean dwell times, while rates come from histogram fits; affects only the fastest points (up to about 30 per cent at 95 mK) [C-004].
- C-09: Γdet (s^-1) is compared with a 1.1 kHz cutoff; the 200 Hz digital filter would give a similar rate.
- C-02: slow segments at 7 mK last 200–350 s, not about 10^3 s.
- C-05: V(4 nA) at 2 mT differs between Fig. 3 (about 1.2 µV) and Fig. 4 (0.74 µV).
- D-07, D-08, D-09: λL carries an order-unity factor; the agreement with [65, 66] is qualitative; no barrier width from G(y) is computed, R□ is unsourced, and the departure from the cubic-parabola S(T) that Ref. [47] reports is not mentioned.
- B-02, B-03: fits show compatibility, not uniqueness. B-04: no fit of the alternative is shown. B-06: speculation.
- E-01: no rate is measured against field.
- Cosmetic, not a registered claim: the text says rates are unavailable near 45 mK, while Fig. 6(b,d) has points at 45 and 50 mK and gaps elsewhere; data stop near 115 mK although the text quotes 120 mK.

## 6. References

[46] supports the sensor and the ρs value; its comparison with other stiffness work is qualitative [C-001]. [47] supports what it is cited for and overlaps substantially [C-002]. [49] supports the Fraunhofer form [C-003]. [70] supports a bandwidth correction but not this formula for histogram rates [C-004]. [48] supports the sensing principle [C-006]; [67] supports the outlook as an analogy [C-005]. Other references were checked at most for their records.

## 7. Methods

- Sensing and state assignment: sound, apart from the untested slow state.
- Waiting-time analysis: described in useful detail; correction and filter consistency need attention.
- Activation and tunneling: exit fits reproduce; ranges, uncertainties and a discriminating test are missing.
- Uncertainties: scatter exceeds plotted bars in Fig. 6(a).
- Data: repository link not live on the review date.

## 8. What would settle the open questions

1. Low-temperature rates against I* and B* (tunneling against noise).
2. Arrhenius plots with fit ranges, uncertainties and event counts.
3. History or cooldown tests of the slow state.
4. Re-fit of fast rates with the detection model applied to the fitted statistic.
5. A live data deposit and a corrected Fig. 6 caption or panels.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: junction senses individual vortices | established |
| C-01: telegraph noise from fast fluctuations | established |
| C-03: modulation by quasi-stationary vortices | established in part |
| C-07: timescales allow disentangling | established |
| D-01: thermal activation above 100 mK | established in part |
| D-03: rates saturate below 80 mK | established |
| D-04: sharp transition to tunneling suggested | established, as a suggestion |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | junction as single-vortex sensor | 2 | Supported | — | Medium |
| A-02 | weak-screening Fraunhofer form | 1 | Supported | — | High |
| A-03 | asymmetric pattern from a near vortex | 1 | Supported | — | Medium |
| A-04 | short-junction limit | 2 | Supported | — | Medium |
| B-01 | noisy feature near the first zero | 1 | Supported | — | High |
| B-02 | single path and maximal shift | 2 | Partially Supported | Minor | Medium |
| B-03 | second maximum from a near-junction vortex | 2 | Partially Supported | Minor | Medium |
| B-04 | alternative fits the main peak worse | 1 | Unsupported | Minor | High |
| B-05 | B0 falls with temperature | 1 | Supported | — | High |
| B-06 | junction superfluid suppression | 2 | Unsupported | Minor | High |
| C-01 | telegraph noise in V(t) | 2 | Supported | — | Medium |
| C-02 | distant-vortex timescale | 1 | Partially Supported | Minor | Medium |
| C-03 | trapped vortices modulate fast fluctuations | 2 | Partially Supported | Major | Medium |
| C-04 | level assignment and its reversal | 2 | Supported | — | High |
| C-05 | cyan level as distant vortex | 2 | Partially Supported | Minor | Medium |
| C-06 | two dissipative levels against junction metastability | 2 | Supported | — | Medium |
| C-07 | timescale separation allows analysis | 2 | Supported | — | High |
| C-08 | bandwidth correction | 1 | Partially Supported | Minor | Medium |
| C-09 | detection rate against filter limit | 1 | Partially Supported | Minor | Medium |
| C-10 | silent segments above 100 mK | 1 | Supported | — | High |
| D-01 | thermal activation above 100 mK | 2 | Partially Supported | Major | Medium |
| D-02 | barriers and attempt frequencies | 2 | Partially Supported | Minor | High |
| D-03 | rates constant below 80 mK | 2 | Supported | — | Medium |
| D-04 | suggestive of a sharp transition to tunneling | 2 | Supported | — | Medium |
| D-05 | action range 24–27 | 1 | Contradicted | Minor | High |
| D-06 | stated ν0 for the action plots | 1 | Contradicted | Minor | High |
| D-07 | ρs and λL from the barrier | 2 | Partially Supported | Minor | Medium |
| D-08 | agreement with stiffness measurements | 1 | Partially Supported | Minor | Medium |
| D-09 | tunneling distance against barrier width | 2 | Partially Supported | Minor | Medium |
| E-01 | characterization against temperature and field | 2 | Partially Supported | Minor | High |
| E-02 | electronics outlook | 1 | Supported | — | Medium |
| E-03 | data availability | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Perego et al., Nat. Commun. (2025) | full_text | confirmed |
| C-002 | Perego et al., arXiv:2601.21735 | full_text | confirmed |
| C-003 | Clem, PRB (2010) | full_text | confirmed |
| C-004 | Naaman and Aumentado, PRL (2006) | full_text | confirmed |
| C-005 | Golod and Krasnov, Nat. Commun. (2022) | full_text | confirmed |
| C-006 | Golod et al., PRL (2010), read as arXiv v2 | full_text | corrected (title) |
| C-007 | DOI Handle System lookup of the data DOI | full_text | confirmed |
| C-008 to C-011 | Refs. [37–40] of the paper | none | unverified |
| C-012 | Ref. [56] | none | unverified |
| C-013 | Ref. [57] | metadata | unverified |
| C-014, C-015 | Refs. [65], [66] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material of Ref. [46] not opened. Published [46] read from PubMed Central, relevant passages; [46] on nature.com returned 503.
- Refs. [49], [70], [48], [67] read as arXiv versions, mostly in relevant passages.
- Refs. [50–52], [54–58], [62–66] not read; statements resting on them were not checked.
- Raw data unavailable (DOI not resolving). Rates and actions were extracted from the figure's vector graphics.
- No verdict or severity rests on the unverified sources C-008 to C-015; they are the paper's own references, named where the review reports what the paper takes from them.
- Phase 7, done in a separate context, is logged in 07_verification.md.
