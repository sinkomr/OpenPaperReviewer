# Review of "Extending the lifetime of a magnon Bose-Einstein condensate through spectrally selective replenishment"

| | |
|---|---|
| Paper | arXiv:2612.14790v1 |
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

The paper pumps a YIG film with a first microwave pulse to make a magnon Bose–Einstein condensate and then applies a second, shorter pulse at a different frequency. The central observations hold: a second pulse that alone gives essentially nothing near the spectral bottom produces a delayed rise after the first pulse, pulses at the two frequencies other than the first pulse's do not deplete the population, and the low-energy signal then lasts longer. Three statements go further than the data. The factor "more than double" rests on two fit points just above 2 and depends on which part of a non-exponential decay is fitted. The fitted time is that of a 450 MHz band holding both condensed and gaseous magnons, not shown to be the condensate's lifetime. The cause (enhancement by the low-energy population, or spectral region rather than drive strength) is not isolated. The single most important reason for caution is that nothing in the paper separates the condensate from the gas around it.

**In plain language.** The authors fed a short-lived quantum-like state of magnetic waves with a second burst of microwaves, and the signal from it faded more slowly. That slower fading is real in their graphs. How much slower is less certain than "more than twice", and the measurement cannot tell whether the special condensed state itself lasted longer or only the crowd of waves around it.

## 2. What the paper establishes

- The stated sample, field and BLS detection (A-01, A-02, A-03) and the background on excitation channels (A-04, A-05, A-06, A-07, D-04, E-01).
- With both single-pulse controls shown, pulse 2 at 16 GHz produces a delayed maximum only after pulse 1 (B-06, B-07, C-03), pointing to magnons still arriving after the drive stops (C-04).
- At 9.864 GHz, pulse 2 alone stays at the noise floor while the two-pulse signal decays more slowly (B-03, B-04, C-01, C-02).
- Depletion appears for pumping at f⊥ (B-01, B-02, D-03) and at no power for the other two frequencies (D-01).
- The fitted decay time grows with P2 at fmin and is nonmonotonic at 16 GHz (C-06, C-08, C-09). The longer persistence is visible without any fit.

The controls in Fig. 2 are a real strength: they exclude a simple sum of two independent populations.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The fitted time is not shown to be a condensate lifetime (E-02, E-03)

The signal is integrated over 4.88–5.33 GHz with no spectrum, linewidth or phase. A cited paper states that this kind of signal is the sum of gaseous and condensed magnons [C-002]. The text says feeding of the condensate cannot be told from replenishment through nearby states (p. 3), but the title, Fig. 3 and the abstract speak of condensate lifetime and persistence. What stands: the low-energy population persists longer. Resolution: time- and frequency-resolved spectra showing the condensate peak itself lasting longer.

#### I-2: "More than double" depends on which part of the decay is fitted (C-07)

Fig. 3c gives 0.253 ± 0.029 µs (39 dBm) and 0.249 ± 0.029 µs (40 dBm) against 0.122 µs without pulse 2: ratios 2.08 and 2.05, with lower band edges at 1.8. No other power passes 1.95. The 40 dBm trace, extracted from the vector graphics of Fig. 3b, is not a single exponential after its second maximum. Fitting the whole decay gives 0.18–0.22 µs (1.5–1.8 times); fitting only its flatter middle stretch gives 0.25–0.31 µs (2.1–2.5 times). The published value is therefore compatible with the plotted trace, but it depends on an interval choice the paper does not list. A clear lengthening stands. Resolution: the intervals, per-repetition data and one stated fit rule.

#### I-3: What enhances the response is not isolated (B-08)

The only comparison is with and without pulse 1. Pulse 1 leaves the low-energy population, but also a hot gas and possibly a shifted pumping condition. Seeding by the low-energy population fits the data, but these other residues are not excluded. Resolution: vary delay and pulse-1 power and relate the pulse-2 response to the measured low-energy population at its start.

#### I-4: Spectral region is confounded with drive strength (D-02)

Pulses are compared at equal nominal power. Pulse 2 alone at f⊥ puts a large signal at the bottom and the others none, and pumping near f⊥ has the lowest threshold [C-003]. The power reaching the antenna at each frequency is not given. Resolution: a power scan at f⊥ and comparison at equal supercriticality or absorbed power.

## 4. Minor and cosmetic points

- The data are said to be openly available, but the Zenodo record is restricted [C-009] (E-05).
- At fmin, direct parametric amplification of the existing population is not separated from added feeding (B-05).
- "Consistent with" theory is qualitative; [47] reports a different process (B-09).
- Fit intervals and repetition number are not stated (C-05).
- Coherent transport is an outlook with no measurement behind it (E-04).
- Traces in Fig. 3 differ by up to about 1.5 times before pulse 2 is applied; the normalization is not defined (methods, Topic 4).
- The pulse-2-only trace at 8 GHz has a slight rise at 5.7–6.0 µs, at the noise level (B-06).

## 6. References

