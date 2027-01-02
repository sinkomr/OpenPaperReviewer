# Review of "Hidden topological signatures in a van der Waals ferromagnet revealed by spin-resolved circular-dichroic photoemission"

| | |
|---|---|
| Paper | arXiv:2611.24468v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports spin- and helicity-resolved photoemission on the van der Waals ferromagnet Ni1/4TaSe2 with DFT, and concludes that the data connect ferromagnetism, spin-polarized states and topological signatures. Spin-polarized photoelectrons from states reaching the Fermi level are observed, and the spin asymmetry at Γ̄ near -1.2 eV reverses with light helicity. The topological reading is not established: circularly polarized light produces a helicity-dependent spin polarization through spin-orbit coupling with or without Berry curvature, and no spin Berry curvature is calculated. The evidence for time-reversal breaking in the spectra lacks a magnetization-reversal or above-TC control. The size of the dichroic polarization also differs by a factor of about 8 to 10 between Fig. 4b and Fig. 4c.

**In plain language.** The authors shine polarized light on a magnetic crystal and measure the spin of the electrons that come out. They do see spin effects. The step from those effects to "topological" behaviour is not shown, because a well-known simpler process can give the same kind of signal.

## 2. What the paper establishes

- Background taken from earlier work is reported faithfully (A-01, A-02, A-04, A-05, B-05).
- The Fermi-surface contours agree qualitatively with earlier ARPES and change little between 95 K and 15 K at the resolution shown (B-01, B-02). The photon-energy scan supports weak kz dispersion (B-04).
- Photoelectrons from states reaching the Fermi level are σz-polarized, visibly above the scatter, along Γ̄-K̄ and near M̄ (C-01, C-02).
- Berry curvature (charge, not spin) is calculated to be nonzero in the probed energy range (D-04).
- Done well: light in the mirror plane with cuts perpendicular to it; both helicities and both spin channels; σz spectra at several momenta; calculations with spin-orbit coupling.

## 3. Main problems

### 3.1 Critical

#### I-1: The topological inference does not follow from the helicity-dependent spin signal (D-05, D-06, E-03)

The only experimental evidence is that the σz asymmetry at Γ̄ reverses between C+ and C− (Fig. 4b,c). Spin-orbit coupling alone gives photoelectrons a spin polarization whose sign follows the helicity, in nonmagnetic solids and in ferromagnets (the Fano effect) [C-005, C-007]. Photoemission interference can by itself set the measured spin direction: in Dil's worked case, a topological surface state under normal-incidence circular light with a free-electron final state, it lies along ± the surface normal [C-006]. None of these predicts the size for this material and geometry; they show that the signal type is not specific to Berry curvature. The mirror-plane geometry does not remove it. The method the paper follows, that of Di Sante et al., identified the signal with spin Berry curvature together with a calculation of that quantity for the measured band [C-002] (the published correction to that article could not be read). The present paper calculates only ordinary Berry curvature (Figs. 4d,e, S5), identifies no calculated band or gap with the -1.2 eV feature, and compares no sign or size. "Consistent with" is literally compatible with the data but would be equally so with zero spin Berry curvature; "suggestive of local topological character" and the title's "topological signatures" go further.

**Resolution:** calculate the spin Berry curvature and the spin-resolved photoemission matrix elements for these states, and measure the photon-energy dependence of the asymmetry.

#### I-2: No demonstrated link between the dichroic signal and the ferromagnetism (E-02)

The signal in Fig. 4c is odd in helicity. Its helicity-even part, where an exchange polarization would appear to first order, is about 0 ± 2 % at -1.2 eV (digitized). No dichroism is shown above TC = 58 K or with reversed magnetization. Di Sante et al. saw helicity-reversing spin signals in kagome metals above their ordering temperatures [C-002]. The abstract's "experimental connection between ferromagnetism, spin-polarized electronic states, and topological signatures" therefore has neither its magnetic-to-dichroic nor its topological link; spin polarization itself is observed (C-01).

**Resolution:** the Fig. 4 measurement through TC and under magnetization reversal, plus I-1.

### 3.2 Major

#### I-3: Time-reversal breaking and agreement with the predicted spin structure are not isolated (C-03, C-04, C-05, C-07)

