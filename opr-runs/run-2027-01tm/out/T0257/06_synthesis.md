# Review of "Epitaxial growth of topological insulator β-Ag2Te thin films"

| | |
|---|---|
| Paper | arXiv:2603.15406v1 (published as Appl. Phys. Lett. 128, 151903; published version not read) |
| Notices on the paper | none found (arXiv listing; Crossref and OpenAlex for the published DOI) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE growth of about 30 nm β-Ag2Te films on InP(111)A and their XRD, STEM/EDX and magnetotransport. The growth result is solid out of plane: sharp (002)-type reflections, a 0.10° rocking curve and a cross-section whose FFT matches the calculated pattern. The Hall data are internally consistent. Three things go further than the evidence shown. The in-plane epitaxial relationship and single-crystallinity are not measured. Two-dimensional conduction rests on a thickness series placed in supplementary material that was not available. The activation energy, and the inference from it about band structure and Fermi level, depends on the assumed form of the fit. No finding is rated Critical. One smaller point also matters for surface studies: the paper's own EDX data show an indium-rich signal at the top surface, where the text says no segregation was observed.

**In plain language.** The authors made very thin, well-ordered crystal films of a material expected to conduct on its surfaces but not inside. The films look good, but the evidence that the electricity flows only in a thin sheet is not included in the version reviewed, and it is not shown that the film is one crystal all over.

## 2. What the paper establishes

