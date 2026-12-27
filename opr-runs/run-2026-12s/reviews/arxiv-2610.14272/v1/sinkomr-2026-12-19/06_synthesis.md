# Review of "Establishing the role of thickness in LaOBr; an alternative gate dielectric for vdW heterostructures"

| | |
|---|---|
| Paper | arXiv:2610.14272v1 (9 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6); Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: five outside sources were opened in full text (C-001 to C-005; C-004 and C-005 were corrected in Phase 7); the remaining cited sources (C-006 to C-018) were confirmed only at record level or not reached (Appendix B).

## 1. Summary

The paper studies exfoliated LaOBr as a top-gate dielectric on graphene in 18 devices of 11–83 nm at 1.5 K. It reports that the leakage-onset and breakdown fields fall with thickness, that the effective dielectric constant from dual-gate capacitance rises from 5.9 to 10.6 with thickness, and that a dead-layer fit gives ε_bulk = 12.2, "in agreement with" a DFT value of 12.5. It then claims that LaOBr combines hBN-like breakdown fields with 2–3 times larger ε, and that it beats hBN in ε×E_LC. The measured trends (Figs. 2d, 3c) are clear and the capacitance method is standard, and the data agree with an earlier measurement of ε ≈ 9 on 46–56 nm flakes. What is not established: that the thickness dependence of ε_eff is an intrinsic dead-layer effect (the fit only shows a thickness-independent series layer of ≈ 1.6–1.9 nm), and the size of the advantage over hBN in ε×E_LC, since the hBN devices of Fig. 4b are not described. Two further points are caveats that leave the conclusions standing: ε_bulk = 12.2 is reproduced (≈ 12 ± 1.5 from my reconstruction of the plot, resting on three thick devices, with no uncertainty given), and the claim of breakdown "comparable to hBN" holds against the thickness-matched hBN value (≈ 1.03 V/nm, 0.7–1.4 times) but not against the mean of the three hBN points in Fig. 4a. The most important reason is that the key comparison with hBN lacks the documentation needed to carry the abstract's numbers.

**In plain language.** The authors made capacitors from thin flakes of a crystal called LaOBr and measured how well they insulate and how much charge they can hold. Thicker flakes hold more charge per volt than thin ones but break down at lower fields; this is clearly seen. They explain the thickness effect with a thin "dead" layer at the surfaces and extrapolate the capacitance of an infinitely thick flake. That extrapolation fits what they measured, but the data cannot tell whether the layer is a property of the crystal or just residue from the transfer process. The comparison with the standard insulator, boron nitride, is promising but incompletely documented.

## 2. What the paper establishes

- Context from earlier work is accurately cited: gap 5.3 eV (A-02), DFT ε = 12.5 (A-03), earlier demonstration of LaOBr as a dielectric (A-01), and hBN ε of about 3–4 (A-04; calculated static out-of-plane 3.3–3.8 [C-005]).
- LaOBr flakes of many thicknesses can be exfoliated and the B1g Raman mode (330 cm-1) is clean and does not shift with thickness (B-01, B-03, B-05).
- In 18 graphene/LaOBr/metal devices, E_LC and E_BD fall with thickness from 11 to ≈ 45 nm and are roughly constant above that, with scatter (C-03); one device shows a floor-level leakage, a rise and a divergence (C-02).
- The Dirac-point slope method (D-01, correct and standard) gives ε_eff increasing from ≈ 6–7.5 at 18–35 nm to ≈ 9–10.6 at 63–83 nm (D-02), always above hBN's 3–4 (D-07). The earlier ε ≈ 9 on 46–56 nm flakes [C-001] lies on this curve.
- Eq. (3) follows correctly from series capacitors (D-05); the charge-density reading of ε×E_LC is correct (E-05).
- ε_bulk ≈ 12, reproduced from the plot at 12.1 and consistent with the DFT 12.5, though with no stated uncertainty and an extrapolation from three thick devices (D-04, Supported in Phase 7).
- Against the thickness-matched hBN breakdown field (41 nm, ≈ 1.03 V/nm) LaOBr's E_BD is 0.7–1.4 times hBN's while ε_eff is 1.7–3.0 times larger (E-03, Supported in Phase 7).
- LaOBr is a promising high-κ layered dielectric on this evidence (F-01).

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

Two findings are Major after the Phase 7 re-rating (three other Phase 3 Major findings were lowered; see 07_verification.md and Section 4).

#### I-1: The dead-layer interpretation is not tested (D-03)

