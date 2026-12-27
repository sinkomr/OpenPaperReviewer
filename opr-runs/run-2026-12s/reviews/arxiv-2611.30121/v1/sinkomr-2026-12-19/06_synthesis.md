# Review of "Indentation-induced polar domain reconfiguration in the charge-density-wave semiconductor EuTe4"

| | |
|---|---|
| Paper | arXiv:2611.30121 v1 (main text only; the supplement was not available) |
| Notices on the paper | none found on the arXiv listing or on the publisher's landing page (the published version is Commun. Mater. 7, 314 (2026), doi:10.1038/s43246-026-01410-8) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6); Phase 7 sub-agent: claude-sonnet-5-5, effort: none exposed (the setting was not shown to the sub-agent) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Supplementary Figs. S1–S12, Note 4 and Videos 1–2 could not be read (the publisher's supplementary file host was refused by the network policy), so claims whose evidence lies only there are marked Cannot Evaluate.

## 1. Summary

The paper reports that EuTe4 crystals contain twin domains whose optical axes and SHG-active axes differ by 90°, that pressing or scanning a ≈ 1 µm needle on the surface produces narrow, line-like regions of altered optical-axis orientation (up to ≈ 60°) next to the contact points, and that DFT shows the CDW stability changes by ≈ 7–12 % under ±0.2 GPa anisotropic stress; it concludes that this establishes mechanical polar-domain "engineering" in a relatively conducting CDW semiconductor, with write/erase-like changes. The twin/polar-axis domain structure in the pristine crystal is well shown, and the line-like optical features near indentation sites are real and crystallographically aligned in the examples given. What the main text does not show is that these features are reconfigured polar domains rather than strained, rotated or damaged regions of the crystal, because the evidence in the main text is an optical-axis angle in a feature near the resolution limit, with no force calibration and no control, while the SHG contrast reversal and the SEM check are described in words and their data lie in the supplement, which was not available; and "erase" is shown once, as the disappearance of one line near a second indentation. The most important reason: the central inference from optical-axis rotation to polar-domain switching rests on one kind of measurement and no discriminating control.

**In plain language.** EuTe4 is a layered crystal whose atoms shift in a pattern that splits it into stripes pointing in two perpendicular directions. The authors poked the crystal with a very fine needle and saw thin bright or dark lines appear next to the poke under a polarising microscope, and concluded that the poke had rotated some stripes. The stripes in the untouched crystal are convincingly shown. That the lines are rotated stripes, rather than just a mark left by the needle or a strained region, is plausible but not yet proved by what is in the main paper.

## 2. What the paper establishes

- A-03, A-04, A-07, A-08: the crystal shown has twin domains with orthogonal in-plane optical axes (Fig. 1) and orthogonal SHG-active axes at ≈ 45° to the walls (Fig. 2), in line with a polar Te-trimer displacement that changes by 90° between domains. This is the base of the paper and it is shown with clear images, although for one crystal and with SHG on two regions only.
- B-01, B-03, B-06: indentation creates narrow line-like regions of altered optical contrast beside the contact zone, whose optical-axis angle changes by ≈ 55–65° in the case measured (Fig. 4c), and in one documented case an earlier line was no longer visible after a second indentation nearby (Fig. 3c,d).
- A-02, A-09, D-05 to D-07, E-02: the carrier-density value, the near-square Te sub-cell (b/3 only 1.7 % above a in [38]), the cited precedents and the statement about earlier work on conducting systems agree with the sources opened (of the sources named for D-06, [48] was not opened).
- D-01: the calculated ΔH values are consistent between the text and Table 1 (+12 % and −7 % at ∓0.2 GPa), the calculation being a CDW versus non-CDW comparison.
- Done well: the paper is explicit about its limitations (manual indentation, no quantified force or strain gradient, no discrimination between mechanisms, p. 6), words most of its mechanistic statements as possibilities, reports the contact zones' appearance honestly in its own figures, and states the time scale as an upper bound.

## 3. Main problems

### 3.1 Critical

No Critical finding. No headline claim is judged to fail in every form its evidence supports: a narrower form of each stands (see 3.2).

### 3.2 Major

#### I-1: Optical-axis anomalies near indentations are not shown to be polar-domain reconfiguration (E-01; the inference step B-07 is Minor, and the headline B-04 is taken up in I-2)

The central step of the paper is the inference from a change of the optical principal axis (Fig. 4c: a dip of ≈ 55–65° below the local baseline, ≈ 0.4–0.5 µm wide at half depth, in a map of otherwise uniform φ ≈ 90–100°) to a change in the polar/structural domain (p. 4, "strongly suggests"; abstract, "reconfigures these domains"; "establish local mechanical-field domain engineering"). Four things keep this from being established in the main text.

