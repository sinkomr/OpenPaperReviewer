# Review of "Design of Nuclear and Magnetic Scattering Length Density Profiles"

| | |
|---|---|
| Paper | arXiv:2610.30416v1 |
| Notices on the paper | none found (arXiv abstract page checked) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows four FeCoAl8Zr2 / Al80Zr20 multilayers, measures them with X-ray and polarised neutron reflectometry, and proposes the Fe:Co ratio as a design knob for magnetic reference layers. The central measured trend stands: the fitted nuclear SLD falls monotonically from 7.14 to 4.63 ×10⁻⁶ Å⁻² with intended Co content, while the magnetic SLD stays near 4.4 ×10⁻⁶ Å⁻² in three samples. Several statements built on it need narrowing. The compositions were not measured and amorphicity is not demonstrated for the four alloys. Only one of the two SLD components was tuned. The "about 1 nm" interface region and its magnetic origin rest on a model that fixes the interface nuclear SLD. The benefit of SLD matching is not demonstrated, because the same second-order peak appears in the unmatched samples. No finding is Critical. The most important gap is that the interface conclusions were not tested against alternative models.

**In plain language.** The authors built stacks of very thin metal films and showed that swapping iron for cobalt changes how strongly the film scatters neutrons. That result looks sound for the trend. The claims about what happens in the last nanometre at each interface, and how precisely one could design a film to order, are stronger than the evidence shown.

## 2. What the paper establishes

- Four periodic multilayers were made and measured (A-01, A-05, A-07). Spacer and magnetic nuclear thicknesses are close in three of them.
- In Fe80Co10Al8Zr2 the fitted spin-down SLDs of magnetic and spacer layers match and the spin-down first-order peak is absent (C-01, C-02); the contrast and that peak grow with Co content (C-03).
- Fitted nuclear SLD values and their monotonic decrease (D-01); a stated first-order approximation for three samples and the ranges that follow from it (D-06, D-07).
- The degeneracy between interface thickness and moment fraction is correctly stated (C-06); a forward calculation from Table S2 agrees with it and reproduces the Fig. 2 Fe80 peak heights.
- Spacer decoupling is supported by the cited multilayer study (C-10); field control of mSLD is a properly hedged expectation (D-09); designing SLD profiles to aid reflectometry is established practice, illustrated here (E-02).
- Methods done well: simultaneous fit of both spin states, tabulated priors, Bayesian intervals, a stated data and notebook DOI.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Interface conclusions are not tested against alternative models (C-04, C-07, C-09)

The fit gives the interface slabs the nuclear SLD of the magnetic layer and lets only the moment vary, so the magnetic reading of the Q ≈ 0.14 Å⁻¹ peak is built in (C-04). A forward calculation supports that some extra interfacial contrast is needed (full moment lowers Q2 about five-fold), and a crude nuclear-only scan recovered about half to two thirds of the peak. It did not refit all parameters, so it neither excludes nor establishes that alternative.

"About 1 nm" (C-07) has no interval and no definition. Table S2 gives 2.5–5.5 Å per interface, or 2.2–4.0 Å of fully dead equivalent. So 1 nm per interface is above every median (upper 68% widths 8.4–9.9 Å), and as a two-interface sum it is 5 Å for Fe80. The about 5 Å roughness spreads each plotted transition over about 1 nm, but that is partly structural width. The fitted moment fractions are not zero, so "dead layer" is too strong. The cited Co70Zr30 study quotes about 1 nm per interface [C-001].

Matching is said to isolate interfacial scattering that would otherwise be hard to resolve (C-09). Fig. 2 shows spin-down second-order peaks about as high or higher in the unmatched Fe60 and Fe45 samples.

Resolution: compare Bayesian evidence for magnetic, nuclear and combined interface models with XRR co-refined; report the integrated deficit per interface with its interval; compare parameter uncertainties between matched and unmatched samples.

#### I-2: Composition and structure are assumed, not measured (A-02, D-02)

