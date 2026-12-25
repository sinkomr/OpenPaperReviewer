# Review of "Confinement Controlled Phase-Pure 2D Layered Perovskites for Band-Edge Engineering"

| | |
|---|---|
| Paper | arXiv:2610.39974v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a solution route to (BA)2Cs(n-1)PbnBr(3n+1) microcrystal powders (n = 1-3), follows crystallization by in situ PL, and measures photoconduction of pellets of pure and mixed powders. The optical data clearly distinguish the three powders, and composition changes the pellets' spectral and time response. The stronger statements go further than the data: purity is not quantified and the n = 3 powder composition has a 30% Cs excess relative to Pb; dwell time was not compared with cooling rate; the responsivity spectra do not follow absorption closely; and the cited ref [39] had already reported these compounds phase-pure. The single most important reason for caution is that the headline words "very high n-phase purity" and "closely follows" rest on qualitative evidence with visible exceptions in the paper's own figures.

**In plain language.** The authors make three related light-absorbing crystals that absorb different shades of violet and blue, and press them into small discs that conduct more under light. That the three differ is clearly shown. How pure each is, why the discs respond as they do, and how new the materials are, are less secure than the text says.

## 2. What the paper establishes

- A complete recipe gives powders of three distinct optical character, with 10x batches pictured for n = 2 and 3 (A-01).
- Each powder has a steep absorption edge and one PL peak, shifting with n; the PL lifetime grows with n (C-01, C-03, C-04).
- The XRD reflections observed within 5-25 degrees match the target phases, with no extra resolved peak (B-03).
- Elemental maps are uniform at micrometre scale (B-04).
- n = 1 pellets have 3-4 orders lower dark current than n = 2 and 3 (D-01); the n = 2 photocurrent levels off while n = 3 keeps rising (D-07).
- 1:1 powder mixtures combine the absorption of their components and conduct like the higher-n pellets (E-01, E-02).
- Spectral and time response depend on composition (E-08).
- Methods done well: in situ PL over six temperatures with time resolution, cooling curves recorded, composition measured on powders, pellets and mixtures, responsivity shown over absorbance so the comparison can be checked.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Phase purity is not quantified, and n = 3 has a composition discrepancy (B-01, B-05)
Support for purity is single-peak optics, XRD from 5 to 25 degrees and EDS. The n = 3 powder EDS (Fig S7) gives Cs/Pb = 17.04/19.67 = 0.87, against 0.67 for the formula; the n = 3 pellet (Fig S18, 0.70) and n = 1, 2 agree, so this may be a measurement artefact, but the text calls all compositions in good agreement. The absence of bulk emission in Fig 1c argues against appreciable bulk CsPbBr3, but emission favouring the lowest gap can hide lower-n inclusions, and no detection limit is given. A quantified XRD refinement, excitation-dependent PL and repeated composition would resolve it.

#### I-2: Dwell time was not compared with cooling rate (A-03)
The time series at fixed bath temperature show that dwell time matters. Cooling rate was never varied at a fixed final temperature; the p7 argument that cooling is much faster than growth does not exclude an effect of rate on nucleation. Two cooling rates to 20 °C would settle it.

#### I-3: Scale-up purity not shown (A-02)
Fig S2 is photographs only. XRD and PL of the 10x batches are needed.

#### I-4: Responsivity does not closely follow absorption (D-09, E-06, E-07)
n = 1 responds in a narrow band at the edge with little response at shorter wavelength, the shape expected from charge-collection narrowing [C-003]. The n = 2 signal rises toward 700 nm, and Mix3 gives about 1.5 mA/W at 600 nm (peak 6) where absorbance is near zero. Distinct peaks of both mixture constituents, notably n = 1, are not resolved. Onsets do shift with composition. Collection-corrected, stray-light-rejected spectra and a two-component fit would resolve it.

#### I-5: Faster response from mixing is not quantified (E-04)
No fitted times, one pellet per composition, contrast down from about 24% (n = 3) to about 8% (Mix2, Mix3), and drifting baselines.

