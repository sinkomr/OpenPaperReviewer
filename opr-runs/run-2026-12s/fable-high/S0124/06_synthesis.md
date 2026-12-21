# Review of "Native-oxide-driven layer asymmetry, two-step switching and exchange bias in Co/Ir/Co trilayers"

| | |
|---|---|
| Paper | arXiv:2610.33595, version v2 (18 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (https://arxiv.org/abs/2610.33595v2); v2 replaces a v1 with a different title and abstract |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies four uncapped Si/Co/Ir(5 nm)/Co trilayers (tCo = 2, 4, 6, 10 nm) and claims that the native oxide on the top Co layer makes the two Co layers magnetically unequal, makes them switch separately, and exchange-biases the top layer at low temperature. The measurements themselves hold up: a Co²⁺-rich oxide on the surface of the 10 nm stack, a loss of moment equivalent to a few nanometres of Co per stack, step-like reversal of the zero-field-cooled magnetization at 171–248 K that is not superparamagnetic blocking, two reversal stages in the 4 and 6 nm stacks, and a coercivity above 1 kOe with a loop shift of +48 Oe in the 4 nm stack at 175 K. The causal chain that ties these to the oxide is not established. The single most important reason is that nothing in the paper isolates the oxide or either Co layer: there is no capped sample, no single-layer reference, no layer-resolved probe and no field-cooled loop, so the properties of each layer are assigned by assumption, and several of the paper's own numbers do not fit the assignment.

**In plain language.** The authors made thin cobalt–iridium–cobalt sandwiches and left the top cobalt layer open to air, where it rusts slightly. They measured the magnetism of each whole sandwich and concluded that the rust makes the top layer behave differently from the bottom one. The measurements look sound, but a magnetometer sees only the two layers added together, and no sandwich was made with the top layer protected from air. The explanation may be right, but the paper does not yet show it, and some of its arithmetic does not agree with its own table.

## 2. What the paper establishes

- **Structure (A-03, A-04, A-05, A-08, A-09).** The films are nanocrystalline, with diffraction dominated by Ir. The paper states plainly what its diffraction and TEM cannot see (the Co/Ir overlap, a thin oxide, the Si/Co interface). XRR totals agree with nominal thickness for the 6 and 10 nm stacks. The exchange-length estimate of 5.8 nm recomputes.
- **A surface oxide (B-02, B-04, F-04).** In the 10 nm stack, XPS finds Co²⁺ with its characteristic satellites only at the air-exposed surface, over metallic Co.
- **Decoupling as a starting assumption (A-02).** Exchange coupling through 5 nm of Ir is expected to be negligible, consistent with the roughly 1 nm oscillation period in the cited work.
- **Lost moment (C-01, C-02, C-03, C-08, C-09).** MS rises from about 550 to about 1250 emu cm⁻³ with thickness; the dead-layer plot has a slope of 1429 ± 97 emu cm⁻³ on an independent refit, equal to bulk Co, so the deficit is lost volume and not a reduced moment per atom. The 2 and 10 nm stacks each lack about 2.6 nm of magnetic Co, as stated.
- **Coercivity (D-01, D-02).** At 175 K the 4 nm stack has HC ≈ 1.13 kOe against 240–445 Oe for the others; figure, table and loops agree.
- **Step-like ZFC reversal that is not superparamagnetic blocking (D-05, D-07).** The step temperatures (171–248 K) are robust, and four independent observations (flat field-cooled branch, no ZFC maximum, constant MS, open loops above the steps) exclude blocking of superparamagnetic grains.
- **Loop shifts as measured (E-01), and the possibility of a bias after zero-field cooling (E-06).** The tabulated shifts match the figure. Both cited sources, read in full, confirm that remanent magnetization can set a bias direction during zero-field cooling.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 1.1 nm asymmetry between the layers is constructed, not measured (B-03, B-05, B-06, C-05, C-06)

The magnetometer gives one number per stack: the total inactive Co. The paper turns this into a magnetic thickness for each layer (Table 1) using four inputs, none of which is secured.

- The oxide term, tox = 1.1 nm (B-03). The overlayer estimate recomputes (1.96 nm of oxide, 1.11 nm of Co consumed), but carries no uncertainty. It uses a 70:30 oxide-to-metal split. In the fit drawn in Fig. 5b the metallic line has about 10% of the Co 2p3/2 area by a crude pixel integration, and about 25–29% of the two summed peak heights; at 10% the same formula gives 3.4 nm of oxide and 1.9 nm of Co. The mean free path adds about 12% and is tabulated for elements, not CoO. A range of 1–2 nm of consumed Co is what the data support.
- The same oxide on all stacks (B-05). XPS was done on the 10 nm stack only. The test offered, total moment, cannot separate oxide from interface terms.
- No inactive Co at the Si/Co interface (B-06). It is "take[n] as sharp" on p. 4, with no measurement of it, while p. 1 says "Co–Si intermixing is expected". The abstract of the paper's own reference [15] reports mixing and alloying in Co/Si multilayers. A substrate-side dead layer of 1.1 nm would make the layers equal; more would reverse the sign.
- A common total of 2.6 nm (C-05). From the paper's MS values and M0 = 1422 emu cm⁻³, the four stacks lack 2.6, 3.5, 4.0 and 2.7 nm at 300 K; only the first and last are quoted (C-09). Eq. (2) as printed has no oxide term although the caption of Fig. 7 says one was used; a refit shows the published δ ≈ 0.77 nm comes from Eq. (2) without it, which means 4δ ≈ 3.1 nm per stack, not 2δ + tox = 2.6 nm. The analysis also uses nominal tCo, while XRR puts the 2 and 4 nm stacks 2.1 and 3.1 nm above nominal.

What stands is narrower: the top layer of the 10 nm stack has lost roughly 1–2 nm of metal to oxide. Whether it is magnetically thinner than the bottom layer, and by how much, is open (C-06). Resolving it needs a layer-resolved measurement (polarized neutron reflectometry) or single Co layers on Si and on Ir, with and without a cap, plus XPS on the thin stacks and a dead-layer fit with one stated model, measured thicknesses and uncertainties.

#### I-2: Two reversal stages are not shown to be the two layers (D-09)

The 4 and 6 nm stacks reverse in two stages on warming after zero-field cooling. The paper assigns one stage to each Co layer, and says itself that it cannot tell which is which. The assignment has no layer-resolved support, and the 175 K loops argue against it: if the layers had coercivities different enough to reach 200 Oe at temperatures 30 K (4 nm) and 65 K (6 nm) apart, the loops below both steps should reverse in two stages. Fig. 6a shows one transition for each stack, at 1.1 kOe and 0.42 kOe. The 6 nm lower stage is also not a sharp step: it is a 45–50 K wide rise starting near 125 K, about 60% complete by 175 K, where the loop coercivity is 410 Oe, twice the measuring field (D-06, D-08). The initial magnetic state before cooling is not reported and Fig. 9 has no magnetization scale, so two stages of reversal within the film as a whole (wall motion, then switching) are not excluded. A surface-sensitive Kerr measurement of the top layer, minor loops, or ZFC curves of single Co layers would settle it.

#### I-3: Oxide pinning is untested, and its scaling argument fails on the paper's own table (E-03, E-04)

The abstract states that the antiferromagnetic oxide pins the Co and gives the coercivity above 1 kOe and the loop shift of about 50 Oe. The body is tentative, and the conclusion says field-cooled loops "would also establish … the oxide pinning". The evidence is one stack at one temperature after zero-field cooling from an uncontrolled remanent state.

- No test separates exchange bias from an artefact: no field-cooled loop, no loop after reversed saturation, no training check, no field calibration. Of the two sources the paper cites for a bias after zero-field cooling, one uses exactly this control, reversing the initial field, to exclude the magnet's remanent field [C-005]; the other names remanent field and minor loops as the artefacts such shifts were long put down to [C-006].
- The 2 nm stack shifts by −55 Oe, as large and opposite in sign, in a stack where by the paper's account almost nothing is left to pin; the paper leaves it "open". Residual shifts reach 18 Oe above the Néel temperature of CoO and differ between samples.
- By Table 1 the bottom layer of the 4 nm stack holds 60% of the moment and does not touch the oxide. A pinned top layer alone would leave the loop crossing zero at the bottom layer's low switching field. The loop instead reverses as a whole at 1.1 kOe, so the bottom layer is equally hard, which pinning of a decoupled top layer does not explain.
- The dilution argument (E-04) refers to a "3 nm stack" that is not in the series, with thickness ratios of 3.5 and 7. Table 1 gives 4.2/2.2 = 1.9 and 8.2/2.2 = 3.7, which predict 25 and 13 Oe for the 6 and 10 nm stacks. Measured: +7 and −10 Oe, on two stacks whose shifts at 250–380 K stay within ± 5 Oe (Fig. 11), so the field offset does not close the gap.

The narrower statement that stands: the 4 nm stack shows an exchange-bias-like shift and a ninefold coercivity enhancement at 175 K, absent at 250 K. Pinning by the oxide is a candidate. Loops after cooling in +H and −H from above 300 K, at temperatures down to 10 K, on the 4 nm stack and a capped twin, would decide it.

#### I-4: No sample without the oxide (F-01)

The central claim is causal: the oxide makes the layers unequal and governs reversal. Every sample has the oxide, so no comparison in the paper isolates it. The two layers also differ in substrate interface and growth surface, as the paper notes on p. 1, and nothing separates those from the oxide. The conclusion advises that such features "should be checked against capped references"; applying that check to this series is the single experiment that would most strengthen the paper.

## 4. Minor and cosmetic points

- A-01: the deposition-rate calibration is not shown; XRR totals are 2.1 and 3.1 nm above nominal for the 2 and 4 nm stacks.
- A-06: oxide swelling (about 0.9 nm, common to all stacks) cannot explain a 2–3 nm excess on two stacks only.
- A-07: the Fig. 4 caption and the text assign the 3.3 and 4.7 nm grain medians to opposite stacks; panel (i) says 2.6 nm, the text 2.5 nm; grain counts (about 23–41) are not given.
- B-01: the oxide main line is at 781.2 eV in Fig. 5b, "near 780 eV" in the text; peak areas are not tabulated.
- B-07: one mixed point per interface at 2.5 nm etch steps cannot show intermixing; the paper lists the alternatives itself.
- C-04: the "systematic increase" of δ by 0.010 nm is about seventeen times smaller than the fit uncertainty (0.17 nm).
- C-07: the 0.15 nm of metallic Co left in the top layer of the 2 nm stack is a difference of numbers uncertain by several tenths of a nanometre; that stack's surface was not measured.
- D-03, F-05: grain size alone is excluded as the cause of the coercivity trend; interfaces are not shown to be the cause.
- D-04, E-05: with loops at 175 and 250 K only, "simultaneous" loss and a blocking temperature cannot be resolved; no loop below 175 K is shown.
- D-06: the 6 nm lower ZFC feature is a broad rise, not a narrow step; Fig. 9 has no magnetization scale or zero.
- D-08: the crossing temperatures 241, 235, 216, 187 K reproduce only with a logarithmic interpolation between two points; the method is not stated. The 10 nm stack's step (171 K) lies below a temperature at which its measured HC (240 Oe at 175 K) still exceeds the measuring field.
- D-10: reading the 10 nm stack's single step as two merged layer steps presupposes I-2.
- E-02: the residual shifts are attributed to the magnet's remanent field without a calibration, and vary between samples.
- F-02: "dominated by oxidation" does not match the paper's accounting, in which the oxide is 1.1 of 2.6 nm (42%).
- F-03: the advice on capped references is sound; it is not a result of this paper.
- Cosmetic: MS(175 K) of the 4 nm stack is 863 in Table 1 and about 811 in Fig. 7a; the metallic Co under the oxide of the 4 nm stack is "1–2 nm" (abstract), "2.2 nm" (Table 1) and "2 nm" (conclusion); the caption of Fig. 1 has "incidence angle" with no value; "Fig. 3(ii)" and "Fig. 9(ii)" refer to panels labelled with letters; the ZFC legend reads "H = 0 Oe" for a curve measured in 200 Oe; the lower bound of D is 4.9 or 5.0 nm; reference [17] lacks volume and pages; reference [65] prints an author as "Furubayashim"; reference [8] could not be found as printed; the Fig. 12 text box mentions a 3 nm stack.

## 5. Concerns raised at intake

Not applicable: this is a standard review.

## 6. References

Thirteen references were examined in Phase 4. All 72 references with a DOI match their records; one background reference ([24]) carries an erratum that no claim depends on [C-024].

- **Support their use:** [71] (full text) for a bias set by remanent magnetization during zero-field cooling; [15] (abstract) as background on Co/Si multilayers.
- **Support in part:** [33] (abstract): oscillatory coupling with a period of about 1 nm, without the Ir-specific limit the paper quotes; [46] (abstract): the overlayer method, not its inputs here; [47] (abstract): mean free paths for elements including Co, not CoO; [65], [66] (abstracts): the derivative method, developed for superparamagnetic particles and borrowed here for films; [70] (full text): a different system, with the specific point made only in its introduction; [75] (abstract): a reduced Néel temperature in thin CoO, not a blocking temperature.
- **Could not be read:** [59], [76], [14], [20]. Only their records were confirmed. No verdict of this review rests on their content; statements attributed to them in the paper were left unjudged.

The same two fully read sources, [70] and [71], describe the control the paper lacks: a real exchange bias follows the direction of the cooling or initial field, and zero-field-cooled shifts must be checked against remanent-field and minor-loop artefacts.

## 7. Methods

- **Samples and thickness (Topic 1).** Growth is described well enough to repeat. Thickness is checked only as a total, deviates by 2–3 nm for the thin stacks, and nominal values are used throughout. One sample per thickness.
- **XPS (Topic 2).** The chemical-state assignment is sound. The oxide thickness has no stated formula, areas or uncertainty, rests on one stack, and is sensitive to the oxide-to-metal ratio.
- **Dead-layer fit (Topic 3).** The method is conventional and returns the bulk magnetization. The model printed, the model captioned and the accounting in the text disagree, and the two middle stacks fall off the line.
- **ZFC/FCW (Topic 4).** The case against superparamagnetic blocking is well made. The initial state, sweep rates, smoothing and magnetization scale are not reported.
- **Loops (Topic 5).** Coercivities are robust. The loop shift has no uncertainty, no field calibration and none of the standard exchange-bias controls.
- **Structure (Topic 6).** Sound within limits the paper states; caption errors in Figs. 1 and 4.
- **Controls (Topic 7).** No capped stack, single-layer reference or layer-resolved probe: the main gap.
- **Consistency and availability (Topic 8).** Most numbers agree across the paper; the exceptions sit in the exchange-bias and dead-layer arguments. Data are available on request only.

## 8. What would settle the open questions

Most decisive first. Items 1–3 are the smallest set that would resolve the Major findings.

1. The same four stacks with a thin non-magnetic cap deposited before air exposure, measured identically (I-4, and by comparison I-1, I-2, I-3).
2. Loops of the 4 nm stack, and of the others, after field cooling in +H and −H from above 300 K, at several temperatures down to 10 K, with repeated loops and a paramagnetic reference for the field offset (I-3).
3. A layer-resolved measurement on one stack: polarized neutron reflectometry for the magnetic thickness of each layer, or surface-sensitive Kerr magnetometry of the top layer against the whole-sample signal (I-1, I-2).
4. Co 2p and O 1s XPS on the 2 and 4 nm stacks, with peak areas, the overlayer formula and a propagated uncertainty (I-1).
5. A layer-resolved XRR fit of each stack, or cross-section TEM with elemental mapping, giving actual layer thicknesses, the oxide and the Si/Co interface (I-1).
6. The dead-layer fit redone with one stated model, measured thicknesses, uncertainties and residuals for all four stacks (I-1).
7. Fig. 9 in magnetization units with a zero, the pre-cooling field history, and HC(T) on a 10 K grid between 100 and 260 K (I-2).
8. The scaling calculation of Sec. 3.2.3 redone for the samples in Table 1 (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: XPS shows oxidation confined to the top surface | established (for the 10 nm stack, the one measured) |
| B-03: about 1.1 nm of Co forms an oxide about 2 nm thick | established in part: an oxide consuming roughly 1–2 nm of Co |
| C-06: the top layer is magnetically about 1.1 nm thinner than the bottom layer | established in part: the top layer loses metal to oxide; the difference between the layers is not determined |
| D-01: coercivity above 1 kOe in the 4 nm stack at 175 K | established |
| D-05: ZFC steps between 171 and 248 K | established |
| D-07: thermally activated switching, not superparamagnetic blocking | established |
| D-09: the 4 and 6 nm stacks switch their layers separately | established in part: two reversal stages are seen; their assignment to the layers is not shown |
| E-01: loop shifts of about +50 Oe (4 nm) and −55 Oe (2 nm) at 175 K | established as measured values, without uncertainty |
| E-03: the antiferromagnetic oxide pins the Co, giving the coercivity and the shift | established in part: the effects are observed; their cause is untested |
| F-01: the oxide makes the layers inequivalent and governs their reversal | established in part: an oxide on the top layer only; its governing role is not shown |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Co rate 3.3 nm/min calibrated by XRR | 1 | Partially Supported | Minor | High |
| A-02 | 5 nm Ir decouples the Co layers to first order | 2 | Supported | none | Medium |
| A-03 | Broad diffraction features, nanocrystalline films | 1 | Supported | none | High |
| A-04 | Apparent crystallite size 4.9 to 6.6 nm | 1 | Supported | none | Medium |
| A-05 | XRR totals agree for 6, 10 nm; deviate for thinner | 1 | Supported | none | High |
| A-06 | Deviations due to oxidation and roughness | 1 | Unsupported | Minor | Medium |
| A-07 | Grain medians 4.7 nm (6 nm) and 3.3 nm (2 nm) | 1 | Partially Supported | Minor | High |
| A-08 | SAED and GIXRD agree; no secondary phase | 1 | Supported | none | High |
| A-09 | Sizes comparable to the 6 nm exchange length | 1 | Supported | none | Medium |
| B-01 | 70% oxidized, 30% metallic Co at the surface | 1 | Partially Supported | Minor | Medium |
| B-02 | Oxidation confined to the top surface | 2 | Supported | none | Medium |
| B-03 | 1.1 nm of Co forms a 2 nm oxide | 2 | Partially Supported | Major | Medium |
| B-04 | Co²⁺-rich surface layer consistent with CoO | 1 | Supported | none | Medium |
| B-05 | Similar oxide on all stacks, tested by magnetization | 2 | Unsupported | Major | High |
| B-06 | Si/Co interface taken as sharp | 2 | Unsupported | Major | High |
| B-07 | Co/Ir interfaces broadened by intermixing | 1 | Partially Supported | Minor | High |
| C-01 | MS from about 550 to 1250 emu/cc at 175 K | 1 | Supported | none | High |
| C-02 | MS(T) change under 3% (≥ 4 nm), 11% (2 nm) | 1 | Supported | none | High |
| C-03 | M0 = 1422 emu/cc, consistent with bulk Co | 1 | Supported | none | Medium |
| C-04 | δ rises systematically from 0.768 to 0.778 nm | 1 | Unsupported | Minor | High |
| C-05 | Each stack contains 2.6 nm of inactive Co | 2 | Contradicted | Major | High |
| C-06 | Top layer magnetically 1.1 nm thinner than bottom | 2 | Partially Supported | Major | Medium |
| C-07 | 2 nm stack: top layer almost fully oxidized | 2 | Unsupported | Minor | Medium |
| C-08 | Reduced magnetic volume, not reduced moment | 1 | Supported | none | Medium |
| C-09 | 2 and 10 nm stacks both lack about 2.6 nm of Co | 1 | Supported | none | High |
| D-01 | HC(175 K) about 1133 Oe for 4 nm, 240–445 Oe others | 1 | Supported | none | High |
| D-02 | Coercivity falls strongly with temperature | 1 | Supported | none | High |
| D-03 | Coercivity trend more likely from interfaces | 2 | Partially Supported | Minor | Medium |
| D-04 | Simultaneous loss of HC enhancement and shift | 1 | Partially Supported | Minor | Medium |
| D-05 | Steps from 248 K (2 nm) to 171 K (10 nm) | 1 | Supported | none | High |
| D-06 | ZFC rises in one or two narrow steps | 1 | Partially Supported | Minor | High |
| D-07 | Switching, not superparamagnetic blocking | 2 | Supported | none | Medium |
| D-08 | HC reaches 200 Oe within 20 K of the steps | 1 | Partially Supported | Minor | High |
| D-09 | 4 and 6 nm stacks switch their layers separately | 2 | Partially Supported | Major | Medium |
| D-10 | 10 nm: bulk-like layers, steps merge | 2 | Unsupported | Minor | Medium |
| E-01 | Shifts at 175 K: +50, −55, under 10 Oe | 1 | Supported | none | Medium |
| E-02 | Residual shifts up to 20 Oe from magnet remanence | 1 | Partially Supported | Minor | Medium |
| E-03 | Oxide pins the Co: HC above 1 kOe, shift of 50 Oe | 2 | Partially Supported | Major | Medium |
| E-04 | Thicker top layers would shift by only 14 and 7 Oe | 2 | Contradicted | Major | High |
| E-05 | Blocking temperature between 175 and 250 K | 1 | Partially Supported | Minor | Medium |
| E-06 | Remanent magnetization can set the bias after ZFC | 1 | Supported | none | High |
| F-01 | Oxide makes layers inequivalent, governs reversal | 2 | Partially Supported | Major | Medium |
| F-02 | Inactive region of constant thickness, dominated by oxide | 2 | Partially Supported | Minor | High |
| F-03 | Check such features against capped references | 1 | Partially Supported | Minor | High |
| F-04 | Uncapped stacks carry a native oxide | 1 | Supported | none | Medium |
| F-05 | Interface chemistry controls; grain size secondary | 2 | Unsupported | Minor | Medium |

Counts: 20 Supported, 17 Partially Supported, 7 Unsupported, 2 Contradicted, 0 Cannot Evaluate (46 claims; C-05 was split into C-05 and C-09 during verification).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Parkin, Phys. Rev. Lett. 67, 3598 (1991) [paper ref. 33] | abstract | confirmed |
| C-002 | Strohmeier, Surf. Interface Anal. 15, 51 (1990) [46] | abstract | confirmed |
| C-003 | Tanuma, Powell, Penn, Surf. Interface Anal. 43, 689 (2011) [47] | abstract | confirmed |
| C-004 | Choudhury et al., J. Phys. D: Appl. Phys. 22, 1185 (1989) [not cited by the paper] | abstract | confirmed |
| C-005 | Wang et al., Phys. Rev. Lett. 106, 077203 (2011) [70] | full_text | confirmed |
| C-006 | Bufaiçal and Bittar, J. Magn. Magn. Mater. 599, 172109 (2024) [71] | full_text | confirmed |
| C-007 | Grundy, Fallon, Blythe, Phys. Rev. B 62, 9566 (2000) [15] | abstract | confirmed |
| C-008 | Mamiya et al., IEEE Trans. Magn. 41, 3394 (2005) [65] | abstract | confirmed |
| C-009 | Bruvera et al., J. Appl. Phys. 118, 184304 (2015) [66] | abstract | confirmed |
| C-010 | Won and Lim, Sci. Rep. 11, 10779 (2021) [56] | abstract | confirmed |
| C-011 | Herzer, IEEE Trans. Magn. 26, 1397 (1990) [45] | abstract | confirmed |
| C-012 | Ambrose and Chien, Phys. Rev. Lett. 76, 1743 (1996) [75] | abstract | confirmed |
| C-013 | Meiklejohn and Bean, Phys. Rev. 105, 904 (1957) [60] | abstract | confirmed |
| C-014 | Langford and Wilson, J. Appl. Cryst. 11, 102 (1978) [39] | abstract | confirmed |
| C-015 | Parratt, Phys. Rev. 95, 359 (1954) [41] | abstract | confirmed |
| C-016 | Nogués and Schuller, J. Magn. Magn. Mater. 192, 203 (1999) [59] | metadata | unverified |
| C-017 | Biesinger et al., Appl. Surf. Sci. 257, 2717 (2011) [48] | metadata | unverified |
| C-018 | Demirci et al., J. Supercond. Nov. Magn. 25, 2591 (2012) [76] | metadata | unverified |
| C-019 | Roy, Singh, Kumar, J. Mater. Sci.: Mater. Electron. 34, 762 (2023) [20] | metadata | unverified |
| C-020 | Singh and Kumar, J. Mater. Sci.: Mater. Electron. 33, 24942 (2022) [14] | metadata | unverified |
| C-021 | Singh, Yadav, Khiangte, J. Magn. Magn. Mater. 629, 173222 (2025) [9] | metadata | unverified |
| C-022 | Sharma et al., J. Nanosci. Nanotechnol. 7, 2041 (2007) [53] | abstract | confirmed |
| C-023 | Camarero et al., J. Phys.: Condens. Matter 12, 7713 (2000) [58] | abstract | confirmed |
| C-024 | Han et al., Erratum, Appl. Phys. Lett. 118, 189902 (2021) [erratum to 24; not cited by the paper] | metadata | unverified |

## Appendix C: Limits of this review

- **Sources not read.** Publisher sites were not reachable from the environment the review ran in, and a web-fetching sub-agent was not permitted. Seven sources were confirmed only as bibliographic records and are unverified: C-016 [59], C-017 [48], C-018 [76], C-019 [20], C-020 [14], C-021 [9] and C-024 (the erratum to [24], of which the review uses only its existence). Fifteen were read as abstracts only, through the OpenAlex record service; two ([70], [71]) were read in full as arXiv copies. Verification re-opened all seventeen and found each quotation in place; OpenAlex, Semantic Scholar and Crossref hold no abstract for the other seven. No verdict rests on the content of an unverified source. Statements in the paper that lean on them (the inverse-thickness scaling of exchange bias, the Co 2p binding energies of CoO, the source of Eq. (2), expected Co–Si intermixing) were not checked against those sources.
- **Values read from figures.** Several findings use values read from plots: MS from Fig. 7a (± 5 emu cm⁻³), loop crossings from Fig. 6a (± 0.03 kOe), ZFC step heights from Fig. 9 (± 5–8 px), and the XPS component areas in Fig. 5b. The last is the crudest: a pixel integration of overlapping drawn curves, good to perhaps a factor of 1.5. The finding that the metallic share is nearer 10% than 30% (B-01, B-03) should be checked against the authors' fit table.
- **No data.** The underlying data are not deposited, so refits used digitized values. The refit of the dead-layer plot reproduces the paper's M0 and δ within reading precision, which supports the digitization.
- **No literature search for uncited work** beyond the sources named. An order-of-magnitude interfacial energy for the loop shift (0.015 erg cm⁻²) was computed but not compared with opened literature values.
- **Earlier version.** v1 of the preprint has a different title and abstract; it was not reviewed and its content was not used.
- **Field judgement.** Whether the 175 K loops must show two stages if the layers switch separately (I-2, I-3) rests on the paper's own decoupled-layer picture; a specialist may weigh sweep-rate and domain-state effects differently.
