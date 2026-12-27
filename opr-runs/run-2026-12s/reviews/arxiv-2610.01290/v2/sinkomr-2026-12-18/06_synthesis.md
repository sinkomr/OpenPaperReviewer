# Review of "Pressure induced structural transitions, coordination crossover, and optoelectronic response in divalent metavanadate CaV2O6"

| | |
|---|---|
| Paper | arXiv:2610.01290, v2 (9 Oct 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-18); no published version is linked |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high. Phase 7 sub-agent: claude-sonnet-5-5; effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: the full text was read for one outside source ([25]); eleven others were read at abstract level (ten confirmed for the statements made about them, one, [54], contained nothing bearing on the statement), and four were checked at record level only (Appendix B). The supplementary material (Figs. S1-S7, section A) was not supplied.

## 1. Summary

The paper reports synchrotron XRD, Raman, PL and UV-Vis absorption of CaV2O6 in a diamond anvil cell to about 31 GPa, with absorption data on MgV2O6, and claims a transition near 1 GPa to a non-centrosymmetric C2 phase with vanadium going from five- to six-fold coordination, a Raman-confirmed phase boundary with soft-mode behaviour, complete PL quenching and a non-monotonic gap caused by the coordination change, an isosymmetric transition above 20 GPa, and a "validation" of the coordination-optical coupling by MgV2O6. The measurements themselves are mostly plausible and several are clearly shown: a transition between about 1 and 5 GPa seen in XRD and Raman at matching pressures, a ~9-10% volume difference between the two coexisting phases, near-complete loss of PL by 1.5 GPa, and a gap that falls and levels off above 17 GPa. What is not shown is what the claims add to those observations: the coordination change itself, the choice of C2 against Cm (the Raman mode count does put the symmetry below C2/m), the cause of the PL quenching and the gap changes, the soft-mode explanation, the isosymmetric transition, and the Mg-based "validation". The most important single reason is that interpretation is taken from coincidence in pressure of weak or poorly characterised features, without uncertainties, controls or calculations.

**In plain language.** The authors squeezed a calcium vanadium oxide powder and watched how its crystal structure, vibrations, light emission and light absorption change. They clearly find that it changes structure between about 1 and 5 GPa and that its glow disappears and its colour changes. But the paper often goes further than its data: it says exactly how the atoms rearrange, why the glow vanishes, and that a second subtle transition happens near 20 GPa, and for these points the evidence is a matter of things happening at roughly the same pressure, with no error bars or tests of other explanations.

## 2. What the paper establishes

- A pressure-induced structural transformation of CaV2O6 begins near 1 GPa (±0.4 GPa) and the sample is one phase again from about 5 GPa to 31 GPa (B-01, B-04). Raman shows anomalies at matching pressures, near 1 and 5 GPa (D-02, D-03, D-06).
- The high-pressure phase has a volume about 9-10% smaller than the extrapolated ambient phase at 1-4.4 GPa (B-07), and a compressibility that is lower than C2/m and increasing with pressure (C-02, C-03).
- The high-pressure phase has a symmetry below C2/m: p. 11 allows 12 Raman-active modes for C2/m, and Fig. 6 shows about 14 mode branches at 1.3-4.8 GPa and about 18 at 5.4-10 GPa for a cell of the same content (B-03, B-05).
- The ambient structure is the known C-centred pseudo-brannerite and the cell is internally consistent (A-02, A-05); the synchrotron data are of good quality for a DAC experiment (Rwp 2-3%).
- The 705 nm PL of CaV2O6 falls by about two thirds by 0.4 GPa, by about 80% at 0.9 GPa and to a ~5% residual from 1.5 GPa (E-03); the sample darkens above 1 GPa and turns orange-red above ~17 GPa (Fig. 9).
- The Tauc-derived indirect gap decreases by ~0.1 eV from 17.3 to 21.8 GPa and is constant within ±0.03 eV to 30.7 GPa (E-09).
- Eleven ambient Raman modes, and the modes' pressure dependences to ~10 GPa, are shown with clarity (D-01, Fig. 6).

