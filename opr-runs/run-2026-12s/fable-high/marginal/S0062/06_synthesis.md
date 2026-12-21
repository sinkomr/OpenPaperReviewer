# Review of "Observation of stacked vortex structure with number controllable Majorana zero mode in Bi2Te3/FeTe heterojunction"

| | |
|---|---|
| Paper | arXiv:2610.17701, version v1 (13 October 2026) |
| Notices on the paper | none found on the arXiv record (checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

Citation verification: all

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The review was made from the 19-page preprint alone. The paper's Methods section and its supplementary figures are cited in the text (Figs. S2 to S4, S6 to S8, S10 and S11) but are not in the PDF and are not on arXiv. Five claims rest wholly on that material and could not be judged.

## 1. Summary

The paper reports scanning tunnelling measurements on islands of one quintuple layer of Bi2Te3 on FeTe. It claims a moiré modulation of the superconducting gap; vortices with two sets of bound states, one dispersing and one consisting of a zero-bias peak with discrete side peaks; that the zero-bias peak is a Majorana zero mode residing in the FeTe layer beneath a Bi2Te3 vortex ("stacked" vortex); that such modes appear in all measured vortices; and that their number is set by field and island size. The gap modulation and the dispersing branch are shown. A zero-bias peak with side peaks near ±0.9 meV is shown for one vortex and is consistent with a Majorana mode, but the paper does not separate it from the ordinary zero-bias peak that its own dispersing branch must produce at the vortex centre, a peak already reported on this top layer and read there as trivial [C-005]. The statement about all measured vortices has no count and no spectra behind it, the layer assignment is inferred and not measured, and the number control is shown as three zero-energy maps without spectra. The single most important reason the Majorana claims do not stand as written is that every piece of evidence comes from one vortex and one technique, with no test that tells the claimed reading from the ordinary one.

**In plain language.** The authors grew a thin layered film that becomes superconducting in small patches, and looked at magnetic vortices in those patches with a scanning tunnelling microscope. At the centre of a vortex they see a peak at zero energy, which is what an exotic "Majorana" state would give, but also what ordinary vortex states in this kind of film are known to give. The paper shows this for one vortex and does not do the tests that would tell the two apart. Its statements that every vortex has such a state and that their number can be controlled are not backed by data in the paper.

## 2. What the paper establishes

- **A moiré pattern and a gap that follows it (A-03, A-06).** Atomic-resolution topography and its Fourier transform show a moiré pattern with a period of about 3 nm. Along one line the inner superconducting gap oscillates by about ±6 % with the same period over four periods. This confirms, for a thicker FeTe layer, what an earlier study of the same family of bilayers reported [C-008].
- **A dispersing branch of vortex states (C-01, C-03).** A pair of peaks moves linearly outwards at 0.07 to 0.09 meV/nm between 10 and 20 nm from the core, and its fitted lines point back to within about 0.5 meV of zero at the centre. The quoted level spacing (~0.03 meV) follows from the quoted gap and Fermi energy and is far below the resolution, so a continuous branch is what one expects.
- **A constant modulation wavevector inside the vortex (B-04).** The standing-wave pattern has |q| ≈ 0.27 Å⁻¹ from −3 to +3 meV.
- **An isotropic central zero-bias feature (C-09).** The zero-bias intensity has the same profile along two cuts through one vortex, with fitted lengths of 10.7 and 11.3 nm.
- **A fair account of earlier work on the star-shaped vortex (B-07).**
- **Methods that are done well.** Every caption gives the tunnelling setpoint and modulation. Raw line cuts are shown beside the fitted peak positions (Fig. 3B to E against 3F, G), so a reader can see the features before fitting. Two cuts in different directions are given for the vortex analysed.

In narrower form than written, the paper also shows: two coherence-peak features and a dip near ±4.4 mV (A-05); a six-ray star-shaped vortex (B-01); a pronounced zero-bias peak at the vortex centre (C-05); non-dispersing side peaks near ±0.9 meV within about 5 nm of the centre of one vortex (C-07); no resolved splitting of the zero-bias peak within about 3 nm (C-08); and a rise in the number of vortex-like features in one island from one at 1.0 T to about three at 2.0 T (E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: "MZMs are observed in all measured vortices" has no count and no spectra behind it (E-01)

The sentence appears only in the abstract. The main text gives no number of vortices, islands or samples, names no figure for it and cites no supplementary item (supplementary figures numbered S1, S5 and S9 presumably exist, are cited nowhere in the text, and were not seen). Spectra are shown at the centre of one vortex in Fig. 2I and along two cuts through the vortex of Fig. 3; for the vortices in the field-dependent maps of Fig. 4B to D there are none. In the systems the paper compares itself with, the fraction of vortices with a zero-energy state is a measured number: about 80 % at 1 T and 40 % at 3 T from a spectrum at every vortex [C-004], and about 20 % of more than 150 measurements [C-003]. A universal yield is a strong claim and is asserted here without data. It would not by itself favour the Majorana reading either: an ordinary zero-bias peak from a band with closely spaced vortex levels is present in every vortex (see I-2).

What would resolve it: a table of every vortex measured, with island, field and temperature, and the centre spectrum of each. If the supplementary material holds such data, this finding would change; the main text does not say that it does.

### 3.2 Major

#### I-2: The Majorana reading is not separated from the ordinary zero-bias peak of the paper's own dispersing branch (D-01, C-07, C-08)

The paper calls its observations "compelling spectroscopic evidence" for Majorana zero modes (p. 6). They are a zero-bias peak, its lack of splitting, and side peaks in an "integer quantized sequence".

- **An ordinary peak must be there too.** The paper assigns the dispersing branch a level spacing of ~0.03 meV, ten times below its resolution of 0.37 meV. Such a branch gives a peak at zero bias at the vortex centre that splits with distance. This is what [C-005] found on a 1-QL Bi2Te3 film on Fe(Te,Se), "a giant peak at zero bias" that "splits into two branches", read there as topologically trivial, and what [C-006] found for 1 to 3 QL Bi2Te3 on NbSe2. In Fig. 3F the fitted lines of the dispersing peaks point back to within about 0.5 meV of zero at the vortex centre, inside the width of the central peak. The paper does not discuss how much of its zero-bias peak this branch supplies.
- **"Unsplit" is shown where splitting could not be seen (C-08).** The dispersing branch has slopes of 0.07 and 0.09 meV/nm. If it runs through zero at the centre, its two peaks are 0.16 meV/nm × r apart and stay merged while that is below the peak width: r below about 2 nm for the 0.37 meV resolution, below about 5.5 nm for the 0.9 mV width read from Fig. 2I. This estimate is good to a few nanometres at best, because the fitted lines themselves stand at −0.5 and +0.3 meV at the centre. The clearly unsplit feature in Fig. 3B spans ±3 nm. Between 3 and 5 nm the evidence is a fit with a fixed number of peaks.
- **The peak is not resolution-limited (C-05).** The text gives a width of about 0.5 meV; the curve in Fig. 2I reads as about 0.9 mV, more than twice the resolution. In [C-003] the corresponding peak is 0.3 meV wide, at that work's resolution limit.
- **The integer sequence is not discriminating (C-07).** One vortex gives second-to-first level ratios of 2.26 ± 0.37 and 2.48 ± 0.60 from the text values; an integer sequence needs 2. The spacings are unequal (0.8 to 0.9 meV, then about 1.2 meV). The outer levels, at 2.0 to 2.4 meV, sit at the inner gap edge. The text gives L−2 as −2.1 ± 0.13 meV while its markers in Fig. 3G cluster near −2.4 mV at the edge of the frame. The rule itself was established on seven vortices against three ordinary ones [C-001]; one of the two references cited for integer levels reports half-odd-integer levels [C-002].
- **The model agreement has a free length (C-10, Minor).** The profile fit uses a fitted decay length, a gap of 4.4 meV that is not one of the paper's two gap values, and a Fermi energy whose source is not given.

What holds: the signatures on this one vortex are consistent with a Majorana zero mode, the wording the paper itself uses in its introduction. What would resolve it: individual spectra 3 to 8 nm from the centre that distinguish one peak at zero from two peaks at ±0.2 to ±0.7 meV; the same on several vortices; the peak width against temperature; level ratios with uncertainties for each vortex.

#### I-3: The two-layer, "stacked" assignment and the FeTe origin are inferred, not measured (D-03, D-04)

The microscope measures the top surface. The paper attributes the dispersing branch to Bi2Te3 through a fit that is in a missing figure (C-04), and the zero-bias branch to "the first FeTe layer" as "a natural assignment" by analogy with iron-based superconductors (p. 6). The stacked vortex is drawn in a schematic (Fig. 4A). No measurement changes one layer and not the other. The two references cited for stacked vortices describe one flux line whose core has two length scales in a proximity bilayer, an ordinary effect, with two subgap branches predicted without any topology [C-010], [C-011]. The study of vortices in superconducting FeTe that the paper cites shows bound states at asymmetric bias and no zero-bias peak in its vortex spectrum, taken at 8 T [C-009]. The proposed origin, FeTe under the Bi2Te3 becoming a topological superconductor, strings together a band-structure result on other samples (missing figures), a possible effect of Te-rich growth ("may produce"), and the Majorana reading of I-2; the paper calls the origin "puzzling" and offers a second, different scenario on the same page, so this point is Minor (D-07).

What holds: two sets of spectral features with different spatial character coexist at one vortex. What would resolve it: the same vortex spectroscopy on Te-annealed bare FeTe from the same chamber and on islands two or more quintuple layers thick.

#### I-4: Number control and the platform claim go beyond the data (E-02, E-03, E-04)

Field control rests on three zero-energy maps of one area (Fig. 4B to D) with no island outline, no marked vortices and no spectra. One vortex at 1.0 T is clear; two at 1.5 T and three at 2.0 T are plausible. The frame holds 2.2, 3.4 and 4.5 flux quanta at these fields, so the trend is what flux quantization gives for any superconducting island. That each vortex carries a Majorana mode is not shown (I-1, I-2). For control by island size there are no data at all. The abstract's closing claim of a "controlled platform for fuse MZMs" is supported as: naturally formed superconducting islands that hold one to a few vortices depending on field, with zero-bias peaks that are candidates for Majorana modes.

What would resolve it: Fig. 4B to D with outlines, vortex positions and a centre spectrum for each vortex; vortex counts for islands of several areas at one field.

## 4. Minor and cosmetic points

- A-01, A-04, B-05, C-02, D-06: Cannot Evaluate. Their evidence is in the Methods or in Figs. S3, S6, S7, S8 and S10, which were not supplied. An earlier report agrees with A-04 [C-007].
- A-02: "stoichiometric" is not backed by a composition measurement; p. 7 says Te-rich growth "may" reduce excess Fe.
- A-05: the fitted gap values cannot be checked; no uncertainties.
- A-07: modulation is shown for the inner gap only, not for "two distinct superconducting gaps".
- A-08: "neither FeTe nor Bi2Te3 is superconducting on its own" sits beside the paper's later reliance on superconducting FeTe [C-009], [C-016].
- B-01: Fig. 3A is captioned 100 nm × 100 nm but its 20 nm scale bar implies about 155 nm × 113 nm; the "~40 nm" ray length depends on which is right.
- B-02: the star shape is attributed to the Fermi surface; the cited work gives a sixfold gap as an equal alternative [C-005].
- B-03: the maps called normal-state are at ±3 meV, the energy of the outer coherence peak (±2.92 meV); nothing clearly outside the gap is shown.
- B-06: an interference origin of the in-vortex modulation is plausible; the comparison with the zero-field pattern and the "pair-breaking" mechanism are not shown.
- C-02: the quoted kF ~0.3 nm⁻¹ is about four times smaller than half the modulation wavevector of Fig. 2G (1.3 nm⁻¹), and gives a dispersion slope about eight to ten times below the one measured; the fit is in a missing figure.
- C-04: the Bi2Te3 origin of the dispersing branch is likely from earlier work [C-005], [C-006], but rests here on a fit not supplied.
- C-05: peak width and height in the text (0.5 meV, "twice") against Fig. 2I (about 0.9 mV, about 1.6 times).
- C-06: the side-peak spacing "about 0.7 meV" against 0.79 to 1.17 meV from the listed levels; reference 50 reports half-odd-integer levels.
- C-10: see I-2.
- D-02: no decay length is given for the first set of states.
- D-05: the argument that topology cannot come from 1QL Bi2Te3 holds for an isolated film [C-012] and is extended to the bilayer without data.
- D-07: the scenario of FeTe as a topological superconductor is not supported by measurements on this sample; the paper presents it as one of two possibilities (see I-3).
- E-05: Majorana edge modes are discussed as tunable and as satisfying braiding requirements; none is observed.
- E-06: Contradicted. The paper cites reference 25 for alloy inhomogeneity "leading to" non-uniform Majorana modes in Fe(Te,Se); that reference reports that quenched disorder is unrelated to the zero-energy state [C-004].
- E-07: the paper cited for a "polar surface problem" in CaKFe4As4 does not describe one [C-013].
- Cosmetic: references 14 and 49 are the same paper; reference 54 is cited nowhere, and the sentence about "another group" detecting Dirac-like states has no citation, while reference 54 is a calculation [C-015]; "consistent with Majorana zero modes(34, 35)" cites two papers on ordinary vortex states; supplementary figure labels disagree (S8, S8A, S10); the Fig. 3 caption says ξ0 where the legends say ξ1; Fig. 2G is centred at +0.02 Å⁻¹; the field of Fig. 3 is not stated; a bias offset of about −0.1 mV is visible in Fig. 2I.

## 5. Concerns raised at intake

None were given: this is a standard review.

## 6. References

All 61 bibliographic records match; reference 51 carries a 2020 author correction. Thirteen references were read for how the paper uses them.

- **Support their use:** [41] for moiré modulation of the gap in this family of bilayers [C-008]; [42] for star-shaped vortices on 1QL Bi2Te3 [C-005]; [14] = [49] for dispersing vortex states in thin Bi2Te3 [C-006]; [32] for superconductivity where 1QL Bi2Te3 covers FeTe [C-007].
- **Support in part:** [51] supplies the integer-level criterion but on ten vortices with a comparison class [C-001]; [17] supplies the non-split-peak and profile tests but with a resolution-limited peak and no fitted parameter [C-003]; [52] and [53] describe a two-scale core of one vortex in a proximity bilayer, not two layer-resolved sets of levels [C-010], [C-011]; [56] supports superconductivity in FeTe without interstitial Fe and shows no zero-bias peak in its vortex spectrum [C-009].
- **Do not support:** [50], cited for integer-quantized levels, reports half-odd-integer levels of ordinary vortices [C-002]; [26], cited for a polar-surface limitation, contains no such statement [C-013].
- **Contradicts:** [25], cited for chemical inhomogeneity causing non-uniform Majorana modes, reports that the two are unrelated [C-004].
- **Could not be read in full:** [48] (abstract only) [C-012]; its abstract supports the absence of a Dirac surface state at one quintuple layer but not the specific kF and EF comparison. [54], [55] and [24] were read as abstracts only.
- Two results in the paper's own references bear on its headline and are not discussed in it: the ordinary, splitting zero-bias peak on 1QL Bi2Te3 in [42], and the absence of a link between disorder and the zero-energy state in [25].

## 7. Methods

- **Sample growth and characterization (Topic 1):** gap. No Methods section; thickness, substrate and stoichiometry cannot be checked.
- **Spectroscopy as acquired (Topic 2):** settings are reported in every caption; the derivation of the 0.37 meV resolution and a bias-offset correction are missing.
- **Length scales and figures (Topic 3):** mostly consistent; Fig. 3A's size and Fig. 4's missing outlines are the exceptions.
- **Multi-peak fitting (Topic 4):** gap. Line shape, number of components, bounds and uncertainty procedure are not stated, and L−2 clusters at the frame edge. Raw data are shown beside the fits, which is sound.
- **Zero-mode profile model (Topic 5):** gap. No equation; one fitted and two unexplained parameters.
- **Numbers of samples and vortices (Topic 6):** gap, the most important one. No count anywhere.
- **Controls and layer assignment (Topic 7):** gap. No measurement separates the claimed reading from the ordinary ones.
- **Consistency of quantities (Topic 8):** mixed; several values differ between text and figures.
- **Availability (Topic 9):** gap. Data and code on request; the cited supplementary material is not posted.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical finding and the central Major one.

1. A table of every vortex measured (sample, island, field, temperature) with the centre spectrum of each (I-1; E-01, E-02).
2. Individual spectra at 3 to 8 nm from the vortex centre, on several vortices, that distinguish a single peak at zero from the two peaks of the dispersing branch at ±0.2 to ±0.7 meV, together with the zero-bias peak width against temperature (I-2; D-01, C-08).
3. Level energies fitted without bounds, with uncertainties, and the second-to-first level ratio for each vortex (C-07).
4. Vortex spectroscopy on Te-annealed, superconducting bare FeTe from the same growth, and on Bi2Te3 islands of two or more quintuple layers (I-3; D-03, D-04; also D-07).
5. Fig. 4B to D with the island outline, vortex positions and spectra; vortex number against island area at fixed field (I-4; E-02, E-03).
6. The Methods section and the supplementary figures (A-01, A-04, B-05, C-02, D-06).
7. The model equation for the zero-bias profile, the measurements behind Δ = 4.4 meV and EF = 20 meV, and a fit with the length fixed (C-10).
8. A measurement of interstitial Fe in the FeTe of the heterostructure (A-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: a moiré superlattice modulates the superconducting gap | established |
| C-01: a dispersive, X-shaped branch of vortex states | established |
| C-08: the zero-bias peak stays unsplit | established in part (within about 3 nm, where splitting would not be resolved) |
| C-07: discrete levels in an integer-quantized sequence | established in part (non-dispersing peaks near 0 and ±0.9 meV on one vortex; the integer sequence is not singled out) |
| D-01: compelling spectroscopic evidence for Majorana zero modes | established in part (consistent with, on one vortex; ordinary readings not excluded) |
| D-03: a stacked-core vortex with two layer-derived branches | established in part (two sets of features at one vortex; the layer assignment is not measured) |
| E-01: Majorana modes in all measured vortices | not established |
| E-02: their number tuned by magnetic field | established in part (number of vortex-like features in one island rises with field) |
| E-04: a controlled platform for Majorana configurations and fusion | established in part (islands holding one to a few vortices) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layer sequence of the heterostructure | 1 | Cannot Evaluate | Minor | High |
| A-02 | A stoichiometric interface | 2 | Unsupported | Minor | Medium |
| A-03 | Moiré superstructure | 1 | Supported | none | Medium |
| A-04 | Superconductivity confined to the islands | 2 | Cannot Evaluate | Minor | High |
| A-05 | Gap energies | 2 | Partially Supported | Minor | Medium |
| A-06 | Moiré superlattice modulates the gap | 2 | Supported | none | Medium |
| A-07 | Modulation of two gaps | 2 | Partially Supported | Minor | High |
| A-08 | Neither constituent superconducts alone | 1 | Partially Supported | Minor | Medium |
| B-01 | Star-shaped vortex with long rays | 1 | Partially Supported | Minor | Medium |
| B-02 | Star shape from the Fermi surface of Bi2Te3 | 2 | Partially Supported | Minor | Medium |
| B-03 | A common sixfold modulation pattern at all energies | 2 | Partially Supported | Minor | Medium |
| B-04 | Same scattering vector at all energies shown | 1 | Supported | none | Medium |
| B-05 | Same wavevector as the zero-field pattern | 2 | Cannot Evaluate | Minor | High |
| B-06 | Pair-breaking induced interference | 2 | Partially Supported | Minor | Medium |
| B-07 | What reference 42 reported | 1 | Supported | none | High |
| C-01 | A dispersive, X-shaped branch | 2 | Supported | none | Medium |
| C-02 | Fitted kF and EF agree with ARPES and with the interference pattern | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Level spacing far below the resolution | 1 | Supported | none | High |
| C-04 | The dispersive branch belongs to the Bi2Te3 layer | 2 | Partially Supported | Minor | Medium |
| C-05 | Width and height of the zero-bias peak | 2 | Partially Supported | Minor | Medium |
| C-06 | Two pairs of side peaks spaced by 0.7 meV | 2 | Partially Supported | Minor | High |
| C-07 | Five discrete levels in an integer sequence | 2 | Partially Supported | Major | Medium |
| C-08 | The zero-bias peak stays unsplit | 2 | Partially Supported | Major | Medium |
| C-09 | Isotropic decay of the zero-bias peak | 2 | Supported | none | Medium |
| C-10 | Agreement with a calculated zero-mode profile | 2 | Partially Supported | Minor | Medium |
| D-01 | Compelling evidence for Majorana zero modes | 3 | Partially Supported | Major | Medium |
| D-02 | A different microscopic origin for the second set | 2 | Partially Supported | Minor | Medium |
| D-03 | A stacked-core vortex with two layer-derived branches | 3 | Partially Supported | Major | Medium |
| D-04 | The second branch comes from the first FeTe layer | 3 | Unsupported | Major | Medium |
| D-05 | The topology cannot come from Bi2Te3 | 2 | Partially Supported | Minor | Medium |
| D-06 | A Dirac-cone-like dispersion in Te-annealed FeTe | 3 | Cannot Evaluate | Minor | High |
| D-07 | FeTe under Bi2Te3 as a topological superconductor | 3 | Unsupported | Minor | Medium |
| E-01 | Majorana modes in all measured vortices | 3 | Unsupported | Critical | Medium |
| E-02 | Number tuned by magnetic field | 3 | Partially Supported | Major | Medium |
| E-03 | Number tuned by island size | 2 | Unsupported | Major | High |
| E-04 | A controlled platform for Majorana configurations and fusion | 3 | Partially Supported | Major | Medium |
| E-05 | Edge modes that satisfy the requirements for braiding | 3 | Unsupported | Minor | High |
| E-06 | Alloy inhomogeneity makes Majorana modes non-uniform in Fe(Te,Se) | 1 | Contradicted | Minor | High |
| E-07 | CaKFe4As4 limited by a polar surface | 1 | Unsupported | Minor | Medium |

Counts: 7 Supported, 19 Partially Supported, 7 Unsupported, 1 Contradicted, 5 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kong et al., Nat. Phys. 15, 1181 (2019), read as arXiv:1901.02293 | full_text | confirmed |
| C-002 | Chen et al., Nat. Commun. 9, 970 (2018) | full_text | confirmed |
| C-003 | Wang et al., Science 362, 333 (2018), read as arXiv:1706.06074 | full_text | confirmed |
| C-004 | Machida et al., Nat. Mater. 18, 811 (2019), read as arXiv:1812.08995 and the published abstract | full_text | confirmed |
| C-005 | Chen et al., Phys. Rev. B 108, 184512 (2023), read as arXiv:2309.08246 | full_text | confirmed |
| C-006 | Xu et al., Phys. Rev. Lett. 114, 017001 (2015), read as arXiv:1312.7110 | full_text | confirmed |
| C-007 | Qin et al., Nano Lett. 20, 3160 (2020), read as arXiv:1903.06485 | full_text | confirmed |
| C-008 | Wang et al., Nature 652, 335 (2026), read as arXiv:2602.22637 | full_text | confirmed |
| C-009 | Yan et al., Nature 652, 342 (2026), read as arXiv:2603.16115 | full_text | confirmed |
| C-010 | Kopnin et al., Phys. Rev. Lett. 110, 027003 (2013), read as arXiv:1206.3169 | full_text | confirmed |
| C-011 | Stolyarov et al., Nat. Commun. 9, 2277 (2018) | full_text | confirmed |
| C-012 | Li et al., Adv. Mater. 22, 4002 (2010) | abstract | confirmed |
| C-013 | Liu et al., Nat. Commun. 11, 5688 (2020), read as arXiv:1907.00904 | full_text | confirmed |
| C-014 | Chen et al., Sci. Adv. 4, eaat1084 (2018), read as arXiv:1804.09319 | full_text | confirmed |
| C-015 | Zhao et al., J. Phys.: Condens. Matter 34, 325801 (2022) | abstract | confirmed |
| C-016 | Xu et al., ACS Nano 20, 16426 (2026), abstract of arXiv:2602.14398 | abstract | confirmed |
| C-017 | Oli et al., AIP Adv. 13, 105224 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- **Missing material.** The Methods section and Figs. S2 to S4, S6 to S8, S10 and S11 are cited in the text but are not in the PDF; arXiv lists no ancillary files and there is no published version. The numbering implies that Figs. S1, S5 and S9 also exist; the main text does not cite them and their content is unknown. Claims A-01, A-04, B-05, C-02 and D-06 received Cannot Evaluate for this reason, and A-03, A-05, B-06, C-04, C-10, D-03, D-07 and E-05 depend on it in part. If the supplement contains per-vortex spectra or statistics, the findings on E-01 and E-02 would need to be revisited.
- **Values read from figures.** Peak widths, level positions, slopes, wavevectors and scale-bar ratios were read from panels of the PDF rendered at 450 dpi. Reading uncertainties are given where the values are used; they are estimates.
- **Sources read as preprints.** Eleven journal articles were read in their arXiv versions, which can differ from the published text; for reference 25 the published abstract was also checked. References 48, 54, 55 and 24 were read as abstracts only.
- **References not read.** The other 48 references were checked as bibliographic records only. Statements the paper takes from them were not checked.
- **No data or code.** Spectra and maps are not available, so no value could be recomputed from data, and the fits could not be repeated.
- **No domain expert has checked this review.** The physical arguments in I-2, in particular the estimate of where an ordinary splitting would be resolved, are order-of-magnitude reasoning from values read off figures and should be checked by a specialist in vortex spectroscopy.
