# Review of "Nontrivial Boundary-Mediated Superconducting Transport in a TRSB Topological Iron-Based Superconductor"

| | |
|---|---|
| Paper | arXiv:2606.21507v2 (published as Phys. Rev. X 16, 041022 (2026); the arXiv version was reviewed) |
| Notices on the paper | none found on the arXiv listing or the Crossref record (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a flat-topped differential-conductance window in exfoliated FeTe0.55Se0.45 devices with sharp-edge contacts, not seen in the trivial-composition devices shown, changed by moving the drain, and lost below the bulk Tc, and reads it as boundary-mediated superconducting transport governed by time-reversal-symmetry breaking. The window and its dependences are visible in the data shown. The interpretation is not established. In the paper's own I-V curves (Fig. 3(b)) the flat top is a small series resistance of about 1 ohm that ends where the voltage jumps at about 0.17 mA, which is the form of a supercurrent being driven past its critical value. The zero-bias conductance is also 20 to 170 times the normal-state value quoted for the contacts, far beyond the factor of two of Andreev reflection.

**In plain language.** The authors see current flow with unusually little resistance in some devices and argue that it travels along special "edge channels". Their own measurements look like ordinary superconducting current that switches off when pushed too hard. Nothing shown rules that out, so the edge-channel explanation is not yet supported.

## 2. What the paper establishes

- Flat-topped dI/dV windows occur for sharp-edge contacts on FeTe0.55Se0.45 devices, seen in DC and AC and for several lead assignments (B-04, C-02). A zero-bias peak is seen for a rough-edge contact (B-03).
- Moving the drain to the top surface turns the flat top into a peak in two devices (D-03); top-surface leads give gap-like spectra (D-01).
- The window is unchanged below 5 K and is lost between about 10 and 12 K, below Tc = 14.2 K, on the device studied (E-04, E-06).
- The three compositions have narrow transitions near 14.2, 13.5 and 12.5 K (A-04), and the trivial-composition spectra shown are within the Andreev range (B-01).
- Kerr data show a trained, sign-reversing signal below Tc in FeTe0.55Se0.45 and Fe1.02Te0.55Se0.45 (A-01, A-08, A-09). Training-sign reversal and repeated spots are good practice.
- The micrometre contact separations far exceed any nanometre coherence length (D-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The plateau has the form of current-limited switching, and this is not excluded (C-01, E-05, F-01, F-03)

Fig. 3(b) shows two- and three-probe voltages linear in current, with slopes of about 0.9 and 1.4 ohm, that jump to beyond 5 mV at about ±0.17 mA. The dI/dV flat tops (about 1.1 and 0.7 S) are those slopes and end at the jump; Fig. 3(c) plots the AC result against current and ends at the same value. A contact in which a superconducting path exceeds its critical current produces such structure [C-004, C-005]. The four-probe trace stays near zero to about 0.2 mA and the slopes are not zero (Fig. 3(b)), which places a switching element, if there is one, at a contact or segment outside the four-probe pair; it does not exclude one. Agreement of AC and DC data cannot distinguish it, since both differentiate the same I-V curve. A window bounded by a switching current also explains the weak thermal smearing at low temperature, without any coherence property (E-05). The exclusion of Andreev bound states and crossed Andreev reflection does not address this alternative (F-03). The reading of the data as boundary-mediated transport therefore does not stand as shown (F-01). This does not show that no edge channel exists.

![Fig. 3(b,c): the flat tops end where the DC voltage jumps](figures/fig3bc_switching.png)

*In (b) the red and violet voltage traces are nearly linear until they jump at about ±0.17 mA, where the dI/dV plateaus (right axis) also end; (c) shows the same current limits for AC data. From Fig. 3 of Liu et al., arXiv:2606.21507v2; cropped to panels (b) and (c).*

Resolution: show the edge current of the plateau against temperature and magnetic field beside the four-probe critical current of the same segment, and test for interference or microwave response.

#### I-2: Conductance far beyond the contact's normal-state value (C-08)

In Fig. 1(k), G(0) ≈ 0.63 S with RN = 276 ohm, a ratio of about 170; Fig. 1(j) gives about 22, and Fig. 5(a,b) reach 43 and 36. A normal-metal/superconductor contact in the spectroscopic regime can at most double its conductance [C-006]. The paper notes that the value exceeds one boundary channel but does not address the Andreev bound, and its size argument against non-ballistic artefacts relies on RN. Resolution: four-probe measurements across single contacts to find which element carries RN and which the zero-bias resistance.

#### I-3: The need for a continuous edge path is not isolated (D-04, F-02)

The drain move changes the path and the drain interface together (the new drain sits on the oxidized top surface). Heating or current redistribution could change the switching current. No experiment cuts the edge while keeping both contacts. The criteria offered in the abstract (composition, TRSB, edge geometry, range) are dependences that a contact-dependent superconducting link could also show. Resolution: interrupt the edge between two matched edge contacts.

#### I-4: Control by TRSB is not shown (E-07)

The loss of the window near 10 K on one device is the evidence. The Kerr onset is uncertain by several kelvin (A-06), the Kerr signal triples between 5 and 2 K while the window does not change, and the trivial composition has a comparable Kerr transition without a plateau. A link whose own critical temperature is near 10 to 12 K would give the same curve. Resolution: change the magnetic state independently, and measure contact critical current against temperature.

### 3.2 Major

#### I-5: Text and figures disagree on what the data show (C-03, E-08, E-09)

- The text gives contact sizes of 10 to 100 nm; Fig. 3(g) shows about 2.7 to 10 nm, which no longer compares with the 20 to 40 nm thickness (C-03).
- "Plateau width tracks θK": θK rises about threefold below 5 K while the width is flat (E-08).
- The width "∼ 0.8 mV" tied to TKerr: half-widths in the paper's figures run from about 0.15 to 1.0 mV (E-09).

#### I-6: Side-surface dominance is not validated (C-04, C-05, C-06)

A small effective contact size does not say where current enters. The STEM image shows an oxide layer but measures no blocking, and a top-surface drain still gives 0.5 to 0.67 S. Resolution: side-insulated control contacts.

#### I-7: Selectivity and reproducibility rest on little shown data (B-02, B-05, B-09, F-06)

The main text shows one rough/sharp pair and a few trivial contacts. The edge statistics and the edge-independence control are in a supplement that is not in the file. Resolution: a table of all contacts with composition, edge class, RN, zero-bias resistance and critical current.

#### I-8: The premise of the drain test holds only below every critical current (D-02)

Drain independence is expected only if nothing in the current path switches or heats, and the measured currents reach the switching range (Fig. 3(b,e)). The drain-dependence itself is visible (D-03); what it implies is narrower than stated. Resolution: compare the two drain positions at equal, measured dissipation, with each drain's contact resistance reported.

## 4. Minor and cosmetic points

- Refs. 27 (a magnetic-proximity review) and 28 (InAs quantum Hall edges) do not report FeTe0.55Se0.45 bound states (A-02).
- The two contacts compared for the peak-to-plateau change have RN of 106 and 276 ohm, against the text's statement that RN is unaltered; Fig. 3(g) shows overlapping RN ranges for the two classes (B-06, Contradicted).
- The count of fifteen plateau contacts cannot be checked without the supplement (B-07).
- The "Z = 0" simulation is plotted up to G/GN = 3.5, above the BTK bound of 2; the equations and normalisation are needed (E-03).
- The multi-channel explanation of the conductance size is a suggestion, not shown (F-04), and the edge framework is qualitative, as the paper says (F-05).
- Ref. 34 attributes the Kerr signal to surface ferromagnetism, although the introduction cites it for bulk TRSB; ref. 35 supports bulk (A-03).
- Ref. 48 reports conductance enhancement above Tc, unlike the "consistent" statement for spectra vanishing at Tc (E-01).
- Kerr onset has no uncertainty (A-06). The BTK map and data use different energy ranges (E-02).
- Cannot be evaluated without the supplement: A-05, A-07, B-08, C-07, F-07.
- Cosmetic, not a claim: the reference list includes a molecular-endocrinology paper (ref. 92) not cited in the main text.
- The arXiv file has no Methods section although the text refers to it.

## 6. References

Supports: 30, 40, 18. Supports in part: 35, 43, 25, 22. Does not support: 27, 28, and 48 for the temperature statement. Contradicts: 34 on bulk against surface. Could not access: 41 (abstract only), 47 (metadata only). Read as preprints: 34, 35, 30, 43, 40, 25, 28, 22, 48.

## 7. Methods

Sound: several lead configurations with I-V data, narrow R(T) transitions, edge imaging, Kerr training reversal. Gaps: no analysis against current or field; contact regime not shown; no device table; supplement, Methods and data deposit absent; simulation equations not given.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) and (2), plus (3).

1. Plateau edge current against T and B, and microwave or interference response, beside four-probe critical current of the same segment.
2. Four-probe resistance across individual contacts, to explain zero-bias resistance far below RN.
3. Interrupt the edge between two matched contacts and remeasure.
4. Change the Kerr state independently and follow the plateau.
5. Side-insulated and top-only control devices; full contact table; supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: boundary-mediated, nonlocal transport with suppressed thermal broadening | not established |
| A-09: TRSB below TKerr < Tc across compositions | established |
| C-06: side-surface-dominant contacts, validated | established in part |
| B-04: conductance plateau on sharp edges | established |
| B-05: plateau absent in trivial compositions | established in part |
| C-01: plateau is not a critical-current artefact | not established |
| D-04: plateau requires source and drain on sharp edges | not established |
| E-05: markedly reduced thermal decoherence | not established |
| E-06: disappears near TKerr rather than Tc | established |
| E-07: temperature evolution governed by TRSB | not established |
| F-02: criteria for identifying boundary transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Spontaneous magnetization in FTS | 1 | Supported | none | Medium |
| A-02 | Citations for bound states | 1 | Partially Supported | Minor | High |
| A-03 | Bulk or surface TRSB | 2 | Partially Supported | Minor | High |
| A-04 | Transition temperatures | 1 | Supported | none | High |
| A-05 | Edge composition (EDX) | 2 | Cannot Evaluate | Minor | Low |
| A-06 | Kerr onset temperature | 2 | Partially Supported | Minor | Medium |
| A-07 | Vortex exclusion in Kerr | 2 | Cannot Evaluate | Minor | Low |
| A-08 | Kerr signal in the trivial composition | 1 | Supported | none | Medium |
| A-09 | TRSB in two compositions | 2 | Supported | none | Medium |
| B-01 | Trivial-composition spectra | 1 | Supported | none | Medium |
| B-02 | Edge independence of trivial devices | 2 | Cannot Evaluate | Major | Low |
| B-03 | Zero-bias peak on a rough edge | 1 | Supported | none | Medium |
| B-04 | The flat-topped conductance window | 2 | Supported | none | High |
| B-05 | Composition selectivity | 2 | Partially Supported | Major | Medium |
| B-06 | What else changes between ZBCP and plateau | 2 | Contradicted | Minor | High |
| B-07 | Reproducibility count | 2 | Cannot Evaluate | Minor | Low |
| B-08 | Edge-geometry thresholds | 2 | Cannot Evaluate | Minor | Low |
| B-09 | Edge-morphology selectivity | 2 | Partially Supported | Major | Medium |
| C-01 | The plateau and the switching current | 2 | Unsupported | Critical | High |
| C-02 | Lead-permutation reproducibility | 2 | Supported | none | High |
| C-03 | Effective contact size | 2 | Contradicted | Major | High |
| C-04 | Size argument for side injection | 2 | Unsupported | Major | High |
| C-05 | Oxide layer under the electrode | 2 | Partially Supported | Major | Medium |
| C-06 | Side-surface-dominant contacts | 2 | Partially Supported | Major | Medium |
| C-07 | Small-contact devices | 2 | Cannot Evaluate | Minor | Low |
| C-08 | Conductance beyond the Andreev bound | 2 | Contradicted | Critical | High |
| D-01 | Surface-lead spectrum | 1 | Supported | none | Medium |
| D-02 | Premise of the drain test | 2 | Partially Supported | Major | Medium |
| D-03 | Drain moved to the top surface | 2 | Supported | none | High |
| D-04 | Is an edge path required? | 3 | Unsupported | Critical | Medium |
| D-05 | Length scales | 1 | Supported | none | Medium |
| E-01 | Agreement with earlier surface spectra | 1 | Partially Supported | Minor | High |
| E-02 | BTK reconstruction of the trivial data | 2 | Partially Supported | Minor | Medium |
| E-03 | The perfect-Andreev simulation | 2 | Partially Supported | Minor | Medium |
| E-04 | Flat behaviour below 5 K | 2 | Supported | none | High |
| E-05 | Reduced thermal decoherence | 3 | Unsupported | Critical | High |
| E-06 | Temperature at which the plateau goes | 2 | Supported | none | Medium |
| E-07 | Is the plateau governed by TRSB? | 3 | Unsupported | Critical | High |
| E-08 | Width against Kerr signal | 2 | Contradicted | Major | High |
| E-09 | Width as an energy scale | 2 | Unsupported | Major | High |
| F-01 | Boundary-mediated transport | 3 | Unsupported | Critical | High |
| F-02 | Identification criteria | 3 | Unsupported | Critical | High |
| F-03 | Excluded alternatives | 3 | Unsupported | Major | High |
| F-04 | Size of the conductance | 3 | Partially Supported | Minor | High |
| F-05 | Phenomenological edge framework | 3 | Unsupported | Minor | Medium |
| F-06 | Summary of selectivity | 2 | Partially Supported | Major | Medium |
| F-07 | Other laboratory, metal and lithography | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Farhang et al. (doi:10.1103/PhysRevLett.130.046702) | full_text | confirmed |
| C-002 | M. Roppongi et al. (doi:10.1038/s41467-025-61651-y) | full_text | confirmed |
| C-003 | M. J. Gray et al. (doi:10.1021/acs.nanolett.9b00844) | full_text | confirmed |
| C-004 | G. Sheet et al. (doi:10.1103/PhysRevB.69.134507) | full_text | confirmed |
| C-005 | D. Gifford et al. (doi:10.1063/1.4965983) | full_text | confirmed |
| C-006 | D. Daghero et al. (doi:10.1088/0953-2048/23/4/043001) | full_text | confirmed |
| C-007 | W. K. Park et al. (arXiv:1005.0190) | full_text | confirmed |
| C-008 | F. Tang et al. (doi:10.1088/1361-648x/ab14c3) | abstract | confirmed |
| C-009 | Y. Li et al. (doi:10.1038/s41563-021-00984-7) | full_text | confirmed |
| C-010 | E.-M. Choi et al. (doi:10.1002/advs.202200186) | abstract | confirmed |
| C-011 | M. Hatefipour et al. (doi:10.1021/acs.nanolett.2c01413) | full_text | confirmed |
| C-012 | S. Ikegaya et al. (doi:10.1103/PhysRevLett.123.207002) | full_text | confirmed |
| C-013 | A. Galluzzi et al. (doi:10.1140/epjst/e2019-800169-5) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Materials and Methods were not available: not in the arXiv PDF, no ancillary files, APS pages returned HTTP 403.
- The published PRX version was not read.
- Ref. 41 was read as an abstract, ref. 47 not at all, ref. 27 as an abstract; ref. 18 as its OSTI submitted manuscript (relevant passages).
- Most other sources were read as arXiv preprints, in the parts relevant to the point checked.
- References not on the reading list were not checked against their records.
- Values read from figures carry the reading uncertainties given in the extraction; no raw data are available.
- Finding I-1 identifies an unexcluded explanation that the data resemble; it does not measure that it is the cause.
