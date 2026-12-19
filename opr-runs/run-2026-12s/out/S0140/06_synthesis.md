# Review of "Cubic-Zn1-xMnxTe optical modes across the phonon and phonon-polariton regimes"

| | |
|---|---|
| Paper | arXiv:2610.40157, version v1 (submitted 29 Oct 2026), with its supplementary information (pp. 23-30 of the same PDF) |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-19); one of its references (Ref. 29) carries an erratum, see section 6 |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Raman scattering (backward and forward), one inelastic-neutron-scattering (INS) series, powder XRD and a one-Mn ab initio calculation on Bridgman-grown zincblende Zn1-xMnxTe (x = 0 to 0.67), and argues that the Zn-Te transverse-optic mode is a "duo" (a homo and a hetero environment), as the authors' percolation model predicts, in place of the single-mode-per-bond MREI picture. What holds: the two-band mTO spectra, a shoulder on the Zn-Te band at x = 0.51 to 0.67 in the direction the single-Mn calculation predicts, phonon-polariton features (PP^- and PP^int+) that depend on scattering angle as expected, and a two-oscillator LO description that reproduces the LO frequencies to 1 to 3 cm-1. What does not hold as written: that a duo is "found", that the forward-scattering data support a "change of paradigm", and that "the test is positive". The most important reason is that no line of evidence discriminates the duo from a single, disorder-broadened Zn-Te mode: the shoulder is not fitted or shown to be TO-polarised, the INS third component sits at about the instrument resolution on a twinned crystal, a two-oscillator system already gives three polariton branches, and the model agrees with the polariton data only after the hetero oscillator is removed by hand. The authors themselves write that the duo "can hardly be resolved ... experimentally" (p. 8).

**In plain language.** The authors look for a subtle splitting of one vibration of a crystal in which two kinds of metal atoms are mixed. They see hints of it in several kinds of measurement, but each hint is also what a single smeared-out vibration could give, and the one competing description was never fitted to the same data. The results are consistent with their idea and do not yet show that it is right.

## 2. What the paper establishes