## 3. Main problems

### 3.1 Critical

None. No headline claim was judged to fail in every form its evidence could support.

### 3.2 Major

#### I-1: The symmetry of the high-pressure phase rests on Raman, not on the refinement, and the VO5 to VO6 change is not demonstrated (B-03, B-05, B-06)

The paper reports that the 5.2 GPa pattern "could only be indexed to a C2 phase". C2/m, C2 and Cm are C-centred monoclinic groups with the same systematic absences, so indexing cannot choose between them, and no refinement in C2/m is compared. In Table II the six oxygen x and z coordinates equal the ambient values (Table I) to within 0.0004, i.e. within 0.0-0.2 of their quoted standard uncertainty (recomputed), so the oxygen atoms appear not to have moved from the starting model; in C2 the origin along b is free, and the symmetry-breaking displacement left is that of O(2), about 0.07 Å with an uncertainty near 0.009 Å. What does bear on the symmetry is the Raman mode count: p. 11 gives 12 Raman-active modes for C2/m, and Fig. 6 shows about 14 branches at 1.3-4.8 GPa and about 18 at 5.4-10 GPa for a cell of the same content, which puts the symmetry below C2/m and leaves C2 or Cm (the paper does not make this argument, and it does not separate C2 from Cm); B-03 and B-05 therefore hold in a narrower form. The coordination claim is weaker. The VO5 to VO6 change is inferred from a ~0.4 Å shift of V with oxygen fixed and a ~9% volume drop; no V-O distances or coordination criterion appear in the main text (Fig. S2 was not supplied). Distances computed from Tables I and II show the problem: at ambient V has five oxygen neighbours (1.49-2.12 Å) and none within 3.4 Å; with Table II and any plausible C2 cell (V = 205-222 Å3) the shortest V-O distance is 0.92-1.01 Å (V has moved onto O(1)) and the sixth-nearest oxygen is 3.2-3.4 Å away, so the printed coordinates give no sixth neighbour and an impossible V-O contact, and are probably in error or poorly constrained. Fig. 1d draws VO6, so the drawn model and the printed table disagree; if neither a corrected Table II nor Fig. S2 gives the distances, B-06 would be Unsupported and, as a headline claim, Critical. This is the point of the review most in need of the authors' reply. In the Mg analogue [25] the same "5+1 to 6" change is a continuous shortening of the sixth bond (2.61 → 2.4 Å by 4 GPa) with no symmetry change. What would resolve it: refinements of the 5.2 GPa pattern in C2/m, C2 and Cm with parameter counts, V-O distances with uncertainties at several pressures, a corrected Table II, and powder SHG.

#### I-2: The isosymmetric transition above ~20 GPa and its "coupling" to the gap rest on weak, partly non-hydrostatic anomalies (C-04, C-06, E-10)

