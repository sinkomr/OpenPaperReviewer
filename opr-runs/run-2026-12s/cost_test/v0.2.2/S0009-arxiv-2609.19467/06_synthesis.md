# Review of "The Origin of the Observed Raman Peaks in α-MnTe"

| | |
|---|---|
| Paper | arXiv:2609.19467, version v1 (16 Sep 2026), with its Supporting Information |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-18: no correction, withdrawal or retraction; no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 (commit a12d43e), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high; Phase 7 by a separate sub-agent (claude-sonnet-5-5; effort: none exposed) |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: several outside sources were read only at abstract or record level or not opened (refs. [24], [27] and the three benchmark references for the checklist), and the sources that carry the Major findings (refs. [23], [32], [48], [25], [21] of the paper) were read in full. Appendix B lists each source and its status.

## 1. Summary

The paper argues that the Raman peaks of α-MnTe at ≈90, 120 and 140 cm⁻¹ are not phonons of MnTe but come from elemental tellurium that forms under the surface oxide when MnTe is exposed to air, and that the measuring laser then drives that Te to crystallize. It supports this with Raman series on MBE films (peaks absent after ≈26–41 min in air, growing after ≈1 h, faster under the beam, absent in one AlOₓ-capped film), XPS (oxygen within 1 min; a Te 3d₅/₂ component moving from 572.2 toward 573.0 eV over 10 days) and cross-sectional STEM-EDS (a 3–5 nm Mn-rich oxide above a Mn-depleted, relatively Te-rich band). Much of this holds: in the films studied the Te-like bands are tied to air exposure, the surface oxidizes within a minute, and the oxide and Mn depletion are seen directly. What does not hold is the strength of the conclusion. The tests that would separate Te from an intrinsic origin (temperature dependence through T_N, Raman of a film never in air, a surface-removed crystal) are not done, although a cited work reports that the lines are intrinsic from just such tests; the capped control is one film on another instrument with unstated conditions, and the "expected" pristine spectrum it is compared with is cited to works that report the lines as MnTe's own; the Te-rich layer is not identified as elemental Te, and the same group's earlier work found MnTe₂ there; and the laser-driven nucleation is argued by analogy, not observed. The single most important reason is the missing discrimination from the intrinsic alternative (I-1).

**In plain language.** The authors show that a thin skin of rust-like oxide forms on manganese telluride within a minute in air, and that a pair of Raman lines long ascribed to the crystal itself grows in the oxidized films after about an hour. They conclude the lines come from tellurium left behind by the oxidation. The film data make that plausible, but they do not rule out that part of the signal is real, and another group reports exactly that for crystals. The proof of the laser mechanism and of the claim that the cause is "unambiguously" resolved is not in the paper.

## 2. What the paper establishes

- The Northeastern film is crystalline, with no detectable oxygen before exposure, and the lattice parameters and mismatch recompute (A-01 to A-04). The DFT mode count and E₂g frequency are in the range other calculations give (A-05).
- The same three bands, near 121, 140.5 and ≈91–93 cm⁻¹, appear in the GaAs and SrF₂ films and in a bulk crystal, with positions within about 2 cm⁻¹ of the paper's own Te film (B-01, B-02, B-03). They also appear as anti-Stokes lines and at 473, 532 and 633 nm (B-05).
- In one film, measured at fresh spots under the same beam, the bands are not resolved at 26 and 41 min and grow from ≈58 to 108 min (C-03); at one spot under 3.2 mW the 120 cm⁻¹ band rises ≈60 % in 20 min (the increase, not its mechanism; C-04). This design isolates air time from laser dose for that film.
- XPS shows an O 1s peak, loss of the Mn 2p satellite and a ≈45 % fall in Te 3d₅/₂ height within 1 min, which by my attenuation estimate means about a nanometre of oxide, rising to 2–3 nm by 10 days (D-01 to D-03, D-07).
- STEM-EDS shows a 3–5 nm Mn- and O-rich layer, Mn depleted by ≈40 % beneath it and a Te:Mn intensity ratio ≈36 % above the interior in a ≈3 nm band, with an O profile consistent with a pre-existing oxide, not FIB damage (E-01, E-02, E-03, E-05).
- No 175 cm⁻¹ peak is visible in the spectra shown (G-01). The MnTe₂ origin of that line is supported by ref. [23], which the paper cites (G-02).
- Methods done well: in-situ UHV characterization of the starting film, a fresh spot for each time point, Stokes and anti-Stokes checks, a Pt cap applied after exposure with an explicit argument about FIB artefacts, and a Te reference film for both Raman and XPS.

