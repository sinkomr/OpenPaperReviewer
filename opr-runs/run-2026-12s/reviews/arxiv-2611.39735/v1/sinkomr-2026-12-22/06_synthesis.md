# Review of "Recombination or Transport? Understanding Electronic and Ionic Processes in Perovskite Solar Cells by Combining Impedance and Light-Modulation Spectroscopies"

| | |
|---|---|
| Paper | arXiv:2611.39735v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures impedance (IS), photocurrent (IMPS) and photovoltage (IMVS) spectra of three perovskite solar cells at open circuit and uses the position of each element relative to the photocurrent source to call each arc "recombination" or "transport". The central demonstration holds: the three-arc cell's mid-frequency arc is absent in IMVS and inverted in IMPS, the signature of a series-path element, and the other large arcs behave differently. The two Major findings are about wording of headline claims: the third cell's slow process is called ion-related in the abstract and conclusions while the body leaves this open, and "resolves the ambiguity" is wider than what is shown (series path against internal node). Further points are Minor but worth fixing: resistances are compared between cells measured at different light intensities, the fitted resistances are not reconciled with the JV curves, and a predicted photocurrent drop is not resolved by the data.

**In plain language.** Shining a flickering light on a solar cell, as well as wiggling its voltage, helps tell whether a slow-down inside the cell is charge being lost or charge struggling to get out. The paper shows this convincingly for one clear case. Some side comparisons between the three cells are not fair because they were tested under different brightness.

## 2. What the paper establishes

- A single impedance spectrum cannot by itself assign an arc; the two circuits of Fig. 1 show why (A-01, A-02, A-03).
- Eq. (1) is used as a cross-check between measurements, and it holds for two devices and fails only at low frequency for the third, as stated (B-04, B-05).
- Both arcs of the two-arc device act on the internal node, with no resolved series element, and the slow one is plausibly ionic (C-01 to C-04).
- The three-arc device has an additional series-path process: absent in IMVS, inverted in IMPS (D-01, D-02). The fits follow all three spectra, including the inverted arc (D-06, F-04).
- The third device's inverted arc appears in both IS and IMVS, so it is not a purely series-path effect (E-01, E-02).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: Ionic origin of the third device's slow process (E-03)

The body says the 0.6 ms time scale "does not exclude ionic involvement" and "Whether ionic or not" (p. 18), and the Discussion says the ion-related assignments rest on characteristic times and previous work (p. 21). The abstract and conclusions state the process as ion-related without that reservation. Only the weaker statement is supported. The cited inductive-circuit work, read in preprint form, concerns time constants of about 0.1-100 s [C-002]. A temperature series would test it.

#### I-2: Scope of "resolves the ambiguity" (F-05)

What is resolved is whether an arc is a series-path element or acts on the internal node, within a lumped one-node circuit. The paper says accumulation against suppressed recombination, location and microscopic nature stay open (§2.2, §3 p. 21), but the abstract says the ambiguity is resolved and §4 speaks of uniquely assigning processes. A transport barrier with recombination beyond it could show in IMVS. There is one device per response type, and no competing circuit was fitted.

## 4. Minor and cosmetic points