- A growth recipe giving (002)-oriented β-Ag2Te on InP(111)A, with a clear Te-flux dependence (A-02, A-05 to A-09, A-17).
- A film about 29–30 nm thick with uniform composition through its body and one orientation in the imaged region, matching the calculated reciprocal lattice (A-10, A-12, A-13).
- p-type Hall response at low temperature, n-type at high temperature and two coexisting carriers in between; p = 1.0×10¹² cm⁻² and μ = 400 cm²/Vs at 2 K recompute from Fig. 4 (B-03, B-09, B-10, B-12 to B-14).
- A reasonable starting film for heterostructure work (D-04), and a correctly hedged statement that surface states are one possible origin (C-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Epitaxy and single-crystallinity are shown out of plane and locally only (A-01, A-03, A-16)

The evidence is θ-2θ scans, rocking curves and one cross-section field about 40 nm wide (Figs. 2, 3). None of these measures how the film is rotated about the surface normal over a wide area, and the paper states no in-plane relationship with InP. A 2–3 nm disordered layer separates film from substrate. The film is annealed at 250 °C, above the β→α transition at 140 °C (p. 4), so it forms cubic and turns monoclinic on cooling, on a threefold substrate. Several rotational variants are an ordinary outcome to exclude (hypothesis; a φ scan with one set of film reflections per substrate period would falsify it). Single-domain growth on InP(111)A has been shown for Bi2Se3 [C-001], so it is possible, but has to be demonstrated. **Resolve with:** φ scans or a pole figure; diffraction across the interface.

#### I-2: Two-dimensional conduction and an insulating bulk are not shown by the material supplied (B-01, B-02, B-15)

The main-text data come from one film of one thickness. Dimensionality rests on "supplementary materials S1 and S2" (p. 8), which are not in the arXiv version and could not be obtained. At 2 K the sheet density, spread over 29 nm, is 3.4×10¹⁷ cm⁻³, so a degenerate bulk or impurity-band hole gas would give the same Hall data; a conducting interface layer (which the paper raises) or a surface accumulation layer would too. Eq. (1) assumes a two-dimensional channel and so cannot test it. What the data show is that the thermally activated electrons freeze out. **Resolve with:** sheet conductance and density against thickness [C-002], and Rxx(B) at several angles.

#### I-3: The activation energy cannot carry the band-structure conclusion (B-07)

Calculation by this review: a refit of the curve digitised from Fig. 4a reproduces Ea = 30.4 meV with the paper's form. Multiplying the activated term by (T/100 K)^n changes it to 5–14 meV (n = +3/2) or 46–51 meV (n = −3/2). Over fit ranges ending at 150–200 K the paper's constant prefactor (n = 0) fits best (rms about 0.5% against 1.1–2.6%), so 30 meV is a fair description of that window; extended to 300 K, n = −3/2 fits better (2.5% against 4.6%). The choice is not justified and no uncertainty is given. The Hall densities likewise give about 28 meV or about 1 meV depending on the prefactor. Agreement with a bulk value, which could not be checked [C-006], therefore does not show that band structure and EF are reproduced. **Resolve with:** ARPES or tunnelling, or a demonstration that Ea is stable against the model.

#### I-4: The surface-Dirac-state platform is a prospect, not a result (C-05)

No measurement identifies a surface state in these films. The paper says so for the origin of the 2D channel (p. 9), but the abstract's platform sentence and the title's label carry no qualification; that rests on work on the material in other forms [C-003, C-005]. **Resolve with:** quantum oscillations with a π phase, ARPES, or antilocalisation against thickness.

## 4. Minor and cosmetic points

- **Indium at the vacuum surface (A-14, Contradicted).** The text says "no additional crystalline phase or elemental segregation was observed at the vacuum surface" (p. 6). In Fig. 3b, In rises from about 3–4 at.% in the film to about 18 at.% (±3, read) in about the outermost nanometre while Ag drops from about 62 to 47 at.%; Fig. 3e shows faint In-rich patches there. P rises only to about 6 at.%. Lamella preparation, a cap or In migration during the anneal could cause it; the paper describes no preparation or cap and does not mention the signal. The film body and the headline conclusions are unaffected, but the sentence needs correcting, and surface or interface users need to know the origin (XPS or a capped lamella).

![In signal at the top surface](figures/fig3_In_surface.png)

*What to look at: the In (purple) trace at distance 0 and the purple patches along the top of the map. From Fig. 3b and 3e of Takegawa et al., arXiv:2603.15406v1 (arXiv non-exclusive licence); cropped and placed side by side.*

- Calling the low-temperature hole channel "consistent with" two dimensions is not a demonstration of it (B-11; see I-2).
- Rs and Rb are defined the wrong way round after Eq. (1): Rs is the metallic channel's low-temperature resistance, Rb the activated prefactor (B-05).
- The fit is drawn only from about 25 to 200 K, not stated; the quoted parameters give 11.3 kΩ at 2 K against about 14.7 measured, and 1.6 against 2.2 kΩ at 300 K (B-05).
- The Fig. 4a inset puts EF inside the surface gap, but EF 84 meV below a Dirac point that lies inside an 80 meV gap would be below the surface valence-band edge (C-03).
- EF estimate: a single velocity is used for a cone predicted to be strongly anisotropic, with equal population of a free surface and a disordered interface (C-02).
- Reference [16] is about Zn1−xCrxTe and does not support the mobility and effective mass of β-Ag2Te (D-02).
- "Half-integer" quantum Hall effect: the abstract of [21] reports a "nondegenerate integer" one (D-01).
- Reference [28] is a Bi2Se3 study, not (Bi,Sb)2Te3 or Bi2(Te,Se)3 (B-04). Its journal is Phys. Rev. B, not Phys. Rev. Lett.; [31] is from 1966, not 1996; [26] is J. Phase Equilib. Diffus. 31, 509.
- 2Ea = 60 meV is just below the quoted 64–80 meV (optical sources not checked); a later calculation gives about 35 meV (B-08).
- p-type conduction is not shown to be surface conduction (C-04); that no doping is needed (D-03), "scalable" (D-05) and the oxide origin of the interface layer (A-15) are asserted without test; "free from major structural defects" holds for the imaged field (A-11); ref. [23] shows (00l) plates but does not state plane stability (A-04); no source could be checked for the 29–33 meV comparison (B-06).
- Unstated: X-ray wavelength, lamella preparation, contact geometry, current, number of devices, β angle. No data statement.

## 6. References

[19] supports the TI prediction and gap. [20], [23] and [29] support part of their use. [16] and [28] do not support theirs. [21], [22], [24], [30], [31], [32] could not be read well enough; in particular neither source given for vF could be checked, nor the optical gaps.

## 7. Methods

XRD out of plane and the FFT-to-calculation comparison are well done, and the Hall analysis recomputes. Gaps: no in-plane diffraction, no lamella or cap description, no magnetoresistance, no fit range or uncertainties, one film per condition, supplement unavailable.

## 8. What would settle the open questions

Smallest set resolving the Major findings:

1. Show the thickness series (S1, S2).
2. φ scans or a pole figure of film and substrate.
3. Fit range, uncertainties and prefactor test, or spectroscopy of EF.

Further: lamella preparation and cap, plus XPS of the surface; Rxx(B) with tilt; gating or quantum oscillations; repeat growths.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: epitaxial growth by MBE | established in part |
| A-02: XRD confirms (002) orientation | established |
| A-03: TEM confirms epitaxial arrangement | established in part |
| B-01: two-dimensional metallic conduction | not established |
| B-02: bulk remains insulating | established in part |
| B-15: thickness dependence supports confinement | not established |
| C-05: platform for surface Dirac states | established in part |
| D-04: platform for heterojunction design | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | epitaxial growth | 2 | Partially Supported | Major | Medium |
| A-02 | (002) orientation | 1 | Supported | none | High |
| A-03 | epitaxial atomic arrangement from TEM | 2 | Partially Supported | Major | Medium |
| A-04 | (002) plane stability | 1 | Partially Supported | Minor | Medium |
| A-05 | (002) spacing | 1 | Supported | none | High |
| A-06 | Ag impurity in sample A | 1 | Supported | none | High |
| A-07 | Laue fringes | 1 | Supported | none | Medium |
| A-08 | rocking curve widths | 1 | Supported | none | High |
| A-09 | Te flux controls quality | 1 | Supported | none | Medium |
| A-10 | film thickness | 1 | Supported | none | Medium |
| A-11 | free from major structural defects | 2 | Partially Supported | Minor | Medium |
| A-12 | FFT matches calculation | 1 | Supported | none | High |
| A-13 | uniform composition | 1 | Supported | none | High |
| A-14 | no segregation at the vacuum surface | 1 | Contradicted | Minor | Medium |
| A-15 | interfacial layer is oxide or sacrificial | 1 | Unsupported | Minor | Medium |
| A-16 | single-crystalline film | 2 | Partially Supported | Major | Medium |
| A-17 | growth procedure | 1 | Supported | none | High |
| B-01 | two-dimensional metallic conduction | 2 | Cannot Evaluate | Major | Medium |
| B-02 | bulk remains insulating | 2 | Partially Supported | Major | Medium |
| B-03 | shape of Rxx(T) | 1 | Supported | none | High |
| B-04 | comparison with other TIs | 1 | Partially Supported | Minor | Medium |
| B-05 | parallel-conduction fit | 1 | Partially Supported | Minor | High |
| B-06 | Ea agrees with bulk reports | 1 | Cannot Evaluate | Minor | Low |
| B-07 | band structure and EF reproduced | 2 | Unsupported | Major | Medium |
| B-08 | gap consistent with 2Ea | 1 | Partially Supported | Minor | Medium |
| B-09 | p-type at low T | 1 | Supported | none | High |
| B-10 | n-type at high T | 1 | Supported | none | High |
| B-11 | 2D holes, 3D electrons | 2 | Partially Supported | Minor | Medium |
| B-12 | two carrier types | 1 | Supported | none | High |
| B-13 | activated electrons | 1 | Supported | none | High |
| B-14 | hole density and mobility | 1 | Supported | none | High |
| B-15 | thickness dependence | 2 | Cannot Evaluate | Major | High |
| C-01 | surface states as one possibility | 1 | Supported | none | High |
| C-02 | Fermi energy from Dirac relation | 2 | Partially Supported | Minor | Medium |
| C-03 | band bending | 2 | Unsupported | Minor | Medium |
| C-04 | p-type versus n-type in bulk | 2 | Partially Supported | Minor | Medium |
| C-05 | platform for surface Dirac states | 2 | Partially Supported | Major | Medium |
| D-01 | TI prediction and experimental support | 1 | Partially Supported | Minor | Medium |
| D-02 | mobility, effective mass and reference [16] | 1 | Unsupported | Minor | High |
| D-03 | no doping needed | 2 | Unsupported | Minor | Medium |
| D-04 | platform for heterojunction design | 1 | Supported | none | Medium |
| D-05 | scalable route | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Guo et al., Appl. Phys. Lett. 102, 151604 (2013) | abstract | confirmed |
| C-002 | Bansal et al., Phys. Rev. Lett. 109, 116804 (2012) | full_text | confirmed |
| C-003 | Zhang et al. [19] | full_text | confirmed |
| C-004 | Ai et al. [23] | full_text | corrected |
| C-005 | Sulaev et al. [20] | full_text | confirmed |
| C-006 | Leng et al. 2023 [21] | abstract | corrected |
| C-007 | Leng et al. 2020 [22] | abstract | confirmed |
| C-008 | Lee et al. [24] | abstract | corrected |
| C-009 | Wang et al. [28] | abstract | corrected |
| C-010 | Zhang et al. [29] | full_text | corrected |
| C-011 | Gao et al. [30] | abstract | confirmed |
| C-012 | Saito et al. [16] | abstract | confirmed |
| C-013 | Dalven [31] | metadata | unverified |
| C-014 | Vassilev et al. [32] | metadata | unverified |
| C-015 | Gierlotka et al. [26] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary sections S1 and S2 were not available: none on arXiv; the publisher page returned HTTP 403.
- The published version was not read; findings apply to arXiv v1.
- [21], [22], [24] read as abstracts only (no open copy found); [30] abstract only (repository host blocked); [31], [32] and [26] record only (so the [26] correction rests on the Crossref record).
- No raw data. Values read from figures carry reading uncertainty; the refit uses a digitised curve.