The magnetization history of the SARPES crystals is not stated, and there is no reversed-magnetization or above-TC spin measurement. The Γ̄ difference under linear light is about 5-7 % of the sum, without errors or Sherman function (C-03). Kramers degeneracy alone does not forbid light-induced photoelectron polarization; mirror symmetry does forbid σz at Γ̄ and M̄ for a nonmagnetic surface under linear p light, but only for exact momenta, alignment and polarization. The momentum of the M̄ spectrum is in doubt: the zone drawn in Fig. 2 puts M̄ near 0.60 Å⁻¹, while a = 6.878 Å [C-001] gives 0.527 Å⁻¹, a gap equal to the step to the next spectrum, which shows almost no polarization (C-04). Either the drawn hexagon or the momentum labelled M̄ may be off; the paper does not say which. If the Γ̄–M̄ cut lies in the light's mirror plane (p. 9 does not say which Γ̄–M̄ line was cut), σz is forbidden along the whole line without magnetism and the time-reversal argument survives a momentum error, though the missing controls remain. "Majority" and "minority" cannot be assigned without the magnetization direction, and along Γ̄-K̄ nonmagnetic layered dichalcogenides can also show σz polarization [C-008] (C-07). The material's ferromagnetism itself is established independently.

**Resolution:** SARPES at ±Γ̄, ±M̄ and ±K̄ for both magnetization directions and above TC, with stated momentum calibration.

#### I-4: The size of the helicity-dependent polarization is inconsistent between panels (D-02)

![Fig. 4b and 4c side by side: saturated 70 per cent colour scale next to spectra differing by a few per cent](figures/fig4bc.png)

*What to look at: near -1.2 eV the maps (left) are close to the ±70 % ends of the colour bar, while the two spectra (right) differ by only a few per cent of their height. From Fig. 4b,c of Paudel et al., arXiv:2611.24468v1; cropped and resized.*

At Γ̄ near -1.2 eV, Fig. 4b reads +53 % (C+) and -65 % (C−); Fig. 4c gives +7 % and -6.5 % (digitized, zero above EF, about ±1.5 points). A Sherman correction applied to 4b but not 4c would need S ≈ 0.10-0.13. A background subtraction would also raise 4c's values, but reaching those of 4b would mean removing about 85-90 % of the counts. With S = 0.5, as quoted in the design paper for this spin detector [C-009], 4c would correspond to about 13-14 %; the value during these measurements is not stated. The text states no magnitude, and the reversal stands on Fig. 4c alone; how "pronounced" it is does not follow from the paper, which describes no Sherman correction or background treatment.

**Resolution:** state S and the processing, and regenerate both panels from the same counts.

## 4. Minor and cosmetic points

- A-03: XMCD in ±0.5 T shows field-induced Ni polarization, not ferromagnetic order by itself; the asymmetry normalization is not given.
- B-03: "reproduces the principal features" rests on visual comparison with a very dense supercell band set; no overlay or unfolding.
- C-06: the multiband explanation of the same-sign Γ̄ signal has no calculated spectrum.
- D-01: the mirror argument applies to the nonmagnetic part; a magnetization along c breaks the vertical mirror.
- D-03: Fig. S4b has no grey scale, so it cannot verify Fig. 4b,c; both momentum ends are labelled K̄.
- E-01: the priority claim is not supported by a survey; earlier spin-resolved dichroic photoemission on ferromagnets [C-005] is not discussed.
- A-06: "Ta 4d" should be Ta 5d (cosmetic; the cited source has the same label).
- Other: Fig. 2d,e and S1 tick labels read 0.5 where -0.5 is meant; Fig. 2c labels "Δ" and "flat band" are not explained; Fig. 1a,b label the stacking axis "a"; Fig. 3c has no polarization scale and its colour convention is opposite to Fig. 4b; Fig. 4d,e Berry curvature has no units; no data availability statement.

## 6. References

All 25 reference records match. [14] supports what it is cited for. [16] supports the measurement only as interpreted with a calculated spin Berry curvature, which the paper omits; it has a publisher correction whose text was not retrieved. [15] is a framework for two-dimensional systems, and [17] concerns spin-integrated dichroism in a nonmagnetic crystal. References [1]-[13] and [18]-[25] were checked as records only.

## 7. Methods

Sound: choice of mirror-plane geometry, two helicities, two spin channels, SOC-including DFT with the Wannier basis stated, photon-energy check on dimensionality. Gaps: no magnetization protocol or control; no Sherman function, errors or counts; no spin Berry curvature or photoemission calculation; inconsistent polarization scales; a drawn zone larger than the known cell implies; no data or code statement.

## 8. What would settle the open questions

The first three items are the smallest set that addresses the Critical findings.