- The sample series and its Raman spectra (A-01, D-01): two optical bands per composition, a lower Zn-Te and an upper Mn-Te band, in line with the older literature (abstracts of Refs. 24 and 27, which describe behaviour intermediate between one- and two-mode).
- A shoulder on the Zn-Te band at x = 0.67 and, less clearly, 0.51 (D-03), stated tentatively by the authors.
- A calculated local compression of Zn-Te bonds next to an isolated Mn and a computed upshift of about 5 to 6 cm-1 (C-01, C-02, read from Fig. 2).
- Angle-dependent phonon-polariton features: PP^- softening and the abrupt appearance of a sharp PP^int+ near the photon-line crossing (F-03; part of F-01), with LO+ sharp at all angles.
- A two-oscillator LO description that reproduces the observed LO frequencies (G-02; my recomputation from the paper's parameters agrees with Fig. 1 to 1 to 3 cm-1).
- The way the paper states the percolation model's "universality" matches the group's own earlier papers (B-02, Refs. 6 and 14 opened in full).
- Methods that are done well: polarisation series recorded at one spot per composition; Raman data shown as full-length spectra, so shoulders are visible; INS counting statistics adequate for the broadening trend; a clear statement of the sample limitations of the INS crystal; the supplementary information is included.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The Zn-Te duo is not shown to be a duo (H-01, D-02, D-04; H-02 Minor)

The central observation is a shoulder a few cm-1 above the main Zn-Te mTO peak at x = 0.51 to 0.67 (Fig. 2c). (a) No fit is given: no positions, widths, areas or errors, and no one-peak versus two-peak comparison (Q-1). (b) The TO symmetry was analysed for "the main ZnTe-like peak" at x = 0.12 and 0.37; the polar plot for x = 0.67 is not shown (Fig. S2h is labelled x = 0.37 in the figure, p. 27), and x = 0.51 is "not so positive" (p. 4). (c) LO+ and LO^int are strong in a geometry that should forbid LO; at x = 0.67 the model's LO^- and LO^int (≈ 169 and ≈ 176 cm-1, Fig. 1, read at 600 dpi) lie ≈ 1.5 cm-1 above the main Zn-Te component (≈ 167.5 cm-1) and within the span of the upper shoulder read in Fig. 2c (≈ 173 to 178 cm-1). (d) The assignment of the upper component to a "pure-Mn environment" and of mixed environments to the lower one is an input: the ab initio cell has one Mn, where a single Mn neighbour already upshifts a bond; with that definition the ratio would be 0.66:1 at x = 0.37, not 6:1. The quoted ratios (~2:1, ~1:1, ~6:1, ~50:1) agree with the formula (2.8:1, 1.2:1, 6.3:1, 68:1; recomputed) and not with measured areas. (e) The conclusion says the duo is "evidenced" (p. 8), the results say "positive signs" and that it "hardly emerges" (p. 4); because the next clause of the conclusion carries the caveat, that sentence (H-02) is a Minor wording point, and the overstatement that matters is the abstract's "found" (H-01). What would resolve it: two-component fits with errors and per-component polarisation dependence at x = 0.37 to 0.67, and a multi-Mn calculation giving the splitting and area ratios without adjustable environment classes.

#### I-2: The INS "distinct duo" is at the resolution limit on a twinned crystal (E-01, E-03; Minor after verification)

At (3 3 0) three Gaussians are fitted with the middle one about 2.0 meV (≈ 16 cm-1) above the main peak, against a stated resolution of 1 to 2 meV (about 1.7 meV at 20 meV by interpolation). No fit parameters, uncertainties or goodness of fit are given and no 2- versus 3-component comparison; several points lie 2 to 3 error bars from the curve by eye. The spacing is about three times the calculated gap, with no zone-boundary calculation. The crystal contains a second grain and twins, and the claim that this is "not so critical" because the mTO modes are "nearly dispersionless" (p. 10) is not supported, given the paper's own statements that the mTO modes disperse by a few cm-1 and that the LO branch is "much dispersive". The authors call the data "indicative only" (p. 5) and their conclusion does not rely on INS to resolve the duo (p. 8), so under the rubric this issue is Minor: every conclusion stands with the INS reduced to a hint. The abstract of the cited INS precedent (Ref. 30) says the doublet survives nearly unchanged to the zone edge, not that it grows. What would resolve it: tabulated resolution-convolved fits with errors, a 2- versus 3-component comparison, and a single-domain crystal or a reciprocal-space map.

#### I-3: The forward-scattering data do not discriminate three modes from two (F-01, F-02)

The argument counts three polariton features and infers three oscillators. By the paper's own account a two-oscillator (MREI) system already has three polariton branches (p. 11). The branch that would be new, PP^int-, lies within about 3 cm-1 of the Zn-Te mTO position, which the same spectra show in backward scattering, and the authors say forward spectra contain a reflected backward-mTO signal (p. 12); no component analysis separates them. PP^- and PP^int+ are consistent with an MREI picture (the PP^int+ at ≈ 188 cm-1 lies on the S-branch between the two-oscillator LO^- at ≈ 183 and the Mn-Te mTO at ≈ 194 cm-1). A two-oscillator model was never fitted to the same spectra with equal freedom. Angle series exist for two compositions only (x = 0.37, 0.67). Refs. 24 and 27 (abstracts) already describe the older picture as intermediate between one- and two-mode, and Ref. 14 treats MREI as the well-matched limit of the percolation model. What would resolve it: fits of two- and three-oscillator models, with the same freedom and input uncertainties, to the forward series.

#### I-4: The polariton "anomalies" are explained by assumed structure and imposed decoupling (F-06, F-07; F-05 Minor)

The sharpness of PP^int+ is attributed to an assumed fine structure of three equally spaced sub-oscillators "sufficient to fix ideas"; the shifts of PP^int± by 2 to 5 cm-1 are attributed to "PP-decoupling" of the two Zn-Te oscillators. In the paper's own dielectric-function model all oscillators couple through the macroscopic field, and the "uncoupled" curves in Fig. 4b are made by deleting oscillators (a variant of the model, which the data approach more closely); the same paper treats the E_L coupling of the same duo as strong (p. 8). The nominal three-mode PP^- lies at ≈ 133.5 cm-1 against ≈ 138 cm-1 observed (±1 cm-1); deleting the hetero oscillator (14% of the Zn-Te strength at x = 0.37; recomputed) closes the gap, which is a one-parameter adjustment. A toy two-oscillator calculation with the paper's parameters (speculation, assumptions in F-04) shows PP^- moving by about 50 cm-1 per unit of group index, i.e. ≈ 4 cm-1 for a 2% error in n_g, and by a few cm-1 for an angular spread of the paper's Δθ ≈ ±0.5°; either is as large as the 4.5 cm-1 disagreement. The truncated curves are a fair competitor to the full model, and the data lie nearer them (F-07 Partially Supported), but the margin has no uncertainty budget. The assumed three-sub-oscillator structure is illustrated by the authors as an assumption ("arbitrarily ... sufficient to fix ideas", p. 6), so F-05 is Minor. The model inputs are partly fitted and no uncertainty budget exists. What would resolve it: a model with both Zn-Te oscillators coupled through the field reproducing the data within a stated uncertainty, and an independent θ.

#### I-5: The premise and the verdict are overstated (B-01, H-03)

Zn1-xMnxTe is presented as the "minimum" distortion case (Δa/a ≈ 2.75%). The paper's own Fig. S1b line gives ≈ 4.1 ± 0.3% between its end members (recomputed from values read at 300 dpi) and ≈ 2.8% over the explored range x ≤ 0.67, so 2.75% may refer to the explored range, which the paper does not say; the 0.8% of the calculated relaxed bond lengths (Fig. 2b) is a different quantity and is not counted as a rival value. Ref. 14 (opened in full) gives Al1-xGaxAs, with ΔL/L ~ 0.8% and ΔRc/Rc ~ 1.6%, as the well-matched MREI-limit example; Zn1-xMnxTe is mismatched about 3 to 5 times more in length (even 2.75% is 3.4 times 0.8%) and 7 times more in covalent radius; the same Ref. 14 gives ΔL/L ~ 4.0% for the Zn1-xMgxS it shows a duo for, as large as the ≈ 4.1% end-member value. "The test is positive" (Abstract) is stronger than the results: no competing model is fitted, one alloy is tested, by the group that proposes the model (whose well-matched limit is MREI, so a null result is hard to obtain), and the authors' conclusion says the duo "can hardly be resolved". What would resolve it: pre-stated criteria for a positive outcome and a table of mismatch parameters from stated sources.

## 4. Minor and cosmetic points

- XRD is shown for two of five samples (A-02); no XRD or a(x) point for x = 0.51; x = 0.67 "not shown".
- The middle composition is x ≈ 0.33 in Fig. S1b and 0.37 in the text and Figs. 2-4; the Fig. 4 caption says Zn0.67Mn0.33Te; the stated composition accuracy is 1 at.% (A-03).
- Surface Raman homogeneity of <1 cm-1 corresponds to Δx ≲ 0.06; bulk not checked (A-04).
- The ab initio set-up is not described (functional, Mn d treatment) and the computed relaxed Mn-Te/Zn-Te bond contrast is 0.8% (C-01; a different quantity from the parent mismatch); the gap being "a priori visible by RS (~0.3 cm-1)" ignores the 12 to 20 cm-1 intrinsic width (C-02).
- The Ref. 27 comparison at x = 0.19 (D-05) and the ratios ~6:1 and ~50:1 are formula values, not fits.
- The number of Gaussians in the INS fits is not tested (E-02); the caption says (3 3 0) is at "90%" of the zone, the Methods say exactly at the boundary (E-04, Cosmetic).
- Anomalies of 2 to 5 cm-1 have no uncertainty budget (F-04); the θ scale is a model output (F-08, F-09); the THz-photonics remark has no measured lifetime or velocity (F-10).
- The MnTe inputs are adjusted, and the fit that fixes the Faust-Henry coefficient is "not shown" (G-01); τmax comparison has no uncertainty and Ref. 29 was not read in full (G-03).
- Citation form: Ref. 22's first author is Happo (printed "Happ"); Refs. 28/51 and 4/45 are duplicates; "Mg-Te" for Mn-Te (SI p. 24); "Zn0.63Mn0.67Te" (Fig. S3), "Zn0.31Mn0.67Te" (Fig. S4c); Fig. S3 caption "θ~12°" against 0.12° in the figure; Fig. S2 caption (g,h) x = 0.67 against x = 0.37 in the panel; the supplementary link is the placeholder "https://..."; Refs. 47 and 48 do not support statements about these crystals; the energy axis of the Raman trace in Fig. 2e is offset by ≈ 3 to 4 cm-1 from Fig. 2c.

## 5. Concerns raised at intake

Not applicable: standard review (the intake question was not asked because the run was automated).

## 6. References

Opened in full text: Ref. 14 (Elmahjoubi et al., Sci. Rep. 2025) and Ref. 6 (Alhaddad et al., Sci. Rep. 2025): both state the model as the paper says (B-02, B-04); Ref. 14 also states MREI as the limit for well-matched alloys with Al1-xGaxAs as the example, which bears on the "minimum distortion" premise (I-5). Abstract only (via the OpenAlex record): Ref. 27 (Peterson et al.: optical phonons intermediate between one- and two-mode; the paper's x = 0.19 comparison not checked), Ref. 29 (Alhaddad et al., JAP 2023: second-neighbour fine structure and E_T coupling described; the τ comparison not checked; the record carries an erratum, doi:10.1063/5.0150353, which in Phase 7 was read via OpenAlex: it completes an affiliation and corrects the x value at the bottom of Fig. 2(a) of that article from x = 1 to x = 0, and does not concern the τ comparison), Ref. 22 (Happo et al.: bond lengths almost unchanged; first author printed Happ), Ref. 24 (Oles & von Schnering: needed next-nearest-neighbour force constants), Ref. 15 (Liu et al.: refractive index below the gap; the source of 2.75% not checked), Ref. 30 (Rao et al.: doublet survives to the zone edge, not shown to grow). Not read: all other references (no identifier or no access); the full texts of Refs. 15, 22, 24, 27, 29 and 30.

## 7. Methods

Sound: polarisation series at one spot, full-length spectra, INS counting time, an honest statement of the INS crystal's limitations, and a model that reproduces the LO frequencies. Gaps: no fit parameters or uncertainties anywhere; θ and the refractive index enter the polariton comparison as model outputs or film data; the competing two-oscillator model is not fitted; INS resolution and domains; ab initio details; composition labelling; availability of data and code ("upon reasonable request"; placeholder supplementary link). Details are in `05_methods.md`.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings (no Critical finding):

1. Two-component fits with errors and per-component polarisation dependence of the Zn-Te band at x = 0.37, 0.51, 0.67 (I-1).
2. Two- and three-oscillator model fits to the same forward-scattering series with equal freedom and stated input uncertainties, and an independent determination of θ (I-3, I-4).
3. A multi-Mn (random-cell) calculation of the Zn-Te mTO splitting and area ratios, with the set-up documented (I-1).
4. INS: tabulated resolution-convolved fits with errors and a component-number comparison, on a single-domain crystal, with a zone-boundary calculation (I-2).
5. A consistent composition label with ICP-OES values and uncertainties, XRD for every sample, and a table of mismatch parameters from stated sources (I-5, minor points).
6. A deposit of the raw spectra and the RCS code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: "the lattice mismatch hits minimum (Δa/a~2.75%...)" / "nearly lattice-matched ... benchmark" | established in part |
| F-02: "the three PPs support an effective change of paradigm from MREI/2-mode to percolation/3-mode" | established in part |
| F-06: "the slight homo/hetero difference ... suffices to prevent an effective ET-coupling" | established in part |
| H-01: "The short Zn-Te bond is found to exhibit a compact optical-duo distinguishing homo from hetero local bond environments" | established in part |
| H-03: "the test is positive, reinforcing the status of the percolation scheme as a robust decryptor" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zn1-xMnxTe single crystals at well-separated compositions x (x=0, 0.12… | 1 | Supported | none | High |
| A-02 | The zb-structure is attested throughout by powder X-ray diffraction ei… | 1 | Partially Supported | Minor | Medium |
| A-03 | The lattice parameter a depends linearly on x (Fig. S1) measured (with… | 1 | Partially Supported | Minor | Medium |
| A-04 | a large crystal (~75 mm3) with homogeneous composition (the Raman shif… | 1 | Partially Supported | Minor | Medium |
| B-01 | Besides, the lattice mismatch hits minimum (Δa/a~2.75%, Mn-Te being th… | 2 | Partially Supported | Major | Medium |
| B-02 | The percolation model successfully applied to all tested SCA so far, w… | 2 | Supported | none | Medium |
| B-03 | the parent-like Zn-Te and Mn-Te bond lengths (l) are preserved at any … | 1 | Supported | none | Medium |
| B-04 | Zn1-xMnxTe is a special case in that the small-Rc substituent, i.e., Z… | 2 | Supported | none | Medium |
| C-01 | An isolated Mn atom in a large (64-atom) zb-ZnTe supercell (x~0) gener… | 1 | Supported | none | Medium |
| C-02 | Small as it is (~5 cm-1), the mTO^Mn_Zn-Te − mTO^Zn_Zn-Te frequency ga… | 2 | Partially Supported | Minor | Medium |
| D-01 | Pure-mTO zb-Zn1-xMnxTe backward-RS spectra display separate Zn-Te (low… | 1 | Supported | none | High |
| D-02 | The Zn-Te duo and the Mn-Te mode are genuine mTO modes at any x, as wa… | 2 | Partially Supported | Major | Medium |
| D-03 | Looking closely, the Zn-Te signal around maximum zb-alloying (x=0.51, … | 2 | Supported | none | Medium |
| D-04 | According to the ab initio insight (Fig. 2a), the lower and upper mode… | 3 | Unsupported | Major | Medium |
| D-05 | The Zn-Te duo nevertheless persists in the form of a slightly asymmetr… | 1 | Partially Supported | Minor | Low |
| E-01 | The Zn-Te mTO-duo, while compact when probed by RS near the BZC (λ~10²… | 2 | Partially Supported | Minor | Medium |
| E-02 | Small error bars due to large neutron-counting times (six hours per sp… | 1 | Partially Supported | Minor | Medium |
| E-03 | Even if an obstacle for a reliable study of the acoustic modes, this i… | 2 | Unsupported | Minor | Medium |
| E-04 | The mTO signal is specifically probed at ~10% of the BZsize, near the … | 1 | Partially Supported | Cosmetic | High |
| F-01 | At any x, cross-polarized zb-Zn1-xMnxTe forward-RS spectra taken with … | 2 | Partially Supported | Major | Medium |
| F-02 | Altogether, the three PPs support an effective change of paradigm from… | 3 | Partially Supported | Major | Medium |
| F-03 | First (anomaly 1), the high-frequency (superscript) PP^int+ (probed at… | 1 | Supported | none | Medium |
| F-04 | Second (anomaly 2), at θmin PP^int− and PP^int+ emerge at lower freque… | 2 | Partially Supported | Minor | Medium |
| F-05 | To our view, anomaly 1 reflects an intramode transfer of oscillator st… | 2 | Unsupported | Minor | Medium |
| F-06 | the slight homo/hetero difference in local lattice distortions around … | 3 | Partially Supported | Major | Medium |
| F-07 | The Zn1-xMnxTe PP-RCS at θmin =0° calculated for the 632.8 nm laser li… | 2 | Partially Supported | Major | Medium |
| F-08 | Remarkably, θc is also critical with respect to the PP^int+ mode, subj… | 2 | Partially Supported | Minor | Medium |
| F-09 | The accurate θ value per forward-RS spectrum was derived from the crit… | 2 | Partially Supported | Minor | Medium |
| F-10 | Notably, just beyond the S-like extinction, PP^int+ is fast (photon-li… | 2 | Unsupported | Minor | Medium |
| G-01 | The last three values were adjusted in this work so as to best fit the… | 1 | Partially Supported | Minor | Medium |
| G-02 | So, in first approximation a MREI model of two {LO^Zn_Zn-Te, LO_Mn-Te}… | 1 | Supported | none | Medium |
| G-03 | Remarkably, zb-Zn1-xMnxTe achieves a higher bond-mixing (τmax~0.5 at x… | 1 | Partially Supported | Minor | Low |
| H-01 | The short Zn-Te bond is found to exhibit a compact optical-duo disting… | 3 | Partially Supported | Major | Medium |
| H-02 | A Zn-Te TO-duo marking a difference in lattice relaxation around Zn-Te… | 2 | Partially Supported | Minor | High |
| H-03 | So, the test is positive, reinforcing the status of the percolation sc… | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Elmahjoubi et al., Hexagonal Zn1-xMgxS sheds light on the lattice dynamics of atomic alloys, Sci. Rep. 15, 34523 (2025) | full_text | confirmed |
| C-002 | Alhaddad et al., Taxonomy of high-pressure vibration spectra of zincblende semiconductor alloys based on the percolation model, Sci. Rep. 15, 1212 (2025) | full_text | confirmed |
| C-003 | Peterson et al., Raman scattering from the vibrational modes in Zn1-xMnxTe, Phys. Rev. B 33, 1160 (1986) | abstract | confirmed |
| C-004 | Alhaddad et al., Raman study of Cd1-xZnxTe phonons and phonon-polaritons, J. Appl. Phys. 133, 065701 (2023) | abstract | confirmed |
| C-005 | Happo et al., Zn, Mn and Te K-edge EXAFS studies of Zn1-xMnxTe, J. Phys.: Condens. Matter 8, 4315 (1996) | abstract | confirmed |
| C-006 | Oles & von Schnering, Raman and infrared studies of optical phonons in Zn1-xMnxTe mixed crystals, J. Phys. C 18, 6289 (1985) | abstract | confirmed |
| C-007 | Liu et al., Optical properties of epitaxial ZnMnTe and ZnMgTe films, J. Appl. Phys. 91, 2859 (2002) | abstract | confirmed |
| C-008 | Rao et al., Lattice dynamics of the model percolation-type (Zn,Be)Se alloy, Phys. Rev. B 89, 155201 (2014) | abstract | confirmed |
| C-009 | Wang et al., The role of nitrogen-nitrogen pairs in the deviation of the GaAsN lattice parameter from Vegard's law, J. Appl. Phys. 96, 2010 (2004) | abstract | confirmed |
| C-010 | Douvris et al., How ICP-OES changed the face of trace element analysis, Sci. Total Environ. 905, 167242 (2023) | metadata | unverified |

## Appendix C: Limits of this review

- References other than C-001 and C-002 were read at the abstract level only (via an open bibliographic index); full texts of Refs. 15, 22, 24, 27, 29 and 30 were not reached, and the erratum on Ref. 29 was read only as the OpenAlex record (affiliation and a Fig. 2(a) axis label). Statements that rest on them are marked in the claim blocks and in section 6.
- The numeric estimates of the angular-spread effect (F-04) and the two-oscillator LO frequencies (G-02) are my own, from parameters read off the paper's figures; the former is a toy-model sensitivity estimate, not a prediction, with assumptions stated.
- Values read off figures carry reading uncertainties of 1 to 2 cm-1, 0.2 meV, 0.003 Å and 0.01 in x as stated in the blocks.
- Not evaluated: the HEA perspective paragraph (no testable claim); the SIESTA calculation could not be reproduced; the INS raw data and fits are not available; the supplementary link in the paper is a placeholder, and no material beyond the PDF was reached; the "not shown" items (XRD at x = 0.67, the symmetry analysis at x = 0.51, the fit of C_FH, the attempts on PP^int-) could not be examined.
- Citation verification is partial: ten outside sources are listed in citations.json, all confirmed against Crossref or arXiv records; nine were opened at abstract or full-text level (two in full text) and one (Douvris et al., the paper's Ref. 47) only as a record, so it is unverified; the one remark that rests on it is marked in 03_scrutiny/group_A.md.
