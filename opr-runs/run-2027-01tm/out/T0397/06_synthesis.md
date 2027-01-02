# Review of "Peierls Transition and Magnetism in a Dirac Semimetal: CaMnBi2"

| | |
|---|---|
| Paper | arXiv:2511.03721v2 (journal reference Phys. Rev. X 16, 041046; published text not compared) |
| Notices on the paper | none found (arXiv listing and Crossref record, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that single-crystal CaMnBi2 undergoes a transition near 46 K, at the resistivity anomaly, into a c-doubled orthorhombic structure, that the antiferromagnetism barely changes, that the proposed 10° spin canting is absent, and that the distortion is a Peierls zigzag of the Bi square net. The transition itself is well shown: half-integer peaks and a small orthorhombic splitting appear in three kinds of measurement and are absent above T*, and a 10° uniform canting is excluded. The Peierls reading is much less secure than the abstract and title say. The choice of the Bi-zigzag model over a Mn-dimerized one rests on small differences in fit quality that go both ways, the Bi displacement is the smaller part of the distortion and is poorly determined, and the paper's own DFT, done without spin-orbit coupling, finds no instability. The stated canting limit of 2° for CaMnBi2 comes from a Na-doped crystal; the parent data reach about 5° at best.

**In plain language.** Cooling this crystal below about 46 K makes its atoms shift very slightly into a new repeating pattern, and the evidence for that is good. The paper says this happens because of the material's unusual electrons, in one particular layer. That explanation is plausible but has not been demonstrated. A limit the paper quotes on how far the magnetic moments tilt is also tighter than its data for this material allow.

## 2. What the paper establishes

- A transition at the resistive anomaly with a superlattice at half-integer L, seen with unpolarized neutrons, polarized neutrons and x-rays, absent above T* (A-01, C-01, C-04).
- In-plane atomic displacements, an orthorhombic splitting of about 2×10⁻⁴, and a Pcmn cell doubled along c; the tetragonal model is clearly rejected (C-02, C-03, C-07, D-01).
- A magnetic as well as a nuclear part of the superlattice intensity, identified by polarization analysis (C-06), and little change of the antiferromagnetism at T* (B-09).
- Smooth, continuous order parameters consistent with one primary order parameter (C-08, C-09).
- Antiferromagnetic order near 270 K with c-axis moments (B-01, B-02), and exclusion of the 10° uniform canting proposed earlier (see B-07). For the x = 0.05 Na-doped crystal, canting above about 2° is disfavoured (B-05).
- Methods done well: independent probes with a null above the transition, polarized-neutron separation of scattering channels, a study of the exponent fit window, and open statements that several refined parameters are poorly constrained.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The canting limit quoted for CaMnBi2 is not what its data give (B-03, B-04, B-07)

The abstract, introduction and conclusions give ≲2°. Sec. IV C gives ≲3° for the parent compound, and 2° is the limit for the x = 0.05 Na-doped crystal (App. A). The parent data do not reach 3° either. This is a calculation from Fig. 4b: the 10° curve is about 2.24 units above the fit, intensity scales as sin²α, so 3° gives about 0.20 units. The points scatter with a standard deviation of about 0.43-0.49, giving a standard error of about 0.21 on a step between the 8 points below 46 K and the 11 above. The observed step is +0.08 ± 0.21, so the upper limit at two standard errors is about 5°, or about 7° if the background slope is fitted together with the step. This assumes Gaussian scatter, a linear background and the paper's model curves. The conclusion that the anomalies "do not originate from spin canting or weak ferromagnetism" therefore holds for the ~10° proposal, not for canting of a few degrees, and c-staggered canting is not bounded at all.

![Integrated (0,0,2) intensity against temperature with calculated canting curves](figures/fig4b_canting.png)

*What to look at: the spread of the points compared with the gap between the gray fit and the 5° (magenta) curve. A 3° curve would lie well inside the spread. From Fig. 4(b) of A. Sapkota et al., arXiv:2511.03721v2; cropped to panel (b); reproduced for comment.*

#### I-2: The Bi zigzag is a modestly preferred model, not a determined structure (D-02, D-04, D-07)

Sec. IV H says the polarized refinements "consistently yield slightly lower χ2 values for the Z5− model". Two of them favour Z5+ (NSF-only 1.999 against 1.995, Table VII; NSF+SF 3.87 against 3.85, Fig. 18b). The combined fits favour Z5−, mainly through the spin-flip channel, with no intensity uncertainties to say how significantly (D-03). In Z5−, the shifts from Table II are Ca 0.092 Å, Bi2 0.040 Å, Bi1 0.016 Å and Mn 0.015 Å, and the Bi1 coordinate has several nearly equal minima between 0.2465 and 0.258, an interval containing the undistorted 0.25. A further argument, that Z5+ would need two coupled order parameters and so a first-order transition, is not demonstrated: no free energy is given, and the paper's Table V allows a continuous Z5+ lattice transition. Resolving this needs a single-crystal x-ray (or neutron) refinement with many superlattice reflections and a fit with Bi1 held at 0.25 for comparison.

#### I-3: The Peierls, Dirac-electron-driven origin is consistent with the data but not shown (D-05, F-01, E-02, E-05)

Diffraction gives positions; no electronic spectrum or phonon is measured. The DFT finds the undistorted structure lowest in every case. The paper attributes this to an energy gain within the DFT uncertainty, but the calculations show a cost, and no uncertainty is estimated. The calculations omit spin-orbit coupling. Lee et al. (ref. 44, read as arXiv:1301.1087) report that SOC opens a gap of order 0.05 eV at the CaMnBi2 Dirac points and that a soft chain-type mode present without SOC disappears with it (stated in the text, with no phonon spectrum shown). That result bears directly on the proposed mechanism and on the computed gap in Fig. 11, and the paper does not discuss it. It is a theory result, and the observed distortion shows that something stabilizes it, so it does not rule the mechanism out. A lattice transition can also arise from momentum-dependent electron-phonon coupling without a Peierls (nesting) origin (Johannes and Mazin, arXiv:0708.1744). The paper's conclusions section itself words the result as "consistent with" such an instability; the abstract and title go further. Phonon softening, a gap tracked across T*, DFT with SOC and the structure's dependence on Na doping would decide it.

## 4. Minor and cosmetic points

- A-02: occupancies support stoichiometry to about 5%, not 1.4%.
- B-06: the x = 0.09 data mentioned are not shown.
- B-10: the 50 K and 5 K moments compared come from different fits; one model gives 3.68(5) and 3.72(7) µB. Across fits the 5 K value runs from 3.72 to 4.23 µB.
- B-11: µx/µz = 0.062/3.97 is 0.9°, not 1.2°.
- C-05: SF and NSF superlattice intensities differ by about 4.5 at (1,0,0.5), not "within a factor of ∼3".
- C-10, F-08: effective exponents fitted far from Tc cannot fix 2D Ising behaviour; the order parameter has two components, and XY with fourfold anisotropy is the natural class to compare. "Rare two-dimensional Peierls" depends on I-3.
- D-03: preference for Z5− in combined fits is small.
- D-06: "minimum and maximum displacements are reliably determined" is shown by no χ² profile.
- D-08: Z5+ with 0.9° canting does give magnetic superlattice intensity of the observed size.
- D-09: c = 21.158 Å in Tables II and XI against 21.968 Å elsewhere.
- E-04: the experimental dimerization is about 0.02 Å, not ∼10⁻³ Å, so the "artificially increased" 0.015 Å is about the real size.
- E-06: a DOS change does not reproduce the optical gapping.
- E-07: SCAN results are not shown. Fig. 22a's axis should be meV, not eV.
- F-02, F-03: ref. 28 is about CaMnSb2 and ref. 7 about SrMnBi2; neither supports the sentence citing it.
- F-05: the Fermi-level explanation for other samples is untested.
- F-06: T* rises about 1.5-1.6 times at x = 0.05 (Sec. II; ref. 23, Fig. 2); the paper's factor near two corresponds to its x = 0.09 value.
- F-07: the YbMnSb2 distortion is several times, not 50%, larger (0.31% orthorhombicity against about 0.04%).
- Not cited: a 2016 transport study of CaMnBi2 (arXiv:1609.04003) that stated, on the strength of the diffraction in ref. 17, that the 50 K anomaly does not come from a change of the average structure. The ref. 17 crystals showed no such anomaly.

## 6. References

Of the nine references examined one by one in Phase 4, refs. 13, 17, 23 and 52 support their use; refs. 35 and 59 support it in part; ref. 44 supports the cited statement and also reports the SOC result above; refs. 7 and 28 do not support the sentences that cite them. Ref. 12 was confirmed as a record only and remains unverified; refs. 21, 22 and 47 were also opened, in full or in abstract.

## 7. Methods

Diffraction across the transition with three instruments and polarization analysis is sound. Gaps: canting limits read against model curves rather than fitted (Topic 3); refinements on few reflections without intensity uncertainties, with parameters that differ between fits (Topic 4); DFT without SOC (Topic 6); no deposited data or refinement files (Topic 7). Exponents are treated as phenomenological, with a window study (Topic 5). Composition is known to about 5% (Topic 1).

## 8. What would settle the open questions

1. Single-crystal synchrotron x-ray refinement of the low-temperature cell, including a comparison with Bi1 fixed at 0.25 (smallest set for I-2).
2. DFT with SOC: phonons at the Z point and bands at the refined amplitude (with item 3, smallest set for I-3).
3. Phonon or diffuse scattering above T* and a gap measurement (ARPES or optics) across T*.
4. A free-parameter canting fit with errors inflated to the scatter, or longer counting (I-1).
5. Structure versus Na doping, and composition and Hall density of the measured crystals.
6. Deposited reflection lists with uncertainties, CIFs and refinement inputs.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: coupled structural/magnetic transition at 46 K | established |
| C-07: orthorhombic phase, c doubled | established |
| B-09: minimal impact on magnetism | established |
| C-08: continuous second-order transition | established |
| C-09: single primary order parameter | established |
| B-04: no uniform canting above 2° | established in part |
| B-07: anomalies not from canting or weak ferromagnetism | established in part |
| D-04: refined pattern is a Bi zigzag BOW | established in part |
| D-05: direct diffraction evidence for a Peierls instability | established in part |
| F-01: intrinsic Dirac-electron-driven Peierls transition | established in part |

"Established" for C-07, C-08 and C-09 is with medium confidence: the space group rests on symmetry analysis, and no hysteresis test was shown.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bulk anomaly temperature | 1 | Supported | none | High |
| A-02 | stoichiometry | 1 | Partially Supported | Minor | High |
| B-01 | Néel transition | 1 | Supported | none | High |
| B-02 | moments along c | 1 | Supported | none | High |
| B-03 | 3° detectability | 2 | Unsupported | Major | Medium |
| B-04 | abstract canting limit | 2 | Partially Supported | Major | High |
| B-05 | Na-doped limit | 2 | Supported | none | Medium |
| B-06 | x = 0.09 measurement | 1 | Cannot Evaluate | Minor | High |
| B-07 | anomalies not from canting | 2 | Partially Supported | Major | Medium |
| B-08 | staggered moments preserve TRS | 1 | Supported | none | Medium |
| B-09 | minimal impact on magnetism | 2 | Supported | none | Medium |
| B-10 | moment values and temperature trend | 1 | Partially Supported | Minor | High |
| B-11 | canting angle for Z5+ | 1 | Contradicted | Cosmetic | High |
| C-01 | superlattice appears below T* | 2 | Supported | none | High |
| C-02 | in-plane displacements | 2 | Supported | none | Medium |
| C-03 | orthorhombic splitting | 2 | Supported | none | High |
| C-04 | coupled transition at 46 K | 2 | Supported | none | High |
| C-05 | SF and NSF intensities comparable | 1 | Contradicted | Minor | High |
| C-06 | magnetic component of superlattice | 2 | Supported | none | Medium |
| C-07 | orthorhombic Pcmn with c doubling | 2 | Supported | none | Medium |
| C-08 | continuous transition | 2 | Supported | none | Medium |
| C-09 | single primary order parameter | 2 | Supported | none | Medium |
| C-10 | exponent implies quasi-2D | 2 | Partially Supported | Minor | Medium |
| C-11 | distortion size against Fe pnictides | 1 | Supported | none | High |
| D-01 | tetragonal model rejected | 2 | Supported | none | High |
| D-02 | consistent preference for Z5− | 2 | Contradicted | Major | High |
| D-03 | combined fits prefer Z5− | 2 | Partially Supported | Minor | Medium |
| D-04 | refined pattern is a Bi zigzag BOW | 2 | Partially Supported | Major | High |
| D-05 | direct diffraction evidence for Peierls | 3 | Partially Supported | Major | High |
| D-06 | displacement bounds reliable | 1 | Unsupported | Minor | High |
| D-07 | Z5+ implies first order | 2 | Unsupported | Major | Medium |
| D-08 | Z5+ cannot give the magnetic peaks | 2 | Unsupported | Minor | High |
| D-09 | Table II lattice parameters | 1 | Contradicted | Minor | High |
| E-01 | DFT finds no distorted minimum | 2 | Supported | none | Medium |
| E-02 | energy gain within DFT uncertainty | 2 | Unsupported | Major | Medium |
| E-03 | Z5− lower than Z5+ in DFT | 2 | Supported | none | Medium |
| E-04 | experimental dimerization ~10^-3 Å | 1 | Contradicted | Minor | High |
| E-05 | Peierls gap in band structure | 2 | Partially Supported | Major | Medium |
| E-06 | optical gapping reproduced by DFT | 2 | Partially Supported | Minor | Medium |
| E-07 | SCAN agrees | 1 | Cannot Evaluate | Minor | High |
| F-01 | intrinsic Dirac-electron-driven Peierls | 3 | Partially Supported | Major | Medium |
| F-02 | no distortion previously in CaMnBi2 | 1 | Partially Supported | Cosmetic | High |
| F-03 | anomaly attributed to canting | 1 | Partially Supported | Cosmetic | High |
| F-04 | Hoffmann predicted the instability | 1 | Supported | none | Medium |
| F-05 | Fermi level explains absence | 2 | Unsupported | Minor | High |
| F-06 | T* nearly doubles at x = 0.05 | 1 | Contradicted | Cosmetic | High |
| F-07 | YbMnSb2 distortion 50% larger | 1 | Contradicted | Minor | Medium |
| F-08 | rare realization | 3 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Wang et al., SrMnBi2 (ref. 7) | full_text | confirmed |
| C-002 | Lee et al. (ref. 44) | full_text | confirmed |
| C-003 | He et al., CaMnSb2 (ref. 28) | abstract | confirmed |
| C-004 | Bhoi et al. (ref. 35) | full_text | confirmed |
| C-005 | Yang et al. (ref. 23) | full_text | confirmed |
| C-006 | K. Wang et al., CaMnBi2 (ref. 21) | full_text | confirmed |
| C-007 | Guo et al. (ref. 17) | full_text | confirmed |
| C-008 | Nandi et al. (ref. 52) | full_text | confirmed |
| C-009 | Papoian and Hoffmann (ref. 13) | abstract | confirmed |
| C-010 | Zachar and Zaliznyak (ref. 59) | full_text | confirmed |
| C-011 | Taroni, Bramwell and Holdsworth | full_text | confirmed |
| C-012 | Johannes and Mazin | full_text | confirmed |
| C-013 | A. Wang et al., interlayer transport | full_text | corrected |
| C-014 | Corasaniti et al. (ref. 47) | abstract | confirmed |
| C-015 | He, Wang and Chen (ref. 22) | abstract | confirmed |
| C-016 | Moon, Riste and Koehler | abstract | confirmed |
| C-017 | Tremel and Hoffmann (ref. 12) | metadata | unverified |

## Appendix C: Limits of this review

- The published PRX text could not be opened (HTTP 403); only arXiv v2 was reviewed.
- Refs. 12 and 22 were not read in full (no open copy found); refs. 28, 13 and 47 were read as abstracts. Refs. 23, 35, 44 and others were read as preprints or accepted manuscripts, so F-07 in particular could differ against published values.
- Core checklist sources and most background references were not opened; background records were only matched.
- Raw diffraction data, reflection lists for HB-3A and refinement files are not available; no refinement or DFT was rerun.
- The canting estimate in I-1 rests on coordinates taken from a figure, not on the authors' data files.
