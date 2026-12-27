# Review of "High-resolution top-down nanopatterning of NbN thin films for superconducting metamaterials"

| | |
|---|---|
| Paper | arXiv:2611.21848, v1 (16 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two electron-beam lithography routes for patterning 5-7 nm epitaxial NbN on sapphire: an HSQ route giving 70-nm-pitch hole grids in 500-nm strips, and a ZEP route giving 100-nm-pitch hole arrays over 2-4 mm². The fabrication results hold: the grids are shown by SEM, TEM and AFM, are etched through the film, and remain superconducting with TC within ~0.3 K of an unpatterned strip; the patterned strips show resistance minima exactly at the computed matching fields; and THz spectroscopy shows a clear reduction of superfluid stiffness in the patterned region. What does not hold as written: the interpretation of the matching minima as enhanced vortex pinning is not separated from field-periodic suppression of TC in what is effectively a wire network with ~20-nm wires; the switching-current oscillations are not resolved as periodic; the Si-capping adhesion result is described but not shown; and "high pattern fidelity" and "robust platform" are not quantified. The most important reason is that the mechanism claim (E-05) lacks the measurement that would distinguish its ordinary alternative.

**In plain language.** The authors show they can cut very fine, regular grids of holes into a superconducting film only a few nanometres thick, and that the film still superconducts afterwards. In a magnetic field the patterned strips respond in a way that repeats each time one magnetic flux quantum is added per hole, which shows that the hole pattern controls the response. Whether this is because the holes hold magnetic vortices in place, as the paper says, or because the narrow wires between holes simply superconduct a little better at those fields, is not settled by the data. Several process improvements are described but not illustrated.

## 2. What the paper establishes

- **Fabrication of 70-nm-pitch superconducting grids (A-01, C-01, C-02, C-03, D-01).** SEM (Fig. 1(b), Fig. 2), cross-sectional TEM (Fig. 4(a): 48-nm holes, 22-nm subwires, NbN removed between them, some overetch into sapphire) and AFM (Fig. 4(c): 70-nm-period relief) show the pattern on several chips; four-terminal transport shows superconductivity retained.
- **Small TC change (D-03).** Midpoint TC of 12.6-12.8 K for three patterned strips vs 12.865 K for the unpatterned one; the values check against the figure to ~0.1 K. The TC criterion is stated and the fits are shown.
- **Expected changes in RN and Isw (D-02, D-04, D-05).** Higher normal-state resistance and switching currents reduced to 0.31-0.47 of the unpatterned value, in line with the conducting-width fraction; device-to-device spread is reported openly.
- **PEC comparison (A-07, A-08, A-10).** A side-by-side dose series on one chip with a described image-analysis pipeline; uncorrected corners are the roundest.
- **Large-area patterning (B-02, B-03, B-05).** 100-nm-pitch arrays over 2 mm x 1 mm and 2 mm x 2 mm, with the write-field-boundary non-uniformity reported against the paper's own interest.
- **Matching-field response (E-01, E-02, E-03, E-06).** Resistance minima fall at integer multiples of H0 = 4220 Oe, computed from the pitch with no free parameter, up to 4-5 H0; the switching current at 4 K is within ~3% of its zero-field value up to 3H0 = 1.266 T. The field scale is set by the lattice.
- **THz results (F-01 to F-05).** Both regions of the same film show a transition near 14 K and a gap scale near 1 THz (2Δ ≈ 4 meV), and the patterned region's superfluid stiffness is about 62% of the pristine value at 9.2 K, using a correct thin-film extraction with self-normalization.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Pinning versus field-periodic TC (E-05).** The paper takes matching minima as "evidence of commensurate vortex pinning". The patterned strip is a mesh with 16-22-nm subwires; near TC the coherence length of NbN (ξ ≈ 4.3 nm at T = 0, ref. 11 [C-001]) grows to roughly 14 nm at 11 K (reviewer's estimate), comparable to the wire width. Such wire networks show TC oscillating with one flux quantum per cell, which produces resistance minima at the same fields without any pinning enhancement; Patel et al. 2007 attribute matching dips in Nb hole-array films to exactly this (abstract, [C-002]), and the paper's own ref. 13 reports field-periodic TC in a nanomesh (abstract, [C-007]). No TC(H), current-dependence or parallel-field data are given. Narrower statement established: flux commensurability with the lattice. Resolves with: TC(H) of the same strip and R(H) at several bias currents.

