# Review of "A relational fabrication-to-modeling database for memristor devices"

| | |
|---|---|
| Paper | arXiv:2609.01500v1 |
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

The paper describes a relational database of automated measurements on oxide memristors (6,190 devices, 161,006 experiments, 169 million points) with a storage benchmark, extracted features and example interfaces. The design, the curation counts and the benchmark arithmetic hold up. The database itself was not yet public in the version reviewed. Several derived features are not shown to mean what their names say: the electroforming code behaves as a threshold in resistance, the non-linearity parameter in nearly ohmic branches looks like a fit artefact, nearly ohmic, non-switching branches that may be shorts sit among "electroformed" devices, and volatility magnitudes have no noise floor. The most important reason for caution is that no measurement-accuracy or noise-floor validation connects the stored numbers to device behaviour.

**In plain language.** The authors built a large, organised collection of test results from tiny electronic memory elements. The organisation looks useful. Some of the automatic labels and summary numbers may reflect the limits of the instrument or broken devices more than working behaviour. The collection could not be opened to check.

## 2. What the paper establishes

- The stated scale and filtering counts are consistent (A-01, A-06, A-08).
- The design links fabrication, wafer position, measurements and features (A-03, A-05, F-02).
- For the tested setup, indexed SQLite and a normalized layout are much smaller or faster (B-01 to B-04).
- Forming-event voltages are broad and differ between stacks (C-03).
- Records pass into a fitting and review interface with traceability (F-04).
- Class counts follow from the table (C-02); the sinh algebra is right (D-01).
- Roff/Ron at 0.2 V rises with sweep amplitude in the higher-b subset (D-04).
- Median absolute switching magnitude grows with pulse voltage in all three stacks (E-01, E-03, E-04); the typical relaxation difference is smaller than the switching difference (E-06).
- No comparable open dataset was found by a search (F-01, low confidence; rests on unverified search summaries, C-004).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The database is not yet released (A-02)

Data Availability says the Zenodo record is restricted and will open before journal publication; the DOI was not registered on 2026-12-22 [C-005]. The abstract's "Released as" is ahead of this. Publishing the record would resolve it.

#### I-2: The electroforming labels rest on an untested fit-quality cut (C-01)

Fig. S10(b) shows R2 stepping from about 1 to about 0 at 4.73e7 Ohm, so the code acts as a resistance threshold. It separates branches with resolvable current from those without; that it identifies forming is not tested. Unformed devices that conduct more than this, or shorted ones, would read as formed. The class counts and success rates inherit this. Labelled test devices would settle it.

#### I-3: Non-linearity medians include values the fit probably cannot determine (D-02)

Below log10 b = -0.68 the distribution is a set of spikes where the sinh term departs from a straight line by under 0.2% at 0.5 V, so b is probably not determined there; the TiOx median (-0.742) is in this range. The ordering of the stacks by how linear they are survives. Related: the "electroformed" set holds nearly ohmic, non-switching branches that are not screened for shorts (D-03, Minor; shorts are a hypothesis, not shown). Fit uncertainties and a failed-device flag would settle it.

#### I-4: Volatility magnitude has no noise floor (E-05)

It is an unsigned difference of two 10-point means in ohms, which is non-zero for pure noise and grows with resistance. The paper notes that readout noise can affect the value (p. 27) but draws recipe and voltage dependence without applying that caveat. Signed, relative values against a no-stimulus or reference-resistor control are needed.

#### I-5: The technical validation does not establish a reliable feature space (F-05)

No accuracy, repeatability or noise-floor test is given. The paper calls the features descriptive summaries that noise can affect (pp. 21-27), yet states that the feature space is a reliable basis for comparison.

## 4. Minor and cosmetic points

- A-04: ALD is "thermal" in Table S1, "N2 plasma" in the attached recipe name.
- A-07: 100 us pulses vs "step width ms=50".
- A-09: validity limits not given.
- B-05, B-06: "several hundred GiB" has no calculation; the paper's benchmark suggests tens of GiB.
- C-04: pre-forming resistance differences are confounded with area and bias.
- C-05: success rates are conditional; pre-formed and irregular devices are left out and not counted (the plotted n sum to 4,619 of 6,190 devices).
- C-06: forming polarity counts differ from class counts by 1 to 10.
- D-03: nearly ohmic branches are not screened for shorts (see I-3).
- D-05: resistance-state dependence is not tested.
- E-02: rate divides a windowed change by one pulse width.
- E-07: two filter rules give identical segment counts.
- E-08: stored relaxation fits cannot be judged.
- F-03: "AI-ready" is not defined or shown.
- F-06 (Contradicted, Minor): read with Table S3, Fig. 4(a) would show near-perfect correlation among wordline, bitline, pulse width and pre-forming resistance (positions 38-41), although the tested wordline and bitline positions are uncorrelated (Fig. S4b). The axis numbers may be positions after clustering; either way the key needs correcting. Panels 4(c)-(g) do not use it.
- F-07: some correlations follow from feature definitions.
- F-08 (cosmetic): Fig. 4(g) y-axis says switching; data are volatility.
- Notes on claims judged Supported: the forming-voltage histograms (C-03) count experiments, about 2.2 per successfully formed HfOxNy device, so they are not first-forming voltages per device; the one displayed model fit (F-04) has R2 0.0153 and 0.0567 and shows the workflow, not a useful model.
- The database is named Memristor_Database.db in the text and Database_NEW_V2.db in the screenshots.

