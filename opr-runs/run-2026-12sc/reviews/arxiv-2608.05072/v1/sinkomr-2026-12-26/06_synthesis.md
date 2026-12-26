# Review of "CCAT: Characterization of the first science-grade MKID array for the Prime-Cam 850 GHz module"

| | |
|---|---|
| Paper | arXiv:2608.05072v1 |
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

The paper reports early tests of the first science-grade 850 GHz TiN MKID array for Prime-Cam: S21 sweeps of 12 networks, and optical loading results for four resonators (noise for two in spectra, four in summary plots). The array clearly works: more than 1,000 resonators appear on each of 11 networks, they respond to optical load, and their white noise rises with power at about the level expected for photon noise. The headline numbers and equivalences are stronger than the data shown. The abstract's 99% yield holds only for the 11 working networks. The 75% optical efficiency is a model curve overlaid on points that imply values from about 0.34 to above 1. The claim that the two inductor architectures perform alike rests on one resonator per design, and the paper's own figures show large differences in dip depth. The paper labels its results preliminary; these findings concern statements made more firmly than that.

**In plain language.** A new detector chip with about 12,000 tiny sensors was made and mostly works. One of its 12 readout lines is scratched, so the share of the whole chip found working in these tests is about 91%, not 99% (the scratched line's sensors were later located with stronger signals). How efficiently it catches light, and whether its two sensor designs behave the same, are not yet measured well enough to say.

## 2. What the paper establishes

- A full-size array was fabricated and read out: more than 1,000 resonators per network on 11 of 12 networks (B-02, B-03), with a designed gap between shorted and non-shorted groups (B-05) and a scratched ninth feedline (B-06).
- More than 10,000 MKIDs on one wafer (B-07), and a planned module count above the comparable camera opened (A-01).
- Resonances shift down with optical load (C-01). Qi falls below 15,000 before 70 pW (C-06), a shortfall the paper reports itself, together with the resulting shallow resonances (C-08).
- Two detectors have similar white NEP (D-01).
- The design and process (A-02, A-04), LED mapping (B-08), the architecture offset (B-09) and the two-octave span (B-04), the last three resting mainly on the cited mapping paper.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Optical efficiency is overlaid, not measured (D-03, D-05)

Fig. 7 (right) draws model curves for η = 1, 0.75 and 0.1 over the NEP points; no fit, error bar or power uncertainty is given. This review reconstructed the curves as NEP² = 2Phν/η + 2P²/Δν with Δν ≈ 150 GHz (a calculation, not stated in the paper) and inverted it point by point: η runs from about 0.34 (Res 1, 1.4 pW) to about 1.3 (Res 3, 66.9 pW, which lies below the η = 1 curve). Typical values per resonator are 0.5, 0.6, 0.7 and 0.9. The authors can reply that from about 12 pW up the points lie within roughly 20% in NEP of the 0.75 curve; that shows agreement in size, not a measured η. At the highest loads the η = 1 and 0.75 curves are only about 9% apart, so those points discriminate weakly. Adding recombination noise, which the plotted model appears to omit, would raise the implied η further (assuming Tc near 1 K [C-002]). No measurement separates feedhorn from detector. A TiN study from the same fabrication line fits η with recombination and constant terms and blanks the horns [C-004]. Resolution: state the power calibration, fit η per resonator with uncertainties over many resonators, and add a blanked-horn run.

#### I-2: Photon-noise-limited performance is shown only for a few resonators in the white band (D-02, D-06)

The load-dependent white level supports photon-like noise for the plotted detectors. At 1 Hz the highest-load spectra rise to about 1e-15 W/√Hz, about 2.5 times the white level (a factor of about 6 in power), and no TLS, amplifier or drift decomposition is given. Data come from a few resonators and mostly below the 71–110 pW expected-loading band. A later companion paper estimates about 60% of this array's resonators would be collided under expected loading before trimming [C-001], and the paper, which mentions trimming against collisions, gives no rate. Resolution: noise decomposition at the scan-signal frequencies and statistics over many resonators at operating load.

#### I-3: Equivalence of the two architectures is not established (C-02, C-04, C-05, E-01)

What agrees: the four fractional frequency shifts (about 1.1e-3 to 47.5 pW) and two NEP spectra. What does not: the paper states depths and linewidths are comparable, but Fig. 6 shows dips of 5 to 11 dB unloaded and about 0.8 to 3.5 dB near 47.5 pW. Qi spans a factor of 2 at 47.5 pW and no detector-to-detector variation is measured to compare with. Fig. 8 does not identify the designs; matching maximum powers with Fig. 6 suggests Res 3 and 4 are shorted (inference), and they have the lower Qi at high load, though mostly also the lower NEP. The Fig. 8 caption says Qi converges within expected variation at expected loading, where only one resonator has a point. With two resonators of each type, neither a difference nor equivalence can be concluded. Resolution: labelled distributions of depth, Qr, Qc, Qi, responsivity and NEP for many resonators of each design.

#### I-4: The 99% yield applies to working networks, not the array (B-01)

The abstract says the array shows 99% yield. The body and Fig. 5 say greater than 90% with one of 12 networks lost, which caps equal networks at 91.7%. The cited mapping paper gives 11,576 of 11,608 designed resonators on the 11 working networks (99.7%) on a 12,696-detector array, or 91.2% overall [C-001]. It also reports that network 9 was later mapped with high-power sweeps, so a lithographic yield near 99% is possible but is not what the paper shows. Resolution: per-network designed, found and usable counts, with the definition of yield.

## 4. Minor and cosmetic points

- D-04: the projected deployment-band efficiency above 90% has no calculation or passbands. It is worded as a projection and neither the abstract nor the Conclusions uses it.
- A-03: unchanged absorber is a design argument, not a demonstration of equal performance.
- A-05: representativeness of the sampled regions has no counts or selection rule.
- A-06: the 70 pW loading is cited to Ref. 8, whose preprint text gives no value in pW [C-003]; Ref. 11 gives 70–110 pW [C-002].
- C-03: fractional-shift agreement is shown only for the four plotted resonators.
- C-07: the Qc factor of 1.5 has no data.
- E-02: the abstract announces array uniformity and on-sky performance that are not presented.
- Fig. 5 has no frequency or dB tick values. Fig. 6's lower-left legend repeats entries. The Fig. 7 colour bar mixes aW and pW.
- Refs. 18, 20 and 26 carry the same SPIE paper number.

## 6. References

- Ref. 26 (mapping) supports its use and supplies the counts behind I-4 (read as a preprint dated after this paper).
- Ref. 24 supports the multilayer technique, not the specific seven-layer recipe.
- Ref. 13 (abstract only) states a design intent of minimal responsivity impact; it supports the paper in part.
- Ref. 16 (abstract only) reports prototype pixels; whether it established feasibility could not be judged.
- Ref. 8: the 70 pW value could not be found in the preprint text.

## 7. Methods

Sound: results are labelled preliminary, the Qi and Qc shortfalls and the scratched line are reported, and a calibrated blackbody with LED mapping is a suitable approach. Gaps: no bath temperature, tone power, film Tc, filter passband, power equation or uncertainty, NEP model, Qi fit model, resonator counts or data statement. Every NEP, Qi-versus-power and efficiency value depends on the unstated power calibration.

## 8. What would settle the open questions

No finding is Critical. In order of effect:

1. Power calibration (passbands, temperatures, uncertainty, blanked horn) and an η fit per resonator (I-1).
2. The same measurements over tens of resonators of each design, labelled (I-3, I-2).
3. Noise decomposition down to about 1 Hz at 70–110 pW (I-2).
4. A per-network yield table, with loaded collision fraction (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: most submillimeter MKIDs in one module | established |
| B-01: 99% fabrication yield | established in part |
| B-07: more than 10,000 MKIDs on one wafer, a record | established |
| D-03: white NEP matches 75% efficiency | established in part |
| D-06: expected efficiency and photon-noise-limited array | established in part |
| E-01: inductor architecture decoupled from response | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | most submillimeter MKIDs in one module | 2 | Supported |  | Medium |
| A-02 | two-octave design adopted | 1 | Supported |  | Medium |
| A-03 | absorber unchanged, performance preserved | 2 | Partially Supported | Minor | Medium |
| A-04 | multilayer process on a 6-inch wafer | 1 | Supported |  | Medium |
| A-05 | representative sample | 2 | Unsupported | Minor | High |
| A-06 | loading reached the expected 70 pW | 1 | Partially Supported | Minor | Medium |
| B-01 | 99% fabrication yield | 2 | Partially Supported | Major | High |
| B-02 | greater than 90% with one network lost | 2 | Supported |  | High |
| B-03 | more than 1,000 detectors per network | 1 | Supported |  | High |
| B-04 | spread over two octaves | 2 | Supported |  | Medium |
| B-05 | shorted and non-shorted groups separate | 1 | Supported |  | High |
| B-06 | scratch on the ninth feedline | 1 | Supported |  | High |
| B-07 | more than 10,000 MKIDs on one wafer, a record | 2 | Supported |  | Medium |
| B-08 | LED mapping performed | 1 | Supported |  | High |
| B-09 | frequency offset between architectures | 1 | Supported |  | Medium |
| C-01 | frequencies shift with loading | 1 | Supported |  | High |
| C-02 | comparable depths, linewidths and fit quality | 2 | Contradicted | Major | Medium |
| C-03 | fractional frequency shifts agree | 2 | Partially Supported | Minor | High |
| C-04 | same Qi trend, within normal variation | 2 | Unsupported | Major | High |
| C-05 | Qi converges at expected loading | 2 | Unsupported | Major | High |
| C-06 | Qi below 15,000 before 70 pW | 1 | Supported |  | High |
| C-07 | Qc 1.5 times higher than expected | 2 | Unsupported | Minor | Medium |
| C-08 | shallow resonators raise amplifier-noise sensitivity | 1 | Supported |  | Medium |
| D-01 | two detectors have the same sensitivity | 2 | Supported |  | Medium |
| D-02 | TLS noise below photon noise | 2 | Partially Supported | Major | Medium |
| D-03 | white NEP matches 75% efficiency | 2 | Partially Supported | Major | Medium |
| D-04 | deployment-band efficiency above 90% | 3 | Unsupported | Minor | High |
| D-05 | detectors and feedhorns work as expected | 2 | Partially Supported | Major | High |
| D-06 | array confirmed photon-noise limited at expected efficiency | 2 | Partially Supported | Major | High |
| E-01 | inductor architecture decoupled from response | 2 | Partially Supported | Major | High |
| E-02 | abstract's list of results | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Burgoyne et al., arXiv:2611.35296 (Ref. 26) | full_text | confirmed |
| C-002 | Chapman et al., arXiv:2208.10634 (Ref. 11) | full_text | confirmed |
| C-003 | CCAT-prime Collaboration, arXiv:2107.10364 (Ref. 8) | full_text | confirmed |
| C-004 | Hubmayr et al., arXiv:1406.4010 | full_text | confirmed |
| C-005 | Huber et al., IEEE TAS 2025 (Ref. 16) | abstract | confirmed |
| C-006 | Huber et al., SPIE 2024 (Ref. 13) | abstract | confirmed |
| C-007 | Vissers et al., arXiv:1209.4853 (Ref. 24) | full_text | confirmed |
| C-008 | Reyes et al., arXiv:2512.14905 (2025) | full_text | corrected |
| C-009 | Gazda et al., arXiv:2510.12162 | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 13 and 16 were read as abstracts only (publisher paywalled; no open copy found). Ref. 14 (thesis) could not be reached from this environment. Refs. 15, 18 and 20 were not opened.
- Sources read as preprints were not compared with published versions. "Full text" sources were searched and read in the relevant sections, not end to end.
- Values from Figs. 6–8 were read or digitised from the images; the underlying data are not available.
- The NEP model form and Δν, and the identification of Res 3 and 4 as shorted, are this review's inferences.
- No exhaustive survey was made for the two detector-count records.