- D-04, E-06 (unsupported as written): spectra were taken at 14.18, 37.83 and 37.22 mW cm⁻² (p. 23). A recombination resistance at open circuit scales roughly as 1/photocurrent. Rrec×(incident intensity) reverses the order between the two related devices (116 against 74.5, arbitrary units) and erases it for the third (80 against 74.5). With fitted internal currents the first pair keeps its order (39 against 53 mV), but that rests on an unexplained ηsep (F-01), and for a diode R = nkT/(qJ) does not depend on the recombination prefactor [C-007]. The lower Rrec therefore does not show more recombination. No conclusion of §4 rests on these comparisons. Use matched-intensity or intensity-series data.
- D-03: the transport arc agrees in direction with the lower FF, but its size is not compared with the JV curve, taken under different light. The fitted RS alone (17.3 Ω cm²) exceeds the three-arc cell's JV slope at Voc (about 7 Ω cm²), and the DC limit of its spectra is about 56 Ω cm². This is not discussed.
- E-05: the photocurrent drop in the third device follows from the fitted circuit, but the paper says the arc is too small to resolve; §4 (p. 22) omits that caveat.
- A-04: uniqueness of element positions is not shown; only two of the three spectra are independent.
- B-03: the spectra were not taken at the Voc marked on the JV plots (stated intensities imply a lower Voc).
- B-01: PCE from one small cell; masking and EQE check not reported.
- C-05: high Voc does not favour suppression over accumulation.
- C-06: recomputed low-frequency shift 1.8 against marked 2.5; IMPS amplitude about 9 % high.
- D-05: one device pair cannot say which contact change removes the process.
- E-04: at open circuit total recombination equals generation; "increasing total recombination" should read as a lower small-signal resistance.
- E-07: the artefact explanation is not tested.
- F-01: ηsep = 34.7 % in a cell with Jsc 24.1 mA cm⁻² needs explanation; absorptance measurement not described.
- F-03: IMVS and IS frequencies differ by 1.6 times in the third device (398 against 251 Hz).
- F-06: the assignment uses a circuit model, so it is not model-independent.
- A-05: could not be checked (Cannot Evaluate).
- Ref. 36 appears to be cited by mistake for the Pavia fabrication (p. 23). Fig. 1b has a typo, "Resisance". No data availability statement.

## 6. References

Read in full or main text: refs 19 (preprint) and 36, and the FAIR principles paper. Abstract only: refs 10, 18, 24, 28, 29, 37, 38 and the other sources in Appendix B. Ref. 19 supports the circuit form but in a much slower regime. Ref. 24 supports the joint method and a silicon-photodiode validation; its equations were not read. Ref. 29 could not be judged on which spectra it fitted. A 2015 study that measured IS, IMVS and IMPS on perovskite cells, IMPS at short circuit [C-007], is not cited. The records of the paper's 50 references were looked up; none showed a mismatch or notice.

## 7. Methods

Sound: one instrument, stated amplitudes, LED correction, and an internal consistency test between techniques. Gaps: no fit diagnostics or competing circuits; no check of DC limits against JV; intensities unmatched; calibration of photon flux and absorptance undescribed; no data deposit. Benchmarks: [C-008] to [C-010].

## 8. What would settle the open questions

1. Temperature series on the third device (I-1).
2. Intensity series (or matched photocurrent) on replicate devices (D-04, E-06).
3. JV under the 465 nm LED and Voc logged during each spectrum (D-03, B-03).
4. Averaged, repeated IMPS sweeps at low frequency (E-05, E-07).
5. Residuals and alternative topologies, ideally with a drift-diffusion cross-check (I-2).

No Critical finding exists, so no minimal set for Critical items is marked.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: IS alone cannot assign an arc | established |
| C-02: two-arc device, both recombination-type | established |
| C-03: slow process is ion-related | established |
| D-02: extra arc is a transport limitation | established |
| E-02: third device's slow process acts on recombination | established |
| E-03: that process is ionic | established in part |
| F-04: one circuit fits all three spectra | established |
| F-05: the ambiguity is resolved | established in part |