## 3. Main problems

### 3.1 Critical

None. For each headline claim a narrower form that the evidence supports stands.

### 3.2 Major

#### I-1: The intrinsic-origin alternative is not tested, and the strongest outside evidence for it is not discussed (F-01, F-02, F-06)

The paper states that the three bands "are all extrinsic" and, in the Introduction, that this holds for α-MnTe in general. What it shows is that in MBE films the bands grow with air time and are absent in one capped film. Ref. [23], read in full, reports for as-grown crystals that the 120 and 140 cm⁻¹ lines are "observed in every α-MnTe sample", show anomalies in frequency and linewidth at T_N ≈ 307 K, that the 140 cm⁻¹ line weakens in cross-polarization "at odds with" elemental Te, and that both lines appear as coherent oscillations at 3.6 and 4.2 THz in its own 800 nm transient reflectivity (an earlier 1560 nm, in-gap experiment that it cites gave the same lines). Ref. [21] likewise argues that these lines "are unlikely to originate from impurities", and ref. [25] reports them on an MBE film on GaAs. The paper cites all three but does not mention their arguments, and it does not apply any of the discriminating tests: no temperature series across 307 K, no polarization test with a stated configuration (Fig. S2 gives none), and no Raman of a film that has never been in air (the vacuum-window data are "not shown"). For the 90 cm⁻¹ band, the Te E₁ mode and the DFT MnTe E₂g mode (93.7–94.8 cm⁻¹) both lie inside "90(5)", and the capped spectrum is too noisy to show or exclude an E₂g line; "extrinsic" for that band is not established. The bulk crystals were measured in vacuum after "an extended duration" in air with no comparison that removes the surface. A size check adds a question: with the Te-rich band ≈3 nm thick and at most ≈26 % excess Te, the Te Raman efficiency per nm would have to exceed that of MnTe's strongest line by roughly 3×10² to 10³ for the observed intensities (a ratio read from Fig. 5d, whose y-axis has no numeric labels); the paper does not discuss this. The authors' best reply is Fig. 5a: the earliest spectra (26 and 41 min) show no 120 or 140 cm⁻¹ band, while lines present "in every α-MnTe sample" would be there from the first spectrum, and the peak then rises from background level to ≈1150 a.u. by 108 min. That discriminates well for the strong lines of this one film; it does not exclude a weaker intrinsic component below the noise, a difference between this film and the crystals of [23], or spot-to-spot variation, and it says nothing about the crystals. What stands: in these films a Te-related surface layer is the likely origin of the bands. Resolving it needs Raman of an as-grown film in vacuum or through a window at minimal dose, a temperature series across 307 K on an air-exposed film and on the same film with the surface layer removed, and a freshly cleaved crystal measured before and after controlled air exposure.

#### I-2: The capped control is not comparable (C-05; the literature comparison, C-07, is Minor)

The abstract's "absent in AlOₓ-capped films" rests on one capped film (Fig. 5d, Fig. S5b), grown and measured at Notre Dame, compared with an uncapped curve whose film, instrument, power and exposure time are not given; the air time of both is "comparable periods". Fig. 5a shows that even the uncapped film has no resolved band before ≈50 min, so a capped spectrum taken early would show nothing for that reason. The capped trace is also free of any MnTe line, including near 94 cm⁻¹. The paper then calls this "consistent with the expected Raman spectrum for pristine MnTe [23],[21],[24],[25]". Read as the predicted spectrum of the ideal structure (Introduction p. 2; Abstract; SI §1.1, one Raman-active E₂g), that is fair for the missing 120 and 140 cm⁻¹ lines, but the four references are the ones cited on p. 2 as treating those lines as intrinsic: refs. [23], [21] and [25], read in full, report them as MnTe's own, and [21] and [25] assign them to MnTe modes in their own calculations (ref. [24] only at abstract level). The capped film therefore disagrees with every prior MnTe spectrum the paper cites; that may be because those samples were degraded, which is the paper's thesis, but the sentence does not say so (C-07, Minor, lowered in Phase 7). The protective effect of the cap is cited to ref. [48], which contains no capping experiment (C-06, Minor). Resolving it needs capped and uncapped pieces of one film, measured on one instrument with matched power, accumulation and air exposure of at least 2 h, with XPS or EDS of the capped piece.

