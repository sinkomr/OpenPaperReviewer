# Review of "A Compact High-Repetition-Rate Intense THz Source for Atomic-Scale Materials Characterization"

| | |
|---|---|
| Paper | arXiv:2611.09255, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a lithium niobate echelon THz source pumped at 100 kHz (80 mW, about 0.13%) and uses it for atom probe tomography (APT) of aluminium. The core demonstration holds: the source produces the stated power, and THz-assisted APT runs at 100 kHz, roughly 100 times faster than the 1 kHz work opened here, with visibly shorter high-mass tails than the laser comparisons. The most important reason for caution is that the comparative claims (state of the art, mass and spatial resolution) and the peak field rest on unavailable supplementary material, on the peak tails only, or on no comparison. The quoted 1e7 ions per hour is about five times what the stated conditions give. Several secondary statements disagree with the paper's own figures (apex field 1.2 against 0.8 V/nm in Fig. 4a; hydride ions not visible); these call for correction but do not change the main conclusions.

**In plain language.** The team built a fast, compact source of very short far-infrared pulses and showed it can pull atoms off a sharp metal needle 100,000 times per second. That works. Several numbers and "better than" statements are stated more strongly than the figures show.

## 2. What the paper establishes

- Power and efficiency (B-02), stability over about 3 h at 27 mW (B-05), pulse shape and spectrum (C-01, C-02, C-05).
- Working 100 kHz THz-APT on Al, apparently for the first time (E-01, E-02), with shorter thermal tails (E-04), visible poles and lattice planes (E-12), and polarity-dependent peak shapes (E-07).
- Good practice: sweep of rate and energy (Fig. 2a), in-situ electron-emission check of the waveform with a silicon attenuator, same-tip THz/IR comparison at matched detection rate.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Benchmarks and field value for the source are not shown (B-04, C-03)

The field derivation (spot, energy, EO constants) is in the unavailable supplement, and "state of the art" has no comparison. The paper's two methods agree (250 and 266 kV/cm, p. 10), but a third value, 170 kV/cm, appears on p. 13. A 144 mW room-temperature 100 kHz LN source was already cited as a record [C-004], and about 1% efficiency at room temperature with an echelon was reported at lower rate [C-006]. The source may well be competitive at its combination of rate and simplicity; a matched table would show it.

#### I-2: Mass and spatial resolution gains are stated more broadly than shown (E-05, E-06, E-13)

Against IR, the THz+ Al+ peak matches near its maximum and is narrower only in the tail (about 0.42 vs 0.5 amu at 1%). Against voltage pulsing the half-maximum widths are similar (about 0.07 amu); THz is narrower at 1% (0.26 vs 0.47 amu). The comparisons with commercial instruments use different tips and temperatures. The paper refers to the supplement for resolution values, which was not available. Widths are read from the plot (±0.02–0.04 amu).

#### I-3: Throughput figure (E-14)

0.005 ion/pulse at 100 kHz is 1.8e6 ions per hour. 1e7 per hour needs 0.028 ion/pulse, an ordinary APT setting but not demonstrated here. The 100-fold speed gain itself stands (E-02).

## 4. Minor and cosmetic points

- D-04: Fig. 4a peaks at 0.79 V/nm (±0.03), not 1.2; times 5.88 gives 4.6 V/nm, not 7.
- D-05: the enhancement then becomes about 330, not 500; the 170 kV/cm input is unexplained. The order of magnitude and the observed ion emission stand.
- E-08: the negative-polarity double peak is attributed to two positive lobes seen in the far field (Fig. 3a), which the near-field trace (Fig. 4a) does not show for that label; page 12 states the sign of the emission-enhancing field two ways.
- E-09: Fig. 6a shows no peak at 28 or 29 amu (the latter at the plot edge), only a small feature near 27.75 amu.
- A-02: no pump-duration study is shown.
- A-03: the peak fluence for 600 µJ and 4.4 × 3.6 mm is about 9.6 mJ/cm², not 4.8.
- B-01: efficiency is shown against repetition rate, not over time.
- B-03: comparable to ref. 35, not to the best echelon result.
- B-06: Fig. 2b spans 175 min, not 3.5 h.
- C-04: a 6% difference between field methods needs no explanation without error bars.
- D-01, D-02, D-03: gate width, side-lobe mismatch and alternative causes of the narrow EO spectrum.
- E-10, E-11: the no-heating statements rest on missing data or on pole visibility.
- F-01: only the APT application is shown.
- Outside the claim list: the image size 2.9 mm does not follow from a one-axis lens on a 4.4 × 3.6 mm beam; ref. 29's 445 mW at 100 kHz was at about 420 W pump, not 500 W [C-004].

## 6. References

Refs. 13 and 15 support the statement that prior THz-APT used 1 kHz plasma sources. Ref. 35 supports the efficiency comparison. Ref. 41 supports only half of the field argument (it also finds the energy/spot method overestimates). Ref. 29 is used with a wrong pump power. Ref. 10 was read as abstract only; its enhancement values were not checked. Refs. 11, 14 and 16 [C-010, C-011, C-012] were read as abstracts only and no verdict rests on them. Identifier lookups found no mismatches.

## 7. Methods

Sound: parameter sweeps, matched detection and repetition rates, same-tip comparison, attenuated in-situ waveform check. Gaps: no uncertainties; thermopile filtering unstated; field derivation and resolution metrics only in the missing supplement; single tips with no replication; several internal numeric disagreements.

## 8. What would settle the open questions

