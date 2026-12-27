# Review of "Low magnon damping of a EuSe film down to millikelvin temperatures"

| | |
|---|---|
| Paper | arXiv:2610.21733v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports broadband ferromagnetic resonance of a 240 nm EuSe film on BaF2 from 30 mK to 10 K. The main observations stand: the linewidth falls with frequency, is nearly temperature independent below 750 mK at 27.5 GHz and above, and does not grow on cooling. Several abstract statements are stronger than the data: temperature independence fails at 20 GHz; 5.5 mT, and with it the 2 ns lifetime and the 1.1e-3 damping bound, is the low point of neighbouring values up to about 7.4 mT; and "close to bulk single crystals" compares 68 GHz film data with 21-24 GHz sphere data. The single most important reason is that headline numbers and comparisons are quoted without the frequency conditions and spread that the figures show.

**In plain language.** The authors measured how quickly magnetic waves die out in a thin film of a europium compound at very low temperatures. The film behaves interestingly and does not get worse on cooling. The quoted best numbers are somewhat optimistic, and the comparison with bulk crystals is not like for like. Usefulness for quantum devices is a possibility, not yet shown.

## 2. What the paper establishes

- Phases, high-field magnetization and effective magnetization near the full Eu2+ value (B-01, B-05, B-07, A-01, A-05).
- A single resonance in the field-aligned state whose width falls with frequency and field and cannot be Gilbert damping alone (C-01, C-03, D-01).
- Temperature independence within 4 % up to 750 mK at 27.5, 47.5 and 67.5 GHz, and no increase on cooling (C-06, D-07), with two setups agreeing at 1.8 K (C-09).
- A diamagnetic substrate that removes the GGG stray-field channel (D-06).
- A similar frequency trend in a 500 nm film from 4 to 16 K (C-12, C-14).

Methods done well: broadband coverage in two cryostats with overlap, magnetometry on the same film, stated radiative correction, and stated limits of the thickness comparison.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline linewidth, lifetime and damping bound rest on the lowest point (C-04, D-03, D-04)

At 30 mK the widths between 66.7 and 67.7 GHz are about 6.8, 7.0, 7.4 and 5.45 mT (Fig. S1b); 7.4 and 5.45 mT are about 0.2 GHz apart. The low value recurs at other temperatures, so the structure depends on frequency and probably reflects the measurement chain (inference, not shown). With 7.4 mT the lifetime is 1.5 ns (not 2.0) and the bound 1.5e-3 (not 1.1e-3). The paper mentions a scatter of about 1 mT (p. 5) but quotes none with these numbers. The smallest width does bound Gilbert damping if it is unbiased, which is not shown. The order of magnitude survives. A frequency-window average with its spread would resolve it.

#### I-2: Temperature independence depends on frequency (C-02)

The abstract has no frequency limit. At 20 GHz the width is about 24, 28, 31 and 35 mT at 30 mK, 500 mK, 750 mK and 1 K (Figs. 3a, S1b), and p. 5 itself says the low-frequency width increases between 30 mK and 1 K (the summary on p. 5 limits the statement to high frequencies; the abstract does not). The narrower statement, for 27.5 GHz and above, holds.

#### I-3: Bulk comparison is at unmatched frequency (E-01)

The film value is at 68 GHz; the sphere values are at 21.48 and 24 GHz, where the film is about 16-24 mT. The body says the film is several times broader there; the abstract does not. The bulk values were checked only against abstracts: 6 mT for Ref. 44 [C-001], none for Ref. 45 [C-002].

#### I-4: The residual width is not shown to be extrinsic (D-10)

Temperature and frequency independence fit an inhomogeneous field distribution but do not exclude an intrinsic share. A 2 mT line at 24 GHz would allow a damping parameter of about 1.2e-3, which is about 5.7 mT at 68 GHz, so it does not show that the film's high-field width can be reduced. FMR of purer EuSe at matched frequency would decide.

#### I-5: The promise extends beyond the measurements (E-07)

One EuSe film was measured at millikelvin temperatures, with a 1.5-2 ns lifetime near 67 GHz. No other europium chalcogenide and no coupling to a quantum system was measured. The narrower statement is that EuSe on BaF2 merits further study.