"Established" for C-02, C-03, D-02 and E-02 rests on one device each and is rated Medium confidence.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IS alone cannot assign an arc | 1 | Supported | none | High |
| A-02 | Z = W/Q | 1 | Supported | none | High |
| A-03 | Series transport is invisible to IMVS | 1 | Supported | none | Medium |
| A-04 | The joint fit fixes element positions | 2 | Partially Supported | Minor | Medium |
| A-05 | Earlier work fitted only IS | 1 | Cannot Evaluate | Minor | Low |
| B-01 | PCE 24.3 % | 2 | Partially Supported | Minor | Medium |
| B-02 | Same steady state for the three spectra | 1 | Supported | none | Medium |
| B-03 | Spectra taken at the point marked on JV | 1 | Contradicted | Minor | High |
| B-04 | Eq. (1) holds | 1 | Supported | none | High |
| B-05 | Reconstruction for the third device | 1 | Supported | none | High |
| C-01 | Arc frequencies | 1 | Supported | none | High |
| C-02 | Both arcs are recombination-type | 2 | Supported | none | Medium |
| C-03 | The slow process is ion-related | 2 | Supported | none | Medium |
| C-04 | Both responses grow toward low frequency | 1 | Supported | none | High |
| C-05 | High Voc supports suppression | 2 | Unsupported | Minor | Medium |
| C-06 | The fit reproduces the frequency shifts | 1 | Partially Supported | Minor | Medium |
| D-01 | Three, two, three arcs | 1 | Supported | none | High |
| D-02 | The mid-frequency process is a transport limitation | 2 | Supported | none | Medium |
| D-03 | Transport limitation and the lower FF | 2 | Partially Supported | Minor | Medium |
| D-04 | Lower Rrec means more interfacial recombination | 2 | Unsupported | Minor | High |
| D-05 | Contact optimization may avoid it | 2 | Partially Supported | Minor | Medium |
| D-06 | Fit of the three-arc data | 1 | Supported | none | High |
| E-01 | IS and IMVS arcs of the third device | 1 | Supported | none | Medium |
| E-02 | The low-frequency process acts on recombination | 2 | Supported | none | Medium |
| E-03 | The process is ionic | 2 | Partially Supported | Major | Medium |
| E-04 | An additional recombination pathway | 2 | Partially Supported | Minor | Medium |
| E-05 | Photocurrent also falls | 2 | Partially Supported | Minor | Medium |
| E-06 | Lower resistance and lower Voc | 2 | Unsupported | Minor | High |
| E-07 | IMPS shift as artefact | 1 | Unsupported | Minor | Medium |
| F-01 | Efficiencies derived from the fit | 2 | Partially Supported | Minor | Medium |
| F-02 | High-frequency arcs are recombination-type | 2 | Supported | none | High |
| F-03 | IMVS matches IS; IMPS shifted modestly | 1 | Partially Supported | Minor | High |
| F-04 | One circuit per device fits all three | 2 | Supported | none | Medium |
| F-05 | The ambiguity is resolved | 2 | Partially Supported | Major | Medium |
| F-06 | Independent of the model | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. O. Alvarez et al. (doi:10.1002/smtd.202100661) | abstract | corrected |
| C-002 | A. O. Alvarez et al. (doi:10.1021/acs.jpclett.0c02331) | full_text | confirmed |
| C-003 | B. A. Seid et al. (doi:10.1002/adma.202501588) | full_text | confirmed |
| C-004 | A. Bou et al. (doi:10.1021/acs.jpclett.0c02459) | abstract | confirmed |
| C-005 | S. Ravishankar et al. (doi:10.1021/acs.jpcc.9b01187) | abstract | confirmed |
| C-006 | A. Guerrero et al. (doi:10.1021/acs.jpcc.6b01728) | abstract | confirmed |
| C-007 | A. Pockett et al. (doi:10.1021/jp510837q) | abstract | confirmed |
| C-008 | B. A. Boukamp (doi:10.1149/1.2044210) | abstract | confirmed |
| C-009 | Joint Committee for Guides in Metrology (doi:10.59161/JCGM100-2008E) | abstract | confirmed |
| C-010 | M. D. Wilkinson et al. (doi:10.1038/sdata.2016.18) | full_text | confirmed |
| C-011 | W. Clarke et al. (doi:10.1002/aenm.202400955) | abstract | confirmed |
| C-012 | H. Wang et al. (doi:10.1039/C9EE00802K) | abstract | confirmed |
| C-013 | A. Riquelme et al. (doi:10.1039/D0NR03058A) | abstract | confirmed |

## Appendix C: Limits of this review

Refs 10, 18, 24, 28, 29, 37, 38, the 2015 study and two checklist benchmarks were read as abstracts only (several publisher and repository pages were not reachable). The experimental section of ref. 36 was not retrieved. Raw data are not available. Values read from figures carry reading errors of about the stated size.