#### I-3: The Te-rich layer is not shown to be elemental Te, and earlier work found MnTe₂ there (E-04; F-03 Minor)

The text says "a few-nm-thick region of mostly elemental Te within a broken MnTe matrix forms". EDS gives composition, as the paper itself says on p. 11. The Te:Mn raw intensity ratio rises from ≈1.1 to ≈1.5, a factor 1.36. If the interior is MnTe, the excess is Te:Mn = 1.36 : 1, so 26 % of the Te would be elemental (range 19–34 % for ±10 % in the baseline) or, equally, 36 % of the Mn would be in MnTe₂. A majority of elemental Te would need a raw ratio near 2.2. The absolute Te intensity in the zone does not exceed its interior value (Fig. 4e); the ratio rises because Mn falls. The averaging through the lamella and roughness may hide a higher local ratio, so "mostly" is not excluded, only not shown. Ref. [32], which the paper cites for the oxidation sequence and read in full here, identifies the Mn-deficient layer under the oxide by TEM and neutron reflectometry as "isolated MnTe₂ layers" (and finds a modified layer ≈24 nm thick in a 45 nm film after longer exposure). The paper does not mention that identification. XPS places a Te state ≈0.8 eV above Te²⁻ at the position of a Te film, but with no stated energy referencing or component fits, and a state between Te²⁻ and Te⁰ (as in a Te-rich telluride) is not separated (D-06, Minor). If MnTe₂ formed under the oxide one would also expect the 175 cm⁻¹ line the paper does not see; the paper does not discuss it. The segregation mechanism (F-03) holds for Mn oxidation and a Te-poor oxide and is not shown for "segregation of elemental Te"; it is Minor because the sentence that states it (p. 11) opens with "STEM-EDS alone cannot determine the chemical state of the accumulated Te", and the shortfall is charged here once. Resolving it needs a phase-sensitive measurement of the near-surface layer (atomic-resolution STEM with diffraction, or EELS) on a lamella from the film that gave the Raman series.

#### I-4: Laser-driven nucleation and the "unambiguous" resolution are not shown (F-04, F-05)

The conclusion states that "the very act of Raman measurement drives them to nucleate and crystallize into t-Te phases" and that the evidence is "unambiguous". What is shown is a ≈60 % rise of the 120 cm⁻¹ band over 20 min at one spot (saturating near 2000 a.u.). There is no diffraction, image, width or position change showing nucleation or crystallization, the high-resolution STEM supporting "no nanostructures before the laser" is not shown (E-06), and the only mechanistic sources are femtosecond-pulse studies of tellurite glass ([49] and [50], abstracts only). The paper's own Fig. 5a shows that the same 3.2 mW beam gives no bands at 26–41 min, so the beam alone does not create them. The power density is ≈2×10⁵ W/cm² by my estimate and a surface-disc heating estimate gives 20 to 300 K for a thermal conductivity between 50 and 3 W/m/K (assumed values; Te melts near 450 °C), so heating and photo-oxidation are open. The anti-Stokes data (Fig. S6) would allow a temperature check; a rough read gives a Stokes/anti-Stokes ratio ≈2.2 against 1.7 at 300 K, and with no instrument-response correction stated no temperature follows. The paper's own hedges ("suggests", "likely responsible", "STEM-EDS alone cannot determine the chemical state", p. 11) are inconsistent with "unambiguous". What stands: continuous illumination raises the Te-like bands at a spot. Resolving it needs a power series at fixed dose with corrected Stokes/anti-Stokes thermometry and a structural measurement of an irradiated spot.

## 4. Minor and cosmetic points

