# Review of "Evidence for superconductivity at 190 K in a pressure-overdoped cuprate"

| | |
|---|---|
| Paper | arXiv:2608.00942, v2 |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the onset temperature of superconductivity in Bi-2223 under quasihydrostatic pressure climbs to 190 K at 60 GPa and attributes this to a second superconducting regime. The susceptibility data up to 39 GPa, with onsets rising to about 141 K, hold. The higher values do not. The data deposit cited by the paper shows that the published phase traces at 43-60 GPa (Fig. 4a) are drawn against an evenly spaced temperature grid rather than the recorded thermometer readings: the data rows plotted at 150, 162, 184 and 194 K were recorded at about 265, 235, 239 and 224 K. The amplitude channel shows no maximum of the kind the criterion needs, and the radio-frequency (RF) traces do not independently establish a transition. The single most important reason is the temperature axis.

**In plain language.** The paper says a ceramic superconductor under very high pressure keeps superconducting up to a record temperature. Its own public raw data show that the temperatures on the key graph are not the temperatures the thermometers recorded. The signals at the highest pressures also do not look like the clear signals seen in the 50/50 samples. The record is therefore not shown.

**How to read the temperature finding.** Calculation from the deposit: it rests on digitising Fig. 4a and matching it to the deposited phase. It would be overturned by a measured temperature record, not in the deposit, that is evenly spaced in time over each run. The recorded readings warm quickly at low temperature and slowly near room temperature, so an even grid is not what either stored thermometer reports. The radio-frequency figure, by contrast, follows the recorded readings.

## 2. What the paper establishes

