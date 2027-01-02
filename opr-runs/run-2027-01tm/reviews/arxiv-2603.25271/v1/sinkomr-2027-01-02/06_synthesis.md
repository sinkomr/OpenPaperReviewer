# Review of "Structural and magnetic phases of topological kagome metal Fe3Sn2 under pressure"

| | |
|---|---|
| Paper | arXiv:2603.25271, v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows Fe3Sn2 under pressure with X-ray diffraction, Fe Kβ emission (XES), Fe K-edge circular dichroism (XMCD) and DFT. The measurements show real changes: the diffraction pattern of the powder changes near 22 GPa, the XES line shape steps between 16 and 21 GPa, and the dichroic signal depends differently on pressure at 300, 100 and 30 K. The interpretation goes further than the data. The central problem is the reading of the weaker 30 K signal as a tilted magnetic state: ambient-pressure Fe3Sn2 is reported to saturate along c at about 1 T, so the 1.3 T measurement should not see a zero-field tilt [C-003, C-004, C-005]. The high-pressure space group, the low-spin state and the DFT explanation are also not established. No finding is rated Critical: every headline claim survives in a narrower form.

**In plain language.** The authors squeezed a magnetic crystal between diamonds and watched its structure and magnetism change. The changes are visible in their data. What the changes mean, in particular whether the tiny atomic magnets tip over at low temperature, is not settled by these measurements.

## 2. What the paper establishes

