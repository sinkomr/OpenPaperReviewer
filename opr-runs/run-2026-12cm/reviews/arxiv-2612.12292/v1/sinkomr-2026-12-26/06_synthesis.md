# Review of "An agentic CVD platform for human-AI collaborative investigation of 2D material growth"

| | |
|---|---|
| Paper | arXiv:2612.12292v1 |
| Notices on the paper | none found (arXiv landing page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a two-zone CVD reactor with automated temperature and flow control, video microscopy and Raman spectroscopy, software interfaces for people and AI agents, and three demonstrations on salt-assisted WS2 growth. The instrument, the logging, the agent-written image analysis and the unsupervised video screening are shown. Agent operation of the reactor itself is not shown in the material available: the cited demonstration is a video that is not in the arXiv record. The kinetic and chemical results are weaker than their presentation: the segmentation is not validated, some points labelled as real data in Fig. 3d are adjusted values, and the intermediate is assigned from one band, on one particle, in the one run shown.

**In plain language.** The authors built a furnace that can grow ultra-thin crystals while a camera and a laser watch. Software, partly written by AI, can then measure the growth from the video. The paper does not show, in what can be read, an AI actually running a growth. Its statement about which chemical forms along the way is a reasonable suggestion, not yet a demonstration.

## 2. What the paper establishes

- An integrated reactor with video and Raman access, with logged setpoints, readbacks and video time stamps (A-01, A-03, A-04, A-06).
- An agent-written, training-free threshold pipeline that follows the growth of domains in one video; coverage rises from about 9 % of background particles to about 28 %, with a peak rate of 1.14 % per s that this review recomputes from Fig. S5 (B-04, B-07, B-09, B-15, B-16).
- Clustering of pretrained image embeddings locates the growth step without labels, at 1006 s, inside the rapid-growth interval (C-01, C-03, C-05).
- WO3 Raman bands fade on heating, a new band appears near 942 cm-1 at 700 °C as the particle shrinks, and WS2 modes appear at 800 °C (D-01, D-02, D-04, D-09, D-10).
- The demonstrations amount to an integrated platform for human-AI collaborative study (E-04), and the paper states its scope accurately in saying it does not demonstrate autonomous mechanism discovery (E-03). The segmentation parameters are reported in enough detail to check much of the analysis.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agent operation of the instrument is not shown (A-02, A-07)

The title and abstract call the platform agentic and say agents have access to instrument functions. The three workflows are: analysis of a finished recording (segmentation, clustering) and a Raman study stated to be entirely human driven (p. 18). Note S1 is an agent session on video analysis. Control through MCP rests on a schematic (Fig. 1c), a code repository not opened in this review, and Supplemental Video 2, which the arXiv record does not contain. These are Cannot Evaluate, not shown false. A logged agent-run growth, printed in the supplement, would settle it.

#### I-2: The segmentation's quantitative accuracy is not established (B-01)

No mask is compared with a manual reference, and the sensitivity to the three thresholds is not given. Pre-growth "coverage" of 8-9.6 % is mostly precursor particles, as the paper says. The pipeline was developed on the frames it analyses. The curve shape is credible; absolute coverage has unknown error.

#### I-3: The intermediate phase rests on one transient band (D-06)

One new band at 941.7 cm-1 appears at one temperature, on one particle, in the one run shown, as the particle shrinks. It is gone at 750 °C, where WS2 is not yet seen (Fig. S8). That something forms before WS2 is detected is shown for this heating sequence; that it is a reproducible intermediate phase is not. The composition is a separate, smaller point (D-05, Minor): no reference spectrum from this set-up is shown, and the cited reference study could be read only as an abstract (C-002). The assignment is plausible, since an independent study reports a Na2W2O7 signature in an annealed Na2WO4 salt particle (C-001), and the paper itself says that assignments need reference spectra and that the proposed intermediate needs further validation.

## 4. Minor and cosmetic points

- The edge velocity of 0.09-0.12 um/s divides by the perimeter of all 228 components, static precursor specks included, and assumes equal circles or triangles. The range is two shape assumptions, not an uncertainty; with an assumed half of the components static the circle estimate is about 0.18 um/s. Read it as of order 0.1 um/s; the paper itself calls it an ensemble approximation (B-11).
- That sulfur converts the 700 °C species is not shown: the band disappears while temperature and sulfur rise together, although the Fig. S8 caption calls the sequence precursor-to-intermediate-to-product (D-07).
- The 941.7 cm-1 band does not single out Na2W2O7; the assignment is provisional, as p. 18 allows (D-05).
- Fig. 3d plots monotonicity-adjusted values as "Real data points" (at 967 s 9.0 % against 8.1-8.3 % implied by Fig. S5), while Methods says reported coverage values use only segmented points; the values quoted in the text do follow the segmentation (B-05). The peak rate is unaffected.

![Figure 3d of the paper, coverage against time](figures/fig3d.png)

*What to look at: the flat run of points from 962 to 977 s, where Fig. S5 implies values between 8.1 and 9.0 %. From Fig. 3d of Sen et al., arXiv:2612.12292v1, CC BY 4.0; cropped.*

- Fig. S4: 13 of 30 "segmented" panels (960.0-988.9 s) show no mask (B-03).
- The text gives hot WS2 peaks as about 353 and 421 cm-1; Fig. 5a shows about 346 and 413 cm-1 at 800 °C, as expected from temperature shifts (the Fig. 5c map puts the first line near 351 and the second near 413) (D-08; C-012, C-013).
- "no significant optical or spectroscopic changes were observed below 300 °C": no new bands, but in Fig. S8 the WO3 peak height is already 17 % down at 200 °C and 38 % at 300 °C (D-03).
- Methods gives a 2 min hold; Fig. S2 shows about 65 s (A-11). The Fig. 4 caption's coincidence with the temperature peak is a time about 45 s into the plateau (C-04).
- The transcript in Note S1 reports different coverage and velocity from the final analysis (B-02).
- Monolayer identity is not established by 353/421 cm-1 peaks (B-08).
- The precursor-background cancellation assumes a constant background (B-06); "coverage rate" is an areal, not a lateral, rate (B-10).
- Reproducibility, time saved and reduced review effort are not measured (A-09, B-18, C-07).
- Robot repeatability, pooling robustness, data and one literature rate could not be checked (A-08, A-10, C-06, B-13).
- Transition temperatures rest on one run with coarse steps (D-11).

## 6. References

All 44 records with identifiers match. Refs. 11, 27, 28 and 42 were read in open full text and support their use, ref. 28 in part (its monolayer peak values differ from the paper's). Refs. 10, 25, 26 and 39 were read as abstracts and support their use. Ref. 44, the basis of the assignment, and refs. 9 and 40 were read only as abstracts; 9 and 40 could not be confirmed for the sentence about both tungstates (E-01 rests on ref. 11 instead). Ref. 24's rate could not be checked. Refs. 41 and 43 were not opened.

## 7. Methods

Sound: detailed segmentation and clustering parameters; logged setpoints and readbacks; same-spot imaging and Raman. Gaps: one run per demonstration, no uncertainties, no mask validation, undescribed Raman processing, no sulfur-free or reference-compound control, data and videos absent from the arXiv record.

## 8. What would settle the open questions

No Critical finding. In order of weight:

1. A logged agent-operated growth (I-1).
2. Manual-mask comparison, threshold sweep, and replot of unadjusted data (I-2, B-05).
3. Repeat heatings on several particles; Na2W2O7 and Na2WO4 references at temperature, ex situ analysis of a quenched sample and a sulfur-free heating (I-3, D-05, D-07).
4. Edge tracking of isolated domains (B-11).
5. Deposit of video, logs, masks and raw spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: hardware platform | established |
| A-02: agents and operators share instrument access | not established |
| A-03: records link conditions and observations | established |
| B-01: agent-built segmentation gives coverage and kinetics | established in part |
| C-01: unsupervised screening finds transitions | established |
| D-01: Raman study tracks changes before WS2 | established |
| D-06: intermediate phase forms before WS2 | established in part |
| E-04: integrated human-AI platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Hardware platform | 1 | Supported | none | High |
| A-02 | Shared human and agent interfaces | 2 | Cannot Evaluate | Major | Medium |
| A-03 | Synchronised records | 1 | Supported | none | Medium |
| A-04 | Logged variables | 1 | Supported | none | High |
| A-05 | HDF5 packaging | 1 | Supported | none | Medium |
| A-06 | Autofocus | 1 | Supported | none | High |
| A-07 | Agent operating the reactor | 2 | Cannot Evaluate | Major | High |
| A-08 | Robotic placement | 1 | Cannot Evaluate | Minor | Medium |
| A-09 | Reproducible execution | 2 | Unsupported | Minor | High |
| A-10 | Data availability | 1 | Cannot Evaluate | Minor | High |
| A-11 | Dwell time | 1 | Contradicted | Minor | High |
| B-01 | Agent-built segmentation | 2 | Partially Supported | Major | Medium |
| B-02 | Transcript of the agent session | 1 | Partially Supported | Minor | High |
| B-03 | Fig. S4 masks | 1 | Contradicted | Minor | High |
| B-04 | Pre-growth coverage range | 1 | Supported | none | Medium |
| B-05 | Plotted points are adjusted | 2 | Partially Supported | Minor | High |
| B-06 | Background and the derivative | 2 | Partially Supported | Minor | Medium |
| B-07 | Coverage curve | 2 | Supported | none | High |
| B-08 | Monolayer assignment | 2 | Unsupported | Minor | Medium |
| B-09 | Peak coverage rate | 2 | Supported | none | High |
| B-10 | Area rate versus lateral rate | 1 | Partially Supported | Minor | High |
| B-11 | Edge velocity | 2 | Partially Supported | Minor | Medium |
| B-12 | Comparison with operando SEM | 1 | Supported | none | High |
| B-13 | Comparison with quartz ribbons | 1 | Cannot Evaluate | Minor | Low |
| B-14 | Comparison with faster methods | 1 | Supported | none | Medium |
| B-15 | Three intervals | 1 | Supported | none | High |
| B-16 | Merging | 1 | Supported | none | High |
| B-17 | WS2 identification | 1 | Supported | none | High |
| B-18 | Saved development time | 2 | Unsupported | Minor | High |
| C-01 | Unsupervised screening | 2 | Supported | none | Medium |
| C-02 | PC1 | 1 | Supported | none | Medium |
| C-03 | Transition time | 1 | Supported | none | High |
| C-04 | Coincidence with temperature | 1 | Partially Supported | Minor | High |
| C-05 | Agreement with segmentation | 1 | Supported | none | High |
| C-06 | Pooling robustness | 1 | Cannot Evaluate | Minor | High |
| C-07 | Less manual review | 2 | Partially Supported | Minor | Medium |
| D-01 | Tracking before WS2 | 2 | Supported | none | Medium |
| D-02 | WO3 at room temperature | 1 | Supported | none | High |
| D-03 | Below 300 °C | 1 | Partially Supported | Minor | Medium |
| D-04 | New band | 1 | Supported | none | High |
| D-05 | Na2W2O7 assignment | 2 | Partially Supported | Minor | Medium |
| D-06 | Intermediate before WS2 | 2 | Partially Supported | Major | Medium |
| D-07 | Intermediate to WS2 | 2 | Partially Supported | Minor | Medium |
| D-08 | Hot WS2 peak positions | 1 | Contradicted | Minor | High |
| D-09 | Particle shrinks | 1 | Supported | none | High |
| D-10 | Residue and flakes | 1 | Supported | none | Medium |
| D-11 | Transition temperatures | 2 | Partially Supported | Minor | Medium |
| E-01 | State of the question | 1 | Supported | none | Medium |
| E-02 | Czochralski precedent | 1 | Supported | none | Medium |
| E-03 | Scope | 1 | Supported | none | High |
| E-04 | Integrated human-AI platform | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yang J. et al., doi:10.1021/acs.chemmater.4c02603 | full_text | confirmed |
| C-002 | Wang J. et al., doi:10.1002/jrs.5036 | abstract | confirmed |
| C-003 | Li C. et al., doi:10.1021/acs.nanolett.6c03200 | abstract | unverified |
| C-004 | Lei J. et al., doi:10.1021/jacs.2c02497 | abstract | unverified |
| C-005 | Xu L. et al., doi:10.1038/srep06745 | full_text | confirmed |
| C-006 | Wang J. et al., doi:10.1021/acs.chemmater.9b05124 | abstract | unverified |
| C-007 | Xin X. et al., doi:10.1039/d2mh00721e | abstract | confirmed |
| C-008 | Zhou S. et al., doi:10.1007/s12274-020-2859-9 | abstract | confirmed |
| C-009 | Zhang Z. et al., doi:10.1093/nsr/nwz223 | full_text | confirmed |
| C-010 | Liu H.-L. et al., doi:10.1038/s41598-018-29587-0 | full_text | confirmed |
| C-011 | Jiang H. et al., doi:10.1038/s41563-024-02069-7 | abstract | confirmed |
| C-012 | Lee G. et al., arXiv:2610.35214 | full_text | confirmed |
| C-013 | Huang X.-T. et al., doi:10.1038/srep32236 | full_text | confirmed |
| C-014 | Taha A. A., doi:10.1186/s12880-015-0068-x | abstract | confirmed |
| C-015 | Li S. et al., doi:10.1039/c9nr04612g | abstract | confirmed |

## Appendix C: Limits of this review

- Supplemental Videos 1-3 were not available; no published version was found.
- The code repository was not opened in this run.
- Publisher full texts of refs. 9, 24, 25, 26, 40 and 44 were not reached; OpenAlex and arXiv searches found no open copy.
- Na2WO4 band positions mentioned as an alternative are recollection and are not verified.
- Temperature coefficients were measured below the 800 °C use point (C-013) or are from a preprint (C-012).
- Values read from figures carry the stated reading uncertainties (about 0.2 % coverage, 2 cm-1, 5 s).