1. The same optical signature can come from other effects of a loaded needle: local lattice rotation or bending, delamination or steps in a layered crystal, elastic shear (photoelastic) birefringence close to the contact, or a thin lamella of the other twin variant (the paper's reading). All the contact zones in Figs. 3c, 4a and 5 are visibly fragmented, and a Hertz estimate (my calculation, with the modulus assumed at 10–100 GPa and a load not given in the paper) puts the peak pressure at 0.6–2.7 GPa for a 10 µN load, the regime the paper itself calls damaging (p. 6), while the far part of a ≈ 7 µm wedge sees 0.4–40 MPa, 5–500 times less than the 0.2 GPa at which the paper's own DFT shows a 7–12 % change. The elastic far field therefore does not by itself explain long features, which points towards damage- or plasticity-fed features, and I give it as a hypothesis, not a finding. The same small far-field stress makes a photoelastic origin of the φ dip unlikely away from the contact, and the wedges run about 45° from a and b (p. 5), the twin-wall direction (Figs. 1c, 6a), which favours a variant lamella over generic damage; both points favour the authors' reading and leave open only whether the lamella is polar-reversed and how it is made.
2. No control in which the effect should be absent is shown in the main text: no crystal without a CDW, no unloaded or sub-threshold contact, no force series (C-07, B-09). The supplementary substrate and thermal-history tests (not available) vary the mounting and the CDW-I/II population, not the presence of the trimer distortion.
3. The measured rotation (≈ 55–65°) is not the ≈ 80–90° of the native twin boundary (Fig. 1d), and the feature width is at the optical resolution (not stated; my estimate 0.37–0.67 µm). This can be reconciled by convolution but it means the angle neither confirms nor excludes a 90° switch.
4. The direct polar probe after indentation (SHG contrast reversal in the wedge, described on p. 4; data in Supp. Fig. S8) and the damage check (SEM, Supp. Fig. S6) are outside the main text and were not available; with them, the case may be stronger than it appears here, though a rotated or damaged region could also change the SHG contrast.

What the authors can answer from their paper: the sentence at issue says "strongly suggests", the abstract says "write/erase-like", the body states only that stimulation "can induce, suppress, or redistribute CDW-induced polar-domain contrast" (p. 4) and that the experiments "do not uniquely isolate either contribution" (p. 6). That answers the inference step (B-07, rated Minor). It does not answer the abstract's "reconfigures these domains" and "establish local mechanical-field domain engineering", nor the conclusions' "we demonstrate", which are stated without those qualifiers; hence this finding stays Major for B-04 and E-01.

The narrower form that stands: indentation creates narrow, crystallographically aligned regions with a changed optical-axis orientation, consistent with local reorientation of the polar-structural order. What would resolve the issue: polarisation-resolved SHG (or micro-diffraction/TEM) on the same wedge before and after indentation, a force-calibrated series, and the same indentation on a crystal without CDW.

#### I-2: "Write/erase-like" behaviour is shown once and not as a reversible operation (B-04)

The abstract states "write/erase-like changes". The main text shows creation of wedge contrast (many examples) and one case where the contrast of an earlier line vanished after a second indentation made near it (Fig. 3c,d), with the loss of a feature near new contact damage as an alternative reading. There is no demonstration that the original state returns, no repeated cycle at a site, no stated force, and no retention test. Reference [15] shows what a reversible mechanical write/erase looks like in a ferroelectric (controlled tip, readout by piezoresponse). The narrower form that stands: indentation can create wedge contrast and, in one example, a nearby second indentation coincided with the loss of an earlier line's contrast. What would resolve it: a repeated write–erase cycle at one site with a recorded force and a before/after probe of the polar axis.

## 4. Minor and cosmetic points

- A-01 (Minor): the quoted resistivity "on the order of 10 mΩcm" at room temperature is 5–20 times below the 0.05–0.2 Ωcm read from Fig. 1b at 300 K (lowest on the plot ≈ 0.02–0.03 Ωcm above 400 K); the cited source [38] gives "as low as approximately 0.02 Ω cm". The conclusion "relatively conducting" is not affected.
- A-06 (Minor): the SHG polar plots (Fig. 2c) have no uncertainties and the arrows of Fig. 2b imply a sign of P that SHG intensity does not give; the axis labels "a (b)", "b (a)" are not explained. A-09 (checked in Phase 7, Supported): "a and b … sufficiently close" is given without values, which is a clarity gap only; in [38] b/3 is 1.7 % above a.
- B-07 (Minor, Partially Supported): the "strongly suggests" step from the φ dip to a change of the polar/structural domain axis lacks an independent probe of the polar axis in the main text; it is rated Minor because the sentence is hedged and the line orientation matches the twin walls (see I-1).
- C-04 (Minor): the needle-orientation, inclination and scan-direction dependences (Fig. 5) are judged by eye from one image each, without counts.
- C-05, C-07, D-04 (Minor, Unsupported): statements worded as "consistent with possible contributions", "primarily associated with the in-plane Te-trimer distortion" and "may involve both" mechanisms do not discriminate anything; the paper itself says it cannot isolate either mechanism. D-02 (Minor): Table 1 compares CDW with non-CDW states, not the two polar variants, and no barrier is computed; the variant splitting implied by Table 1 is ≈ 3 meV/f.u. at 0.2 GPa.
- Cannot Evaluate, all Minor: B-02, B-05, B-08, B-09, C-01, C-02, C-03, C-06, D-03 (the evidence is in the supplement, not supplied; for D-03, a linear extrapolation of Table 1 gives ΔH → 0 at ≈ 1.7 GPa against "several GPa").
- Cosmetic: the arXiv text gives "Nat. Mater. 25, 420–426 (2025)" for ref. 41 (volume and year do not match, though they match the journal's online-first record), and refs. 27 and 42 lack volume/pages or an article number.

## 5. Concerns raised at intake

None (standard review; the intake question was not asked because the run was automated).

## 6. References

- Read at the level of the full text for the relevant sections: [38] (supports the carrier density and the polar structure; its lowest quoted resistivity, ≈ 0.02 Ωcm, is not the paper's "10 mΩcm") [C-001].
- Read at abstract level: [25] (theory, polar metal; supports its use), [26] (experiment, metal; supports its use), [6], [15], [47] (tip-induced switching in insulating ferroelectrics at nanoscale; support the general statement, in a different regime) [C-002 to C-006].
- Added or upgraded in Phase 7: [46] was read in full text through its arXiv version (arXiv:2005.10461), the sole outside support for the ferroelastic mechanism [C-007]; [44] (full text), [27] and [45] were read [C-016 to C-018]. Not opened: [48], [43], [17], [39] [C-019 to C-022]. The record check of all 58 references found each as cited, except [7] (a 1964 Soviet journal, no record), and incomplete details for [27] and [42].
- Related work not cited by the paper: optical, non-volatile control of the polar order in EuTe4 [C-008] and electrical switching between its CDW states [C-009], both cited in the paper's own [38]; they concern other stimuli, and put the opening claim that polar control in conducting materials "remains experimentally challenging" in context.

## 7. Methods

Sound: the growth recipe and DFT inputs are described well enough to repeat the main points; the optical domain map and its angle scale are clear (Fig. 1d); the paper states its manual-indentation nature and limitations; the DFT numbers agree between text and table. Gaps: no sample table, no force, tip or contact-stress data, no controls in the main text, no uncertainties on SHG or φ, the optical resolution is not stated, and the number of sites or crystals is not given beyond one count in the supplement. Ten of twelve supplementary figures hold evidence for claims here and could not be read.

## 8. What would settle the open questions

Smallest set that resolves I-1 and I-2 (marked *):
1. * SHG imaging (or micro-diffraction/TEM) at sub-micrometre resolution of the same wedge before and after indentation, with polarisation scans and uncertainties.
2. * A force-calibrated indentation series (load, tip radius) with a damage threshold and the elastic-stress map from a finite-element model, to be compared with the 0.2 GPa scale of Table 1.
3. * A control with no CDW (above the transition, or an isostructural crystal without Te trimers) and one with a non-polar twinned crystal.
4. * Repeated write–erase cycles at one site, with the original state recovered by a defined operation.
5. Counts per condition (angles, lengths) over many indentations and crystals; the optical resolution and a line-spread function; ρ(300 K) on the measured branch; the lattice parameters and cell convention; variant-resolved DFT energies and a barrier.
6. The supplementary file (Figs. S1–S12, Note 4, Videos 1–2), which would move up to nine Cannot Evaluate claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: Polarised-light microscopy and SHG reveal CDW-induced in-plane polarisation domains in a ≈ 90° configuration | established |
| B-04: Indentation reconfigures these domains, producing write/erase-like changes in wedge-shaped regions | established in part |
| E-01: These results establish local mechanical-field domain engineering in a relatively conducting CDW semiconductor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the room-temperature resistivity remains on the order of 10 mΩcm | 1 | Partially Supported | Minor | Medium |
| A-02 | a carrier density of ~10 19 cm-3 | 1 | Supported | none | High |
| A-03 | This map resolves two domains whose principal-axis orientations… | 1 | Supported | none | High |
| A-04 | These observations establish that EuTe4 forms well-defined domains… | 1 | Supported | none | Medium |
| A-05 | Since SHG is extremely sensitive to inversion-symmetry breaking43,… | 1 | Supported | none | Medium |
| A-06 | The corresponding polarisation vectors (yellow arrows in Fig. 2b)… | 2 | Partially Supported | Minor | Medium |
| A-07 | Polarised-light microscopy and second-harmonic-generation… | 2 | Supported | none | Medium |
| A-08 | We therefore attribute the 90° domain structure in EuTe 4 to the… | 2 | Supported | none | Medium |
| A-09 | the a and b lattice parameters are sufficiently close that it can… | 1 | Supported | none | Medium |
| B-01 | Following indentation (Fig. 3c), a wedge-shaped region nucleates… | 1 | Supported | none | High |
| B-02 | its mean width is ~1 µm and its mean length is ~7 µm, as… | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | Focusing on the domain marked by the yellow arrow in Fig. 3c, we… | 1 | Supported | none | Medium |
| B-04 | Local indentation with a ~1 µm-apex-radius needle reconfigures… | 2 | Partially Supported | Major | Medium |
| B-05 | The write/erase-like contrast change occurred on the timescale of… | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | The maximum change in φ reaches approximately 60°, indicating a… | 2 | Supported | none | Medium |
| B-07 | this large local change strongly suggests that the axis… | 2 | Partially Supported | Major | Medium |
| B-08 | SHG microscopy after indentation shows a clear… | 2 | Cannot Evaluate | Minor | Medium |
| B-09 | Preliminary tests using needles with different apex radii showed… | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | No clear cracks, scratches, or permanent surface deformation were… | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | indicating that the modified optical contrast is not simply a… | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | We also confirmed that similar mechanically induced birefringence… | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | The resulting wedge-like or line-like birefringence contrast was… | 2 | Partially Supported | Minor | Medium |
| C-05 | These crystallographic and scanning-direction dependences provide… | 2 | Unsupported | Minor | Medium |
| C-06 | Similar line-like or wedge-like birefringence contrast changes… | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | the mechanically induced reconfiguration can occur in both CDW-I-… | 2 | Unsupported | Minor | Medium |
| D-01 | Tensile strain along the a axis makes ΔH more negative, changing… | 1 | Supported | none | Medium |
| D-02 | This strain sensitivity provides a possible microscopic basis for… | 2 | Partially Supported | Minor | Medium |
| D-03 | the estimated stress required to strongly destabilize the CDW… | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | The observed reconfiguration may involve both… | 2 | Unsupported | Minor | Medium |
| D-05 | In quasi-two-dimensional rare-earth tritellurides, in-plane… | 1 | Supported | none | High |
| D-06 | Previous studies on polar materials have shown that mechanically… | 1 | Supported | none | Medium |
| D-07 | Recent theoretical and experimental studies have shown that… | 1 | Supported | none | Medium |
| E-01 | These results establish local mechanical-field domain engineering… | 3 | Partially Supported | Major | Medium |
| E-02 | In previous experimental demonstrations, however, built-in… | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi, H., Yoshida, K., Nakano, A. & Ishiwata, S., Enhanced thermopower in a magnetic semiconductor EuTe4 with multiple charge-density-wave instabilities, PRX Energy 4, 033009 (2025) | full_text | confirmed |
| C-002 | Zabalo, A. & Stengel, M., Switching a polar metal via strain gradients, Phys. Rev. Lett. 126, 127601 (2021) | abstract | confirmed |
| C-003 | Peng, W. et al., Flexoelectric polarizing and control of a ferromagnetic metal, Nat. Phys. 20, 450 (2024) | abstract | confirmed |
| C-004 | Park, S. M. et al., Selective control of multiple ferroelectric switching pathways using a trailing flexoelectric field, Nat. Nanotechnol. 13, 366 (2018) | abstract | confirmed |
| C-005 | Lun, Y. et al., Ultralow tip-force driven sizable-area domain manipulation through transverse flexoelectricity, Adv. Mater. 35, 2302320 (2023) | abstract | confirmed |
| C-006 | Liu, H. et al., Reversible flexoelectric domain engineering at the nanoscale in van der Waals ferroelectrics, Nat. Commun. 15, 4556 (2024) | full_text | confirmed |
| C-007 | Straquadine, J. A. W., Ikeda, M. S. & Fisher, I. R., Evidence for realignment of the charge density wave state in ErTe3 and TmTe3 under uniaxial stress via elastocaloric and elastoresistivity measurements, Phys. Rev. X 12, 021046 (2022) | full_text | confirmed |
| C-008 | Liu, Q. et al., Room-temperature non-volatile optical manipulation of polar order in a charge density wave, Nat. Commun. 15, 8937 (2024) | abstract | confirmed |
| C-009 | Venturini, R. et al., Room-temperature memristive switching between charge density wave states, arXiv:2412.13094 (2024) | abstract | confirmed |
| C-010 | Fiebig, M., Pavlov, V. V. & Pisarev, R. V., Second-harmonic generation as a tool for studying electronic and magnetic structures of crystals: review, J. Opt. Soc. Am. B 22, 96 (2005) | metadata | unverified |
| C-011 | Denev, S. A., Lummen, T. T. A., Barnes, E., Kumar, A. & Gopalan, V., Probing ferroelectrics using optical second harmonic generation, J. Am. Ceram. Soc. 94, 2699 (2011) | abstract | confirmed |
| C-012 | Zubko, P., Catalan, G. & Tagantsev, A. K., Flexoelectric effect in solids, Annu. Rev. Mater. Res. 43, 387 (2013) | abstract | confirmed |
| C-013 | Oliver, W. C. & Pharr, G. M., An improved technique for determining hardness and elastic modulus using load and displacement sensing indentation experiments, J. Mater. Res. 7, 1564 (1992) | abstract | confirmed |
| C-014 | Lejaeghere, K. et al., Reproducibility in density functional theory calculations of solids, Science 351, aad3000 (2016) | abstract | confirmed |
| C-015 | Johnson, K. L., Contact Mechanics, Cambridge University Press (1985) | none | unverified |
| C-016 | Kondo, M. et al., Tunable spin-valley coupling in layered polar Dirac metals, Commun. Mater. 2, 49 (2021) | full_text | confirmed |
| C-017 | Lun, Y. et al., Polarization vortices in a ferromagnetic metal via twistronics, Nat. Mater. (2026) | abstract | confirmed |
| C-018 | Shi, C. et al., Domain-dependent strain and stacking in two-dimensional van der Waals ferroelectrics, Nat. Commun. 14, 7168 (2023) | full_text | confirmed |
| C-019 | Wu, D. et al., Layered semiconductor EuTe4 with charge density wave order in square tellurium sheets, Phys. Rev. Mater. 3, 024002 (2019) | metadata | unverified |
| C-020 | Chang, K. et al., Discovery of robust in-plane ferroelectricity in atomic-thick SnTe, Science 353, 274 (2016) | metadata | unverified |
| C-021 | Matsubara, M. et al., Magnetoelectric domain control in multiferroic TbMnO3, Science 348, 1112 (2015) | metadata | unverified |
| C-022 | Wang, B. et al., Mechanically induced ferroelectric switching in BaTiO3 thin films, Acta Mater. 193, 151 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S12, Note 4 and Supplementary Videos 1–2 were not supplied with the arXiv version, and the publisher's supplementary files (static-content.springer.com) could not be opened because the network policy refused the host. Nine claims (B-02, B-05, B-08, B-09, C-01, C-02, C-03, C-06, D-03) are Cannot Evaluate for this reason, and the assessment of B-04, B-07 and E-01 would be stronger or weaker depending on Supp. Figs. S6 and S8.
- The published version of the paper (Commun. Mater. 7, 314 (2026)) was not read; this review is of arXiv v1.
- Of the sources the review relies on, [48], [43], [17] and [39] (C-019 to C-022), the SHG review of Fiebig et al. (C-010) and the contact-mechanics textbook (C-015) were not opened, so the statements that rest only on them stay marked as unverified (the Hertz formulas were recomputed in Phase 7, not taken from the book). The abstracts of C-011 to C-014 were read in Phase 7.
- Values read off figures (Fig. 1b, 1d, 4c) carry reading uncertainties given in the text (about ±10 % on a log axis, ±3° on φ). The Hertz contact estimate uses assumed values (E* = 10–100 GPa, loads 0.1–1000 µN, R = 1 µm; the paper gives none) and a surface-stress scaling used as an order-of-magnitude indication only.
- The literature search for earlier work on tip-induced polar switching in conducting materials was two web searches; it is not a survey.
- No person checked this review.