1. Publish the supplement with a field budget and uncertainties at each plane (I-1).
2. MRP at FWHM, FW0.1M, FW0.01M and spatial distribution maps, on several tips (I-2).
3. A matched benchmark table for 100 kHz LN sources (I-1).
4. A throughput run or a corrected figure (I-3).
5. Reconcile 0.8 vs 1.2 V/nm and the sign convention; give a labelled hydride spectrum (minor points).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: 80 mW, >0.13% | established |
| B-04: state of the art, several hundred kV/cm | established in part |
| B-05: stability | established |
| C-03: peak field about 250 kV/cm | not established |
| E-01: first 100 kHz metal THz-APT | established |
| E-02: efficient rapid 100 kHz THz-APT | established |
| E-04: reduced thermal tailing | established |
| E-05: improved mass resolving power | established in part |
| E-12: high-quality reconstructions | established |

C-03 is judged Cannot Evaluate: the inputs are in supplementary material that was not available.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Echelon avoids dispersion of grating schemes | 1 | Supported | none | Low |
| A-02 | Long narrow-band pump pulses explored | 1 | Unsupported | Minor | Medium |
| A-03 | Peak fluence 4.8 mJ/cm² | 1 | Contradicted | Minor | High |
| A-04 | Demagnification about 0.2 | 1 | Supported | none | High |
| B-01 | Efficiency unchanged, efficient cooling | 1 | Partially Supported | Minor | High |
| B-02 | 80 mW, >0.13% at 100 kHz | 2 | Supported | none | Medium |
| B-03 | Efficiency comparable to state of the art | 2 | Partially Supported | Minor | Medium |
| B-04 | State-of-the-art source, several hundred kV/cm | 2 | Partially Supported | Major | Medium |
| B-05 | ±0.25% power stability | 1 | Supported | none | High |
| B-06 | 3.5 h monitoring | 1 | Contradicted | Minor | Medium |
| C-01 | Single cycle, 0.82 ps | 1 | Supported | none | High |
| C-02 | 0.85 THz centre, 0.9 THz width | 1 | Supported | none | High |
| C-03 | Peak field about 250 kV/cm | 2 | Cannot Evaluate | Major | Medium |
| C-04 | 266 vs 250 explained by EO | 1 | Unsupported | Minor | High |
| C-05 | Extra reflection flips polarity | 1 | Supported | none | High |
| D-01 | No response function needed | 2 | Partially Supported | Minor | Medium |
| D-02 | Consistent waveforms, broader spectrum | 1 | Partially Supported | Minor | High |
| D-03 | EO bandwidth narrows spectrum | 2 | Unsupported | Minor | Medium |
| D-04 | Apex field 1.2 V/nm | 2 | Contradicted | Minor | High |
| D-05 | Enhancement about 500 | 2 | Partially Supported | Minor | Medium |
| E-01 | First 100 kHz THz-APT on a metal | 2 | Supported | none | Medium |
| E-02 | Efficient 100 kHz THz-APT, rapid acquisition | 2 | Supported | none | High |
| E-03 | Prior work at few kHz | 1 | Supported | none | Medium |
| E-04 | Reduced thermal tailing | 2 | Supported | none | Medium |
| E-05 | Improved mass resolving power | 2 | Partially Supported | Major | Medium |
| E-06 | Better resolution than commercial (mass) | 2 | Partially Supported | Major | Medium |
| E-07 | Polarity splits Al peaks | 1 | Supported | none | High |
| E-08 | Split from two positive lobes | 2 | Unsupported | Minor | Medium |
| E-09 | AlH+ and AlH2+ detected | 2 | Contradicted | Minor | Medium |
| E-10 | Power reduction shows no heating | 2 | Cannot Evaluate | Minor | Medium |
| E-11 | Poles prove no heating | 2 | Unsupported | Minor | High |
| E-12 | High-quality reconstructions | 2 | Supported | none | Medium |
| E-13 | Better spatial resolution | 2 | Cannot Evaluate | Major | Medium |
| E-14 | Up to 1e7 ions per hour | 2 | Unsupported | Major | High |
| E-15 | Tip shape unchanged | 1 | Supported | none | Medium |
| F-01 | Broad strong-field platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-002 | Karam, M. et al., doi:10.1088/1367-2630/ad0855 | full_text | confirmed |
| C-003 | De Tullio, M. et al., doi:10.1103/PhysRevB.111.045428 | full_text | confirmed |
| C-004 | Vogel, T. et al., doi:10.1364/ol.532219 | full_text | confirmed |
| C-005 | Kong, D. et al., doi:10.1364/PRJ.563949 | full_text | confirmed |
| C-006 | Guiramand, L. et al., doi:10.1364/PRJ.428418 | full_text | confirmed |
| C-007 | Ropagnol, X. et al., doi:10.1088/2515-7647/adf168 | full_text | confirmed |
| C-008 | Houard, J. et al., doi:10.1063/5.0022182 | abstract | confirmed |
| C-009 | Gault, B. et al., doi:10.1093/mam/ozag064 | abstract | confirmed |
| C-010 | Vella, A. et al., doi:10.1126/sciadv.abd7259 | abstract | confirmed |
| C-011 | Karam, M. et al., doi:10.1063/5.0209916 | abstract | confirmed |
| C-012 | Karam, M. et al., doi:10.1063/5.0306293 | abstract | confirmed |

## Appendix C: Limits of this review

Supplementary material and raw data unavailable. Refs. 11, 14, 16 read at abstract level only; refs. 33, 39, 42, 48 not opened; ref. 10 abstract only (host blocked); books not checked. Refs. 27, 29, 35 and 15 were read as preprints. The priority claim (E-01) rests on two web searches. Plot values carry the stated reading uncertainties.