The composition axis of Fig. 3 is nominal. Dividing fitted nSLD by the nominal mean scattering length gives number densities falling from 0.087 to 0.080 Å⁻³ toward Co-rich alloys, although Co is the denser element [C-005] (calculation). Composition error, a real density change or fit bias could each cause this. Amorphicity rests on one uninterpreted XRD trace of the Fe80 sample with a weak hump near 44.5° (A-02); its width suggests a correlation length of about 2–3 nm (rough estimate). This does not show the films are crystalline, only that the four have not been shown amorphous. Resolution: compositional analysis and GIXRD or TEM on all four.

#### I-3: The Fe70 sample is set aside on an untested explanation (D-04, D-05)

The abstract gives mSLD ≈ 4.3–4.5 ×10⁻⁶ Å⁻² for the series; Fe70 gave 3.46. §3.2, §4 and Fig. 3 state the exception, the abstract does not; the change needed there is to name it. The finite-size attribution rests on a thinner fitted layer (27.14 +0.38 −8.27 Å) whose interval overlaps that of Fe60 (32.60 +0.47 −6.98 Å). The cited study concerns a different alloy [C-001]. Resolution: a matched-thickness Fe70 sample or a thickness series with magnetometry, and the exception named in the abstract.

#### I-4: One knob was demonstrated, not independent or targeted design (D-08, E-01)

Varying Fe:Co traces a single curve in the nSLD–mSLD plane: nSLD changes, mSLD is roughly fixed. That is useful, but it is not independent control of both, and no pre-stated target was set and reached. Field control of mSLD was not measured, as the paper says. §4 already words this narrowly (compositional control of nSLD, mSLD largely preserved); the Highlights, abstract and §3.2 should match it. Resolution: a field series or second composition variable, and a grow-to-target test.

## 4. Minor and cosmetic points

- A-03: the GenX XRR fit used for verification is not shown.
- A-04: lateral homogeneity was not measured.
- A-06: Q4 and Q6 are weak and not seen in all three samples; the sharp high-Q peaks are mostly odd orders.
- B-01: saturation at 500 mT asserted without magnetometry (likely adequate).
- B-02: strongly asymmetric intervals, alumina nSLD at the prior bound of 5.7, curves are maximum-likelihood while the table gives medians.
- B-03, C-05: interface slabs are a model choice; no comparison fit; roughness (≈5 Å) exceeds most internal slabs.
- C-02 (verdict Supported): Fe80 neutron Q1 is about 0.070 Å⁻¹, not 0.08.
- C-08: the cited works do not all give a comparable length.
- D-03: scattering length explains a 30% fall; the fitted fall is 35%.
- E-03: Zenodo record not checked.
- Editorial: the CRediT statement, the corresponding e-mail and ORCIDs are duplicated; two reference entries have garbled author names; the model description names nine repeats and does not mention where the tenth spacer sits; polarisation efficiencies are not stated.

## 6. References

Korelis et al. support spacer decoupling and reduced moments in thin Fe90Zr10 layers; no 1 nm width was found in the passages read (supports in part). Kurichenko et al. support finite-size moment reduction and about 1 nm per interface in Co70Zr30, not in these alloys (supports in part). Korelis et al.'s fit gives a critical thickness of 6.5 Å, another length again. Huang et al. (abstract read) report Curie-temperature scaling in ultrathin films, not an interface moment region (supports in part).

## 7. Methods

Growth is described in reasonable detail. Gaps: no composition analysis, XRD for one sample, no magnetometry, no polarisation efficiencies, one sample per composition. The reflectivity analysis is a sound joint Bayesian fit of one slab model, without model comparison or XRR co-refinement. Data are stated to be on Zenodo (not opened).

## 8. What would settle the open questions

No finding is Critical; in order of weight:

