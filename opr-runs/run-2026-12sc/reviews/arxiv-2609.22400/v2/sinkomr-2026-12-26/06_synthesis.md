# Review of "Raman scattering in cuprate oxychlorides high-temperature superconductors single-crystals"

| | |
|---|---|
| Paper | arXiv:2609.22400v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Raman spectra of Na-doped Ca2CuO2Cl2 at four dopings and three or four laser lines. The undoped results are strong: many modes beyond the two allowed A1g phonons appear, and a broad band near 400 meV is present only in B1g-containing polarization channels, consistent with two-magnon (bimagnon) scattering. The weaker part is what is built on top. The bimagnon energies quoted for the superconducting samples (212 and 163 meV) come from difference spectra whose two independent versions disagree with red light, where those fits were made. The resonance mechanism rests on three laser energies without correction for the sample's optical response. Some individual multiphonon labels do not survive arithmetic, although reading the high-energy peaks as multiphonon scattering stands.

**In plain language.** The measurements of the non-superconducting parent crystal look sound. The paper's story about how the magnetic signal shifts when charge carriers are added is not yet established. The explanation for why the extra vibrational peaks appear is plausible but has not been demonstrated.

## 2. What the paper establishes

- Spectra are reported for x = 0, 0.06, 0.10 and 0.18 (F-04).
- Many peaks beyond the allowed A1g phonons appear in the undoped crystal, on two instruments (B-01), with two sharp A1g modes near 25 and 37 meV (B-02) and two low-energy peaks matching calculated A2u modes (B-06).
- A B1g band near 400 meV (D-01) that is well described as two-magnon scattering (D-02), softening and broadening on warming (D-04) and absent in A1g+A2g at all temperatures (D-07). Six polarization channels with linear and circular light make this a careful measurement.
- Extra peaks consistent with single phonons below 85 meV and multiphonon scattering above it (B-09); the individual labels are an empirical approximation, as the paper says.
- Strong intermediate-energy peaks collapse on doping (B-12), and the 38 meV mode gains relative to the 30 meV forbidden mode toward red excitation (C-02).
- Fluorescence is identified by plotting against absolute wavelength, and laser heating is disclosed.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in at least a narrower form.

### 3.2 Major

#### I-1: Doped-sample bimagnon energies rest on a subtraction that does not close (E-01, E-02, E-03, E-07)

The B1g−B2g spectrum is formed two ways, (A1g+B1g)−(A1g+B2g) and (A2g+B1g)−(A2g+B2g). Selection rules make them the same quantity [C-001]. For the undoped crystal in blue light they agree. With 660 nm light, used for the x = 0.10 and 0.18 fits, they differ in size, sign and curvature. The paper attributes the negative values to polarization-dependent fluorescence, which also means that fluorescence is not removed by the subtraction. At x = 0.10, the 212 meV value comes from a window in which one trace has only a shoulder below a larger maximum near 360 meV; the other has a broad maximum near 220 meV but is negative and falls steeply above it. The blue and green data show no maximum there. At x = 0.18 a broad maximum near 160 meV is visible at all three lasers, but nothing shows that it is the bimagnon rather than electronic continuum scattering. What survives: the sharp band is lost and the B1g response broadens and weakens with doping.

![The 660 nm column of Fig. 15, showing the two difference spectra diverging](figures/fig15_red_column.png)

*Compare the solid and dotted traces in each panel; both estimate the same B1g−B2g response. Shaded regions are the paper's fit windows. From Fig. 15 of Fawaz et al., arXiv:2609.22400v2; cropped to the 660 nm column.*

**Resolution.** Give separate fit results for the two traces over several windows, on data with fluorescence measured and removed, and follow the maximum's temperature and excitation dependence.

#### I-2: The resonance arguments lack a corrected excitation profile (A-04, B-13, C-01, E-04, E-06)

Appendix C corrects the spectrometer response only. Absorption, penetration depth and reflectivity of the crystal change between 1.88 and 2.54 eV and are not corrected. In the undoped crystal the forbidden modes are strong at all three energies, including below the gap; read from Fig. 4a–c, red is weaker than green but as strong as or stronger than blue. At x = 0.18, Fig. 15 shows no preference for red over green, so the parallel drawn with HgBa2CuO4+δ [C-004] is not established. A resonant origin of the forbidden modes is a reasonable hypothesis; the statement that it is shown, and that it follows from strong electron–phonon coupling, goes further than the data.

**Resolution.** More photon energies spanning the gap, intensities corrected with measured optical constants or an internal standard.

## 4. Minor and cosmetic points