1. Calculated spin Berry curvature and spin-resolved photoemission intensities (C+, C−) for the -1.2 eV states.
2. Fig. 4 repeated above 58 K and with reversed remanent magnetization.
3. Photon-energy dependence of the dichroic spin asymmetry.
4. Linear-light SARPES at Γ̄ and M̄ under magnetization reversal, with errors.
5. Sherman function, processing chain and raw counts; Fig. 4b and 4c from one chain.
6. Momentum calibration and the emission angle of the M̄ spectrum.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: spin-polarized states crossing EF | established |
| C-05: signatures of broken time-reversal symmetry | established in part |
| D-02: helicity-dependent spin response | established in part |
| D-05: consistent with finite spin Berry curvature | not established |
| D-06: suggestive of local topological character | not established |
| E-02: connection between magnetism, spin polarization and topology | not established |
| E-03: title, topological signatures revealed | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Curie temperature and proximity to superconductivity | 1 | Supported | none | High |
| A-02 | Ni and Ta moments | 1 | Supported | none | High |
| A-03 | XMCD as support for magnetic order | 1 | Partially Supported | Minor | High |
| A-04 | Superconductivity on Ni depletion | 1 | Supported | none | High |
| A-05 | Earlier DFT prediction | 1 | Supported | none | High |
| A-06 | Orbital character | 1 | Partially Supported | Cosmetic | High |
| B-01 | Agreement with earlier ARPES | 1 | Supported | none | Medium |
| B-02 | Little change across TC | 1 | Supported | none | Medium |
| B-03 | DFT reproduces the dispersion | 2 | Partially Supported | Minor | Medium |
| B-04 | Weak kz dispersion | 1 | Supported | none | Medium |
| B-05 | Calculated spin character at K and M | 1 | Supported | none | Medium |
| C-01 | Spin-polarized states crossing EF | 2 | Supported | none | Medium |
| C-02 | Polarization along Γ̄-K̄ and Γ̄-M̄ | 2 | Supported | none | Medium |
| C-03 | Finite polarization at Γ̄ | 2 | Partially Supported | Major | Medium |
| C-04 | Finite polarization at M̄ | 2 | Partially Supported | Major | Medium |
| C-05 | Signatures of broken time-reversal symmetry | 2 | Partially Supported | Major | Medium |
| C-06 | Multiband explanation of the same sign at Γ̄ | 2 | Unsupported | Minor | Medium |
| C-07 | Verification of the predicted spin polarization | 2 | Partially Supported | Major | Medium |
| D-01 | Geometry reduces geometric dichroism | 2 | Partially Supported | Minor | Medium |
| D-02 | Helicity reversal of the spin response | 2 | Partially Supported | Major | Medium |
| D-03 | Fig. S4b as the underlying data | 1 | Cannot Evaluate | Minor | Medium |
| D-04 | Calculated Berry curvature in that energy range | 2 | Supported | none | Medium |
| D-05 | Consistency with finite spin Berry curvature | 3 | Unsupported | Critical | Medium |
| D-06 | Suggestion of local topological character | 3 | Unsupported | Critical | Medium |
| E-01 | First extension to an intrinsically ferromagnetic phase | 2 | Cannot Evaluate | Minor | Low |
| E-02 | Experimental connection between magnetism, spin polarization and topology | 3 | Unsupported | Critical | Medium |
| E-03 | Title: topological signatures revealed | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maksimovic et al. 2022 | full_text | confirmed |
| C-002 | Di Sante et al. 2023 | full_text | confirmed |
| C-003 | Schüler et al. 2020 | full_text | confirmed |
| C-004 | Cho et al. 2021 | full_text | confirmed |
| C-005 | Minár et al. 2005 | full_text | confirmed |
| C-006 | Dil 2019 | full_text | corrected |
| C-007 | Heinzmann and Dil 2012 | abstract | confirmed |
| C-008 | Riley et al. 2014 | full_text | corrected |
| C-009 | Bigi et al. 2017 | full_text | confirmed |

## Appendix C: Limits of this review

- Numbers from figures were digitized from the arXiv PDF; no data files are available. The zero level for spectra was taken above EF. Fig. 4b values come from colour matching.
- The correction to ref. [16] was not retrieved. Refs. [14], [15], [16] and the sources C-005, C-006, C-008 and C-009 were read as arXiv versions, not the published ones.
- Heinzmann and Dil (C-007) was read as an abstract only; open copies at two repositories were blocked by the network policy.
- Earlier angle-resolved spin-resolved dichroism work on ferromagnets was not surveyed (E-01).
- Supporting Information was included and read; nothing was missing.
