# Review of "The Origin of the Observed Raman Peaks in α-MnTe"

| | |
|---|---|
| Paper | arXiv:2609.19467, v1 (16 Sep 2026), with the Supporting Information bundled in the PDF |
| Notices on the paper | none found (arXiv listing opened 2026-12-18; no correction, withdrawal or ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), skill, unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that the dominant Raman lines of α-MnTe at ≈120 and ≈140 cm⁻¹, together with a weaker band near 90 cm⁻¹, are not intrinsic phonons but come from elemental tellurium formed when the surface is exposed to air, and that laser light drives the Te to nucleate and crystallize. For air-exposed MBE MnTe films the paper establishes a well-supported correlation: the lines sit within ≈2 cm⁻¹ of the Te modes, are absent at 26–41 min and dominant by 108 min of air exposure, grow faster under the laser, and a single AlOx-capped film shows none; XPS shows oxidation of surface Mn within a minute and STEM-EDS shows a 3–5 nm oxide over a region of raised Te:Mn count ratio. What it does not establish is the universal statement in the abstract that the lines are "all extrinsic" in MnTe, the laser nucleation mechanism, or that the buried layer is mostly elemental Te; and it does not engage a cited study of as-grown crystals that reports temperature anomalies of the same lines at the Néel temperature, which that study argues tellurium would not produce. The most important single reason is that the paper's controls (one unmatched capped film, an unshown air-free test) show that air and laser exposure produce Te-like lines, not that no intrinsic contribution exists.

**In plain language.** The authors show that when thin MnTe films sit in air, a surface layer forms that gives Raman lines that look just like those of pure tellurium, and that the lines grow with time in air and with laser light. That is a useful warning for anyone measuring this material. But showing that tellurium-like lines can be made in this way does not prove that every earlier report of these lines was caused by it, and another group has measured evidence of a different kind that the lines belong to MnTe itself. The paper's strongest wording ("unambiguous", "all extrinsic") goes further than its data.

## 2. What the paper establishes

- **Structure and surface state of the as-grown films** (A-02, A-03, A-04): epitaxial hexagonal MnTe(0001) on GaAs(111); the as-grown surface, transferred in UHV, shows no oxygen. The lattice numbers recompute (XRD c = 6.68 Å from 2θ = 54.9°).
- **The Raman lines in air-exposed MnTe** (B-01, B-02, B-04, C-03): three lines near 90, 121 and 140 cm⁻¹ occur in two film types and a crystal (Fig. 1), at fixed Raman shift in Stokes and anti-Stokes and at three excitation wavelengths (Figs. S6, S7), and agree with a Te film to ≈2–4 cm⁻¹ (≈2 for most lines).
- **Time dependence** (C-07, C-03, C-04): in one film the lines are absent at 26–41 min and clear at 58 min onward, with the fresh-spot design keeping laser dose per point constant; at one spot under 3.2 mW the 120 cm⁻¹ intensity rose ≈63 % in 20 min, about four times the rate of the air-only trend (rough, one run).
- **Surface chemistry** (E-01, E-02, E-03, E-05): within one minute oxide O 1s appears, the Mn–Te charge-transfer satellite disappears and the Te 3d5/2 intensity halves; the Te peak moves from ≈572.2 to ≈573.1 eV over 10 days; an overlayer of ≈1.4–3 nm reproduces the Te attenuation (a calculation using an estimated mean free path), in line with the 3–5 nm oxide of Fig. 4.
- **The oxide at the surface** (F-02, F-03 in part): after weeks in air, O and Mn peak together within the top 3–5 nm (Pt cap applied after exposure), with a ≈3–4 nm region just below where the Te:Mn count ratio is ≈1.5 against ≈1.1 inside the film.
- **Formation of Te-like species after air exposure** (G-03, G-04, G-07): the laser-free XPS and the fresh-spot time series support air-driven formation; a buried Te-rich-relative region is a plausible host of the lines (hedged in the paper); no 175 cm⁻¹ line is seen in the spectra shown.

## 3. Main problems

No finding reaches Critical: a narrower, supported form of every headline claim stands.

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "All extrinsic" is not shown, and contrary evidence in a cited paper is not addressed (G-01, G-02)