- A-01, A-02: no magnetization or diffraction data shown; x assignment for the 0.06 sample not explained.
- A-03: 532 nm is 2.33 eV, not 2.23 eV.
- B-03: "more than 10 times" holds against the 37 meV A1g peak (about 10–15 times) but not the 25 meV one (about 6–8). B-04: Eu(1) is not observed. B-05: most forbidden single-phonon peaks are broader than A1g, but not the "Bu" peak.
- B-10: at least four peaks, not two, lack a two-phonon assignment. Table I gives the two strongest intermediate peaks (113.9 and 134.3 meV) four-phonon labels and leaves two undetermined. The alternative Eu(4)+Eu(4)−A2u(2) for the 113.9 meV peak evaluates to 131.3 meV from the paper's own energies, and a difference process with a 22.8 meV phonon has a thermal weight near 3×10⁻⁶ at 21 K. A two-phonon spectrum calculated from the DFPT dispersion would test the labels.
- B-07: the same modes differ by 0.5–1.3 meV between Tables I and IV, far beyond the quoted uncertainties.
- B-08: the IR study is Ref. 28; Ref. 9 is titled as a phase-diagram paper.
- B-11: Table VIII has the A1g(2) overtone and A1g(1)+A1g(2) swapped, and uses hybrid-DFT or other-than-Table-I inputs for some Eu and Eg sums.
- C-03: the review cited gives about 2.0 eV for cuprates (preprint version), not 2.2 eV for this compound. C-04, C-05: screening is one explanation; several Cu–O-related modes are much weaker than A1g. C-06: the zone-boundary label of the 82 meV peak is not shown.
- D-03: the 400 meV band is about 100–120 meV wide, not 80 meV. D-05: J is not stated. D-06: Loudon–Fleury is not valid merely because the photon energy is below 2Δ [C-001, C-002].
- E-05, F-03: "strongest in blue" and the link to exchange are stronger than the data shown.
- E-06: Li et al. [C-004] report a rearrangement of inter-band transitions; the paper writes "intraband".
- Other slips: the second setup is named "Grenoble" and the text then labels the first setup so; Figs. 3a and 14a say 633 nm while the listed red laser is 660 nm; the Fig. 4 caption and others give 0.6 for 0.06; Fig. 6 caption says "532 meV"; the Néel temperature is ~250 K and ~260 K.

## 6. References

Lebert et al. 2017 [C-003] supplies J as cited. Li et al. [C-004] is described correctly on the resonance trend, but its inter-band transitions are called "intraband" in the paper. Devereaux and Hackl [C-001] supports the bimagnon assignment but not the stated validity condition. The charge-transfer value is supported only approximately by the preprint of Ref. 29 [C-005]. Ref. 9 appears to be a swapped entry [C-006, C-007]. Lebert et al. 2020 [C-007] carries a published correction whose content was not read. The Fröhlich references (18, 20) [C-010, C-011] had no open copy, and Ref. 28 [C-009] was not read. Resonant two-magnon theory [C-002] and resonance profiles on Sr2CuO2Cl2 [C-008] are not cited and bear directly on Sect. IV.B.

## 7. Methods

Sound: multi-channel polarization analysis of the undoped crystal; instrument-response correction; fluorescence identification; disclosed heating. Gaps: no sample optical correction; difference spectra that disagree; fit windows chosen per spectrum with no robustness test; no spectral resolution, calibration uncertainty or actual sample temperature; no magnetization data; no data availability statement.

## 8. What would settle the open questions