#### I-6: Novelty relative to the cited prior work (F-01)
Ref [39] reports pure-phase (BA)2Cs(n-1)PbnBr(3n+1) single crystals, n = 1-3 [C-001]. The new element can be the long-dwell powder route, not the confinement control in these materials.

## 4. Minor and cosmetic points

- The paper's maps show n = 3 as the single phase at 15 °C as well as 20 °C (Figs S12, S14), against "mixed-phase products" at 3-15 °C and "only near 20 °C"; no repeat count supports "reproducibly" (A-05, A-10).
- The n = 2 current axis in Fig 4c runs from 3 (top) to 5 (bottom), probably dropped minus signs; state the bias and sign (D-10).
- "Stable" n phases: no ambient, pressing or bias data (F-02); ref [39] reports stable n = 3 crystals [C-001].
- Times to "phase-pure" rest on in situ PL alone (A-04).
- Competing 45 °C phases are not identified (A-06); no experiment tests intercalation (A-07).
- Fig 2e's bulk-first, hour-scale pathway disagrees with Fig 2a-d (A-08).
- Identical biexponential time constants do not show two thermal pathways (A-09).
- Confocal intensity images over 410-530 nm cannot test n purity (B-02); excitation given as 400 and 405 nm.
- Tauc values are excitonic onsets, below which the PL energies should not lie for a true gap (C-02).
- Table S1: n = 1 average 4.90 ns does not follow from its parameters (1.16 or 1.61 ns) (C-05).
- No millisecond data (D-02); ionic and trap interpretations untested (D-03, D-04, D-08); fits not shown (D-06).
- Ref [40] not read, so D-05 is unjudged.
- Pellet diameter 5 mm vs 13 mm die, sputtered vs evaporated Au (D-11); "Figure 3" does not exist.
- Interface-trap and n = 1 edge explanations untested (E-03, E-05).
- D* is a shot-noise estimate; the n = 2 value implies a 0.5 nA dark current against 3-5 nA in Fig 4c (F-03).

## 6. References

Ref [39] [C-001] was read in full: it supports the precursor ratios and reference structures and predates the confinement-control claim. Ref [40] [C-005] could not be read (unverified). The exciton-binding [C-002] and collection-narrowing [C-003] sources were brought in by the review; C-002 at abstract level. The detector-characterization reference [C-004] is unverified and no verdict rests on it alone.

## 7. Methods

Recipe and in situ monitoring are clearly described. Missing: repeat counts, XRD settings, EDS uncertainty, bias, optical power, scan rate, device count and raw data. Phase maps use an undefined ">50 %" rule.

## 8. What would settle the open questions