The abstract states that the 120 and 140 cm⁻¹ peaks, and the 90 cm⁻¹ peak, "are all extrinsic". The evidence is from air-exposed films (Figs. 1, 5) and one capped film. Not measured: temperature dependence, a never-exposed film in vacuum, or an attempt to fit an intrinsic part. The cited work of Uykur et al. [23] (opened in full, C-001) reports the same two lines in every as-grown crystal, with anomalies in frequency and linewidth at T_N ≈ 307 K that "would not be the case if elemental tellurium were their origin", a 140 cm⁻¹ line weakening in cross polarization, and coherent oscillations in transient reflectivity; Wu et al. [21] (C-003) report them in freshly cleaved crystals without oxide. The paper cites [23] only as reporting "unassigned" modes (p. 3) and does not discuss this evidence. Both readings can be partly true (surface Te adds to intrinsic lines at the same frequencies); the paper's data cannot separate them. For the ≈90 cm⁻¹ band the calculated E2g mode (93.7–94.8 cm⁻¹ in the SI; ≈100 and 91.8 cm⁻¹ in [23], [25]) lies inside the quoted 90(5) cm⁻¹; the band grows with the Te lines at about Te's E-mode ratio, so it is probably Te in these films, but the capped spectrum shows no E2g line, so an intrinsic line is unobserved, not absent. **Resolve with:** temperature-dependent Raman through T_N on capped and air-exposed films, Raman of a vacuum-transferred film, a fit of 85–100 cm⁻¹ with Te E and E2g components, and a discussion of [23] and [21].

#### I-2: The controls do not isolate air from laser, and the capped control is single, unmatched and unvalidated (D-01, D-02, D-03, C-05)

The capped film (Fig. 5d, one film, Notre Dame instrument) has no stated power, time or exposure, no y-axis values, and no uncapped counterpart from the same instrument; the one source cited for the cap's protective effect, [48] (opened in full, C-004), contains no statement or test of it (its only Al layer is a STEM-specimen protective layer). The only in-paper hint that the cap blocks oxidation, the absence of the weak 506/537 cm⁻¹ Mn-oxide bands (Fig. S5b), is below the capped trace's noise. The sentence that the featureless capped spectrum is "consistent with the expected Raman spectrum for pristine MnTe [23], [21], [24], [25]" (p. 11, D-03, Minor) cites the same works the introduction cites for 120/140 being the dominant intrinsic spectrum; the three opened (C-001, C-002, C-003) measure those lines in as-grown or cleaved MnTe, so it holds only against the calculated Γ-point spectrum (E2g alone) of [23] and [25], not against measured pristine spectra. The decisive air-versus-laser test is "data not shown" (p. 12), and at ≈2×10⁵ W cm⁻² (3.2 mW in a ≈1.3 µm-diameter spot; a calculation, up to about 50× the density used in [23], which reports surface damage at higher power) laser decomposition is the known alternative for tellurides [28] (C-006). The air-laser dependence (C-04, C-07) and the laser-free XPS keep "formed during air exposure" supported (G-03). **Resolve with:** matched capped/uncapped pieces on one instrument at stated power and time, XPS of the capped surface, a power series, and the vacuum comparison shown.

#### I-3: The "Te-enriched", "mostly elemental Te" layer rests on an unquantified EDS ratio (F-01, F-04)