## 4. Minor and cosmetic points

- A-02: at 4.6 K the FiM-FM field is about 30 mT below the reference boundary, not within 10 mT.
- A-03: absence of strain is inferred indirectly; XRD would settle it.
- A-04: Fig. 2a shows a small up/down splitting (about 4 mT) at the FiM-FM step at 1.8 K, against "only at the AFM-FiM transition".
- A-06, A-08: zero-field remanence is about 3 % at 1.8 K but about 11 % at 3 K and 6 % at 4 K.
- A-07: no data shown for the absence of signal in the ferrimagnetic phase.
- B-03: the line also broadens by about 20 % at 67.5 GHz between 30 mK and 2 K.
- B-06, B-08: full moment and the cause of the fit deviation are consistent but not separated or modelled.
- C-10: coupling correction untested; show loaded widths.
- C-11: resonance fields of the two films differ by about 9 % at 10 K, 20 GHz.
- C-15, D-02: interpretive statements that need a further test.
- E-02: bulk undistilled spheres are not clearly narrower than the film.
- E-03: name the EuSe temperature; at 10 K EuSe is broader than Permalloy.
- E-04: Ref. 6 stops at 40 GHz; the 70 GHz YIG comparison is extrapolated.

## 6. References

Ref. 6 supports the diamagnetic-substrate statements but has no data near 70 GHz. Refs. 44 and 45 could be read only as abstracts, so the bulk ranges and g value are unverified. Refs. 23 and 50 support their use in part (abstracts).

## 7. Methods

