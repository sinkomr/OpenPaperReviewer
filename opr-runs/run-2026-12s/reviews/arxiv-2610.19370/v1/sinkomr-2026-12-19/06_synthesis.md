# Review of "Odd-to-Even-Layer Switch of Spontaneous Excitonic State in TiSe2 Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.19370, v1 |
| Notices on the paper | none found on the arXiv abstract page (fetched 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows 1L to 4L TiSe2 films on Nb-doped SrTiO3(111) and measures them by He I ARPES. It reports that even-layer films (2L, 4L, and more weakly 6L) show a weakened VB apex at Γ and a broad conduction-band Fermi edge with intensity above E_F at 10 K, that both features weaken near 250 K, and that odd-layer films (1L, 3L) do not show them. It reads these as spontaneous excitons, supported by a two-layer mean-field model, and as evidence for an odd-to-even-layer switch of excitonic order. What holds: the sample growth and the parity-dependent spectral difference are well documented by images (B-02, C-01, D-01), the odd layers give a clean null, and the CDW folding is correctly read. What does not hold: the step from these spectra to excitons. Photoemission at 10 K cannot show electrons above E_F (the intensity at +0.1 eV is not explained), nothing shows free holes or charge transfer, the temperature scale coincides with the CDW loss so exciton and CDW are not separated, and the model has its gap and damping set to match the data and was not computed for odd or for thicker films. The most important reason: the central observable, the extra Fermi-edge intensity, is read as unoccupied electronic states, which equilibrium ARPES cannot see, and no test excludes the ordinary alternatives (CDW with a two-layer period, interlayer subbands, a Fermi-level offset).

**In plain language.** The authors grew very thin films of a layered crystal one layer at a time and measured their electrons with light. Films with an even number of layers look different from films with an odd number of layers, and the differences fade when warmed above about 250 K. The authors say this shows that electrons and "holes" pair up to form excitons. The differences are real in the pictures, but the pictures are also what other known effects (a periodic distortion of the crystal, or the layers interacting with each other) could produce, and one feature, signal above the Fermi level at very low temperature, cannot come from the electrons the authors describe. The paper's calculation was set up to resemble the data. The claim of direct evidence of excitons goes beyond what was shown.

## 2. What the paper establishes

- The growth method gives 1L to 4L (and rougher 5L, 6L) TiSe2 films on SrTiO3(111) in which the nominal thickness dominates but islands and holes remain (A-01, A-04, Fig. 1, S2). The RHEED lattice constant of all films equals the bulk value to about 1 % (A-02, A-03), although the 1L number recomputes to 3.51 Å rather than the printed 3.57 Å.
- The odd-layer films (1L, 3L) show a sharp parabolic VB at Γ (B-01) and a sharp CB Fermi edge about 40 meV wide at 10 K (Fig. 2j, l); the 2L to 4L films show the folded VB at M that marks the 2 x 2 CDW (B-04).
- Even-layer films (2L, 4L, 6L) differ from odd-layer films at 10 K by a reduced weight at the VB apex (B-02) and a much broader CB edge with intensity at positive energy (C-01). The VB difference disappears on warming above about 250 K (D-01), as do changes in the CB edge (D-04, with caveats). Two even films (2L, 4L) and a weaker one (6L) show it, one film per thickness.
- The odd layers are a real control within the same growth and instrument: the same analyser gives a 36-42 meV edge for them (Fig. 2j, l).
- The SI is transparent about the model inputs and equations (SI part G), which allows the reader to see exactly what was fixed by hand.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Intensity above E_F at 10 K is read as electrons transferred to unoccupied CB states (B-06, C-05, C-06)

The CB EDCs of 2L and 4L at 10 K are still at 10-20 % of maximum at +0.14 eV, and E10% sits near +0.106 eV (Fig. 2k, m; Fig. 3g). At 10 K, k_B T = 0.86 meV and the Fermi function at +0.1 eV is exp(-116); equilibrium photoemission measures the spectral function times the Fermi function, so it probes only occupied states (C-001; C-002; C-003 includes the cutoff in its fits). The paper reads the signal as "extra electrons above Fermi level at CB that are transferred from the VB notch" (p. 5), argues that an exciton, as a composite boson, "will result in the deviation of Fermi distribution" (p. 6, no derivation), and rests the transfer on charge conservation (p. 4-5), although the VB apex lies below E_F in all films. The signal in Fig. 2k, m extends across the whole displayed momentum window, not along the CB. The energy resolution and the E_F reference are not stated, the Fermi-edge fit of Fig. S3 is shown for a sharp-edge EDC and the panel labelled 2L there does not resemble Fig. 2k. Alternatives that would give intensity above a reference E_F (a Fermi-level offset or inhomogeneity across the 1 mm^2 spot, resolution, background) are not tested. What would resolve it: a metal reference edge on the same system, the resolution, EDCs divided by f convoluted with the resolution, a second 2L film, and an explanation of the S3a label.

#### I-2: The VB-apex weight loss and its temperature dependence are not separated from the CDW or from interlayer hybridization, and "free holes" are not shown (B-03, D-05, E-05)

The VB apex lies near -0.1 eV (2L, 4L) and -0.15 to -0.17 eV (1L, 3L), all below E_F, so a loss of intensity there is not a hole population (B-03); no carrier count (CB or VB pocket areas against layer number, transport) is given. The 250 K change coincides with the disappearance of the folded VB at 200-250 K, which the paper itself labels the CDW transition (SI part F), in films where it cannot extract the CDW gap (SI p. 7). In bulk TiSe2 the exciton picture and the CDW are coupled; an exciton condensate "is nearly impossible to distinguish from a Peierls charge density wave" (C-004). The paper asserts that a CDW gives "band structure renormalization without introducing the spectra weight broadening" (E-05), which rests on a 1L overlay. The bulk 2 x 2 x 2 CDW has a two-layer period (the paper, p. 2; C-005 calls the bilayer "the two-dimensional limit for its 2 × 2 × 2 CDW order"), so the even-odd contrast could be a stacking effect on the CDW; interlayer splitting of the Γ-point VB (a thickness-dependent number of subbands) and mixed thickness are also open (the SI itself attributes a notch in a nominal 5L film to mixed thickness). What would resolve it: the CDW amplitude (diffraction or STM) and the folded-band intensity against temperature for the same films, a hole count, and a calculation with the CDW and interlayer hopping included.

#### I-3: The model is tuned to the data and was only computed for a bilayer (E-01, E-02, E-03, E-04)

The SI shows that a finite-Q excitonic instability criterion is met (an RPA zero contour, Fig. S9) in a two-band continuum model, which is the narrower statement that holds; it is not a self-consistent mean-field solution on top of a CDW (E-01). The exciton gap (0.2 eV), the exciton damping (0.2 eV, set "to account for the ARPES data"), the CB damping (0.2 eV), kappa = 5 and the ordering vector are inputs (E-02, E-03). The calculated CB spectral function has no Fermi factor and so cannot be compared with intensity above E_F (E-03). The model CB k_F of 0.089 Å^-1 differs from the measured 0.25-0.3 Å^-1 and the calculated VB apex (-0.33 eV) from the data by 0.1-0.2 eV (E-02). No calculation exists for 3L or 4L; the "paired bilayer plus unpaired top layer" picture of Fig. 4g is an assumption (why the unpaired layer is the top one and not the interface layer is not argued), although the paper's interlayer interaction acts between all layers (E-04). What would resolve it: parameters fixed from independent data, the same calculation for 3L and 4L with the CDW included, spectra with f(ω) and the resolution.

#### I-4: "Direct evidence of spontaneous exciton formation" (F-01, F-02)

The measurement is single-particle ARPES read through the model. The paper's own opening says direct observation of the pairing state "is still lacking". No pair-specific observable (the ±Q replicas or the anticrossing of the VB with the CB that the LO model predicts, a bound-state spectrum, a collective mode, an order parameter separate from the CDW) is shown. The data show a parity-dependent spectral change that weakens near 250 K; that is consistent with, but not specific to, excitons (I-1, I-2, I-3). What would resolve it: a measurement that differs between an excitonic order and a CDW, for example the replica or anticrossing predicted by the model with the Fermi-factor correction, together with the CDW amplitude of the same films.

## 4. Minor and cosmetic points

- A-01: "large area" and "precisely" are not quantified; area fractions of each layer number are missing, and the 4L film has sizeable 3L regions by eye (Fig. 1i).
- A-02: the 1L lattice constant recomputes from the SI inputs (62.3, 97.9, a_STO = 3.905 Å, Eq. S2) to 3.514 Å, against 3.57 ± 0.03 Å printed.
- A-03, E-06: "neglect lattice mismatch and interfacial strain effect" and "quantitatively agree" are stronger than the evidence (the paper itself invokes interface charge transfer and suppressed folding for 1L).
- B-05: the 1L CDW rests on a model; the data show no folding.
- C-02: the energy resolution is not stated; a ~36-42 meV edge is called "the total resolution ability" although a similar setup is reported at better than 10 meV (C-003).
- C-03, D-02, D-04: widths and the 250 K "transition" carry no error bars; the W(2L) is not "unchanged from 10 K to 230 K" (141 meV falls to 117 meV by 70 K); the 250 K change is one point of a 20 K grid.
- C-04: the SI Fermi-edge fit panel labelled 2L conflicts with Fig. 2k; no reference edge is shown.
- C-07: the cited theory predicts a rigid chemical-potential shift (about +60 meV in bulk), not intensity above E_F (C-002, C-003).
- C-08: at 5L and 6L the contrast weakens (88 and 123 meV), with mixed thickness invoked for the 5L notch.
- D-03: "3L agrees with the standard Fermi distribution" holds only qualitatively (differences of 20-40 meV); the two dashed-line labels in Fig. 3g appear interchanged (the dark line is 4.394 k_B T, the light line 2.197 k_B T).
- D-06, F-04: BEC statements are hedged by the paper and unsupported; F-03: the 250 K "excitonic transition" exceeds the bulk 190 K and coincides with the CDW range.
- F-05: novelty was not checked.
- Cosmetic: the text quotes the high-temperature VB peak at "-0.15 eV" while the figure arrows are at about -0.1 eV; SI captions for Fig. S4 and S5 do not match their panels; "APRES" typos; the reference [5] year is 2025 in its record; the SI cites "Ref. [8]" for a coupled-layer dielectric function that points to a graphene paper; no data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Opened in full text: Monney 2009 (C-002) and Monney 2010 (C-003) support the exciton-condensate model and ARPES line shapes in bulk TiSe2, with the Fermi-Dirac cutoff in the intensity; they predict or report a chemical-potential shift, not occupied intensity above E_F (the paper's use at p. 6 supports in part). Kogar 2017 (C-004) supports bulk signatures at TC = 190 K, with the caveat that excitonic and Peierls order are hard to separate and that the pairing is between bands. Opened at abstract level: Zhu 2023 (C-005; the bilayer STS study, framed as the 2D limit of the 2 x 2 x 2 CDW) and Lian 2019 (C-006; CDW gap hampers exciton formation in bulk). The ARPES review of Damascelli et al. (C-001), not cited by the paper, is the benchmark for the Fermi factor. Not opened [unverified]: [8], [16], [17], [30]-[32], [34]-[36], SI refs 8 and 9 (C-007 to C-016). Records of 33 of 35 looked-up references match; [5] shows a year difference (2024 against 2025) and [32] resolved first only to a preprint record (Phase 7 found its journal record, doi:10.1002/eem2.12879; C-014, record only).

## 7. Methods

The growth and structural characterisation are sound as far as they go (Fig. 1, S1, S2) with islands and holes acknowledged. The odd-layer control within one instrument is a strength. The ARPES analysis lacks resolution, E_F reference, a defined baseline for the 10-90 % width, error bars and repeat films; the Fermi factor is missing from the theory; SI captions and the Fig. 3g legend contain errors; the model has several inputs chosen to match the data; data and code availability is not stated (05_methods.md, Topics 1-8).

## 8. What would settle the open questions

1. (Smallest set for I-1 and I-4.) A gold or other metal Fermi edge on the same analyser and conditions; the energy resolution; the 2L and 4L CB EDCs divided by f(E, T) convoluted with the resolution; the same data on a second, independently grown 2L film; clarification of the Fig. S3a label.
2. The CDW amplitude of the same films against temperature and thickness (diffraction, STM or folded-band intensity), to separate a 2 x 2 x 2 parity effect from an excitonic effect (I-2).
3. A carrier count by layer number from the CB and VB Fermi/hole pocket areas, and transport on the same films (I-1, I-2).
4. A mean-field calculation with the CDW included, parameters fixed from independent data, for 2L, 3L and 4L, with f(ω) and the resolution applied (I-3).
5. A pair-specific observable: the ±Q replica or anticrossing of the VB with the CB predicted by the LO model, or a tunnelling or optical bound-state signature that follows the parity and the temperature dependence (I-4).
6. Error bars and a finer temperature grid between 200 and 270 K, with a second film (D-02, D-04, D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: even-layer VB broadens and opens a notch at its top | established |
| C-01: even-layer CB has broadening and extra signal above E_F | established |
| F-01: the features show that extra holes and electrons form spontaneous excitons | established in part |
| F-02: direct evidence of spontaneous exciton formation | established in part |
| E-02: the model reproduces the characterised band structures with exciton formation | established in part |
| E-04: interlayer coupling leads to the odd-to-even switch | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we realize the precisely control of the TiSe2 film thickness from 1 … | 2 | Partially Supported | Minor | Medium |
| A-02 | … 3.57 ± 0.03 Å for 1L, 3.54 ± 0.03 Å for … | 1 | Partially Supported | Minor | High |
| A-03 | These values are same to the bulk TiSe2, and do not show … | 1 | Partially Supported | Minor | Medium |
| A-04 | The ~2L sample surface are mainly covered by 2L TiSe2 with a … | 1 | Supported | none | Medium |
| B-01 | For the odd-layer (1L and 3L) TiSe2, the VB shows a typical … | 1 | Supported | none | High |
| B-02 | for the even-layer (2L and 4L) TiSe2, the spectra of the VB … | 2 | Supported | none | Medium |
| B-03 | this opening notch may suggest the non-full-filling of VB and the formation … | 3 | Unsupported | Major | High |
| B-04 | From 2L to 4L, the top VB at the Γ point shows … | 1 | Supported | none | Medium |
| B-05 | Although the band folding is absent in 1L TiSe2, our later band … | 2 | Partially Supported | Minor | Medium |
| B-06 | the depleted electrons from the notch of VB have to transfer to … | 3 | Unsupported | Major | High |
| C-01 | for the even-layers, there is significant broadening of spectra weight and extra … | 2 | Supported | none | Medium |
| C-02 | For the odd-layers, the broadening width is as narrow as ~40 meV, … | 1 | Unsupported | Minor | Medium |
| C-03 | for the even-layers, the widths significantly broaden to ~140 meV, and extend … | 2 | Partially Supported | Minor | Medium |
| C-04 | The green curves of the Fermi function confirm the correct calibration of … | 1 | Partially Supported | Minor | Medium |
| C-05 | implying the existence of extra electrons above Fermi level at CB that … | 3 | Unsupported | Major | High |
| C-06 | The electron-hole pairing exciton is a composite boson, thus will result in … | 3 | Unsupported | Major | High |
| C-07 | the extra intensity above the Fermi level can also be considered as … | 2 | Partially Supported | Minor | High |
| C-08 | More APRES data on the thicker TiSe2 (5L and 6L) also exhibit … | 2 | Partially Supported | Minor | Medium |
| D-01 | when the temperature is above 250 K, the notch of the VB … | 2 | Supported | none | Medium |
| D-02 | for the 2L TiSe2, the broadening width remains unchanged from 10 K … | 2 | Partially Supported | Minor | Medium |
| D-03 | … values of 3L agree with the standard Fermi distribution, only show … | 1 | Partially Supported | Minor | High |
| D-04 | … values of 2L show a distinct dip at the transition temperature … | 2 | Partially Supported | Minor | Medium |
| D-05 | The closing of VB notch and the recovery of Fermi edge at … | 3 | Unsupported | Major | High |
| D-06 | … values below 50 K may imply the possible BEC of the … | 3 | Unsupported | Minor | High |
| D-07 | More VT-ARPES spectra of 1L, 3L and 4L in the Supplementary Information … | 2 | Partially Supported | Minor | Medium |
| E-01 | Hartree-Fock level mean-field calculations demonstrate formation of finite-momentum excitons on top of … | 2 | Partially Supported | Major | Medium |
| E-02 | we reproduce the characterized band structures with spontaneous exciton formation | 3 | Partially Supported | Major | High |
| E-03 | A detailed computation leads to the spectra function of the CB shown … | 3 | Unsupported | Major | High |
| E-04 | the interlayer inter-band coupling in TiSe2 plays a key role, which leads … | 3 | Partially Supported | Major | High |
| E-05 | In principle, the formation of CDW mainly contributes to band structure renormalization … | 2 | Unsupported | Major | Medium |
| E-06 | Both the renormalized band structure and the Fermi energy quantitatively agree with … | 1 | Partially Supported | Minor | Medium |
| F-01 | These features indicate that the extra holes (notched VB) and electrons (broadening … | 3 | Partially Supported | Major | High |
| F-02 | Our results provide direct evidences of the spontaneous exciton formation | 3 | Partially Supported | Major | High |
| F-03 | the observed high transition temperature (250 K) of the excitonic state in … | 2 | Unsupported | Minor | High |
| F-04 | promising an excitonic condensate as versatile platform for realizing Bose-Einstein condensate (BEC) … | 2 | Unsupported | Minor | High |
| F-05 | This points to a novel odd-even effect in excitonic physics unreported before | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Damascelli, Z. Hussain and Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors (arXiv v1: Angle-resolved photoemission spectroscopy of the cuprate superconductors), Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |
| C-002 | C. Monney et al., Spontaneous exciton condensation in 1T-TiSe2: BCS-like approach, Phys. Rev. B 79, 045116 (2009) | full_text | confirmed |
| C-003 | C. Monney et al., Temperature-dependent photoemission on 1T-TiSe2: Interpretation within the exciton condensate phase model, Phys. Rev. B 81, 155104 (2010) | full_text | confirmed |
| C-004 | A. Kogar et al., Signatures of exciton condensation in a transition metal dichalcogenide, Science 358, 1314 (2017) | full_text | confirmed |
| C-005 | L. Zhu et al., Electron-Exciton Coupling in 1T-TiSe2 Bilayer, Chin. Phys. Lett. 40, 057101 (2023) | abstract | confirmed |
| C-006 | C. Lian, Z. A. Ali and B. M. Wong, Charge density wave hampers exciton condensation in 1T-TiSe2, Phys. Rev. B 100, 205423 (2019) | abstract | confirmed |
| C-007 | P. Chen et al., Dimensional Effects on the Charge Density Waves in Ultrathin Films of TiSe2, Nano Letters 16, 6331 (2016) | metadata | unverified |
| C-008 | T. Kaneko, Y. Ohta and S. Yunoki, Exciton-phonon cooperative mechanism of the triple-q charge-density-wave and antiferroelectric electron polarization in TiSe2, Phys. Rev. B 97, 155131 (2018) | metadata | unverified |
| C-009 | R. Wang et al., Susceptibility indicator for chiral topological orders emergent from correlated fermions, Phys. Rev. B 109, L241113 (2024) | none | unverified |
| C-010 | R. Wang, T. A. Sedrakyan, B. Wang, L. Du and R.-R. Du, Excitonic topological order in imbalanced electron-hole bilayers, Nature 619, 57 (2023) | metadata | unverified |
| C-011 | P. Chen et al., Charge density wave transition in single-layer titanium diselenide, Nature Communications 6, 8943 (2015) | metadata | unverified |
| C-012 | B. H. Moon, A. Mondal, D. K. Efimkin and Y. H. Lee, Exciton condensate in van der Waals layered materials, Nature Reviews Physics 7, 388 (2025) | none | unverified |
| C-013 | J. Zong et al., Inducing itinerant ferromagnetism by manipulating van Hove singularity in epitaxial monolayer 1T-VSe2, Science Bulletin 68, 990 (2023) | metadata | unverified |
| C-014 | M. S. Akhanda et al., Enhanced Thomson and Unusual Nernst Coefficients in 1T-TiSe2 Due to Bipolar Transport and CDW Phase Transition, Energy & Environmental Materials 8, e12879 (2025) | none | unverified |
| C-015 | E. H. Hwang, R. Sensarma and S. Das Sarma, Coulomb drag in monolayer and bilayer graphene, Phys. Rev. B 84, 245441 (2011) | metadata | unverified |
| C-016 | C. Riekel, Structure refinement of TiSe2 by neutron diffraction, J. Solid State Chem. 17, 389 (1976) | none | unverified |

## Appendix C: Limits of this review

- References [8], [16], [17], [30], [31], [32], [34], [35], [36] and SI refs 8 and 9 were not opened; statements that lean on them are marked unverified.
- Zhu 2023 (C-005) and Lian 2019 (C-006) were read at abstract level only; the bilayer STS paper's data were not examined.
- No systematic literature search for earlier thickness-parity effects in TiSe2 was made (F-05 is Cannot Evaluate).
- Values read from figures carry reading uncertainties of about ±3 to ±5 meV (Figs. 3g, S5h) and ±0.02 to ±0.03 eV (band positions); no raw data were available.
- The Fermi-function curves in Fig. 3g were compared by their plotted values; the legend labels may be swapped, as noted in D-03.
- The paper was read as PDF text and rendered page images; SI figures S7 to S10 were read from the text and not examined as images in detail.
- The Phase 7 check was done by a separate agent (see 07_verification.md).