The data are a straight line of t/ε_eff against t with an intercept D ≈ 1.6–1.9 nm (read from the plotted fit and from my fit of the points; the paper never states D). Any series layer that does not depend on t gives this line: transfer residue, adsorbates or gaps at the graphene/LaOBr interface, damage under the evaporated gate, or a thickness offset in AFM. For ε_i = 1 the layers must total 1.7–2.1 nm, and for ε_i = 5 about 14–16 nm, larger than van der Waals gaps (≈ 0.3 nm each). The paper defines the dead layer phenomenologically (p. 5), so an extrinsic interface layer is still an "interfacial dead-layer" in its words; what is not shown is that the layer is the intrinsic effect of the cited theory. That theory [C-003] describes an intrinsic dead layer in cubic SrTiO3 between identical metal electrodes at 2.7 nm; here the crystal is tetragonal and layered, one electrode is graphene, and the films are 11–83 nm. Stengel and Spaldin and Huang et al. could not be opened (C-006, C-007). "A direct consequence of the dead-layer effect" and the abstract's "interfacial dead-layers cause" are therefore narrowed to "a thickness-independent series contribution of ≈ 1.6–1.9 nm reduces ε_eff". Resolving it: ε_eff for devices with a deliberately varied interface (second transfer route, hBN spacer of known thickness), or cross-section TEM of the interfaces.

#### I-2: The size of the advantage over hBN is not fixed (E-06; E-04)

In Fig. 4b the hBN devices are described by one sentence, and their ε is an assumed literature band while LaOBr's is measured (an assumption that favours hBN, so it does not inflate the gap). The plotted LaOBr values exceed the plotted hBN values at every thickness from 18 to 83 nm, by 2.4–10 times at matched thickness but only 1.25–1.8 times best to best, since thin hBN reaches ε×E_LC ≈ 4.3 at ≈ 4 nm and LaOBr has no ε below 18 nm. The direction is shown; the stack, temperature, thickness method, E_LC criterion and device count of the hBN devices are not given, so its size cannot be audited. Resolving it: documented hBN devices with ε_eff from the same capacitance method, and LaOBr devices below 18 nm.

## 4. Minor and cosmetic points

- B-02: only the 330 cm-1 Raman peak is clearly above noise in Fig. 1d; the flake thickness is not given. B-04: constancy of one mode does not confirm the crystal structure.
- D-04 (lowered from Major in Phase 7): ε_bulk = 12.2 has no uncertainty and is an extrapolation from three devices at 63–83 nm (my fit: 12.1, 1σ 11.3–12.9, bootstrap 95 % 9.8–13.9, 8.7 from the 8 points below 50 nm, 13.2 if weighted by the plotted bars); the reported value stands within about ±1.5.
- E-03 (lowered from Major in Phase 7): the three hBN E_BD values in Fig. 4a coincide with those of [C-004] at 4.6, 11.5 and 41.3 nm; the paper does not give the thicknesses. Against the 41 nm value (≈ 1.03 V/nm) LaOBr's E_BD is 0.7–1.4 times hBN's; against the mean (1.25) 0.6 times at ε ≈ 3 times hBN's. The data sets differ in temperature (1.5 K against room temperature) and electrodes, and no hBN above 41 nm is shown.
- F-02 (lowered from Major in Phase 7): "full compatibility with van der Waals heterostructures" is not tested here; the paper rests it on this work together with [14, 15], and [15] shows a MoS2 transistor with LaOBr as gate dielectric [C-001].
- B-06 and F-05: speculative statements (moiré route; "direct knob" for screening) with no data.
- C-04: the volume-scaling reading of E_BD is not tested; E_BD is flat above ≈ 45 nm and no device areas or Weibull statistics are given. C-05: the rule that colours the three regimes in Fig. 2c is not given. C-06: "low leakage" is not quantified (floor of one device, no area).
- D-06: Eq. (4) has t where the source model [C-003] has half the thickness; l = 4.5 nm is 15–30 times the source's value for SrTiO3; k and l are two-parameter fits to the same points as Eq. (3).
- E-04: the hBN devices in Fig. 4b are undocumented and use an assumed ε. F-03: "concrete proof" of compatibility with standard fabrication. F-04: "indispensable" is a generalisation from one material.
- Cosmetic: E-02, Al2O3 "ε ≈ 0.5" in the text against ≈ 8.5 in Fig. 4a; the 428 cm-1 mode is labelled Eg² here and Eg³ in the source; references [5] and [8] are the same entry; "hense", "antisymetric", "out-of-place", "materias"; hBN ε is given as 2–4, 2.1–3.2 and ≈ 3.5 in different places; the abstract's "6 to 11" against "5.9 to 10.6".
- The paper does not compare its ε with the earlier measured ε ≈ 9 and E_BD ≈ 0.8 V/nm in [C-001], which agree with it; no data or code availability statement; only 11 of 18 devices have ε_eff.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened in full text: [15] Söll et al. (supports; earlier measured ε ≈ 9, E_BD ≈ 0.8 V/nm; the arXiv version was read), [22] Osanloo et al. (supports the DFT 12.5), [28] Majdoub et al. (supports in part: a different system and regime, thickness convention differs from Eq. 4; the arXiv version was read), [33] Wang et al. (supports; hBN E_BD falls with thickness at room temperature: 15.1, 11.0, 10.4 MV/cm at 4.6, 11.5, 41.3 nm), [10] Laturia et al. (calculated static out-of-plane hBN ε 3.29 monolayer to 3.76 bulk; corrected in Phase 7 from 3.0–3.8). Not opened (paywalled or not found): [30] Stengel and Spaldin, [31] Huang et al., [32] McPherson et al., [25]–[27], [24], [11]–[13]; their records match (Crossref/arXiv record check; [25] and [24] were found only in Phase 7 by a bibliographic search, after Phase 1 had not found them).