- AC susceptibility shows diamagnetic onsets rising from about 121 K at 16 GPa to 141 K at 39 GPa, with a linear baseline that the raw data reproduce (B-01). Thermometer readings differ by 3-5 K, so a few K of uncertainty applies.
- This is consistent with the earlier report of a second rise of Tc in Bi-2223 above about 24 GPa, and a single parabolic dome does not describe it (D-02).
- The 50/50 mixtures show clear, reproducible transitions in raw amplitude and phase, a good demonstration that the double-modulation set-up detects superconductivity near 105 K. Their onsets do not rise with pressure (B-05, narrowed).
- Pressure was measured by standard gauges (A-02), the RF method has a published basis (A-06), and a weak structural anomaly near 24-30 GPa is reported in the cited work (D-07).
- Much of the raw lock-in data is public, which made the checks below possible (C-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The high-pressure temperatures are not the recorded ones (C-02, C-03, E-01)

The deposit (C-001) stores a thermometer reading for each data row. Minus the deposited phase, plus a constant offset, reproduces the published Fig. 4a traces down to individual noise spikes when the rows are placed on an evenly spaced temperature grid running from about the first to the last reading (residual 0.4-0.75°). Placed at the recorded readings it does not (2.7-7.9° even allowing a straight-line background). The paper describes no such step. The deposited 50/50 workbook contains such a grid as its plotting column for three of four pressures. At 43-55 GPa part of each bend used to read Tc coincides with the warming slowing down: the recorded temperature advanced per plotted kelvin falls two- to four-fold across the arrow. The abstract's 190 K does not appear as a plotted point either: Fig. 5 has 187 and 175 K at 60 GPa, Fig. 4a marks 194 K and Fig. 4b 178.5 K. No uncertainty is given. The record claim (above 164 K for Hg-1223 at 31 GPa, C-010) rests on these values and on the single RF step of I-4.

![Recorded temperature against the evenly spaced grid, overlay of published and deposited phase, and phase against recorded temperature](figures/fig4a_temperature_axis.png)

*What to look at. Left: the recorded temperature (blue) is far from the even grid (orange). Middle: the published trace (black, digitised) coincides with the deposited phase on the grid (red). Right: the same phase against recorded temperature; the red line marks where the row plotted as Tc was recorded. Data: Mark et al., Zenodo record 21072112 (CC BY 4.0); black traces digitised from Fig. 4a of Mark et al., arXiv:2608.00942v2 (CC BY 4.0); deposited phase sign-reversed and offset by a constant.*

To resolve it: replot Figs. 3-5 against recorded temperature, publish the processing, and re-derive Tc.

#### I-2: The second superconducting regime is not shown (D-04, D-01, D-05, D-09)

No Fermi surface or carrier density is measured, and no dome closes: Tc in Fig. 5 only rises. The Fermi surfaces in Fig. 6 are schematics. The DFT doping values (0.35-0.53) would give negative Tc in the paper's own Eq. 2 (zero is reached at nH = 0.27), already at 15 GPa, where Tc is on the ordinary first dome, so they are hard to read as that doping (D-01). The cited pairing calculation is for Ba2CuO3+δ, not Bi-2223 (C-006, D-05). One of the two sources for the concluding inference studies the end of a single dome (C-007, D-09). The second rise of Tc up to 39 GPa stands and is compatible with such a regime, as the abstract's "may be understood" allows. To resolve it: a direct probe of the electronic structure or Hall coefficient under pressure.

### 3.2 Major

#### I-3: The stated Tc criterion is not met (C-01, A-05)

The methods define Tc by the onset of a broad maximum in the sideband amplitude together with a phase departure from a near-constant background. No amplitude is shown for the 20/80 samples. In the deposit it has no broad maximum at 43-60 GPa: within ±25 K of each plotted value it departs from a smooth curve by 0.8-2.6 % peak to peak, against 7.6-9.2 % in the 50/50 runs at 14-44 GPa. At the recorded temperatures of the features there are small steps or slope changes (up to about 6 %). The paper notes that drive levels favoured the phase for the smallest samples, which can explain a weak amplitude but does not show the two channels agree.

![Raw sideband amplitude against recorded temperature](figures/raw_sideband_amplitude.png)

*What to look at. The first two panels (50/50) have a clear peak near 105 K; the 20/80 runs at 43-60 GPa have nothing comparable. Data: Mark et al., Zenodo record 21072112 (CC BY 4.0); plotted for this review.*

To resolve it: show both channels, with a bias-field or modulation-amplitude test.

#### I-4: The RF traces do not corroborate (C-04, C-05)

The RF figure follows the recorded readings, and at 60 GPa has a step at 175-178 K, which would by itself exceed 164 K. It is not enough: it comes from one short run with a gap and a 6.7 K thermometer difference, with no null run or field test. The deposited normalisation reverses the sign of the raw signal at 0.1 GPa but not at 48 or 60 GPa. The 25 GPa file starts at 127.5 K, above the plotted step, and the 60 GPa file stops at 226 K although the plot runs to about 240 K. The 48 GPa raw trace has a step of comparable size and opposite sense near 284 K that the plot does not reach, and a curved background although baselines are described as linear. RF is said to read 2-5 K low; it reads about 15 K below the phase value at 60 GPa and 11 K below the ambient Tc at 0.1 GPa.

#### I-5: "Multiple techniques to 60 GPa" holds only in part (E-02)

Direct AC susceptibility stops at 39 GPa. Above that are the phase traces (I-1, I-3) and the RF traces (I-4).

#### I-6: The 50/50 temperatures are an even grid too (B-05)

At 44 GPa the onset is about 109 K on recorded temperature and 100 K as plotted. The rows at the four plotted arrows were recorded at 108.5-109.2 K. So there is no rise above 30 GPa (one pressure), but the fall at 44 GPa, and the "skewed" domes drawn from it, are not established. An onset near ambient Tc at all pressures could also come from material outside the nominal pressure; nothing shown excludes it.

![50/50 amplitude at 44 GPa on two temperature axes](figures/fig3_44GPa_axis.png)

*What to look at. The peak moves by about 6 K between the recorded temperature and the plotting column. Data: Mark et al., Zenodo record 21072112 (CC BY 4.0); plotted for this review.*

#### I-7: The low-pressure dip is not independently resolved (B-04)

Fig. 5 agrees with the published curve within scatter, but the dip near 23 GPa rests on a few points with undefined error bars and no shown traces; the AC traces rise monotonically from 16 to 22 GPa.

## 4. Minor and cosmetic points

- A-01: no ambient-pressure characterisation of the batch is shown.
- A-03: 420 turns of 48 AWG at 12 mm diameter would be about 350 Ω and a few mH, not 100 Ω and 40 µH.
- A-04: the excitation and modulation frequencies and sideband formula are not mutually consistent as written.
- B-02: the χ′ baselines are straight lines, but the deposited χ″ and 50/50 baselines are curves; no Tc is read from χ″. Publish the procedure.
- B-03: stress gradients at 39 GPa are untested; a similar weak feature at 22 GPa is not discussed.
- B-06: the media explanation is plausible but the loadings were not diagnosed.
- C-06: several datasets behind the figures are absent from the deposit.
- D-03: Ba2CuO3+δ at 70 K has δ ≈ 0.2 (formal p about 0.4), not nH ≈ 0.9.
- D-06: the monolayer study used STM, not TEM, and reports no enhanced Tc.
- D-08 (cosmetic): ref. [10] is about organic crystals.
- The Fig. 4b caption mentions a 6 GPa set that is not plotted.

## 6. References

Full-text reading supports the use of refs [8] and [12] and in part [16], [55] and [7]; [66] supplies the earlier record. Ref. [63] does not support the TEM and enhanced-Tc sentence, ref. [45] does not give nH ≈ 0.9, ref. [56] does not propose multiple states, and ref. [10] (abstract) has no Bi-2223 data. Ref. [5] was read only as an abstract. Refs [13], [15], [17] were not read.

## 7. Methods

Temperature assignment in Figs. 3 and 4a is the decisive gap. The 50/50 runs and the χ′ analysis are sound demonstrations of the techniques. The χ″ and RF processing differ from the description. No run counts, uncertainty budget, null runs or field tests are given. The DFT estimate lacks its charge definition. Publishing raw records is a strength.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1, 2 and 6.

1. Replot all traces against the measured temperature, with the processing script and sensor description.
2. A second loading at 55-60 GPa showing the transition in amplitude and phase, shifting under a magnetic bias field, with an empty-gasket null run.
3. Resistance or field-cooled magnetisation above 40 GPa.
4. RF runs with field dependence over the full range and one sign convention.
5. χ″ with the stated baseline.
6. A carrier-density or electronic-structure probe under pressure before invoking a second dome.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-02: multiple techniques probe the Meissner onset to 60 GPa | established in part |
| B-04: non-monotonic Tc below 25 GPa | established in part |
| C-02: phase data give Tc of 150-194 K at 43-60 GPa | contradicted |
| C-03: Tc reaches 190 K at 60 GPa | not established |
| E-01: highest cuprate Tc reported | not established |
| D-04: second superconducting regime | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Starting sample quality | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Pressure determination | 1 | Supported |  | Medium |
| A-03 | Coil specification | 1 | Contradicted | Minor | Medium |
| A-04 | Modulation scheme | 1 | Contradicted | Minor | Medium |
| A-05 | Tc criterion and calibration | 2 | Unsupported | Major | High |
| A-06 | RF method | 1 | Supported |  | Medium |
| B-01 | Field expulsion up to 39 GPa | 2 | Supported |  | Medium |
| B-02 | Linear background subtraction | 2 | Contradicted | Minor | High |
| B-03 | Second transition at 39 GPa | 2 | Partially Supported | Minor | Medium |
| B-04 | Non-monotonic Tc below 25 GPa | 2 | Partially Supported | Major | Medium |
| B-05 | 50/50 mixtures: no rise above 30 GPa | 2 | Partially Supported | Major | High |
| B-06 | Media explain the differences | 2 | Partially Supported | Minor | Medium |
| C-01 | Phase agrees with sideband amplitude | 3 | Unsupported | Major | Medium |
| C-02 | Phase-angle Tc values at 43-60 GPa | 3 | Contradicted | Critical | High |
| C-03 | Tc reaches 190 K at 60 GPa | 3 | Unsupported | Critical | High |
| C-04 | RF corroborates the other methods | 3 | Unsupported | Major | Medium |
| C-05 | RF values 2-5 K lower | 2 | Contradicted | Major | High |
| C-06 | All data deposited | 1 | Partially Supported | Minor | High |
| D-01 | DFT hole doping | 2 | Partially Supported | Major | Medium |
| D-02 | Additional mechanisms at high doping | 2 | Supported |  | Medium |
| D-03 | Ba2CuO3+δ doping value | 1 | Contradicted | Minor | High |
| D-04 | Second dome and Lifshitz transition | 3 | Unsupported | Critical | High |
| D-05 | Calculated Bi-2223 Fermi surface | 2 | Unsupported | Major | Medium |
| D-06 | Monolayer Bi-2212 and TEM | 1 | Contradicted | Minor | High |
| D-07 | Compression mechanism change | 1 | Supported |  | High |
| D-08 | Cited discrepancy among Tc data | 1 | Partially Supported | Cosmetic | High |
| D-09 | Consistency with pressure-doping proposals | 2 | Unsupported | Major | Medium |
| E-01 | Highest cuprate Tc | 3 | Unsupported | Critical | High |
| E-02 | Multiple techniques to 60 GPa | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zenodo 21072112 (data deposit) | full_text | confirmed |
| C-003 | Li et al., PNAS 2019 (preprint) | full_text | confirmed |
| C-004 | Jin et al. 2021 (preprint) | full_text | confirmed |
| C-005 | Zhong et al. 2016 (preprint) | full_text | confirmed |
| C-006 | Maier et al. 2019 (preprint) | full_text | confirmed |
| C-007 | Maier et al. 2020 (preprint) | full_text | confirmed |
| C-008 | Adachi et al. 2001 | abstract | confirmed |
| C-009 | Chen et al. 2010 | abstract | confirmed |
| C-010 | Deng et al. 2026 (preprint) | full_text | confirmed |
| C-011 | Mark et al. 2023 (preprint) | full_text | confirmed |
| C-012 | Ohkuma et al. 2026 (preprint) | full_text | confirmed |
| C-013 | Semenok et al. 2026 (preprint) | full_text | confirmed |
| C-014 | Deng et al. 2019 (preprint) | full_text | confirmed |
| C-015 | Goldfarb et al. 1991 (ref [13]) | metadata | unverified |
| C-016 | Geballe and Marezio 2009 (ref [17]) | metadata | unverified |
| C-017 | Presland et al. 1991 (ref [25]) | metadata | unverified |
| C-019 | Timofeev et al. 2002 (ref [15]) | metadata | unverified |
| C-020 to C-027 | refs [22]-[24], [28], [32], [39], [60], [65] | metadata or none | unverified |

## Appendix C: Limits of this review

- The .ogwu project files in the deposit were searched for column names only (no further temperature column was found by name); their data blocks were not decoded and may hold processing steps.
- Fig. 4a and 4b comparisons use digitised traces. Recorded temperatures at the plotted Tc values carry about ±2 K from the choice of grid end points.
- Ref. [5] full text was not reached; refs [13], [15], [17], [25] were not read. Checklist items P-23 and P-24 are unverified judgement.
- Preprint versions, not published versions, were read for refs [7], [8], [12], [16], [45], [55], [56], [63], [66].
- Wire-resistance values used for A-03 are from standard tables recalled, not opened.
- No DFT calculation was repeated.