**Switching-current oscillations (E-04).** The abstract reports "switching-current oscillations at magnetic fields set by the hole-array pitch". Fig. 6(b) shows a clear plateau to 3H0 with 1-2.5 µA structure above the error bars, but the extrema do not sit systematically at integer H/H0 (for example I- has a dip at zero field), and no periodicity analysis is shown. Resolves with: extrema positions or a Fourier transform of Isw(H).

**Si capping layer (A-04).** "A thin Si capping layer was found to significantly improve HSQ adhesion" is an abstract claim. The same-chip comparison is described (Sec. II.A) but no image or survival metric is shown, and it is not stated whether the measured devices carry the cap. Ref. 32 reports a similar effect on diamond (abstract, [C-003]). Resolves with: paired SEM images and counts for the capped and uncapped halves.

**"High pattern fidelity" over mm² (B-01).** Only a few SEM frames of a 4 x 10^8-hole array are shown, alongside the paper's own report of smaller holes near write-field boundaries; no hole-size statistics or defect counts. Resolves with: SEM at stated positions across the array with diameter histograms.

**Cross-validation of dimensions (C-05).** SEM, TEM and AFM were applied to different chips, AFM gives no lateral dimension, and no uncertainties are given; the results are consistent in scale, which is complementary rather than cross-validating. Resolves with: the three techniques on one structure.

**"Robust fabrication platform" (G-01).** Yield, uniformity and reproducibility are not reported; the field-dependent and THz results are from one device and one chip each.

## 4. Minor and cosmetic points