## 7. Methods

Sound: the Dirac-slope capacitance method and Eq. (3); the Raman calibration; a clear thickness trend in E_LC and E_BD over 18 devices; internal consistency between Figs. 2d, 3c and 4b where devices can be matched. Gaps: thickness and ε uncertainty budget, fit uncertainties, E_LC and E_BD criteria and device areas, the hBN comparison, selection of the 11 of 18 devices, and availability of data (Phase 5, Topics 1–7).

## 8. What would settle the open questions

Most decisive first; the first two resolve the Major findings.

1. A Methods entry and data for the hBN devices of Fig. 4b, hBN ε_eff by the same method (I-2), and the hBN thicknesses in Fig. 4a, with thickness-matched hBN E_BD up to 83 nm (E-03).
2. An interface-controlled series of devices, or cross-section TEM, to test whether D is intrinsic (I-1).
3. Fit uncertainty of ε_bulk and D, weighting, and the fit-range test (D-04).
4. A heterostructure characterisation of graphene under LaOBr (F-02).
5. Device table (thickness, area, ε_eff, E_LC, E_BD) and the numerical criteria for E_LC and E_BD, with E_BD distributions.
6. A comparison with the earlier ε ≈ 9 and E_BD ≈ 0.8 V/nm [15], and a data availability statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: leakage-onset and breakdown fields decrease systematically with thickness | established |
| D-02: ε_eff rises from 5.9 to 10.6 with thickness | established |
| D-03: interfacial dead layers cause the thickness dependence | established in part |
| D-04: ε_bulk = 12.2, in agreement with theory | established (no uncertainty stated) |
| E-03: breakdown comparable to hBN with ε 2 to 3 times larger | established (against thickness-matched hBN) |
| E-06: the advantage over hBN is confirmed | established in part |
| F-01: LaOBr is a promising dielectric for integration | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior work established LaOBr as a potential dielectric | 1 | Supported | none | High |
| A-02 | Gap 5.3 eV | 1 | Supported | none | High |
| A-03 | DFT ε = 12.5 | 1 | Supported | none | High |
| A-04 | hBN ε reported 2–4 | 1 | Supported | none | Medium |
| B-01 | Thickness a few nm to 160 nm | 1 | Supported | none | High |
| B-02 | Four Raman peaks, B1g at 330 | 1 | Partially Supported | Minor | Medium |
| B-03 | Raman position and FWHM independent of thickness | 1 | Supported | none | Medium |
| B-04 | Tetragonal structure preserved | 1 | Partially Supported | Minor | Medium |
| B-05 | Raman intensity rises with thickness | 1 | Supported | none | High |
| B-06 | Symmetry mismatch as a moiré route | 1 | Unsupported | Minor | Medium |
| C-01 | 18 devices, 11–83 nm | 1 | Supported | none | Medium |
| C-02 | Leakage floor, rise, divergence | 1 | Supported | none | Medium |
| C-03 | E_LC and E_BD decrease with thickness | 2 | Supported | none | Medium |
| C-04 | Defect-mediated, volume-scaling breakdown | 2 | Partially Supported | Minor | Medium |
| C-05 | Three leakage regimes | 1 | Partially Supported | Minor | Medium |
| C-06 | Low leakage current | 1 | Partially Supported | Minor | Medium |
| D-01 | Dirac-slope gives ε_eff | 1 | Supported | none | Medium |
| D-02 | ε_eff rises from 5.9 to 10.6 | 2 | Supported | none | Medium |
| D-03 | Direct consequence of dead layers | 2 | Partially Supported | Major | Medium |
| D-04 | ε_bulk = 12.2 in agreement with theory | 2 | Supported | none | Medium |
| D-05 | Eq. (3) from series capacitors | 1 | Supported | none | High |
| D-06 | k = 0.35, l = 4.5 nm | 2 | Partially Supported | Minor | Medium |
| D-07 | ε_eff above ε_hBN | 1 | Supported | none | High |
| E-01 | Larger ε, lower E_BD across families | 1 | Supported | none | Medium |
| E-02 | Al2O3 ε ≈ 0.5 | 1 | Contradicted | Cosmetic | High |
| E-03 | Comparable breakdown, ε 2–3 times hBN | 2 | Supported | none | Medium |
| E-04 | LaOBr exceeds hBN across the range | 2 | Partially Supported | Minor | Medium |
| E-05 | ε×E_LC as charge density | 1 | Supported | none | Medium |
| E-06 | Advantage over hBN confirmed | 2 | Partially Supported | Major | Medium |
| F-01 | Validated as a promising dielectric | 2 | Supported | none | Medium |
| F-02 | High breakdown and full compatibility | 2 | Partially Supported | Minor | Medium |
| F-03 | Concrete proof of compatibility | 2 | Partially Supported | Minor | Medium |
| F-04 | Thickness benchmarking indispensable | 1 | Partially Supported | Minor | Medium |
| F-05 | Tunable ε as a knob for screening | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Söll et al. (arXiv:2307.13431; ACS Nano 2024, 18, 10397) | full_text | confirmed |
| C-002 | Osanloo et al., Nat. Commun. 12, 5051 (2021) | full_text | confirmed |
| C-003 | Majdoub et al., Phys. Rev. B 79, 115412 (2009) (arXiv:0812.2083) | full_text | confirmed |
| C-004 | Wang et al., Nat. Commun. 16, 8078 (2025) | full_text | corrected |
| C-005 | Laturia et al., npj 2D Mater. Appl. 2, 6 (2018) | full_text | corrected |
| C-006 | Stengel and Spaldin, Nature 443, 679 (2006) | metadata | unverified |
| C-007 | Huang et al., Nature 605, 262 (2022) | metadata | unverified |
| C-008 | McPherson et al., IEDM 2002, 633 | metadata | unverified |
| C-009 | Sheng et al., Appl. Phys. Lett. 126 (2025) | metadata | unverified |
| C-010 | Tung et al., Appl. Phys. Lett. 83, 2223 (2003) | metadata | unverified |
| C-011 | Lombardo et al., J. Appl. Phys. 98, 121301 (2005) | metadata | unverified |
| C-012 | Young et al., Phys. Rev. B 85, 235458 (2012) | metadata | unverified |
| C-013 | Kim et al., ACS Nano 6, 8583 (2012) | metadata | unverified |
| C-014 | Ahmed et al., Adv. Funct. Mater. 28, 1804235 (2018) | metadata | unverified |
| C-015 | JCGM 100:2008 (GUM) | none | unverified |
| C-016 | Sajan et al., Adv. Mater. 2026, e74730 | metadata | unverified |
| C-017 | Li et al., Adv. Mater. (2026) | metadata | unverified |
| C-018 | Yuan et al., Nat. Mater. (2026) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists or is cited; none was missing.
- The device-level data behind Figs. 2d, 3c, 4a and 4b were not available; all values were read from the plots at 300 dpi (±0.03 V/nm in E, ±0.1 in ε, ±3 nm in t), and the fit of ε_bulk is my reconstruction from those readings, not a re-analysis of the authors' data.
- Refs [30], [31], [32] (paywalled) and [24], [25] (records found, not opened) could not be opened; no verdict rests on them.
- The ACS Nano (published) versions of [15] and the Phys. Rev. B version of [28] were not read; the arXiv versions were.
- The authors' hBN devices (Fig. 4b) are not described in the paper and could not be assessed beyond the plot.
- Phase 7 was done by a separate agent; see 07_verification.md. Citation verification: partial. C-006 to C-018 remain unverified (record level or none): the statements resting on them are the dead-layer theory [30] (D-03), Eq. (3) source [31] (D-05), E_BD–ε trade-off [32] (E-01), the defect-breakdown references [25]–[27] (C-04), hBN ε lower end [11]–[13] (A-04), [24] (B-06), [14] and [6] (background), and the GUM (Phase 5); none is a basis for a Critical severity or a Contradicted verdict.