See the methods file: coupling correction untested (gap); frequency-to-frequency spread understated (gap); magnetometry sound for transition fields, with history effects under-reported; Kittel analysis sound at millikelvin but without uncertainties; cross-study comparisons unmatched (gap); data only on request (gap).

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Frequency-averaged linewidths with spread near 67 GHz, with a second transmission line (I-1).
2. Linewidth against temperature at 20-22.5 GHz (I-2).
3. Bulk EuSe FMR near 68 GHz, or films of varied purity (I-3, I-4).
4. Loaded widths and a spacer test of the coupling correction.
5. Transition fields, remanence and sweep rate per temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: saturation magnetization and phases below 0.25 T | established |
| C-01: linewidth falls with frequency and field | established |
| C-02: no temperature dependence below 750 mK | established in part |
| C-04: 5.5 mT at 68 GHz, 30 mK | established in part |
| D-03: damping bound 1.1e-3 | established in part |
| D-04: lifetime 2 ns | established in part |
| E-01: close to bulk crystals | established in part |
| E-07: europium chalcogenides are promising | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transition field versus temperature | 1 | Supported | none | High |
| A-02 | Agreement with the reference phase diagram | 1 | Partially Supported | Minor | High |
| A-03 | Absence of significant strain | 2 | Partially Supported | Minor | Medium |
| A-04 | Where hysteresis appears | 1 | Contradicted | Minor | High |
| A-05 | High-field magnetization | 1 | Supported | none | High |
| A-06 | Zero-field magnetization | 1 | Partially Supported | Minor | High |
| A-07 | No signal in the ferrimagnetic phase | 1 | Cannot Evaluate | Minor | High |
| A-08 | Zero-field state without moment | 2 | Partially Supported | Minor | Medium |
| A-09 | Scope of the characterization | 1 | Supported | none | High |
| B-01 | Phases and saturation magnetization | 1 | Supported | none | High |
| B-02 | Line shape | 1 | Supported | none | Medium |
| B-03 | Temperature shift and broadening | 1 | Partially Supported | Minor | High |
| B-04 | Gyromagnetic ratio | 1 | Supported | none | Medium |
| B-05 | Effective magnetization at millikelvin | 1 | Supported | none | High |
| B-06 | Full moment and small anisotropy | 2 | Partially Supported | Minor | Medium |
| B-07 | Stability of Meff | 1 | Supported | none | High |
| B-08 | Cause of the Kittel-fit deviation | 2 | Partially Supported | Minor | Medium |
| C-01 | Linewidth falls with frequency and field | 2 | Supported | none | High |
| C-02 | No temperature dependence below 750 mK | 2 | Partially Supported | Major | High |
| C-03 | Range of the 30 mK linewidth | 2 | Supported | none | High |
| C-04 | Headline linewidth | 2 | Partially Supported | Major | Medium |
| C-05 | Collapse at high frequency | 1 | Supported | none | High |
| C-06 | 4 % stability at three frequencies | 1 | Supported | none | High |
| C-07 | Rise with temperature | 1 | Supported | none | High |
| C-08 | Behaviour above TN | 1 | Supported | none | High |
| C-09 | Agreement of setups | 1 | Supported | none | High |
| C-10 | Radiative-coupling correction | 2 | Partially Supported | Minor | Medium |
| C-11 | Resonance fields of the two films | 1 | Partially Supported | Minor | High |
| C-12 | Common frequency dependence | 1 | Supported | none | High |
| C-13 | Thickness comparison | 1 | Supported | none | Medium |
| C-14 | Trend in the 500 nm film | 1 | Supported | none | High |
| C-15 | Generality over EuSe films | 2 | Partially Supported | Minor | Medium |
| D-01 | Not Gilbert damping | 2 | Supported | none | High |
| D-02 | Role of the metamagnetic transition | 2 | Partially Supported | Minor | Medium |
| D-03 | Upper bound on Gilbert damping | 2 | Partially Supported | Major | Medium |
| D-04 | Magnon lifetime | 2 | Partially Supported | Major | Medium |
| D-05 | Thermal processes at high frequency | 2 | Supported | none | Medium |
| D-06 | Diamagnetic substrate | 1 | Supported | none | High |
| D-07 | No damping increase on cooling | 2 | Supported | none | High |
| D-08 | Nature of the residual width | 2 | Supported | none | Medium |
| D-09 | Slow-relaxer interpretation | 2 | Supported | none | Low |
| D-10 | Residual width is extrinsic | 2 | Unsupported | Major | Medium |
| E-01 | Comparison with bulk crystals | 2 | Partially Supported | Major | Medium |
| E-02 | Low-field broadening specific to the film | 2 | Partially Supported | Minor | Medium |
| E-03 | Comparison with Permalloy | 1 | Partially Supported | Minor | Medium |
| E-04 | Comparison with YIG near 70 GHz | 2 | Partially Supported | Minor | High |
| E-05 | Novelty | 2 | Supported | none | Medium |
| E-06 | Surface-wave speed | 2 | Supported | none | Medium |
| E-07 | Promise for quantum technology | 2 | Partially Supported | Major | Medium |
| E-08 | Expected weak damping | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. 44, Brown et al. 1968 | abstract | confirmed for the 6 mT value only |
| C-002 | Ref. 45, Everett and Jones 1971 | abstract | unverified for the 2 mT value |
| C-003 | Ref. 6, Serha et al. 2026 | full text | confirmed |
| C-004 | Ref. 24, Wang et al. 2022 | full text | confirmed |
| C-005 | Ref. 50, Ney et al. 2026 | abstract | confirmed |
| C-006 | Ref. 23, Lechner et al. 2005 | abstract | confirmed |
| C-007 | Ref. 49, Probst et al. 2015 | full text | confirmed |
| C-008 | Ref. 39, Díaz et al. 2010 | abstract | confirmed |
| C-010 | Ref. 48, Schoen et al. 2015 | abstract | confirmed |
| C-011 | EuS thin-film FMR listing (not used) | none | removed |
| C-012 | Ref. 40, Damon and Eshbach 1961 | none | unverified |
| C-013 | Ref. 53, Clogston 1955 | none | unverified |
| C-014 | Ref. 54, Seiden 1964 | none | unverified |

## Appendix C: Limits of this review

Refs. 44, 45, 23, 39, 48 and 50 were read only as abstracts; background references were not checked. Plot values were read by eye from high-resolution renders, with no raw data. The quoted checklist card sources were not opened or relied on. Refs. 40, 53 and 54 were not opened.