The evidence is a split of the V(P) curve at 23.1 GPa chosen from the data, a third-region B' = 2.0(9) from a nine-point three-parameter fit whose quoted B0 uncertainty (±0.9 GPa) is inconsistent with that B' uncertainty (about ±24 GPa by the approximation δB0 ≈ δB'·P̄ and about ±32 GPa from the full covariance of nine points at the pressures read from Fig. 3, calculated; V0 would then be uncertain by ~4.7 Å3, not 0.09), although the data do lie slightly (≈1%) below the earlier curve above 23 GPa, a 2% rise of the VO6 distortion index from 20.8 GPa, Raman broadening that starts at 12-17 GPa while the signal vanishes (Fig. 5), and a gap plateau from ~22 GPa. The pressure of the "transition" is given as 20, 20.8, 21-23, 22 and 23.1 GPa. XRD peaks broaden from ~8 GPa (Fig. 2a), so the medium has probably lost hydrostaticity in the range, and the Ag and ruby scales are not referenced. Isosymmetric transitions are first order or are crossovers located at a minimum of a second derivative with respect to an order parameter [C-009]; neither is shown, and the cited precedents [39], [40] are, respectively, a compressibility anomaly with no structural transition and a case with a predicted isosymmetric polymorph [C-004, C-005] ([40] does use the word "isosymmetric" for a constant-space-group compressibility change, so the terminology has precedent; the criterion is what is missing). Calling the coincidence of weak features "proof" of a coupled structural-electronic transition (E-10, Minor: the next sentence on p. 16 says that calculations are needed, and the Conclusions, p. 18, do not repeat "proves") is a further step with no calculation. What would resolve it: lattice parameters with uncertainties and an F-f plot across 5-31 GPa in a hydrostatic medium, and a band-structure calculation from the refined structures.

#### I-3: The soft-mode explanation of the transition (D-05)

Negative mode Grüneisen parameters (M3 falls from 242 to 231 cm-1 over 0-5 GPa, about 4.5%; M1 shifts by ~3 cm-1 before disappearing) are read as phonon instability that "drives the structural collapse". The modes that give the mixed-phase values were measured after the transition had begun (1.3-5.2 GPa); no frequency heads towards zero; and the transition is first order with a 9-10% volume difference. A phonon calculation or a soft frequency approaching zero before the transition would be needed.

#### I-4: PL quenching is attributed to the coordination change and to non-radiative defect pathways without a test (E-04, E-05)

About 65% of the PL peak is gone by 0.4 GPa and ~75% by 0.6 GPa (Fig. 8a, re-read at 300 dpi in Phase 7), where the text of Sec. III A (p. 7) gives a single C2/m phase and Fig. 8c shows the transmission has not yet collapsed (Fig. 2c plots 79.5% C2/m at 0.6 GPa, which would leave some C2 at 0.6 GPa if the remainder is C2, but there is no XRD point at 0.4 GPa). The link to VO5 → VO6 is by timing alone and the timing does not fit. The mechanism (a rise in defect density opening non-radiative paths) has no measurement behind it (no lifetime, power or temperature dependence), the transmission drop and darkening above 1 GPa could reduce excitation and emission by themselves, and the defect origin of the PL rests on a reference whose text could not be read [31]. What would resolve it: PL, XRD and absorption at matched pressures in one loading, with time-resolved PL.

#### I-5: The gap evolution has no uncertainty and its normalisation is not described (E-06)

The "non-monotonic" gap is five points in 0-1.6 GPa (2.51, 2.62, 2.66, 2.50, 2.47 eV) with a maximum from one point near 0.7 GPa (not 1 GPa), a rise of 0.21 eV/GPa, no error bars and one run. The transmission spectra of Fig. 8c-d, which carry sharp lines near 825 and 885 nm in every curve, look like unnormalised source spectra (my reading, not stated by the authors), and no reference spectrum, thickness or fit window is given. The maximum lies in the single-phase region, not in the mixed-phase one as the text says. What would resolve it: reference-corrected absorbance with thickness, Tauc windows and uncertainties, repeated in another loading.

#### I-6: The MgV2O6 data do not "validate" the coupling (F-03)

The single gap curve for MgV2O6 (Fig. 10) is not accompanied by any structural measurement. It rises by 0.24 eV by ~2.6 GPa, is flat from 3 to 12 GPa through the 4 GPa coordination change, and falls by 0.46 eV between 12 and 16 GPa, a feature the text never discusses; it ends next to the 17 GPa line that Fig. 10 draws for the Raman-detected structural transition, which could be read as a coupling to that transition, but that is not the coordination change the abstract names and the paper does not argue it. In [25] the coordination crossover and the C2/m → C2 transition are separate events (4 and ~20 GPa), and the former has no symmetry change, whereas the paper places both at 1 GPa in CaV2O6. No "scaling law" is written down. Two compounds are used to generalise to "divalent metavanadates". What would resolve it: a structural parameter, such as V-O distance, plotted against the gap for both compounds, with Mg XRD.

## 4. Minor and cosmetic points

- A-01: MgV2O6 purity is asserted without a pattern.
- E-03: "complete PL quenching near 1 GPa" is loose: about a fifth of the peak remains at 0.9 GPa and a ~5% residual persists to ~10 GPa; the quenching is ~95% complete from 1.5 GPa.
- E-10: "proves" a coupled transition is an overstatement of coincident weak anomalies; the paper says on the next lines that calculations are needed (I-2).
- A-03: "hydrostatic compression" is used for a series to 31 GPa in 4:1 methanol-ethanol; peaks broaden from ~8 GPa.
- B-02, B-08: the coexistence window is 1-4.4 GPa in the abstract and 1.0-5.2 GPa elsewhere; Fig. 2c fractions have no uncertainties, rise non-monotonically between 1.0 and 1.8 GPa, and the 0.6 GPa point (79.5% C2/m) has no C2 partner although the text says single phase.
- Raman and XRD disagree on phase content at 1.0-1.8 GPa (no C2/m modes against 72-82% C2/m), and the Raman modes jump at 5.2 GPa where the XRD volume is continuous (B-02, D-03).
- C-01, C-02: B0 = 49.1(2) GPa with B' free over a 4 GPa window and the C2 "bulk moduli" with B' fixed to 4 and different V0 are not comparable numbers; K at equal pressure (calculated from Fig. 3) is more meaningful (C-02).
- C-05, C-08, D-07, D-09: mechanisms (tilting from B' < 4, distortion "drives" the transition, lifetimes from FWHM as anharmonic decay, "absence of change confirms") are asserted without tests; Eq. 3 as printed sums signed deviations and is zero.
- D-04: the abstract's γ values (−0.42, −0.46) depend on an unstated B0 and window (−0.17 to −0.48 from the same data, calculated).
- D-08: the Raman broadening starts at 12-17 GPa, before the stated 20 GPa, while the signal is lost.
- E-01: the ambient literature gap is given as 2.52 eV (p. 4) and as 2.56-2.66 eV (p. 13); no Tauc uncertainty or direct-gap test.
- E-02, E-08, E-13, F-01, F-06, C-09, C-10: could not be checked (sources or supplement unavailable). E-12: InTaO4 statement has no reference. F-04: priority statement cannot be settled. F-05: "correlation" from two points; F-07: "interplay" is inferred.
- Methods text gives calcination and sintering at "5500 C" and "6500C" (probably 550 and 650 °C). The Stokes shift is quoted as 1.15 eV; 423 nm and 705.81 nm give 1.17 eV (rounding-level). The paper has no data or code availability statement.

## 5. Concerns raised at intake

Not applicable: a standard review.

## 6. References

- [25] Tang et al. (full text read): supports the structural facts the paper takes from it; it also shows that in MgV2O6 the coordination crossover occurs with no symmetry change and 16 GPa below the structural transition (ref_25, C-001).
- [39], [40] (abstract): cited for an isostructural transition; they are precedents for a compressibility anomaly with a fixed space group, not demonstrations of an isosymmetric transition (ref_39, ref_40).
- [53] (abstract): supports the statement made, which concerns transport (ref_53).
- [30] (abstract): confirms the VO5 layered structure only; [26] (abstract): confirms the Zn transition near 16.6 GPa; [31] and [52] were read at abstract level and [54] at abstract level with no gap value in it; [21] at record level only; so the PL-defect, Urbach-tail, charge-transfer and Mg-gap-comparison statements are unconfirmed (ref_30, ref_31, ref_52, ref_21).
- Two works the paper does not cite are relevant: Christy (1995) on isosymmetric transitions and Klotz et al. (2009) on pressure media (ref_X1, ref_X2).

## 7. Methods

Sound: synchrotron XRD with a calibrated detector and an in-sample pressure marker; Rwp 2-3%; a clearly displayed Raman series; consistent timing of XRD and Raman at the first and second boundaries; a single-phase ambient sample for CaV2O6. Gaps (Topics 1-9 of 05_methods.md): no uncertainty on the pressure scale or the ruby and Ag references, hydrostatic range of the medium not stated, no comparison of C2 and C2/m, data-selected EOS windows with understated uncertainties, Grüneisen parameters without stated B0, windows or uncertainties, PL and absorption without reference spectra, thickness, power or repeats, the number of loadings per technique not stated, and no data statement.

## 8. What would settle the open questions

1. Rietveld refinements of the 5.2 GPa pattern in C2/m and C2, with V-O distances and uncertainties, and powder SHG at 6-10 GPa (resolves I-1; the smallest set that settles the largest issue).
2. A hydrostatic (neon or helium) XRD series to 31 GPa with lattice parameters, an F-f plot, and Ag/ruby scale references (I-2).
3. Absorbance with a reference spectrum, thickness, Tauc windows and error bars at 0-2 GPa and 15-31 GPa in more than one loading; PL with time resolution, power dependence and absorption at 488 nm; matched-pressure XRD and PL (I-4, I-5).
4. A DFT calculation of band structure and phonons for C2/m, C2 and the 20-31 GPa structure (I-2, I-3, I-6).
5. XRD and bond lengths for MgV2O6 against its gap, with a quantity plotted for both compounds (I-6).
6. The supplement and the full texts of [31], [52], [21], [54].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: new phase begins near 1 GPa | established |
| B-03: 5.2 GPa pattern is C2 | established in part (a C-centred monoclinic cell and a symmetry below C2/m from the Raman mode count; C2 against Cm not shown) |
| B-04: single phase to 31 GPa | established |
| B-05: non-centrosymmetric | established in part (follows from the mode count; C2 against Cm and a direct test missing) |
| B-06: VO5 to VO6 | established in part (drawn and inferred from a V shift; no distances; Table II as printed gives no sixth neighbour) |
| C-06: isosymmetric transition above 20 GPa | established in part (mild coincident anomalies) |
| D-03: Raman corroborates the boundaries | established |
| E-03: complete PL quenching near 1 GPa | established (~80% lost at 0.9 GPa, ~95% from 1.5 GPa; "complete near 1 GPa" is loose) |
| E-05: due to non-radiative pathways from distortions | established in part (quenching observed; mechanism untested) |
| E-06: non-monotonic gap, 2.67 eV near 1 GPa | established in part (five points, no uncertainty) |
| E-09: gap stabilises near 2.05 eV | established |
| F-03: MgV2O6 validates the coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The single monoclinic phase of the samples were confirmed by lab XRD. | 1 | Partially Supported | Minor | Medium |
| A-02 | a = 10.063(7)Å, b = 3.6743(2)Å, c = 7.0403(5)Å, … and unit cell volume… | 1 | Supported | — | Medium |
| A-03 | Under hydrostatic compression, the system undergoes a structural phase… | 1 | Partially Supported | Minor | Medium |
| A-04 | High-pressure synchrotron X-ray diffraction, Raman spectroscopy, photo… | 1 | Supported | — | High |
| A-05 | Ambient CaV2O6 crystallizes in a centrosymmetric pseudo-brannerite mon… | 1 | Supported | — | Medium |
| B-01 | The onset of a structural phase transition occurs at approximately 1 G… | 2 | Supported | — | Medium |
| B-02 | This gives a wide structural phase coexistence window in the range 1 t… | 2 | Partially Supported | Minor | Medium |
| B-03 | The pattern at 5.2 GPa could only be indexed to a C2 phase. | 2 | Partially Supported | Major | Medium |
| B-04 | The structure remains in the monoclinic C2 phase up to the highest pre… | 2 | Supported | — | Medium |
| B-05 | lower-symmetry, non-centrosymmetric monoclinic phase (C2) | 2 | Partially Supported | Major | Medium |
| B-06 | In the C2 phase, the coordination number of V increases and the VO5 bi… | 2 | Partially Supported | Major | Medium |
| B-07 | One can see that the C2 phase results in a volume collapse. | 2 | Supported | — | Medium |
| B-08 | the phase fraction of the C2/m phase gradually decreases under pressur… | 1 | Partially Supported | Minor | Medium |
| C-01 | For the C2/m phase, the volume vs. pressure data is fitted with a 3rd-… | 1 | Partially Supported | Minor | Medium |
| C-02 | The first region fit results in a bulk modulus value of 80.0(9) GPa, s… | 2 | Partially Supported | Minor | Medium |
| C-03 | The large increase in bulk modulus in the pure C2 phase indicates that… | 1 | Supported | — | Medium |
| C-04 | resulting in a softening of the rate at which the material becomes les… | 2 | Partially Supported | Major | Medium |
| C-05 | the unit cell framework of the crystal accommodates the extreme pressu… | 2 | Unsupported | Minor | Medium |
| C-06 | an isosymmetric structural modification within the C2 phase | 2 | Partially Supported | Major | Medium |
| C-07 | Interestingly, around 20.8 GPa, an increase in the distortion index is… | 2 | Supported | — | Medium |
| C-08 | The enhanced distortion index of VO6 octahedra contributes to the anom… | 2 | Unsupported | Minor | Medium |
| C-09 | In contrast, for the C2 phase, all the lattice parameters show isotrop… | 1 | Cannot Evaluate | Minor | Low |
| C-10 | an anomaly in polyhedral distortion and internal strain drives an isos… | 2 | Cannot Evaluate | Minor | Low |
| D-01 | At ambient conditions, our experiments reveal 11 Raman active modes, w… | 1 | Supported | — | Medium |
| D-02 | Around 1.3 GPa, we can see a pronounced rearrangement of Raman spectra… | 2 | Supported | — | High |
| D-03 | High-pressure Raman scattering corroborates the structural phase bound… | 2 | Supported | — | Medium |
| D-04 | Similarly in the mixed phase region, the modes M3 and N9 yields the va… | 2 | Partially Supported | Minor | Medium |
| D-05 | A negative Mode-Grüneisen parameter serves as a signature of optical p… | 2 | Unsupported | Major | Medium |
| D-06 | every single mode exhibits a discontinuity with a sharp inflection in… | 2 | Supported | — | Medium |
| D-07 | This reduction in scattering rates indicates that entering the pure C2… | 2 | Partially Supported | Minor | Medium |
| D-08 | Above 20 GPa, the high frequency N10 and P3 modes (localized inside th… | 2 | Partially Supported | Minor | Medium |
| D-09 | The absence of any volume discontinuity along with any drastic change… | 2 | Unsupported | Minor | Medium |
| E-01 | The band gap obtained from the calculation is 2.52 eV. | 1 | Partially Supported | Minor | Medium |
| E-02 | According to Jin et al. PL emission is attributed to defect states suc… | 1 | Cannot Evaluate | Minor | Low |
| E-03 | The optical measurements show complete PL quenching near 1 GPa | 2 | Supported | — | Medium |
| E-04 | One can immediately see that this optical quenching is directly relate… | 2 | Unsupported | Major | Medium |
| E-05 | complete PL quenching near 1 GPa due to non-radiative recombination pa… | 2 | Partially Supported | Major | Medium |
| E-06 | the optical band gap increases to about 2.67 eV at about 1 GPa | 2 | Partially Supported | Major | Low |
| E-07 | the onset of C2/m to C2 transition provides a natural microscopic orig… | 2 | Unsupported | Minor | Medium |
| E-08 | The observed color change is associated with the O2− to V5+ charge tra… | 1 | Cannot Evaluate | Minor | Low |
| E-09 | Above 17 GPa, the optical band gap decreases and stabilizes to a value… | 2 | Supported | — | Medium |
| E-10 | This direct alignment proves that the high-pressure state in CaV2O6 ho… | 2 | Unsupported | Minor | Medium |
| E-11 | Zhao et al. [53] showed that for the metavanadate LiVO3, at the struct… | 1 | Supported | — | Medium |
| E-12 | a high-pressure study on InTaO4 reported an increase in the coordinati… | 1 | Unsupported | Minor | High |
| E-13 | The slight differences in values can be attributed to Urbach tail in t… | 1 | Cannot Evaluate | Minor | Low |
| F-01 | MgV2O6 is found to be an indirect band gap semiconductor, with an opti… | 1 | Cannot Evaluate | Minor | Low |
| F-02 | With the increase in pressure, the band gap initially increases up to… | 2 | Partially Supported | Minor | Medium |
| F-03 | Comparative high-pressure band-gap measurements on the sister compound… | 2 | Partially Supported | Major | Medium |
| F-04 | this study reports them here for the first time to the best of our kno… | 1 | Cannot Evaluate | Minor | Low |
| F-05 | the reported structural transition pressure of divalent metavanadate M… | 1 | Partially Supported | Minor | Medium |
| F-06 | The high-pressure Raman results are consistent with the already report… | 1 | Cannot Evaluate | Minor | Low |
| F-07 | These findings highlight the fundamental interplay between local coord… | 1 | Partially Supported | Minor | Medium |

Totals: 15 Supported, 21 Partially Supported, 8 Unsupported, 0 Contradicted, 8 Cannot Evaluate (52 claims). Severities: 10 Major, 27 Minor, 15 none; no Critical.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tang et al., Sci. Rep. 6 (2016), MgV2O6 under high pressure | full_text | confirmed |
| C-002 | Jin et al., Inorg. Chem. 61, 17623 (2022) | abstract | confirmed (abstract statements only; defect attribution not checked) |
| C-003 | Yu et al., RSC Adv. 5 (2015) | abstract | confirmed (structure only) |
| C-004 | Ghosh et al., Electron. Struct. 3 (2021) | abstract | confirmed |
| C-005 | Clarke et al., J. Phys. Chem. B 124 (2020) | abstract | confirmed |
| C-006 | Garg et al., J. Phys. Chem. Lett. 14 (2023) | abstract | confirmed (abstract only) |
| C-007 | Zhao et al., Appl. Phys. Lett. 124 (2024) | abstract | confirmed |
| C-008 | Lakshminarasimhan et al., J. Solid State Chem. 312 (2022) | metadata | unverified |
| C-009 | Christy, Acta Cryst. B 51, 753 (1995) | abstract | confirmed |
| C-010 | Klotz et al., J. Phys. D 42, 075413 (2009) | abstract | confirmed (hydrostatic limit not read) |
| C-011 | Li et al., APL Mater. 3 (2015) | abstract | unverified (abstract has no gap value) |
| C-012 | Islam et al., J. Alloys Compd. 829 (2020) | metadata | unverified |
| C-013 | Tang et al., J. Phys. Chem. C 118 (2014), ZnV2O6 | abstract | confirmed (Zn transition near 16.6 GPa) |
| C-014 | Angel, Rev. Mineral. Geochem. 41 (2000) | metadata | unverified |
| C-015 | Mao et al., J. Geophys. Res. 91 (1986) | abstract | confirmed (ruby calibration only) |
| C-016 | Makuła et al., J. Phys. Chem. Lett. 9 (2018) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S7 and section A were not supplied and are not on the arXiv listing; claims C-09, C-10 and F-06 are Cannot Evaluate for that reason, and the C2 lattice parameters, bond lengths, strain analysis, ambient Tauc fit and Mg Raman data could not be seen.
- Eleven sources were read at abstract level only and four at record level only (Appendix B). A verdict of Contradicted or Critical was not used. The hydrostatic limit of 4:1 methanol-ethanol was not read from a source and is not a basis for any verdict.
- The figures were read from the PDF; values read from plots carry the stated reading uncertainty. The raw data were not available.
- The statement that the transmission spectra look like unnormalised source spectra is a reading of the figures; the authors' procedure is not described.
- The statement about typical pressure coefficients of oxide gaps (E-06) is recalled, not sourced.
- The V-O distances for the 5.2 GPa structure (B-06) were computed from Table II with assumed cell parameters, because the C2 lattice parameters are only in the unsupplied supplement; the shortest-contact result depends on the a axis alone, the sixth-neighbour result on the assumed range of cells. The Raman branch counts (B-03, B-05) are read from Fig. 6 and are approximate.
- Written without any consultation of reviews of this paper, authors, or other works by the same group.