- A change in the powder diffraction pattern near 22 GPa in 4:1 methanol-ethanol, and rhombohedral lattice parameters and volume below it (A-01 in part, A-03).
- A drop in the XES low-energy satellite between 16 and 21 GPa (B-01). All spectra and difference curves are shown.
- XMCD spectra at three temperatures, all shown, with a large signal at 300 K to 22 GPa, a step near 10 GPa at 100 K, and a weaker, flat signal at 30 K that lasts to about 31–38 GPa (C-09; C-02, C-06 in part).
- Within GGA: a good ambient lattice (D-03), ferromagnetic leading exchange couplings (D-07), growth of the anisotropy energy and of two DM vectors between two volumes (D-09), and a metallic density of states (D-14).
- Also supported: the ambient low-temperature reorientation away from c (C-04), and, on a limited search, that the magnetic side of the transition had not been measured before (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 30 K signal does not show a tilted state (C-05, C-06, C-10)

At 30 K and 0 GPa the plotted moment is 0.90 µB against 1.96 µB at 300 K, measured with 1.3 T along c. Single crystals saturate along c at about 1 T at 2 K, with 2.17 µB/Fe [C-003]; Ms along c is about 2.1 µB/Fe at 5 K [C-004]; films behave alike [C-005]. A zero-field tilt or easy plane (C-04) should therefore be pulled to c by the field. Even a thin platelet with c normal to its face would need only about 1.1 T (my estimate from the constants in [C-003]). Possible reasons for the low value include misalignment, a temperature-dependent K-edge response, a difference of normalisation between runs, or a real difference in these crystals. The paper tests none. The 30 K versus 300 K difference is observed; calling it a tilted phase, and saying pressure stabilises that phase at 100 K, is not established. The two bulk-crystal studies were read as preprints and are on other samples, so confidence is Medium. A field loop at 30 K and 300 K on the loaded crystals near ambient pressure would settle it.

![Plotted moment against pressure at 30, 100 and 300 K](figures/fig3d_moment.png)

*What to look at: the 30 K value at 0 GPa is under half the 300 K value although 1.3 T is applied. From Fig. 3d of Chattopadhyay et al., arXiv:2603.25271v1, CC BY 4.0; cropped.*

#### I-2: The XMCD signal does not give orientation or collinearity by itself (C-01, C-02)

A single-axis K-edge measurement gives a field-induced projection times an edge-dependent factor; absolute values are hard to extract [C-008]. At 300 K a 1.3 T field can align moments that point elsewhere in zero field, and collinearity is not probed. Single spectra are noisy: signal-free windows at 300 K have an rms of about a quarter of the signal (my pixel estimate). Field loops, errors and a stated integration rule would resolve this.

#### I-3: The transition and the control parameter are not shown to be hydrostatic (A-01, E-02)

4:1 methanol-ethanol solidifies near 10.6 GPa at 300 K [C-007], and all tested media develop non-hydrostatic stress on cooling [C-006]. A single-crystal study in helium, not cited, reports no structural transition to about 28 GPa [C-002]. Against this, the 2006 study the paper cites used nitrogen and reports two transitions to 25 GPa [C-001]; its pressures and phases could not be read. The paper's transition is visible in its own data, but whether it belongs to hydrostatically compressed Fe3Sn2 is open. The helium study was read as a preprint. Loadings in helium or neon, with decompression, would decide it.

#### I-4: Low-spin state and coincidence of transitions (B-02, B-03)

The XES normalisation puts 35 GPa at zero by construction; about 80% of the shoulder intensity at 7055 eV remains above 20 GPa. No reference spectrum or moment is given, and a spin value from Kβ needs reference experiments [C-010], so "low spin" is not shown. XES steps at about 20 GPa, XRD near 22.5 GPa, and at 22 GPa the 300 K XMCD still reads 86% of ambient. The offset is attributed to the pressure media, untested; the fitted curves differ by about 4 GPa, not 2 (B-04). XES and XRD on one loading in one medium would settle it.

#### I-5: The DFT does not explain or match the observed behaviour (D-06, D-10, D-11)

The computed moment falls smoothly by 11%, unlike the XES step. D/J rises only from 0.02 to 0.04, a canting of order 1–2°, far from the 60° or so that the moment reduction would need if read as tilt. A larger easy-plane energy favours collinear in-plane order, though it could plausibly raise the reorientation temperature, which is not computed. The ground state of the computed spin model, K1 and K2 against volume, and the high-pressure phase would be needed.

#### I-6: Independent tuning of orientation and moment is not demonstrated (E-03)

The moment was probed by XES only at 300 K, where no orientation change occurs before the moment changes. The one separate change is the 100 K step, where the moment was not measured. XES at 100 and 30 K would test it.

## 4. Minor and cosmetic points

- The Pnma high-pressure phase is a candidate, not an identification (A-04, A-06): composition, positions and enthalpy are not given, only a cell and space group are tested by Le Bail fit, and the R-3m fit said to fail is not shown. The paper says the predicted positions do not reproduce the pattern, and its conclusions claim only a lower-symmetry phase.
- The shaded areas of Fig. 3a–c give a 30 K to 300 K ratio of about 0.5–0.7 (my pixel measurement), against about 0.4 in Fig. 3d. The shading starts below the level of the signal-free parts of the traces, and the integration window, baseline and errors are not stated (C-12). The ordering of the isotherms holds.
- The XMCD does not show the "progressive tilting" of Sec. VI.B: 300 K holds then drops, 30 K is flat, 100 K steps (D-12). Nothing computed or measured makes canting a precursor of the loss of order (D-13).
- The compressed DFT cell is −5% in lattice parameter, about −14% in volume, not −5% in volume (D-01).

![Unit-cell volume against pressure, theory and experiment](figures/fig4a_volume.png)

*What to look at: the computed 21.7 GPa cell is near 419 Å3, against 489 Å3 at ambient. From Fig. 4a of Chattopadhyay et al., arXiv:2603.25271v1, CC BY 4.0; cropped.*

- GGA B0 = 102.8 GPa is not "high fidelity" to the measured 79 ± 5 GPa, which Table I omits (D-04).
- c/a is fixed in the calculation (D-05); Fig. 4 has nothing across the transition (E-01).
- 79 ± 5 GPa in the text, 80 ± 3 GPa in Fig. 1c (A-03).
- The earlier XRD study reports two transitions (A-02).
- XMCD collapse is between 22 and 24 GPa (C-03); the 30 K bound should be stated with its noise (C-07); the low-temperature structural trend is unsupported (C-08); no phase diagram is drawn (C-11).
- J3 falls by 26%, so not all couplings strengthen (D-08).
- The FM versus AFM energies are not shown (D-02).
- Wording: a sentence on Kβ′ is duplicated (Sec. IV); the last section is headed "NEW CONCLUSION".

## 6. References

Ref. 18 supports the confirmation claim in part [C-001]. Ref. 19 characterises media only to 10 GPa [C-006]. Ref. 13 supports field-induced reorientation [C-005]. Ref. 12 supports the spin structure more than the electronic-structure statement [C-009]. Ref. 32 has a published author correction of two grant numbers [C-012]; no finding here depends on it. Two relevant works are not cited: the helium high-pressure study [C-002] and an ambient-pressure reorientation study [C-003].

## 7. Methods

Sound: pressure marker and equation of state below the transition; full display of XES and XMCD spectra; ambient DFT lattice. Gaps: no phase-fit measures; non-hydrostatic media with no pressure uncertainties; no IAD calibration; no XMCD field loops or errors; fixed c/a and rhombohedral-only calculations; no synthesis details or data statement.

## 8. What would settle the open questions

1. XMCD field loops at 30 and 300 K near ambient pressure on the same loading, with released spectra and errors (I-1, I-2). This is the most decisive.
2. XRD in helium or neon on powder and crystal, with decompression (I-3; A-04, A-06).
3. Low-temperature XRD under pressure (C-06, C-08).
4. Calibrated XES at 300, 100 and 30 K, on a loading shared with XRD (I-4, I-6).
5. Structure file and competing fits for the high-pressure phase (A-04, A-06).
6. Relaxed c/a, spin-model ground state and K1, K2 against volume (I-5).

No finding is Critical. Items 1 and 2 would resolve the most Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Structural transition | established in part |
| B-01: Moment reduction in XES | established |
| B-02: High-spin to low-spin | established in part |
| B-03: Coincidence with the structural transition | established in part |
| C-02: 300 K collinear phase along c | established in part |
| C-06: Low-temperature tilted phase stable to higher pressure | established in part |
| C-10: Pressure stabilises the low-temperature phase at 100 K | established in part |
| D-07: Exchange remains ferromagnetic | established |
| D-09: SOC anisotropy and DMI enhanced | established |
| D-10: Favouring non-collinearity | established in part |
| D-11: DFT explains the tilted phase | established in part |
| E-02: Hydrostatic pressure as control parameter | established in part |
| E-03: Independent tuning of orientation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structural transition | 2 | Partially Supported | Major | Medium |
| A-02 | Agreement with earlier XRD | 1 | Partially Supported | Minor | Medium |
| A-03 | Bulk modulus | 1 | Partially Supported | Minor | High |
| A-04 | Pnma candidate | 2 | Cannot Evaluate | Minor | High |
| A-05 | Quality of Pnma Le Bail fit | 1 | Partially Supported | Minor | High |
| A-06 | Pnma as the high-pressure symmetry | 2 | Unsupported | Minor | High |
| B-01 | Moment reduction in XES | 2 | Supported | none | Medium |
| B-02 | High-spin to low-spin | 2 | Partially Supported | Major | Medium |
| B-03 | Coincidence with the structural transition | 2 | Partially Supported | Major | Medium |
| B-04 | Cause of the XES–XMCD offset | 2 | Unsupported | Minor | High |
| C-01 | What XMCD measures | 2 | Partially Supported | Major | High |
| C-02 | 300 K collinear phase along c | 2 | Partially Supported | Major | Medium |
| C-03 | Sharp collapse near 20 GPa | 1 | Partially Supported | Minor | High |
| C-04 | Ambient low-temperature tilt | 1 | Supported | none | High |
| C-05 | Tilt causes the reduced 30 K signal | 2 | Contradicted | Major | Medium |
| C-06 | Low-temperature tilted phase stable to higher pressure | 2 | Partially Supported | Major | Medium |
| C-07 | Signal persists to at least 33–39 GPa | 2 | Partially Supported | Minor | High |
| C-08 | Low-temperature structural robustness | 2 | Unsupported | Minor | High |
| C-09 | 100 K step near 10 GPa | 2 | Supported | none | Medium |
| C-10 | Pressure stabilises the low-temperature phase at 100 K | 2 | Partially Supported | Major | Medium |
| C-11 | Phase diagram | 2 | Partially Supported | Minor | High |
| C-12 | Conversion of dichroic area to moment | 1 | Partially Supported | Minor | Medium |
| D-01 | Volume range in DFT | 1 | Contradicted | Minor | High |
| D-02 | Ferromagnetism favoured | 1 | Cannot Evaluate | Minor | High |
| D-03 | GGA ambient lattice | 1 | Supported | none | High |
| D-04 | Compressibility | 1 | Contradicted | Minor | High |
| D-05 | a(p) and c(p) | 1 | Partially Supported | Minor | High |
| D-06 | DFT moment agrees with XES | 2 | Contradicted | Major | High |
| D-07 | Exchange remains ferromagnetic | 1 | Supported | none | Medium |
| D-08 | Exchange strengthens | 1 | Contradicted | Minor | High |
| D-09 | SOC anisotropy and DMI enhanced | 2 | Supported | none | Medium |
| D-10 | Favouring non-collinearity | 2 | Partially Supported | Major | Medium |
| D-11 | DFT explains the tilted phase | 2 | Partially Supported | Major | Medium |
| D-12 | Progressive tilting seen by XMCD | 2 | Contradicted | Minor | High |
| D-13 | Canting precedes loss of order | 2 | Unsupported | Minor | High |
| D-14 | Metallic under pressure | 1 | Supported | none | High |
| E-01 | Theory matches experiment across the transition | 1 | Contradicted | Minor | High |
| E-02 | Hydrostatic pressure as control parameter | 2 | Partially Supported | Major | Medium |
| E-03 | Independent tuning of orientation | 2 | Partially Supported | Major | Medium |
| E-04 | Novelty | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Giefers, M. Nicol, High pressure X-ray diffraction study of all Fe–Sn intermetallic compounds and one Fe–Sn solid solution, J. Alloys Compd. 422, 132 (2006) | abstract | confirmed |
| C-002 | M. V. Gonçalves-Faria et al., High-pressure modulation of breathing kagome lattice: Cascade of Lifshitz transitions and evolution of the electronic structure, arXiv:2502.02123 (2025) | full_text | confirmed |
| C-003 | Prodan et al., Easy-cone state mediating the spin reorientation in topological kagome magnet Fe3Sn2, arXiv:2502.03239 (2025) | full_text | confirmed |
| C-004 | Q. Wang, S. Sun, X. Zhang, F. Pang, H. Lei, Anomalous Hall effect in a ferromagnetic Fe3Sn2 single crystal with a geometrically frustrated Fe bilayer kagome lattice, Phys. Rev. B 94, 075135 (2016) | full_text | confirmed |
| C-005 | Z. Ren et al., Plethora of tunable Weyl fermions in kagome magnet Fe3Sn2 thin films, npj Quantum Materials 7, 109 (2022) | full_text | confirmed |
| C-006 | N. Tateiwa, Y. Haga, Evaluations of pressure-transmitting media for cryogenic experiments with diamond anvil cell, Rev. Sci. Instrum. 80, 123901 (2009) | full_text | confirmed |
| C-007 | M. S. Torikachvili, S. K. Kim, E. Colombier, S. L. Bud'ko, P. C. Canfield, Solidification and loss of hydrostaticity in liquid media used for pressure measurements, Rev. Sci. Instrum. 86, 123904 (2015) | full_text | confirmed |
| C-008 | O. Mathon, F. Baudelet, J.-P. Itié, S. Pasternak, A. Polian, S. Pascarelli, XMCD under pressure at the Fe K edge on the energy-dispersive beamline of the ESRF, J. Synchrotron Rad. 11, 423 (2004) | full_text | confirmed |
| C-009 | L. A. Fenner, A. A. Dee, A. S. Wills, Non-collinearity and spin frustration in the itinerant kagome ferromagnet Fe3Sn2, J. Phys.: Condens. Matter 21, 452202 (2009) | full_text | confirmed |
| C-010 | G. Vankó et al., Probing the 3d spin momentum with X-ray emission spectroscopy: the case of molecular-spin transitions, J. Phys. Chem. B 110, 11647 (2006) | abstract | confirmed |
| C-011 | B. H. Toby, R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21, 67 (2006) | abstract | confirmed |
| C-012 | R. Lou et al., Author Correction: Orbital-selective effect of spin reorientation on the Dirac fermions in a non-charge-ordered kagome ferromagnet Fe3Ge, Nat. Commun. 15, 10655 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Preprint v1 was reviewed; the version behind the related DOI was not opened.
- Ref. 18 was read only as an abstract; its transition pressures and phases are unknown to this review.
- C-002 to C-009 were read as arXiv versions. The 10.6 GPa solidification value is second-hand through C-007.
- C-010 was read only as an abstract; a repository copy listed for it could not be reached from this session.
- No raw data are available. Values read from figures carry the stated reading uncertainties; the Fig. 3 area ratio, baseline and noise estimates come from pixel analysis of the published image and are approximate.
- The Pnma structure could not be examined.
- The search for uncited and prior work was limited.