1. Smallest set for the Major findings: both difference spectra, fluorescence-free, with window variation, for x = 0.10 and 0.18; optically corrected intensities at several photon energies.
2. A calculated two-phonon spectrum compared channel by channel.
3. Temperature dependence of the 160 meV maximum, compared with the B2g continuum.
4. Magnetization curves, doping calibration, spectral resolution and deposited spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-04: Raman response from antiferromagnet to superconductor | established |
| B-01: several modes beyond the allowed phonons | established |
| B-09: they are single, double phonons and harmonics | established |
| C-01: excited by resonance from strong electron–phonon coupling | established in part |
| D-01: well-defined B1g mode in the antiferromagnet | established |
| D-02: it is a bimagnon | established |
| E-01: it weakens and softens with doping | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Doping and Tc from SQUID | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Crystal quality and orientation | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Green photon energy | 1 | Contradicted | Cosmetic | High |
| A-04 | Correction for comparing laser energies | 2 | Partially Supported | Major | Medium |
| B-01 | Extra modes are present | 1 | Supported | none | High |
| B-02 | Two sharp A1g modes | 1 | Supported | none | Medium |
| B-03 | Intense intermediate-energy modes | 1 | Partially Supported | Minor | Medium |
| B-04 | All other single phonons observed | 1 | Partially Supported | Minor | High |
| B-05 | Forbidden modes are broader than A1g | 2 | Partially Supported | Minor | High |
| B-06 | α, β are A2u modes | 2 | Supported | none | Medium |
| B-07 | Fitted peak positions | 2 | Partially Supported | Minor | High |
| B-08 | Attribution of IR measurement | 1 | Contradicted | Minor | Medium |
| B-09 | Extra modes are single phonons, two phonons and harmonics | 2 | Supported | none | Medium |
| B-10 | All but two peaks fit two-phonon processes | 2 | Contradicted | Minor | High |
| B-11 | Table VIII combinations | 1 | Contradicted | Minor | High |
| B-12 | Intermediate modes weaken with doping | 1 | Supported | none | High |
| B-13 | Loss of intensity under red excitation | 2 | Partially Supported | Major | Medium |
| C-01 | Forbidden modes are activated by resonance from strong electron–phonon coupling | 2 | Partially Supported | Major | Medium |
| C-02 | A1g(2) gains toward red | 1 | Supported | none | Medium |
| C-03 | Charge-transfer gap 2.2 eV from Ref. 29 | 1 | Partially Supported | Minor | Medium |
| C-04 | Screening explains the doping trend | 2 | Partially Supported | Minor | Medium |
| C-05 | Cu–O-related modes as strong as A1g | 2 | Partially Supported | Minor | Medium |
| C-06 | Peak 17 is the zone-boundary bond-stretching phonon | 2 | Unsupported | Minor | Medium |
| D-01 | B1g mode near 400 meV | 1 | Supported | none | High |
| D-02 | Band is a bimagnon | 1 | Supported | none | High |
| D-03 | Width of the bimagnon | 1 | Contradicted | Minor | High |
| D-04 | Softening with temperature | 1 | Supported | none | Medium |
| D-05 | 397 meV equals 2.7(2) J | 2 | Partially Supported | Minor | Medium |
| D-06 | Validity condition for Loudon–Fleury | 2 | Contradicted | Minor | High |
| D-07 | No band in A1g+A2g at any temperature | 1 | Supported | none | High |
| E-01 | Bimagnon weakens and softens with doping | 2 | Partially Supported | Major | High |
| E-02 | 163 meV bimagnon at x = 0.18 | 2 | Partially Supported | Major | Medium |
| E-03 | 212 meV bimagnon at x = 0.10 | 2 | Unsupported | Major | Medium |
| E-04 | Red resonance for the superconducting dopings | 2 | Unsupported | Major | High |
| E-05 | Blue resonance for x = 0.06 | 2 | Partially Supported | Minor | Medium |
| E-06 | Same resonance shift as in HgBa2CuO4+δ | 2 | Unsupported | Major | Medium |
| E-07 | The B1g−B2g subtraction isolates the bimagnon | 2 | Partially Supported | Major | High |
| F-01 | Not previously studied by Raman | 2 | Supported | none | Low |
| F-02 | No known structural transition | 1 | Supported | none | Medium |
| F-03 | Information on multimagnon excitations and exchange | 2 | Partially Supported | Minor | Medium |
| F-04 | Study spans antiferromagnet to superconductor | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Devereaux and Hackl 2007 (arXiv cond-mat/0607554) | full_text | confirmed |
| C-002 | Chubukov and Frenkel, resonant two-magnon theory (arXiv cond-mat/9503010) | full_text | confirmed |
| C-003 | Lebert et al. 2017 | full_text | confirmed |
| C-004 | Li et al. 2013 | full_text | confirmed |
| C-005 | Lee, Nagaosa, Wen 2006 | full_text | confirmed |
| C-006 | Zenitani et al., Physica C 2005 | metadata | unverified |
| C-007 | Lebert et al. 2020 | full_text | confirmed |
| C-008 | Blumberg et al. 1996 (arXiv cond-mat/9511080) | full_text | confirmed |
| C-009 | Zenitani et al., J. Phys. Soc. Jpn. 2005 (Ref. 28) | metadata | unverified |
| C-010 | Reedyk et al. 1994 (Ref. 18) | metadata | unverified |
| C-011 | Sugai et al. 2003 (Ref. 20) | metadata | unverified |

## Appendix C: Limits of this review

- Preprint versions, not published versions, were read for C-001, C-003, C-004, C-005, C-007 and C-008.
- Refs. 9, 18, 20 and 28 were not read; no open copy was found. The content of the correction on Ref. 11 was not read.
- Intensities and widths were read from the figures; reading uncertainties are about 10% for peak heights and 10 meV for the 400 meV width.
- No raw spectra are available, so fits could not be repeated.
- The search for earlier Raman work on this compound was two web searches, not a systematic search.