## 6. References

[14] supports the 0.2 V read bias and the adapted workflow (partial text). Other method references were not opened; their records match where looked up.

## 7. Methods

Sound: staged curation with counts, retention of original recipe files, common-bias readout, medians with interquartile ranges. Gaps: measurement range and noise floor; classification validation; parameter identifiability and fit quality; wafer and area confounding; open data.

## 8. What would settle the open questions

1. Open the database and code (I-1).
2. Reference resistors and open/short structures through the same pipeline, giving a noise floor and labelled test cases (I-2, I-3, I-4, I-5).
3. Per-device first-forming statistics with all outcomes by stack, area and wafer (C-03, C-05).
4. Regenerate Fig. 4(a) with named axes and without derived duplicates (F-06, F-07).
5. Fit-quality distributions for the stored models (F-04, E-08).

No finding is Critical. Items 1 and 2 matter most.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: scale of database | established |
| A-02: public release | established in part |
| A-03: scope of integration | established |
| C-03: forming-voltage distributions | established |
| D-02: recipe medians of b | established in part |
| D-04: Roff/Ron voltage dependence | established |
| E-04: switching vs voltage | established |
| E-05: volatility dependence | established in part |
| F-01: open datasets scarce | established |
| F-02: querying and statistics | established |
| F-04: modeling and validation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Scale of the database | 2 | Supported | none | Medium |
| A-02 | Public release | 1 | Partially Supported | Major | High |
| A-03 | Scope of integration | 1 | Supported | none | Medium |
| A-04 | ALD process | 1 | Partially Supported | Minor | Medium |
| A-05 | Common mask design | 1 | Supported | none | Medium |
| A-06 | Complete set per device | 1 | Supported | none | Low |
| A-07 | Pulse timing of forming sweeps | 1 | Partially Supported | Minor | Medium |
| A-08 | Effect of validation filtering | 1 | Supported | none | High |
| A-09 | Exclusion rules | 1 | Partially Supported | Minor | High |
| B-01 | SQLite speed | 1 | Supported | none | Medium |
| B-02 | Footprint reduction | 1 | Supported | none | High |
| B-03 | Query speed-up | 1 | Supported | none | Medium |
| B-04 | Deployed size | 1 | Supported | none | Medium |
| B-05 | Size if denormalized | 2 | Unsupported | Minor | Medium |
| B-06 | Necessity of normalization | 1 | Partially Supported | Minor | Medium |
| C-01 | R2 as forming indicator | 2 | Partially Supported | Major | Medium |
| C-02 | Dominant classes | 1 | Supported | none | High |
| C-03 | Forming-voltage distributions | 2 | Supported | none | Medium |
| C-04 | Pre-forming resistance | 2 | Partially Supported | Minor | Medium |
| C-05 | Success rate vs recipe and area | 2 | Partially Supported | Minor | Medium |
| C-06 | Forming polarity counts | 1 | Partially Supported | Minor | High |
| D-01 | b as non-linearity measure | 1 | Supported | none | High |
| D-02 | Recipe medians of b | 2 | Partially Supported | Major | Medium |
| D-03 | Electroformed population | 2 | Partially Supported | Minor | Medium |
| D-04 | Voltage dependence of Roff/Ron | 2 | Supported | none | Medium |
| D-05 | Memory window interpretation | 2 | Partially Supported | Minor | Medium |
| E-01 | Switching magnitude definition | 1 | Supported | none | High |
| E-02 | Switching rate definition | 1 | Partially Supported | Minor | Medium |
| E-03 | Recipe ordering of switching | 1 | Supported | none | Medium |
| E-04 | Switching vs voltage | 1 | Supported | none | High |
| E-05 | Volatility depends on voltage and recipe | 2 | Partially Supported | Major | Medium |
| E-06 | Volatility smaller than switching | 1 | Supported | none | Medium |
| E-07 | Filter for volatility set | 1 | Partially Supported | Minor | Medium |
| E-08 | Stored relaxation fits | 1 | Cannot Evaluate | Minor | High |
| F-01 | Scarcity of open datasets | 2 | Supported | none | Low |
| F-02 | Querying and statistics | 1 | Supported | none | Medium |
| F-03 | AI-ready and downstream use | 2 | Unsupported | Minor | Medium |
| F-04 | Model fitting and validation | 2 | Supported | none | Medium |
| F-05 | Reliable feature space | 2 | Unsupported | Major | Medium |
| F-06 | Key to the correlation map | 1 | Contradicted | Minor | Medium |
| F-07 | Cohesive feature space | 1 | Partially Supported | Minor | Medium |
| F-08 | Panel 4(g) | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Stathopoulos et al. 2019 | abstract | confirmed |
| C-002 | ArC ONE product page | none | unverified |
| C-003 | Lanza et al. 2019 | metadata | unverified |
| C-004 | Web search of open datasets | none | unverified |
| C-005 | DOI handle lookup for the Zenodo DOI | full_text | confirmed |

## Appendix C: Limits of this review

- The database was not available; zenodo.org is also blocked here.
- The code repository was not opened: access was not permitted in this run.
- Instrument documentation and several method references ([19], [28] and others) could not be reached or were not opened. The instrument product page and the dataset record behind C-004 are on hosts this session may not reach.
- One effort level, one model; no human check.