- A-02: the failure of denser grids with 2% HSQ/TMAH is stated without an image.
- A-03: delamination on bare NbN is stated without an image.
- A-05: the Si-O-Si adhesion mechanism is untested (blocked by A-04).
- A-06: 30-nm-pitch salty-development result is stated without a figure.
- A-09: the PEC ranking (7.7 vs 8.8 vs 9.1 nm) has no spread over the ~100 openings; the metric is labelled "minimum corner radius" but is described as a mean of four peak curvatures; pixel size and threshold not stated.
- B-04: the ~30-nm post-transfer hole diameter is measured on a charging image; the 40% shrinkage from the mask is unexplained.
- C-04: the 6-11 nm HSQ-remaining estimate ignores the overetch seen by TEM.
- F-06: "far larger than the estimated area reduction" gives no estimate; an effective-medium estimate gives ~0.87 for 30-nm holes but ~0.67 for mask-sized holes, so the claim depends on the uncertain hole size (reviewer's estimate).
- G-02: "adhesion-layer integration" not demonstrated (blocked by A-04).
- Film labels: "A chips"/"B chips" (Sec. II.A) are never defined; the field device is 6.2 nm against "approximately 5-nm-thick" HSQ films.
- Quoted 62% vs ~0.64 read from Fig. 7(e); unclear whether the 5% prefactor difference was applied.
- The THz transition (~14 K, ZEP6) is ~1.5-2 K above the transport TC of the HSQ films; no transport TC for ZEP6 is given.
- Results of the 50 °C development test are not reported.
- Cosmetic: "Fig. 2(c)" in Sec. III.B should be Fig. 3(c); "unsder-size" in the Fig. 2 caption; "characterrization"; "with a with a N2 gun".

## 6. References

- Ref. 11 (Thakur et al., full text [C-001]): supports its use; it reports matching up to eight periods in NbN antidot arrays at 350-400 nm pitch.
- Ref. 13 (Xu et al., abstract [C-007]): supports the paper's statement; also reports field-periodic TC in a nanomesh, relevant to E-05.
- Ref. 10 (Bose, abstract [C-006]), ref. 32 (Radtke et al., abstract [C-003]), ref. 33 (Glover and Tinkham, abstract [C-004]), ref. 34 (Nuss et al., abstract [C-005]): support in part; each is consistent with its use, with ref. 32 on a different substrate (diamond), and the full texts of 10, 33 and 34 not opened.
- Ref. 31 (Zhang et al. [C-008]): only the record was reached; unverified.
- Uncited but relevant: Patel et al. 2007 [C-002] (abstract).
- All 34 reference records were checked: 32 match, 2 differ only in year (online vs print year); no notices found.

## 7. Methods

Process parameters (EBL, development, RIE, ZEP writing) are given in enough detail to repeat (Topic 1). The PEC comparison uses a side-by-side dose series and a described image pipeline, without spreads (Topic 1). Dimensional metrology uses three techniques sensibly but on different chips (Topic 2). Film and chip bookkeeping is incomplete: thickness labels, Si cap presence (Topic 3). Zero-field transport uses a stated TC criterion with fits shown (Topic 4, sound). Field-dependent data are clean but lack the controls that would separate mechanisms (Topic 5). The THz extraction is correct and self-normalized, with spot size and band flatness not shown (Topic 6). Every functional result beyond R(T) rests on one device or chip, and uncertainties are mostly absent (Topic 7). Data are available on request only (Topic 8).

## 8. What would settle the open questions

1. TC(H) of the HSQ14 strip and R(H) at several bias currents, to separate pinning from field-periodic TC (E-05).
2. Positions of Isw(H) extrema relative to integer H0, or a Fourier analysis (E-04).
3. Paired SEM images and line-survival counts for the Si-capped and uncapped halves, and which devices carry the cap (A-04, G-02, A-05).
4. Hole-diameter statistics across the ZEP arrays (centre, edges, field boundaries), and AFM of ZEP6 holes (B-01, B-04, F-06).
5. SEM, AFM and TEM of the same structure with uncertainties (C-05).
6. Chip and device yield, and a second field device and THz chip (G-01).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 70-nm-pitch superconducting grids fabricated | established |
| B-01: mm² 100-nm-pitch arrays with high pattern fidelity | established in part |
| C-01: pattern transferred into ~5-nm NbN by RIE | established |
| C-05: SEM/TEM/AFM cross-validation of dimensions | established in part |
| D-01: superconductivity retained after patterning | established |
| E-02: resistance minima at multiples of H0 | established |
| E-04: switching-current oscillations with period H0 | established in part |
| E-05: evidence of commensurate vortex pinning | established in part |
| E-06: hole array sets the field scale of transport | established |
| F-01: spectroscopic transition near 14 K in both regions | established |
| F-05: patterned-region superfluid stiffness ~62% of pristine | established |
| G-01: robust fabrication platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 70-nm-pitch superconducting grids | 2 | Supported | none | High |
| A-02 | 2% HSQ reproducible at 70 nm; denser failed | 1 | Partially Supported | Minor | Medium |
| A-03 | Delamination on bare NbN | 1 | Unsupported | Minor | Medium |
| A-04 | Si cap improves HSQ adhesion | 2 | Unsupported | Major | Medium |
| A-05 | Si-O-Si mechanism | 1 | Unsupported | Minor | Medium |
| A-06 | 30-nm pitch with salty developer | 1 | Unsupported | Minor | Medium |
| A-07 | No PEC: overexposed intersections | 1 | Supported | none | High |
| A-08 | Corner-radius values | 1 | Supported | none | Medium |
| A-09 | Dose and ODUS PEC improve; ODUS best | 2 | Partially Supported | Minor | Medium |
| A-10 | Shape PEC narrows subwires | 1 | Supported | none | Medium |
| B-01 | mm² arrays with high fidelity | 2 | Partially Supported | Major | Medium |
| B-02 | Field-boundary non-uniformity | 1 | Supported | none | High |
| B-03 | Mask holes 47-52 nm | 1 | Supported | none | Medium |
| B-04 | Holes ~30 nm after transfer; 40% smaller | 1 | Partially Supported | Minor | Medium |
| B-05 | ZEP: larger area, less shape control | 1 | Supported | none | High |
| C-01 | Pattern transferred into ~5-nm NbN | 1 | Supported | none | High |
| C-02 | TEM subwire 22 nm, hole 48 nm | 1 | Supported | none | Medium |
| C-03 | NbN removed; sloped HSQ; overetch | 1 | Supported | none | Medium |
| C-04 | AFM peaks 11-16 nm; 6-11 nm HSQ | 1 | Partially Supported | Minor | Medium |
| C-05 | SEM/TEM/AFM cross-validation | 1 | Partially Supported | Major | High |
| D-01 | Superconductivity retained | 1 | Supported | none | High |
| D-02 | Higher RN from reduced cross-section | 1 | Supported | none | High |
| D-03 | TC values; no pronounced suppression | 1 | Supported | none | High |
| D-04 | Isw 135 vs 63, 44, 42 µA | 1 | Supported | none | High |
| D-05 | Device-to-device variation | 1 | Supported | none | High |
| E-01 | H0 = 4220 Oe | 1 | Supported | none | High |
| E-02 | R minima at multiples of H0 | 2 | Supported | none | High |
| E-03 | Isw nearly flat to 3H0 | 2 | Supported | none | High |
| E-04 | Isw oscillations with period H0 | 2 | Partially Supported | Major | Medium |
| E-05 | Evidence of commensurate vortex pinning | 2 | Partially Supported | Major | Medium |
| E-06 | Array sets field scale of transport | 2 | Supported | none | Medium |
| F-01 | Transition near 14 K in both regions | 1 | Supported | none | Medium |
| F-02 | 2Δ ≈ 4 meV, in line with BCS | 1 | Supported | none | Medium |
| F-03 | Gap maxima within 15% | 1 | Supported | none | Medium |
| F-04 | ρs from ω Im[1/r] | 1 | Supported | none | Medium |
| F-05 | Patterned ρs ~62% of pristine | 2 | Supported | none | Medium |
| F-06 | Reduction far larger than area reduction | 2 | Unsupported | Minor | Medium |
| G-01 | Robust fabrication platform | 2 | Partially Supported | Major | High |
| G-02 | Optimized through PEC and adhesion layer | 1 | Partially Supported | Minor | Medium |
| G-03 | Nb nanomesh at depairing limit (ref. 13) | 1 | Supported | none | Medium |
| G-04 | |ET/EN| maximum at 2Δ (ref. 33) | 1 | Supported | none | Medium |
| G-05 | Pinning arrays give commensurability (refs. 10, 11) | 1 | Supported | none | High |

Totals: 27 Supported, 10 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Thakur et al., Appl. Phys. Lett. 94, 262501 (2009) [ref. 11] | full_text | confirmed |
| C-002 | Patel et al., Phys. Rev. B 76, 020508 (2007) | abstract | confirmed |
| C-003 | Radtke et al., Micromachines 10, 718 (2019) [ref. 32] | abstract | confirmed |
| C-004 | Glover and Tinkham, Phys. Rev. 108, 243 (1957) [ref. 33] | abstract | confirmed |
| C-005 | Nuss et al., Phys. Rev. Lett. 66, 3305 (1991) [ref. 34] | abstract | confirmed |
| C-006 | Bose, Supercond. Sci. Technol. 36, 063003 (2023) [ref. 10] | abstract | confirmed |
| C-007 | Xu, Cao and Heath, Nano Lett. 10, 4206 (2010) [ref. 13] | abstract | confirmed |
| C-008 | Zhang et al., Microelectron. Eng. 128, 59 (2014) [ref. 31] | metadata | unverified |
| C-009 | Incalza et al., Nano Lett. 26, 6848 (2026) [ref. 7] | abstract | confirmed |
| C-010 | Gorelick et al., Nanotechnology 21, 295303 (2010) [ref. 30] | abstract | confirmed |
| C-011 | Yang and Berggren, JVST B 25, 2025 (2007) [ref. 24] | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; none was missing.
- Full texts of refs. 10, 13, 32, 33 and 34 were not opened (abstracts only); ref. 31 was reached only as a bibliographic record and remains unverified. The publisher host for ref. 32 was not reachable from this session.
- Raw data are available only on request, so values were read from the figures (Fig. 2, 4, 5, 6, 7 at up to 600 dpi).
- Several estimates in this review (mesh resistance ratio, conducting-width fraction, coherence length at 11 K, BCS gap at 9 K, effective-medium stiffness ratio) are the reviewer's own order-of-magnitude calculations and are labelled as such; they are not taken from a source checked in this run.
- The run had no sub-agent tool; all phases, including Phase 7, were done by one agent.