1. Model-evidence comparison of interface models (refit of existing data).
2. Integrated magnetic deficit with intervals from the existing posterior samples.
3. Composition analysis of the four films.
4. GIXRD or TEM of the four films.
5. Magnetometry, and a thickness-matched Fe70 sample.
6. A grow-to-target test and a field series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: films are amorphous | established in part |
| C-07: about 1 nm reduced-moment region | established in part |
| C-09: matching isolates interfacial scattering | established in part |
| D-01: nSLD from 7.14 to 4.63 | established |
| D-02: approximately linear in Co content | established in part |
| D-04: mSLD 4.3–4.5 across the series | established in part |
| D-08: largely independent control by composition | established in part |
| E-01: practical route to targeted SLDs | established in part |
| E-02: SLD profiles can be designed | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | samples prepared | 1 | Supported | none | High |
| A-02 | films are amorphous | 2 | Partially Supported | Major | Medium |
| A-03 | XRR verified intended structure | 1 | Partially Supported | Minor | High |
| A-04 | smooth, laterally homogeneous films | 2 | Partially Supported | Minor | High |
| A-05 | Q2 absent, L1 ≈ L2 | 1 | Supported | none | High |
| A-06 | Q4 and Q6 peaks show unequal thicknesses | 1 | Partially Supported | Minor | Medium |
| A-07 | Fe70 has unequal layers | 1 | Supported | none | High |
| B-01 | 500 mT saturates the films | 1 | Unsupported | Minor | Medium |
| B-02 | reported values and uncertainties | 1 | Partially Supported | Minor | High |
| B-03 | interface regions necessary | 2 | Partially Supported | Minor | Medium |
| C-01 | spin-down SLD match | 2 | Supported | none | High |
| C-02 | spin-down Q1 absent | 1 | Supported | none | High |
| C-03 | contrast and Q1 grow with Co | 1 | Supported | none | High |
| C-04 | Q2 peak from reduced-moment interfaces | 2 | Partially Supported | Major | Medium |
| C-05 | interface regions in all samples | 2 | Partially Supported | Minor | Medium |
| C-06 | deficit better constrained than thickness | 1 | Supported | none | Medium |
| C-07 | about 1 nm reduced-moment region | 2 | Partially Supported | Major | Medium |
| C-08 | consistent with other work | 1 | Partially Supported | Minor | Medium |
| C-09 | matching isolates interfacial scattering | 2 | Partially Supported | Major | Medium |
| C-10 | layers magnetically independent | 1 | Supported | none | Medium |
| D-01 | nuclear SLD values | 2 | Supported | none | Medium |
| D-02 | approximately linear in Co content | 2 | Partially Supported | Major | Medium |
| D-03 | consistent with Fe to Co substitution | 1 | Partially Supported | Minor | Medium |
| D-04 | magnetic SLD 4.3–4.5 across the series | 2 | Partially Supported | Major | High |
| D-05 | Fe70 deficit is a finite-size effect | 2 | Unsupported | Major | Medium |
| D-06 | constant mSLD, linear nSLD approximation | 1 | Supported | none | Medium |
| D-07 | spin-dependent SLD ranges | 1 | Supported | none | High |
| D-08 | largely independent control by composition | 2 | Partially Supported | Major | High |
| D-09 | field control in principle | 1 | Supported | none | Medium |
| E-01 | route to targeted SLDs | 2 | Partially Supported | Major | Medium |
| E-02 | SLD profile can be designed | 1 | Supported | none | High |
| E-03 | data and notebook on Zenodo | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kurichenko et al., arXiv:2604.23222 | full_text | confirmed |
| C-002 | Higson et al. 2018 | abstract | confirmed |
| C-003 | Korelis et al. 2012, arXiv:1207.1327 | full_text | confirmed |
| C-004 | Huang et al. 1993 | abstract | confirmed |
| C-005 | periodictable 2.1.0 | full_text | confirmed |

The checklist cards' own benchmark sources guided the questions; no finding rests on them.

## Appendix C: Limits of this review

- The Zenodo record, the ILL portal and the NIST scattering-length page could not be reached; no refit of the data was possible.
- The forward calculation uses Table S2 medians, an inferred tenth spacer layer and my own smearing; peak positions and heights read from figures carry about ±0.003 Å⁻¹ and a factor of about 1.5.
- The bcc Fe (110) position, expected soft saturation and standard-practice expectations are recalled, not checked.
- Most background references were not opened.