In Fig. 4 the Te:Mn count ratio peaks at ≈1.5 against ≈1.1 inside the film, over ≈3–4 nm. Te counts never exceed their interior value; the peak arises from Mn depletion (Mn ≈135→≈83 a.u., Te ≈148→≈125). With no sensitivity factors, thickness or uncertainty, the excess corresponds to about a quarter of the Te in that layer if all Mn there is bound to Te (a calculation under stated assumptions; "mostly" would need a count ratio about twice the film's, not 1.4 times), not "mostly elemental Te"; EDS gives no chemical state (the paper says so on p. 11); and the paper's own prior reference [32] (opened, C-005) identifies the Mn-deficient region under the oxide as MnTe₂ islands. The film edge is placed using Te itself, so outward Mn diffusion is inferred. The Te 3d shift to ≈573 eV is consistent with, not unique to, Te⁰ (E-04, no fit, one reference film, no view above 576 eV). **Resolve with:** quantified EDS or EELS with uncertainty across the transition, lattice imaging or diffraction of the layer, and fitted Te 3d including the Te-oxide region.

#### I-4: Laser-driven nucleation and "unambiguous" resolution outrun the evidence (G-05, G-10)

The claim that "the very act of Raman measurement drives them to nucleate and crystallize" rests on one irradiated spot growing faster than the air-only trend (Fig. 5b, 5c). No TEM, diffraction or linewidth analysis of an irradiated spot is shown; the paper itself says its STEM shows no Te nanostructures; the supporting references [49], [50] concern femtosecond irradiation of tellurite glass (not read here, C-009, C-010). Laser-enhanced oxidation, heating-induced segregation or decomposition and annealing of existing amorphous Te give the same acceleration (see [28], C-006). The concluding statement of "unambiguous experimental evidence" that "resolves the chemical origin ... and the microscopic mechanism" conflicts with limits the paper states elsewhere (EDS cannot give chemical state; vacuum and UHV controls not shown; XPS areas not quantified). **Resolve with:** cross-sectional TEM and diffraction at irradiated and unirradiated spots, linewidth analysis, a power series, and rewording.

## 4. Minor and cosmetic points

- A-01: "widely accepted as intrinsic" omits that the Te reading has precedent, including in the paper's own references [28], [16] and in [48] (assigns 122/140 to precipitated surface Te), [22]; [23] itself says the Te reading was the general one before it.
- A-05, C-05: UHV-storage XPS and vacuum-port Raman are "data not shown".
- D-03: "consistent with the expected Raman spectrum for pristine MnTe [23], [21], [24], [25]" is true for the calculated Γ-point spectrum of [23] and [25] but not for the measured pristine spectra the same works report; the capped spectrum is the paper's own finding.
- B-03: Fig. S2 is one unanalysed polarization map without configuration or Te reference; "confirms the assignment" is too strong.
- C-02: "emerge within approximately 26 minutes" (p. 3) does not match Fig. 5a, in which the lines are first distinct at 58 min (absent at 26 and 41 min); the 150 cm⁻¹ feature at 26 min is not a Te mode.
- E-04: Te⁰ assignment without fit; the Te reference film's growth is not described.
- E-06: "no apparent drop in Mn 2p3/2 peak area" is visual (offset, unlabelled plot) while the paper says areas are beyond its scope.
- F-03: text says the ratio falls to "≈0.2 near 45 nm"; Fig. 4f gives ≈0.3 at 45 nm and ≈0.2 near 46–47 nm.
- G-06: the glass studies [49], [50] could not be read (Cannot Evaluate).
- G-08: absence of the 175 cm⁻¹ line in the authors' samples does not "confirm" its MnTe₂ origin (the MnTe₂ attribution is established by [23], [26]); [22] proposes a plasmon.
- G-09, G-11: restate G-01 and G-05.
- H-01, H-02, H-03: Raman needs about an hour at this dose, not "the briefest" exposure; extension to other tellurides is untested; Mn–Te chemistry cannot apply to Bi₂Te₃.
- Fig. 5c plots raw intensities that include a baseline as large as the earliest "peaks"; Fig. 1 peaks lie ≈1–4 cm⁻¹ above the Te reference (the GaAs film's broad 120 cm⁻¹ line is the largest offset); Fig. 3b y-axis values are absent; the ±3 and ±5 cm⁻¹ tolerances have no stated basis.
- p. 5 cites [30], [31] (Raman papers) among photoemission references (cosmetic); the text gives [27] with a date that differs from the arXiv record.

## 5. Concerns raised at intake

None (standard review; the intake question was not asked because the run was automated).

## 6. References

- [23] Uykur et al. (full text, C-001): reports 120/140 as intrinsic with T_N anomalies; MnTe₂ origin of 175–180 cm⁻¹ supported; the paper's three uses of it pull in different directions (A-01 supports in part, D-03 supports in part: only its calculated Γ-point spectrum fits, G-08 supports in part).
- [25] Sheokand et al. (C-002) and [21] Wu et al. (C-003): report 121/140 cm⁻¹ as MnTe lines; cited by the paper for the "expected Raman spectrum for pristine MnTe", which holds only against the calculated Γ-point spectrum of [25] (and [23]), not against the measured spectra they report. [24] Zhang et al.: not opened (C-011); A-01 and D-03 are judged without it.
- [48] Shao et al. (C-004): does not support the cap's protective effect; assigns 122/140 to surface Te precipitates and shows a native TeOx XPS doublet.
- [32] Bey et al. (arXiv version, C-005): supports the oxide-over-Mn-deficient-layer picture; identifies MnTe₂ in the layer.
- [28] Manjón et al. (full text of the arXiv preprint, C-006): supports Te segregation as the origin of anomalous bands in tellurides and stresses laser heating.
- [22] Thapa et al. (arXiv version, C-007) and [26] Wulferding et al. (C-008): partly support the paper's statements; [22] proposes a plasmon for 175 cm⁻¹.
- [49], [50] (C-009, C-010): not read.
- Not opened, relied on only as the paper's citations: [39]–[43] (C-015 to C-019) for the Mn 2p satellite (E-02), [45]–[47] (C-021 to C-023) for the Mn-oxide Raman range (B-06), [16], [29], [30], [31] (C-026, C-024, C-012, C-025) for Te-chalcogenide Raman precedents (A-01, B-02, H-02), SI [10] (C-027) for Te polarization rules (B-03). The verdicts on those claims rest on the paper's own figures, not on these sources.

## 7. Methods

Sound: the as-grown film characterization and UHV transfer; the Pt cap deposited after air exposure to localize the oxide; fresh-spot sampling for the open symbols of Fig. 5c; the Te reference film; the attenuation picture reproducing the XPS drop. Gaps: laser dose and acquisition parameters; single traces, films and lamellae with no repeats or uncertainties; no power series; the air-free and UHV-storage controls not shown; XPS referencing, fits, areas and the Te-oxide window; EDS quantification; sample and exposure per panel; no raw data deposit. See `05_methods.md`.

## 8. What would settle the open questions

Smallest set for the Major findings:

1. Raman between 10 and 350 K through T_N on an air-exposed and a capped MnTe film (separates intrinsic from Te; I-1).
2. Matched capped and uncapped pieces on one instrument at stated and reduced power, with XPS of the capped surface and a vacuum or inert-gas series at one spot (I-2).
3. Quantified EDS or EELS across the oxide/Te-rich transition and fitted Te 3d including the 575–577 eV region (I-3).
4. TEM and diffraction at an irradiated and an unirradiated spot, and a power series (I-4).

Further: a fit of the 85–100 cm⁻¹ region; the polarization map with configuration and Te reference; deposit of the spectra; replicates with uncertainties; reading [49], [50].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: peak positions agree with trigonal Te | established |
| C-07: peaks emerge soon after air exposure | established (one film) |
| D-01: absent in AlOx-capped films | established in part |
| E-02: XPS shows air exposure breaks Mn–Te bonds and oxidizes Mn within a minute | established |
| F-01: Mn out-diffusion, oxide above a Te-enriched region | established in part |
| G-01: the 120/140 peaks are all extrinsic, from elemental Te | established in part |
| G-02: the 90 cm⁻¹ peak is extrinsic | established in part |
| G-03: elemental Te formed during air exposure | established |
| G-04: buried Te-enriched region likely responsible | established (hedged) |
| G-05: the Raman measurement drives nucleation and crystallization | established in part |
| G-07: no sample shows the 175 cm⁻¹ peak | established |
| G-10: "unambiguous" resolution of origin and mechanism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | "widely accepted as intrinsic" | 1 | Partially Supported | Minor | Medium |
| A-02 | epitaxial growth | 1 | Supported | none | High |
| A-03 | high quality, chemically pristine samples | 1 | Supported | none | Medium |
| A-04 | oxygen below detection in the pristine film | 1 | Supported | none | Medium |
| A-05 | UHV-stored samples did not oxidize ("data not shown") | 1 | Unsupported | Minor | High |
| B-01 | three features in all MnTe forms | 1 | Supported | none | High |
| B-02 | positions agree with trigonal Te | 2 | Supported | none | Medium |
| B-03 | angle-resolved Raman agrees with Te symmetries | 2 | Unsupported | Minor | Medium |
| B-04 | anti-Stokes and wavelength dependence | 1 | Supported | none | Medium |
| B-05 | weak 506 and 537 cm⁻¹ features | 1 | Supported | none | Medium |
| B-06 | MnOx from the 506/537 features | 2 | Supported | none | Medium |
| C-01 | broad feature near 150 cm⁻¹ at 26 min | 1 | Supported | none | Medium |
| C-02 | "emerge within approximately 26 minutes" | 2 | Partially Supported | Minor | High |
| C-07 | "emerge soon after air exposure" | 2 | Supported | none | Medium |
| C-03 | discernible Te-modes after further exposure | 1 | Supported | none | High |
| C-04 | laser accelerates the bands | 2 | Supported | none | Medium |
| C-05 | vacuum optical port ("data not shown") | 2 | Unsupported | Minor | High |
| C-06 | Raman probes deeper than XPS | 1 | Supported | none | Medium |
| D-01 | absent in AlOx-capped films | 2 | Partially Supported | Major | Medium |
| D-02 | the cap protects against oxidation [48] | 1 | Unsupported | Major | Medium |
| D-03 | capped spectrum "consistent with the expected" pristine MnTe spectrum [23],[21],[24],[25] | 2 | Partially Supported | Minor | Medium |
| E-01 | strong O 1s within one minute | 1 | Supported | none | Medium |
| E-02 | XPS shows air exposure breaks Mn–Te bonds and oxidizes Mn within a minute | 2 | Supported | none | Medium |
| E-03 | Te 3d5/2 shifts to ≈573.0 eV with falling intensity | 1 | Supported | none | High |
| E-04 | the 573.0 eV component is elemental Te | 2 | Partially Supported | Minor | Medium |
| E-05 | Te drop is attenuation by an overlayer | 1 | Supported | none | Medium |
| E-06 | Mn 2p3/2 area does not drop | 1 | Unsupported | Minor | Medium |
| F-01 | Mn out-diffusion, oxide above a Te-enriched region | 2 | Partially Supported | Major | Medium |
| F-02 | the oxide layer pre-dated FIB preparation | 1 | Supported | none | Medium |
| F-03 | the Te:Mn ratio and "Te enrichment" | 2 | Partially Supported | Minor | Medium |
| F-04 | "mostly elemental Te" | 2 | Unsupported | Major | Medium |
| G-01 | the 120 and 140 cm⁻¹ peaks are all extrinsic, from elemental Te | 3 | Partially Supported | Major | Medium |
| G-02 | the ≈90 cm⁻¹ peak is extrinsic | 3 | Partially Supported | Major | Medium |
| G-03 | elemental Te formed during air exposure | 3 | Supported | none | Medium |
| G-04 | a buried Te-enriched region is likely responsible | 2 | Supported | none | Medium |
| G-05 | the Raman measurement itself drives nucleation and crystallization of Te | 3 | Partially Supported | Major | High |
| G-06 | femtosecond irradiation forms Te nanocrystals in tellurite glass | 1 | Cannot Evaluate | Minor | Low |
| G-07 | no 175 cm⁻¹ peak | 2 | Supported | none | Medium |
| G-08 | this "confirms" a MnTe₂ origin of the 175 cm⁻¹ peak | 2 | Partially Supported | Minor | High |
| G-09 | Raman response "strongly influenced by Raman-active Te species rather than by the intrinsic MnTe lattice" | 2 | Partially Supported | Minor | Medium |
| G-10 | "unambiguous" resolution of origin and mechanism | 3 | Partially Supported | Major | High |
| G-11 | mechanism "in tandem" | 3 | Partially Supported | Minor | Medium |
| H-01 | implications for surface-sensitive and optical characterization | 2 | Partially Supported | Minor | Medium |
| H-02 | plausibly explains anomalous bands in other Te-based chalcogenides | 2 | Partially Supported | Minor | Medium |
| H-03 | Mn–Te surface chemistry relevant to Bi₂Te₃ and MnBi₂Te₄ | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Uykur et al., Revisiting the symmetry and optical phonons of altermagnetic α-MnTe, arXiv preprint (2026) (arXiv:2603.06460) | full_text | corrected |
| C-002 | Sheokand et al., Observation of the Optical Phonons in α-MnTe films, arXiv preprint (2026) (arXiv:2605.26075) | full_text | corrected |
| C-003 | Wu et al., Optical signatures of noncentrosymmetric structural distortion in altermagnetic MnTe, arXiv preprint (2025) (arXiv:2503.17742) | full_text | corrected |
| C-004 | T.-H. Shao et al., Epitaxial Growth and Anomalous Hall Effect in High-Quality Altermagnetic α-MnTe Thin Films, arXiv preprint (2026) (arXiv:2602.11645) | full_text | confirmed |
| C-005 | S. Bey et al., Interface, bulk and surface structure of heteroepitaxial altermagnetic α-MnTe films grown on GaAs(111), arXiv preprint (2025); Phys. Rev. Mater. 9, 074404 (2025) (arXiv:2504.12126) | full_text | confirmed |
| C-006 | F. J. Manjón et al., Anomalous Raman modes in tellurides, J. Mater. Chem. C 9, 6277 (2021) (arXiv:2102.11580) | full_text | corrected |
| C-007 | B. Thapa, K. D. Belashchenko, I. I. Mazin, Possible origin of the 175 cm−1 Raman mode in altermagnetic MnTe, Phys. Rev. B 114, 074416 (2026) (doi:10.1103/7pd9-xwmw) | full_text | confirmed |
| C-008 | Wulferding et al., Plaid-Like Spin Splitting and Chirality of Magnon Bands in Antiferromagnetic MnTe2, arXiv preprint (2026) (arXiv:2607.02114) | full_text | confirmed |
| C-009 | G. Torun, T. Kishi, D. Pugliese, D. Milanese, Y. Bellouard, Formation Mechanism of Elemental Te Produced in Tellurite Glass Systems by Femtosecond Laser Irradiation, Adv. Mater. 35, 2210446 (2023) (doi:10.1002/adma.202210446) | metadata | unverified |
| C-010 | R. G. Capelo et al., Controlled formation of metallic tellurium nanocrystals in tellurite glasses using femtosecond direct laser writing, J. Mater. Res. Technol. 13, 1296 (2021) (doi:10.1016/j.jmrt.2021.05.037) | metadata | unverified |
| C-011 | J. Zhang et al., Spin-phonon coupling and two-magnons scattering behaviors in hexagonal NiAs-type antiferromagnetic MnTe epitaxial films, J. Raman Spectrosc. 51, 1383 (2020) (doi:10.1002/jrs.5928) | metadata | unverified |
| C-012 | D.-Q. Yang et al., Band Structure and Lattice Vibration of Elemental Tellurium Investigated by Temperature-Dependent Mid-and-Far Infrared Transmission and Raman Spectroscopy, Phys. Status Solidi B 259, 2100625 (2022) (doi:10.1002/pssb.202100625) | metadata | unverified |
| C-013 | M. Fairley et al., Systematic and collaborative approach to problem solving using X-ray photoelectron spectroscopy, Applied Surface Science Advances 5, 100112 (2021) (doi:10.1016/j.apsadv.2021.100112) | metadata | unverified |
| C-014 | M. Watanabe, D. B. Williams, The quantitative analysis of thin specimens: a review of progress from the Cliff-Lorimer to the new ζ-factor methods, J. Microscopy 221, 89 (2006) (doi:10.1111/j.1365-2818.2006.01549.x) | metadata | unverified |
| C-015 | R. J. Iwanowski, M. H. Heinonen, B. Witkowska, X-ray photoelectron study of NiAs-type MnTe, Journal of Alloys and Compounds 491, 13 (2010) (doi:10.1016/j.jallcom.2009.10.223) | metadata | unverified |
| C-016 | S. Mori, Y. Sutou, D. Ando, J. Koike, Optical and Electrical Properties of α-MnTe Thin Films Deposited Using RF Magnetron Sputtering, Materials Transactions 59, 1506 (2018) (doi:10.2320/matertrans.M2018086) | metadata | unverified |
| C-017 | R. J. Iwanowski, M. H. Heinonen, E. Janik, Sputter cleaning and annealing of zinc-blende MnTe surface - XPS study, Applied Surface Science 249, 222 (2005) (doi:10.1016/j.apsusc.2004.11.087) | metadata | unverified |
| C-018 | Woochul Kim et al., Room-Temperature Ferromagnetic Property in MnTe Semiconductor Thin Film Grown by Molecular Beam Epitaxy, IEEE Transactions on Magnetics 45, 2424 (2009) (doi:10.1109/TMAG.2009.2018596) | metadata | unverified |
| C-019 | R. J. Iwanowski, M. H. Heinonen, E. Janik, X-ray photoelectron spectra of zinc-blende MnTe, Chemical Physics Letters 387, 110 (2004) (doi:10.1016/j.cplett.2004.01.109) | metadata | unverified |
| C-020 | F. Jiao et al., The Layer-Inserting Growth of Antiferromagnetic Topological Insulator MnBi2Te4 Based on Symmetry and Its X-ray Photoelectron Spectroscopy, J. Supercond. Nov. Magn. 34, 1485 (2021) (doi:10.1007/s10948-021-05821-1) | metadata | unverified |
| C-021 | C. M. Julien, M. Massot, C. Poinsignon, Lattice vibrations of manganese oxides, Spectrochimica Acta Part A 60, 689 (2004) (doi:10.1016/S1386-1425(03)00279-8) | metadata | unverified |
| C-022 | A. Macrelli et al., Nanostructure and phase engineering of manganese oxide thin films grown by pulsed laser deposition: A Raman and XRD study, Phys. Rev. Materials 7, 083403 (2023) (doi:10.1103/PhysRevMaterials.7.083403) | metadata | unverified |
| C-023 | N. Mironova-Ulmane, A. Kuzmin, M. Grube, Raman and infrared spectromicroscopy of manganese oxides, Journal of Alloys and Compounds 480, 97 (2009) (doi:10.1016/j.jallcom.2008.10.056) | metadata | unverified |
| C-024 | H. Antony et al., Resolving Intrinsic Versus Anomalous Raman Modes in 2D Ferromagnet Fe3-xGeTe2 with Application to Regulating the Surface Oxide, ACS Appl. Mater. Interfaces 17, 62429 (2025) (doi:10.1021/acsami.5c13248) | metadata | unverified |
| C-025 | J. J. Fonseca et al., Bandgap Restructuring of the Layered Semiconductor Gallium Telluride in Air, Advanced Materials 28, 6465 (2016) (doi:10.1002/adma.201601151) | metadata | unverified |
| C-026 | W. Szuszkiewicz et al., Raman scattering as a tool to characterize semiconductor crystals, thin layers, and low-dimensional structures containing transition metals, Phys. Status Solidi B 251, 1133 (2014) (doi:10.1002/pssb.201350142) | metadata | unverified |
| C-027 | C. Wang et al., Anisotropic Properties of Tellurium Nanoflakes Probed by Polarized Raman and Transient Absorption Microscopy: Implications for Polarization-Sensitive Applications, ACS Applied Nano Materials 5, 1767 (2022) (doi:10.1021/acsanm.1c03132) | metadata | unverified |
| C-028 | A. E. Fahmy et al., Towards the First Realization of Weyl Magnons in the Non-Coplanar Antiferromagnet MnTe2, arXiv preprint (2025) (arXiv:2512.18534) | metadata | unverified |
| C-029 | D. Takegami et al., Circular Dichroism in Resonant Inelastic X-Ray Scattering: Probing Altermagnetic Domains in MnTe, Phys. Rev. Lett. 135, 196502 (2025) (doi:10.1103/512v-n5f9) | metadata | unverified |

## Appendix C: Limits of this review

- Publisher-hosted texts (the journal versions of [28], [32], [22], [24], [49], [50]) were not reachable from this environment; [28], [32] and [22] were read as arXiv versions, [24], [49], [50] were not read.
- The Supporting Information was bundled in the PDF and complete; no raw spectra or data files exist, so values were read from plots (stated uncertainties) and nothing could be refitted.
- The Te 3d window above 576 eV, XPS fits, EDS counts and the unshown control data were not available.
- Citation verification is partial: [24], [49], [50], the paper's citations named in section 6, and the three ad hoc benchmark sources named in the checklist (C-012, C-013, C-014) were not opened; statements about XPS and EDS standard practice (E-04, F-03, F-04) therefore rest on unverified judgement.
- Estimates of laser power density (a diffraction-limited spot, so an upper bound), inelastic mean free path and the Te excess in the EDS layer are calculations with stated assumptions, not measurements.
- This is an AI-assisted draft for a qualified person to check.