- The introduction says the peaks "emerge within approximately 26 minutes"; in Fig. 5a,c they are first resolved between 41 and 58 min, and the 26-min spectrum shows only a broad hump near 150–160 cm⁻¹ that is not assigned (C-01, C-02).
- "Markedly accelerated" by the laser (C-04): in absolute terms the laser series rises 1.7–4.4 times faster than the fresh-spot increments, in fractional terms at a similar rate; there are no error bars and the fresh-spot spectra are themselves irradiated for an unstated time.
- The 506 and 537 cm⁻¹ Mn–O features (C-08) are shown once, in an inset whose scale cannot show their absence in the controls.
- The paper says ref. [23] reports "unassigned" modes and that refs. [21], [23], [24], [25] show a "widely accepted" intrinsic reading (B-06, B-07); in fact [23] assigns them as intrinsic and describes Te impurity as the earlier general view. The Te-origin idea was already proposed in ref. [48] and in the works [23] cites; the paper's own wording "have not yet been established" is fair (G-05).
- XPS: the exposure protocol, energy referencing and component fits are missing; the claim that Mn–Te bonds break "within a minute" rests on the satellite loss, and the Te-side evidence builds over hours to days (D-04, D-05, D-06). The 0-min Mn 2p panel carries a "Mn⁴⁺" marker that the text does not discuss.
- "Data not shown" for the UHV XPS, the vacuum-port Raman and the high-resolution STEM (D-08, C-10, E-06); the NIST power series in the Methods is not shown anywhere.
- The Raman measurements lack acquisition time, accumulations, spot size and calibration; "(3)" and "(5)" in the peak positions are not defined; there are no fitted positions or widths.
- The angle-resolved Raman (Fig. S2) states no polarization geometry or expected pattern (B-04).
- The 175 cm⁻¹ sentence reads "does originate from MnTe2 phase impurities" where "does not" is probably meant (G-02, cosmetic); MnTe₂ presence is not tested in the samples.
- Statements about other tellurides, Bi₂Te₃ and MnBi₂Te₄ (G-04, G-07) are untested extensions; Bi₂Te₃ contains no Mn. The implications for optical probes need about an hour in air or laser dose, not the "briefest" exposure (G-03).
- Ref. [27] is cited with year 2026 and a shorter title than its record (2025, "Towards the First Realization of Weyl Magnons…"); LaTeX markup remains in the titles of refs. [22], [23], [26], [27]; ref. [32]'s DOI is split across lines (cosmetic).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Read in full: [23] (supports the paper's use for the 175 cm⁻¹ line and for the positions, but argues the opposite on the origin of 120 and 140 cm⁻¹; as support for the p. 11 "expected" spectrum it fits only if that means the calculated ideal-structure spectrum); [32] (supports the oxide and Mn-deficient layer, identifies the layer as MnTe₂, which the paper omits); [48] (does not contain the AlOₓ capping result it is cited for; attributes the 122 and 140 cm⁻¹ bands to trace surface Te by assertion); [25] and [21] (both treat the lines as intrinsic and assign them to MnTe modes; the p. 11 use is contradicted); [26] (reports the MnTe₂ Ag phonon at ≈179 cm⁻¹, supporting the 175 cm⁻¹ use). Abstract only: [28] (supports Te precipitates as the origin of anomalous bands in tellurides), [49] (supports in part: single femtosecond pulses on a glass), [50] (supports in part: fs-laser Te nanocrystals with Raman bands near 120 and 140 cm⁻¹ in a doped tellurite glass), [24] (could not judge). Opened without finding the relevant statement: [27]. Not read: [22], [30], [39]–[47] and the background references.

## 7. Methods

Growth and in-situ characterization of the starting film are sound. The Raman design (fresh spot per time point) is good for isolating air time, but dose, replication and calibration are not documented, and the key controls (capped film, Te reference, as-grown film in vacuum) are not matched or not shown. XPS trends are clear but unreferenced and unfitted; the attenuation estimate agrees with the STEM thickness. STEM-EDS shows Mn depletion and oxide but cannot give the phase, and the lamella is of a film exposed for weeks. The three techniques use different times and probably different films, and the formation of the oxide (1 min) and the appearance of the bands (≈50 min) are not on the same time scale. Statistics: one series each, no error bars. Data: no repository; four measurements are not shown.

## 8. What would settle the open questions

The smallest set that would resolve the four Major issues:

1. Raman of an as-grown film in vacuum or through a window at minimal dose, then after controlled air exposure, with a temperature series across 307 K and polarization in a stated geometry (I-1).
2. Capped and uncapped pieces of one film, one instrument, matched dose and air exposure of at least 2 h, with XPS or EDS of the capped piece (I-2).
3. Atomic-resolution STEM with diffraction or EELS of the near-surface layer on a film that also gave the Raman series, with Te 3d fits and a MnTe₂ comparison spectrum (I-3).
4. A power series at fixed dose with corrected Stokes/anti-Stokes thermometry, and structural characterization of an irradiated spot (I-4).