[33], [44], [45], [46] support their use. [34] and [47] support it in part: theory gives seeded exponential growth, and [47] concerns virtual magnons. [36] and [30] were read as abstracts, which support the use made of them; the publisher site for [36] returned errors. All checked bibliographic records match; [49] has a correction notice [C-010] (metadata only, text not read) and is background only.

## 7. Methods

Time-resolved BLS with good dynamic range and both single-pulse controls are sound. Gaps: no separation of condensate and gas; no per-frequency threshold or power calibration; unstated fit intervals and repetitions; undefined normalization with run-to-run level differences; closed data.

## 8. What would settle the open questions

No finding is Critical. In order of decisiveness:

1. Frequency-resolved BLS of the condensate peak during and after pulse 2.
2. Open data with per-repetition traces, and fits under one stated rule.
3. A power scan at f⊥ with measured thresholds and absorbed power at all three frequencies.
4. Delay and pulse-1 power scans.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: delayed growth only with the condensate present | established |
| B-08: transfer enhanced by the pre-existing low-energy population | established in part |
| D-01: replenishment without initial suppression | established |
| C-07: decay time more than doubled | established in part |
| E-02: the fitted time is the condensate lifetime | established in part |
| E-03: persistence extended beyond free decay | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample and field | 1 | Supported | none | High |
| A-02 | broadband antenna | 1 | Supported | none | Medium |
| A-03 | BLS intensity and population | 1 | Supported | none | High |
| A-04 | lowest-threshold states | 1 | Supported | none | Medium |
| A-05 | kinetic instability forbidden near f⊥ | 1 | Supported | none | Medium |
| A-06 | multistage route after pulse 1 | 2 | Supported | none | Medium |
| A-07 | post-pump rise | 1 | Supported | none | High |
| B-01 | depletion at f⊥ | 1 | Supported | none | High |
| B-02 | second maximum at f⊥ | 1 | Supported | none | High |
| B-03 | slower decay at fmin | 1 | Supported | none | High |
| B-04 | nothing from pulse 2 alone at fmin | 1 | Supported | none | High |
| B-05 | mechanism at fmin | 2 | Partially Supported | Minor | Medium |
| B-06 | nothing from pulse 2 alone at 8 GHz | 1 | Supported | none | Medium |
| B-07 | delayed growth with condensate present | 2 | Supported | none | High |
| B-08 | what enhances the transfer | 2 | Partially Supported | Major | Medium |
| B-09 | consistency with theory | 2 | Partially Supported | Minor | Medium |
| C-01 | fmin power dependence | 1 | Supported | none | High |
| C-02 | feeding at fmin | 2 | Supported | none | Medium |
| C-03 | second maximum at 8 GHz | 1 | Supported | none | High |
| C-04 | transient reservoir | 2 | Supported | none | Medium |
| C-05 | fit procedure | 2 | Partially Supported | Minor | High |
| C-06 | moderate increase at fmin | 2 | Supported | none | High |
| C-07 | decay time more than doubled | 2 | Partially Supported | Major | Medium |
| C-08 | nonmonotonic τ | 2 | Supported | none | Medium |
| C-09 | control parameters | 2 | Supported | none | Medium |
| D-01 | no initial depletion | 2 | Supported | none | High |
| D-02 | depletion is spectrally selective | 2 | Partially Supported | Major | Medium |
| D-03 | overheating picture | 2 | Supported | none | Medium |
| D-04 | kinetic instability bypasses cascade | 1 | Supported | none | High |
| E-01 | strong injection can deplete | 1 | Supported | none | High |
| E-02 | band signal as condensate lifetime | 2 | Partially Supported | Major | High |
| E-03 | persistence beyond free decay | 2 | Partially Supported | Major | High |
| E-04 | coherent transport outlook | 2 | Unsupported | Minor | High |
| E-05 | data openly available | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Serga et al. 2014 [36] | abstract | confirmed |
| C-002 | Kreil et al. 2018 [33] | full_text | confirmed |
| C-003 | Clausen et al. 2015 [46] | full_text | confirmed |
| C-004 | L'vov et al. 2024 [34] | full_text | confirmed |
| C-005 | L'vov et al. 2023 [47] | full_text | confirmed |
| C-006 | Azevedo et al. 2026 [44] | full_text | corrected |
| C-007 | Serga et al. 2012 [45] | full_text | corrected |
| C-008 | Kühn et al. 2026 [30] | abstract | confirmed |
| C-009 | Zenodo record 25003053 [53] | full_text | confirmed |
| C-010 | Correction notice to [49] | metadata | unverified |

## Appendix C: Limits of this review

- One AI review, no human check; effort medium.
- Refits use traces read from the figure's vector paths, not the authors' data; the 39 dBm point, the maximum, is not shown as a trace.
- Zenodo data were restricted. [36] full text not reached (publisher HTTP 503). Preprint versions were read for [33], [34], [45], [46], [47], [30]; long ones in part.
- References not on the reading list were checked for record only, not content; [31] and [52] could not be checked at all.
- Outside sources are largely from the same research community as the paper; no independent test of the effect was found or searched for systematically.