No finding is Critical. In order of weight:
1. Quantified XRD refinement and repeated composition of n = 3 (I-1).
2. Collection- and stray-light-checked spectra with a two-component fit (I-4).
3. Two cooling rates to 20 °C and purity of the 10x batch (I-2, I-3).
4. Fitted response times on several pellets (I-5).
5. A statement of what is new over ref [39] (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: synthesis method | established |
| B-01: very high n-phase purity | established in part |
| B-03: XRD agrees, no extra peaks | established |
| B-05: composition matches stoichiometry | established in part |
| C-01: sharp edge, single narrow peak | established |
| D-09: responsivity agrees with absorption | established in part |
| E-01: spectral absorption tailored by mixing | established |
| E-06: mixtures show peaks from both phases | established in part |
| E-07: response follows absorption, intrinsic edges | established in part |
| E-08: response depends on composition | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | synthesis method | 1 | Supported | none | Medium |
| A-02 | scale-up with retained purity | 2 | Partially Supported | Major | High |
| A-03 | dwell time rather than cooling rate | 2 | Partially Supported | Major | High |
| A-04 | time to reach phase purity | 2 | Partially Supported | Minor | Medium |
| A-05 | purity only near 20 °C | 2 | Partially Supported | Minor | High |
| A-06 | 45 °C products | 1 | Partially Supported | Minor | Medium |
| A-07 | no A-site intercalation | 2 | Unsupported | Minor | Medium |
| A-08 | proposed pathway | 2 | Contradicted | Minor | Medium |
| A-09 | two thermal relaxation pathways | 1 | Contradicted | Minor | High |
| A-10 | low temperatures give mixed products | 2 | Partially Supported | Minor | High |
| B-01 | very high n-phase purity | 2 | Partially Supported | Major | Medium |
| B-02 | confocal uniformity shows purity | 2 | Unsupported | Minor | High |
| B-03 | XRD agrees, no extra peaks | 1 | Supported | none | Medium |
| B-04 | homogeneous elemental maps | 1 | Supported | none | Medium |
| B-05 | composition matches stoichiometry | 2 | Partially Supported | Major | High |
| C-01 | sharp edge, single narrow peak | 1 | Supported | none | High |
| C-02 | Tauc band gaps | 1 | Partially Supported | Minor | High |
| C-03 | blue shift with decreasing n | 1 | Supported | none | High |
| C-04 | lifetime rises with n | 1 | Supported | none | High |
| C-05 | n = 1 average lifetime | 1 | Contradicted | Minor | High |
| D-01 | n = 1 dark current | 1 | Supported | none | Medium |
| D-02 | tens of milliseconds response | 2 | Unsupported | Minor | High |
| D-03 | reproducible hysteresis means ionic paths | 2 | Partially Supported | Minor | Medium |
| D-04 | shallow-trap ionic currents | 2 | Unsupported | Minor | Medium |
| D-05 | halide migration reported larger at higher n | 1 | Cannot Evaluate | Minor | Low |
| D-06 | bi-exponential photocurrent components | 2 | Unsupported | Minor | High |
| D-07 | n = 2 saturates, n = 3 keeps rising | 1 | Supported | none | Medium |
| D-08 | carriers insufficient to passivate traps | 2 | Unsupported | Minor | Medium |
| D-09 | responsivity agrees with absorption | 2 | Partially Supported | Major | High |
| D-10 | strong, slow photoresponse for n = 2 and 3 | 1 | Partially Supported | Minor | High |
| D-11 | pellet diameter | 1 | Contradicted | Minor | High |
| E-01 | spectral absorption tailored by mixing | 1 | Supported | none | Medium |
| E-02 | mixed pellets conduct like higher-n | 1 | Supported | none | Medium |
| E-03 | interface traps in Mix1 | 2 | Unsupported | Minor | Medium |
| E-04 | faster photoresponse by mixing | 2 | Partially Supported | Major | High |
| E-05 | n = 1 detrimental, n = 3 improves | 2 | Unsupported | Minor | Medium |
| E-06 | mixtures show peaks from both phases | 2 | Partially Supported | Major | Medium |
| E-07 | response follows absorption, intrinsic edges | 2 | Partially Supported | Major | High |
| E-08 | response depends on composition | 1 | Supported | none | Medium |
| F-01 | extends range of materials | 2 | Contradicted | Major | High |
| F-02 | phase-pure and stable n-phases | 2 | Unsupported | Minor | High |
| F-03 | detectivity values | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Chen et al., doi:10.1126/sciadv.aay4045 | full_text | confirmed |
| C-002 | J.-C. Blancon et al., doi:10.1038/s41467-018-04659-x | abstract | confirmed |
| C-003 | J. Li et al., doi:10.1038/s41467-019-08768-z | full_text | confirmed |
| C-004 | Y. Fang et al., doi:10.1038/s41566-018-0288-z | metadata | unverified |
| C-005 | J. Y. Park et al., doi:10.1016/j.matt.2024.03.005 | metadata | unverified |

## Appendix C: Limits of this review

Raw data are not available. Refs [1]-[31] and [33]-[38] were not checked, and [32], [40] and [41] were not read. An accepted manuscript of [40] appears to be hosted at par.nsf.gov, which the network settings block. Values read from plots carry the reading uncertainties given in the extraction. The bulk CsPbBr3 peak positions are recalled, not verified. No search was made for the authors or for other reviews. Text extraction garbled some glyphs; those passages were read from page images.