Further: repeat series and error bars on independent films; referenced and fitted XPS; deposit the raw spectra; show the "data not shown" items.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: peaks closely match elemental Te | established |
| C-03: Te-like bands emerge soon after air exposure | established |
| C-05: bands absent in AlOₓ-capped films | established in part (one capped film, conditions not matched) |
| E-02: oxidation leads to Mn out-diffusion, an oxide layer above a Te-enriched region | established |
| F-01: the 120 and 140 cm⁻¹ peaks are extrinsic Te formed during air exposure | established in part (likely Te-related surface origin in these films; pristine absence, elemental Te and the T_N test missing) |
| F-02: the 90 cm⁻¹ peak is extrinsic Te | established in part (band grows with air exposure; Te E₁ and MnTe E₂g not separated) |
| F-04: Raman measurement drives nucleation and crystallization of t-Te | established in part (laser raises the band; mechanism not shown) |
| F-05: "unambiguous" resolution of origin and mechanism | established in part (a likely Te-related origin and a plausible mechanism, not "unambiguous") |
| F-06: same origin for bulk crystals and α-MnTe generally | established in part (films only; bulk shows the bands but no origin test) |
| G-01: no sample showed the 175 cm⁻¹ peak | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Taken together, our RHEED, STEM, PEEM, XPS, and momentum microscopy data esta… | 1 | Supported | none | Medium |
| A-02 | The O1s spectrum (Figure 3a) in the pristine sample confirms that the concent… | 1 | Supported | none | High |
| A-03 | X-ray diffraction (XRD) and selected-area electron diffraction (SAED) confirm… | 1 | Supported | none | High |
| A-04 | The GaAs (111) surface exhibits a hexagonal surface lattice with a = 3.998 Å,… | 1 | Supported | none | High |
| A-05 | among the twelve phonon modes, the E2g mode at 94.81 cm-1 is only Raman activ… | 1 | Supported | none | Medium |
| B-01 | MnTe films grown by MBE on GaAs (111) (Figure 1a) and SrF₂ (111) (Figure 1b),… | 1 | Supported | none | High |
| B-02 | the observed peak positions consistently agree closely with the characteristi… | 2 | Supported | none | Medium |
| B-03 | We note that the mode at 90(5) cm⁻¹ is broad and could be accounted for by tw… | 1 | Supported | none | Medium |
| B-04 | Angle-resolved Raman of an air-exposed MnTe/ GaAs sample shows agreement with… | 2 | Partially Supported | Minor | Medium |
| B-05 | Identical Raman features were found in the anti-Stokes modes and laser-wavele… | 1 | Supported | none | Medium |
| B-06 | These features agree with previously reported but unassigned Raman modes of M… | 1 | Partially Supported | Minor | High |
| B-07 | The reported spectrum is dominated by two intense peaks at 120(3) cm-1 and 14… | 1 | Partially Supported | Minor | Medium |
| C-01 | we find that these peaks emerge within approximately 26 minutes of ambient ex… | 2 | Partially Supported | Minor | High |
| C-02 | Within 26 minutes of air-exposure, a weak and broad feature appears near 150(… | 1 | Unsupported | Minor | Low |
| C-03 | Upon further exposure, the spectra evolve with clearly discernible Te-modes n… | 2 | Supported | none | Medium |
| C-04 | prolonged laser irradiation of a fixed location accelerates the development o… | 2 | Partially Supported | Minor | Medium |
| C-05 | Moreover, these peaks are absent in the Raman spectra of air-exposed AlOx cap… | 2 | Partially Supported | Major | Medium |
| C-06 | The AlOₓ capping layer protects the MnTe surface from air-induced oxidation [… | 1 | Unsupported | Minor | High |
| C-07 | The absence of Te-like modes in the capped films is consistent with the expec… | 2 | Partially Supported | Minor | Medium |
| C-08 | air-exposed MnTe exhibits weak but reproducible Raman features near 506 cm-1… | 1 | Partially Supported | Minor | Medium |
| C-09 | Compared with surface-sensitive XPS (≈5 nm), Raman spectroscopy probes substa… | 1 | Supported | none | Medium |
| C-10 | Air-exposed samples on which Raman spectra were measured through a vacuum opt… | 2 | Cannot Evaluate | Minor | High |
| D-01 | The appearance of a strong oxygen peak within a 1-minute exposure to ambient… | 1 | Supported | none | Medium |
| D-02 | We observed mainly two changes in the Mn 2p3/2 region after air exposure: (1)… | 1 | Supported | none | Medium |
| D-03 | the MnTe surface is heavily oxidized within the 1-minute of air exposure | 1 | Supported | none | Medium |
| D-04 | The rapid disappearance of the satellite peak, within just a minute of air ex… | 2 | Partially Supported | Minor | Medium |
| D-05 | no apparent drop in Mn 2p3/2 peak area, and (3) conversion of Te²⁻ to Te⁰, ac… | 1 | Partially Supported | Minor | Medium |
| D-06 | We attribute the ≈ 573.0 eV component to elemental Te (Te⁰), confirmed by a s… | 2 | Partially Supported | Minor | Medium |
| D-07 | The decrease in Te 3d5/2 peak area is due to attenuation of the Te signal as… | 1 | Supported | none | Medium |
| D-08 | we found that samples kept under UHV (~10⁻¹⁰ mbar) for extended periods did n… | 1 | Cannot Evaluate | Minor | High |
| E-01 | the approximately 3 nm to 5 nm thick MnOx layer formed after few weeks of air… | 1 | Supported | none | Medium |
| E-02 | reveals that the oxidation leads to Mn out-diffusion, forming a few-nanometer… | 2 | Supported | none | Medium |
| E-03 | Immediately below this layer, the relative ratio of the integrated EDS counts… | 2 | Supported | none | Medium |
| E-04 | Taken together, our analysis suggests that a few-nm-thick region of mostly el… | 2 | Partially Supported | Major | Medium |
| E-05 | because the Pt cap was deposited only after air exposure, this oxygen-rich re… | 1 | Supported | none | Medium |
| E-06 | did not reveal any evidence of such nanostructures in high-resolution STEM im… | 2 | Cannot Evaluate | Minor | High |
| F-01 | This work establishes that these peaks, together with the 90(5) cm⁻¹ peak … a… | 3 | Partially Supported | Major | Medium |
| F-02 | the 90(5) cm⁻¹ peak that matches a theoretically predicted mode, are all extr… | 3 | Partially Supported | Major | Medium |
| F-03 | preferential Mn oxidation disrupts Mn-Te bonding, excludes Te from the growin… | 2 | Partially Supported | Minor | Medium |
| F-04 | the very act of Raman measurement drives them to nucleate and crystallize int… | 3 | Partially Supported | Major | High |
| F-05 | This unambiguous experimental evidence of this microscopic mechanism hence no… | 3 | Partially Supported | Major | High |
| F-06 | we show that the three anomalous Raman peaks observed near 90(5) cm-1, 120(3)… | 3 | Partially Supported | Major | Medium |
| G-01 | Additionally, no sample exhibited the 175 cm⁻¹ Raman peak which is commonly a… | 2 | Supported | none | Medium |
| G-02 | we note that in our high-quality single crystals and MnTe films, there was no… | 2 | Partially Supported | Minor | Medium |
| G-03 | The aggressive surface oxidation and associated elemental Te formation in MnT… | 1 | Partially Supported | Minor | Medium |
| G-04 | Our finding also plausibly explains the two anomalous broad Raman bands frequ… | 2 | Unsupported | Minor | High |
| G-05 | the formation of elemental Te clusters, their connection to the Raman feature… | 1 | Supported | none | Medium |
| G-06 | This has generated considerable debate within the altermagnet community and n… | 1 | Supported | none | Medium |
| G-07 | the same aggressive Mn-Te surface chemistry is likely relevant to other funct… | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. Uykur et al., Revisiting the symmetry and optical phonons of altermagnetic α-MnTe, arXiv:2603.06460 (2026); Phys. Rev. B 113, 224107 (2026) | full_text | corrected |
| C-002 | S. Bey et al., Interface, bulk and surface structure of heteroepitaxial altermagnetic α-MnTe films grown on GaAs(111), Phys. Rev. Mater. 9, 074404 (2… | full_text | confirmed |
| C-003 | T.-H. Shao et al., Epitaxial Growth and Anomalous Hall Effect in High-Quality Altermagnetic α-MnTe Thin Films, arXiv:2602.11645 (2026) | full_text | confirmed |
| C-004 | H. Sheokand et al., Observation of the Optical Phonons in α-MnTe films, arXiv:2605.26075 (2026) | full_text | confirmed |
| C-005 | A. Wu et al., Optical signatures of noncentrosymmetric structural distortion in altermagnetic MnTe, arXiv:2503.17742 (2025) | full_text | confirmed |
| C-006 | J. Zhang et al., Spin-phonon coupling and two-magnons scattering behaviors in hexagonal NiAs-type antiferromagnetic MnTe epitaxial films, J. Raman Sp… | abstract | unverified |
| C-007 | F. J. Manjón et al., Anomalous Raman modes in tellurides, J. Mater. Chem. C 9, 6277 (2021) | abstract | confirmed |
| C-008 | G. Torun et al., Formation Mechanism of Elemental Te Produced in Tellurite Glass Systems by Femtosecond Laser Irradiation, Adv. Mater. 35, 2210446 (2… | abstract | confirmed |
| C-009 | R. G. Capelo et al., Controlled formation of metallic tellurium nanocrystals in tellurite glasses using femtosecond direct laser writing, J. Mater. R… | abstract | confirmed |
| C-010 | D. Wulferding et al., Plaid-Like Spin Splitting and Chirality of Magnon Bands in Antiferromagnetic MnTe2, arXiv:2607.02114 (2026) | full_text | confirmed |
| C-011 | A. E. Fahmy et al., Towards the First Realization of Weyl Magnons in the Non-Coplanar Antiferromagnet MnTe2, arXiv:2512.18534 (2025; the paper cites… | abstract | unverified |
| C-012 | G. Greczynski and L. Hultman, X-ray photoelectron spectroscopy: Towards reliable binding energy referencing, Prog. Mater. Sci. 107, 100591 (2020) | metadata | unverified |
| C-013 | C. J. Powell, Practical guide for inelastic mean free paths, effective attenuation lengths, mean escape depths, and information depths in x-ray photo… | metadata | unverified |
| C-014 | D. B. Williams and C. B. Carter, Transmission Electron Microscopy: A Textbook for Materials Science, 2nd ed. (Springer, 2009) | metadata | unverified |

Citation ids C-001 to C-014 are sources outside the paper; C-nn (two digits) in the text are claim ids of group C.

## Appendix C: Limits of this review

- Refs. [28], [49], [50] and [24] were read at abstract level only (for [50] the abstract text came from the OpenAlex mirror of the record, not from the publisher); the publisher PDFs of [28], [49] and [50] and the text of [24] were not reachable. Ref. [26] was read in full and gives the MnTe₂ Ag phonon at 22.2 meV (≈179 cm⁻¹, my conversion); ref. [27] was opened but its phonon frequencies are in figures that were not examined.
- Refs. [22], [30], [39]–[47] and the background references were not read; the paper's XPS assignments and Mn–O Raman ranges were therefore taken as given, and the review's statements about them are not verified.
- Ref. [32] was read as the arXiv preprint, ref. [23] as arXiv v1; the published versions were not opened.
- The benchmarks for the ad hoc checklist items P-27 to P-29 (C-012 to C-014) were not opened; those items are unverified judgement.
- Quantitative readings from plots (peak heights and positions in Figs. 3 and 5, EDS profiles) are from 300 to 600 dpi crops with the uncertainties stated in the text. The inelastic mean free path (≈2 nm), the thermal conductivities (3 and 50 W/m/K), the 60 % absorbed fraction and the Cu Kα wavelength used in checks are my assumptions, recalled and not looked up.
- No raw data were available: spectra and EDS profiles were read from figures, so the size check in F-01 and the rate comparison in C-04 are order-of-magnitude. The y-axis of Fig. 5d has no numeric labels, so the size check uses a unit-free ratio of peak height to noise read in pixels.
- Not available: the "data not shown" items (UHV-stored XPS, vacuum-port Raman, high-resolution STEM, the NIST power series), and the details of the Raman acquisition. Claims resting on them are Cannot Evaluate.
- No sample was measured and no reviewer checked the paper's samples; the review is of the paper's content only.
