# Review of "Tracking gas-solid hydration kinetics by non-contact in situ transflection micro-FTIR spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.19568, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper tests whether integrated O–H band areas from transflection micro-FTIR on powder deposits follow hydration as measured by TG, for La2(SO4)3, CaSO4 and CaO. The spectroscopic observations stand: molecular water, hydroxide and carbonate are told apart and followed in situ. Time-course agreement is good for one La run and the CaSO4 run. It does not carry over to CaO or to the second La humidity, where times to the same fraction of the rise differ about two- to fourfold (graphical reading). No repeats are reported, so the review cannot tell whether the method, the specimens or the microgram TG reference cause the differences.

**In plain language.** The authors shine infrared light on thin powder layers to watch them soak up water vapour, and check this against weighing. The light clearly shows which chemical forms appear. In two tests its timing matched the weighing; in others it did not. More repeated tests are needed before it can be trusted to measure speed.

## 2. What the paper establishes

- Separate infrared signatures for molecular water (sulfates), hydroxide (CaO) and growing carbonate (B-01 to B-04, E-01).
- Close time-course agreement for La2(SO4)3 at 800/20 and for CaSO4 (C-03, C-04).
- The gas-phase water background is small against the sample signals, shown with a blank-substrate series (B-06).
- Matching TG geometry to the FTIR deposits, motivated by a pan-mass test (A-05).
- The relative-only nature of the signal is stated (E-05), and selective monitoring on small deposits is shown as a potential (E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agreement with TG does not hold across the conditions tested (C-02, C-08)

The figures match the two methods at t = 0 and t_plateau (Fig. 4 caption; Fig. S6 is drawn the same way), so only the shape between is tested. Read from the plots (about ±3% of full scale; ranges cover two independent readings):

| Case | Rise fraction | TG | FTIR |
|---|---|---|---|
| La 800/20 (Fig. S6a) | 1/2; 3/4 | 3.0–3.2; 8.2–8.5 min | 3.1–3.8; 9.1–10.5 min |
| La 700/100 (Fig. S6b) | 1/2; 3/4 | 0.4–0.7; 2.0–2.2 min | 1.6–1.9; 7–8 min |
| CaO 650/150 (Fig. 4c) | 1/2; 3/4 | 14.5–15.5; 45–50 min | 4; 23 min |

Between La conditions TG speeds up about 5-fold or more at half rise and 4-fold at three quarters; FTIR about 2-fold and 1.2- to 1.3-fold. Between CaO conditions TG x at 60 min differs 1.9-fold and the hydroxyl area 1.13-fold (Fig. 5b,c). The abstract's "close agreement for La2(SO4)3" and the statement that band areas track differences arising from reaction conditions therefore need narrowing to the cases shown to agree, or new evidence. The paper states the CaO difference (C-05, minor) and notes a deviation at 700/100 in the Fig. S6 caption, but its Sec. 4 summary of agreement for La2(SO4)3 is unrestricted. The broader statement that the profiles are broadly consistent with TG stands (C-01). The TG trace may itself be at fault in the first minute of Fig. S6b (a signal of about 3 µg); that would remove the reference for that case, not restore the agreement. Resolution: replicated runs at several pH2O with rate metrics from both methods.

![La2(SO4)3 at 700/100: FTIR band area lags the TG hydration number early in the run](figures/fig_s6b_la_700_100.png)

*Compare the red points with the green line in the first 10 minutes. From Fig. S6(b) of Shizume et al., arXiv:2611.19568v1 (arXiv non-exclusive distribution licence); cropped and resampled.*

## 4. Minor and cosmetic points

- A-01: deposit dehydration temperatures are 40–100 °C below the pan data, not "similar".
- A-02: the La step "between 100–240 °C" conflicts with Fig. 2a (about 35–270 °C).
- A-03: the amorphous-intermediate citation could not be checked.
- A-04: Fig. S1 does not show complete CaSO4 dehydration at 140 °C; Figs. 2b and S3 do.
- A-07: x is an increment from a partly rehydrated state; CaSO4 reaches 0.61 against 0.5; no uncertainty on Δm.
- A-08: particle size and layer count are asserted, not measured.
- B-05: the bending-band time series is not shown.
- C-05: for CaO, "profile details" understates a 2- to 4-fold difference in early and middle kinetics, which the paper otherwise reports.
- C-07: CaSO4 outlet pH2O differs by about 40% between instruments; 800/20 reads 0.0010–0.0018 atm across figures.
- C-09: the Fig. S6 caption places the deviation "particularly at longer reaction times"; in Fig. S6b the largest gap is in the first 10 minutes (about 0.66 against 0.43 of the rise at 1 min; about 0.15 or less after 25 min). Drift cannot explain the early gap.
- D-03: the carbonation-inhibition inference is confounded with pH2O and uses two different specimens.
- D-04: the humidity-transient explanation for CaO is untested.
- E-04: high-throughput mapping is not demonstrated; 14 s per spectrum would give about 140 s per point for 10 points.
- Fig. S6a repeats the data of Fig. 4a without saying so.

## 6. References

Refs 24, 31 (full text), 30, 23 (abstract) support their use. Refs 22 and 33 support it in part (abstract): ATR on cement, and carbonate inhibition at 200–350 °C. Refs 26 and 34 could not be judged. Ref 32 (band assignment) was not opened. Other references were not read.

## 7. Methods

Sound: matched deposit geometry, blank humidity series, logged humidity in both instruments, explicit plateau algorithm. Gaps: no replicates or uncertainties, no linearity check for transflection area, no blank for microgram TG, uncalibrated humidity, no data statement.

## 8. What would settle the open questions

1. **Smallest set for I-1:** three or more independent runs per material at two or more pH2O, both methods, t50 and t90 with spread.
2. A blank-substrate TG switching run and an uncertainty on Δm.
3. A loading series for band area against absorbed mass; several spots per deposit.
4. Calibrated humidity at the sample position, with matched transients.
5. CO2-free and CO2-dosed CaO runs at one pH2O.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: water and hydroxide distinguished | established |
| B-04: carbonate formation detected | established |
| C-01: broadly consistent with TG trends | established (direction, ordering, time span) |
| C-02: close agreement for both sulfates | established in part |
| C-08: tracks differences from material and conditions | established in part |
| E-01: separate monitoring of reactions | established |
| E-03: potential for selective monitoring | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Deposit and pan dehydration ranges | 1 | Partially Supported | Minor | High |
| A-02 | La nonahydrate temperature range | 1 | Contradicted | Minor | High |
| A-03 | Amorphous intermediate citation | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Choice of dehydration temperatures | 1 | Partially Supported | Minor | High |
| A-05 | Pan-mass dependence | 1 | Supported |  | High |
| A-06 | Partial rehydration on cooling | 1 | Supported |  | Medium |
| A-07 | Definition of the TG hydration number | 1 | Partially Supported | Minor | Medium |
| A-08 | Layer structure | 1 | Unsupported | Minor | High |
| B-01 | Sulfate water bands | 1 | Supported |  | High |
| B-02 | Molecular-water insertion | 1 | Supported |  | Medium |
| B-03 | Molecular water against hydroxide | 1 | Supported |  | High |
| B-04 | Carbonate formation | 1 | Supported |  | High |
| B-05 | H–O–H bending time courses | 1 | Cannot Evaluate | Minor | High |
| B-06 | Gas-phase background | 1 | Supported |  | High |
| C-01 | Broad consistency with TG | 2 | Supported |  | Medium |
| C-02 | Close agreement for the sulfates | 2 | Partially Supported | Major | High |
| C-03 | La agreement at 800/20 | 2 | Supported |  | High |
| C-04 | CaSO4 time course | 1 | Supported |  | High |
| C-05 | CaO overall trend | 2 | Partially Supported | Minor | High |
| C-06 | Axis adjustment | 1 | Supported |  | High |
| C-07 | Water vapour profiles | 1 | Partially Supported | Minor | High |
| C-08 | Relative kinetics across materials and conditions | 2 | Partially Supported | Major | High |
| C-09 | Where the La 700/100 deviation lies | 2 | Contradicted | Minor | Medium |
| D-01 | TG x at 60 min | 2 | Supported |  | High |
| D-02 | Carbonate profiles differ | 1 | Supported |  | High |
| D-03 | Carbonation inhibits hydration | 2 | Unsupported | Minor | Medium |
| D-04 | Explanation of the CaO deviation | 2 | Unsupported | Minor | Medium |
| E-01 | Separate monitoring of reactions | 1 | Supported |  | High |
| E-02 | Timescales tracked | 1 | Supported |  | High |
| E-03 | Potential for chemically selective monitoring | 1 | Supported |  | Medium |
| E-04 | High-throughput screening | 2 | Unsupported | Minor | Medium |
| E-05 | Relative, not absolute | 1 | Supported |  | High |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mayerhöfer 2020 | full_text | confirmed |
| C-002 | Tang 2019 | full_text | confirmed |
| C-003 | Ullrich 2026 | abstract | confirmed |
| C-004 | García 2024 | abstract | confirmed |
| C-005 | Song and Kim 1990 | metadata | unverified |
| C-006 | Hatada 2017 | abstract | confirmed |
| C-007 | Toyoura 2017 | abstract | confirmed |
| C-008 | Bassan 2013 | abstract | confirmed |
| C-009 | Santos 2021 (ref 32) | metadata | unverified |

## Appendix C: Limits of this review

- Times and values from plots are pixel readings of 200 dpi figure images; the source data are not available.
- Refs 22, 33 read as abstracts only (repository hosts refused by the network); ref 34 not reached; most other references not read.
- Refs 10, 11, 20, 27 records not checked.
- No replicate or raw data to test reproducibility.
