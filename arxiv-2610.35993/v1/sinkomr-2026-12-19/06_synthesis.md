# Review of "Amorphization-Depth-Dependent Bismuth Redistribution and Activation in Silicon for Quantum Devices"

| | |
|---|---|
| Paper | arXiv:2610.35993v1 (26 Oct 2026), cond-mat.mtrl-sci |
| Notices on the paper | none found (arXiv abstract page, 2026-12-18; no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares 20 keV Bi (10^14 cm^-2) implanted into Si with and without a 60 keV, 10^16 cm^-2 Si preimplant, annealed for 300 s at 650–950 °C. It reports amorphous depths of about 47 and 177 ± 15 nm, equal channeling substitutional Bi densities at 650 °C (7.1 ± 0.5 × 10^13 cm^-2 for both), and Hall-derived activation of 60 % and 90 %. It concludes that amorphization depth and regrowth geometry govern Bi redistribution and influence activation. The measurements themselves are mostly sound and honestly worded as "Hall-derived": the yield difference at 650 °C with equal substitutional density is real in the data shown (Table S1, Fig. 4a). What does not stand is the causal story. No redistribution measurement is compared between amorphous depths; the one buried-Bi candidate is a weak RBS excess at 0.80 MeV that equally matches surface As, Ge or Ga, appears only in the high-activation sample, and is unquantified; and the route difference is a 10^16 cm^-2 Si implant, whose effect cannot be separated from depth. The most important reason is that the redistribution evidence is in the wrong samples and temperatures to explain the 650 °C activation difference.

**In plain language.** The authors implanted heavy bismuth atoms into silicon, with or without a prior silicon bombardment that makes the damaged layer thicker, and found that the thicker damaged layer gave more electrically active bismuth after a gentle heat treatment, even though the same number of bismuth atoms sat on proper lattice sites. That finding is supported. Their explanation, that bismuth moves around differently depending on the damaged-layer thickness, is not demonstrated: the images offered for it come from different samples and temperatures, and one faint signal could be a surface contaminant instead of bismuth.

## 2. What the paper establishes

- **A-01, A-03, A-05.** The Si preimplant makes the amorphous layer about four to six times thicker (about 177 nm against roughly 30–47 nm), shown by aligned RBS in Fig. 2c,d; the 520 cm^-1 Raman line returns after the 650 °C anneal in both routes.
- **B-01, B-02, B-04.** The Hall sheet densities, after subtraction of an identically annealed unimplanted wafer, correspond to 60 % and 90 % of the nominal dose at 650 °C, 56 % and 67 % at 750 °C, and about 30–38 % for both at 850–950 °C (Table S1); the paper words these correctly as "Hall-derived" and states the limits of that reading.
- **C-01, C-02, C-03, C-04, C-05.** At 650 °C the two routes carry the same substitutional Bi density (7.1 ± 0.5 × 10^13 cm^-2, Fig. 4a) while the Hall densities differ by 3.0 × 10^13 cm^-2, so the extra carriers in the Si-preimplanted sample are not matched by extra channeling-substitutional Bi. The paper states this carefully, including that the two quantities use different reference populations.
- **D-05, D-07.** The Bi-only sample at 950 °C shows a Bi peak at the surface position and a depleted main region, accompanying the loss of substitutional and active Bi.
- **B-03.** The comparison with the 150 keV, 5 × 10^14 cm^-2 work (95 % substitutional, 90 % active) matches that work's abstract [C-001], and the paper states that the implants differ.
- **E-01.** No Bi-oxide contribution is resolved, with the low signal stated as a limit.

Methods done well: the Hall reference subtraction is negligible in size and its formula and an example are given (SI S1); the paper repeatedly states what each technique cannot determine (Raman, XPS, PL, channeling); both RBS detectors are used and the Bi depth scale is drawn in the figure; and the caveat on the denominators of the 91/89 % and the Hall yields is given.

## 3. Main problems

### 3.1 Critical

#### I-1: Redistribution is not compared between amorphization depths (F-01, D-04, D-06)

"These results show that the initial amorphization depth and resulting regrowth geometry govern Bi redistribution" (Abstract) requires a redistribution measure compared across depths. What is shown is a weak spectral excess in the Si-preimplanted sample at 650 °C (Fig. 4b) and a surface peak in the Bi-only sample at 950 °C versus 650 °C (Fig. 4c): different samples, different panels, different temperatures, and no total, surface or buried Bi areal density for any of them. "Increasing surface segregation at higher annealing temperatures" rests on two spectra of one sample, a scope the paper's text and Fig. 4c caption state but the abstract and conclusion do not (D-06, Major as a headline claim, narrowed form stands); the 750 and 850 °C spectra and the Si-preimplanted spectra are not shown, and SI S2 mentions strong redistribution at 950 °C in the Si-preimplanted sample without showing it. At 850 and 950 °C, where redistribution is largest, the two routes give the same Hall yield (38 against 36 %, 28 against 31 %) and substitutional density (4.3 against 4.1 × 10^13 cm^-2 at 850 °C), so nothing measured depends on the route there. At 650 °C the main Bi peak of the Si-preimplanted sample follows the simulated profile (Fig. 4b). The spatial association of the buried feature with the deeper regrowth (D-04) depends on that feature being Bi (I-2) and on depth being separable from the Si implant (I-3). Narrowed form that stands: Bi redistributes at 950 °C in the Bi-only sample; a possible buried excess appears in the Si-preimplanted sample at 650 °C. Resolved by same-window RBS (and SIMS) of both routes at all four temperatures with total, buried and surface Bi, plus at least three amorphous depths at fixed Si dose.

### 3.2 Major

#### I-2: The 0.80 MeV "buried Bi-related feature" is not identified or quantified (D-02)

The feature in Fig. 4b is a weak, broad excess (0.04–0.06 in normalised yield against scatter of about 0.03) near channel 697, 0.80 MeV. For 1 MeV He at 165° the surface energies are 0.810 (As), 0.805 (Ge), 0.798 (Ga) and 0.9275 MeV (Bi) (calculation), so the position fits surface As, Ge or Ga as well as Bi buried at 170–240 nm. The paper calls As "unlikely" without showing a control: the same window for the Bi-only or as-implanted Si-preimplanted spectra, an area with its uncertainty, or a second beam energy or angle. My rough size estimate is about 8 % of the main-region Bi (0.5–0.8 × 10^13 cm^-2, ± 50 %) if it is Bi. It is found only in the sample with the higher activation, so it cannot explain the lower activation of the Bi-only sample. The mechanism "trapped near end-of-range defects" cites [35], which could not be opened [C-006]. Narrowed form that stands: a weak excess exists at an energy compatible with Bi at 170–240 nm. Resolved by the control spectra, the feature's area and significance, and SIMS of the Si-preimplanted sample to 300 nm.

#### I-3: The activation difference is not isolated to amorphization depth (F-02, F-03)

The yield difference is real in the data (B-01, C-04): 90 against 60 % at 650 °C, 67 against 56 % at 750 °C, none at 850–950 °C. The routes differ by one step, a 60 keV, 10^16 cm^-2 Si implant, which changes at once the amorphous depth, the interstitial excess at the end of range, regrowth distance and time, residual defects (the Si-preimplanted aligned yield at 650 °C reads about 0.25 of random against about 0.03 for Bi-only, Fig. 2c,d; Hall mobility 80 against 155 cm² V^-1 s^-1, Fig. S1b) and near-surface damage. [29] reports Bi motion mediated by Si vacancies and interstitials [C-003], a competing mechanism. Only two conditions are compared, one sample each, with no Si-only implanted control. In three cells the Hall density exceeds the substitutional density by 1.1–3.1 × 10^13 cm^-2 (about 3.5σ on the RBS error alone), and the Si-preimplanted layer has the lower Hall mobility (Fig. S1b; 80 against 155 cm² V^-1 s^-1), which fits more defect scattering and equally mixed conduction, so possible Hall artefacts (mixed conduction, a graded layer) or non-Bi carriers are not excluded; the paper itself warns of compensation and parallel conduction. The conclusion that redistribution plays "a key role" (F-03) is not supported by the measured redistributions: the buried feature is in the high-activation sample, the Bi-only sample shows no segregation at 650 °C, and the segregation at 950 °C accompanies convergence of the routes. Narrowed form that stands: at 650–750 °C a Si preimplant raises the Hall-derived yield without raising the channeling substitutional density. Resolved by a Si-only implanted Hall control, Si preimplants at several energies at equal dose, replicate samples and the Hall sign.

## 4. Minor and cosmetic points

- A-02: the retained dose of 9.7 × 10^13 cm^-2 "within 3 %" has no calibration uncertainty and was measured for one sample only; no retained dose for the Si-preimplanted sample, whose 90 % yield depends on the nominal dose.
- A-01: the 47 nm interface reads about 30–39 nm from Fig. 2c with the paper's own Bi depth scale; the criterion for the interface is not stated.
- A-04: the Si-preimplanted sample retains an aligned yield near 0.25 of random after 650 °C, not mentioned in the text.
- C-06: the fractions 91 ± 2 % and 89 ± 4 % are not derived; they imply about 7.8–8.0 × 10^13 cm^-2 in the main region, leaving about 2 × 10^13 cm^-2 unaccounted for.
- C-07: the "nonmonotonic" substitutional density (3.6 ± 0.9 at 750 °C, 4.3 ± 1.0 at 850 °C) is a 0.5σ change.
- D-01: the feature's area, significance and depth reference (surface or Bi peak) are not stated.
- E-02: XPS Bi amounts (0.02–0.03 at.%) are flat and 3–8 times below the SIMS profile near the peak; "confirms retention" is too strong.
- E-03: no reference PL spectrum; the line energy of Bi D0X could not be checked [C-004]. E-04: laser heating is not considered.
- B-06, F-05: the 64 % activation attributed to ref. 31 and the novelty framing could not be checked [C-005]; the paper does not discuss why its Si-preamorphized sample reaches about 90 %.
- F-04: a hedged suggestion resting on D-02.
- Fig. S1a: the implanted-sample resistivities (about 10^-2 Ω cm) correspond to a thickness of about 0.1 µm, not the wafer thickness the text states; the panel is not used further.
- Cosmetic: unlabeled blue curve in Fig. 4b; legend "650 °C random rot" in Fig. 2d; Hall carrier sign discarded (|R_H,s|); no data or code statement; reference list forms (refs. 2, 4, 5, 15, 28, 32, 39).

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run is automated.

## 6. References

Records of refs. 1–27, 29–31, 33–38 and 40–42 match Crossref (refs. 4, 8, 9 and 15 also through `verify_citations.py`); refs. 28, 32 and 39 could not be looked up. No notice was found on any record. Deep-dives: [36] supports the numbers cited (abstract) [C-001]; [42] supports the lattice-location half of the channeling limitation [C-002]; [29] and [33] support in part [C-003, C-004]; [31] and [35] could not be read beyond the abstract and the record [C-005, C-006], so the 64 % comparison number and the end-of-range sink statement rest on unread sources. Phase 7 (fresh context, web access, 2026-12-19) re-opened the abstracts of C-001 to C-005 and the records of C-006 and C-008; see `07_verification.md`.

## 7. Methods

Hall: standard and described (SI S1), with a negligible reference subtraction, but the carrier sign, substrate type, replication and retained-dose normalisation are missing and the Hall density sits above the substitutional count in three cells. RBS: two detectors and good spectra, but no analysis detail, no totals, a weak feature unidentified. SIMS, XPS, PL: modest conclusions, honestly hedged; XPS amounts and PL assignment unreferenced. Design: one process variable changed, but it co-varies several things; no control, no replicate. The paper's explicit limits on every technique are a strength.

## 8. What would settle the open questions

Smallest set that would resolve I-1 (marked with ★):

1. ★ Random and aligned RBS (same window, same detector) for both routes at 650, 750, 850 and 950 °C, with total, substitutional, surface and buried areal densities and errors; and SIMS of the Si-preimplanted sample.
2. ★ Si preimplants of at least three energies at equal damage dose, so that depth varies at fixed damage.
3. A Si-only implanted and annealed Hall control; replicate samples; carrier sign and a temperature-dependent Hall series.
4. The 0.80 MeV window for the Bi-only and as-implanted Si-preimplanted samples, with the feature's area, plus a second beam energy or angle.
5. The retained dose of each Hall sample; calibration uncertainties.
6. The full texts of refs. 31 and 35.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: amorphous depths of about 47 nm and 177 ± 15 nm | established |
| B-01: Hall-derived yields of about 60 % and 90 % at 650 °C | established |
| C-01: comparable substitutional populations at 650 °C | established |
| C-04: the Hall difference is not explained by more substitutional atoms | established |
| D-02: the feature is a buried Bi population trapped near end-of-range defects | established in part |
| D-06: increasing surface segregation at higher annealing temperatures | established in part |
| F-01: amorphization depth and regrowth geometry govern Bi redistribution | not established |
| F-02: depth and geometry influence activation beyond substitutional incorporation | established in part |
| F-03: redistribution and geometry play a key role in the active Bi population | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Amorphous-layer depths of 47 nm and 177 ± 15 nm | 2 | Supported | none | Medium |
| A-02 | Retained dose of 9.7 × 10^13 cm^-2, within 3 % of nominal | 1 | Partially Supported | Minor | Medium |
| A-03 | Raman shows lattice recovery | 1 | Supported | none | Medium |
| A-04 | Aligned yield falls after annealing, indicating extensive recovery in both structures | 1 | Partially Supported | Minor | Medium |
| A-05 | Preamorphization moves the interface deeper | 1 | Supported | none | Medium |
| B-01 | Hall-derived yields of about 60 % and 90 % at 650 °C | 2 | Supported | none | Medium |
| B-02 | Yields highest at 650 °C, falling and converging at higher temperature | 1 | Supported | none | High |
| B-03 | 90 % is comparable to deeper 150 keV implants | 2 | Supported | none | Medium |
| B-04 | Yield defined by normalizing to the nominal fluence | 2 | Supported | none | High |
| B-05 | Reduced Hall mobility consistent with defect and impurity scattering | 1 | Supported | none | Medium |
| B-06 | Ref. 31 reports 64 % maximum activation after Si preamorphization | 2 | Cannot Evaluate | Minor | Low |
| C-01 | Comparable substitutional populations at 650 °C | 2 | Supported | none | Medium |
| C-02 | Bi-only substitutional density falls from 7.1 to 2.0 × 10^13 cm^-2 | 1 | Supported | none | High |
| C-03 | Si-preimplanted route lower at 750 °C, comparable at 850 °C | 1 | Supported | none | High |
| C-04 | The Hall-derived difference is not explained by more substitutional atoms | 2 | Supported | none | Medium |
| C-05 | Channeling does not establish a carrier per substitutional atom | 1 | Supported | none | Medium |
| C-06 | Substitutional fractions of 91 ± 2 % and 89 ± 4 % within the main implanted region | 2 | Partially Supported | Minor | Medium |
| C-07 | Non-monotonic substitutional density in the Si-preimplanted series | 1 | Unsupported | Minor | High |
| D-01 | A weak feature at an energy corresponding to about 220 nm | 2 | Partially Supported | Minor | Medium |
| D-02 | The feature is a Bi population trapped near end-of-range defects | 2 | Partially Supported | Major | Medium |
| D-03 | End-of-range defects act as sinks for mobile impurities | 1 | Supported | none | Low |
| D-04 | The association of the feature with deeper regrowth shows amorphization depth influences Bi redistribution | 2 | Unsupported | Major | Medium |
| D-05 | A surface Bi peak appears and the main region depletes at 950 °C | 2 | Supported | none | Medium |
| D-06 | Increasing surface segregation at higher annealing temperatures | 2 | Partially Supported | Major | Medium |
| D-07 | Loss of substitutional and active Bi is accompanied by redistribution | 2 | Supported | none | Medium |
| E-01 | No distinct Bi2O3 contribution is resolved | 1 | Supported | none | Medium |
| E-02 | XPS confirms Bi retention in the near-surface region | 1 | Partially Supported | Minor | Medium |
| E-03 | A donor-related optical signature at 1.1475 eV | 1 | Partially Supported | Minor | Low |
| E-04 | Power dependence explained by saturation and quenching | 1 | Unsupported | Minor | Medium |
| F-01 | Amorphization depth and regrowth geometry govern Bi redistribution | 3 | Unsupported | Critical | Medium |
| F-02 | Amorphization geometry influences activation beyond substitutional incorporation | 3 | Partially Supported | Major | Medium |
| F-03 | Redistribution plus geometry plays a key role in the active Bi population | 3 | Partially Supported | Major | Medium |
| F-04 | Thicker preamorphization could separate buried defects from the donor region | 1 | Unsupported | Minor | Medium |
| F-05 | The role of initial amorphous depth in Bi partitioning is less clearly established | 1 | Cannot Evaluate | Minor | Low |


## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | De Souza and Fichtner, J. Appl. Phys. 74, 119 (1993), doi:10.1063/1.354142 | abstract | confirmed |
| C-002 | Picraux, Brown and Gibson, Phys. Rev. B 6, 1382 (1972), doi:10.1103/PhysRevB.6.1382 | abstract | confirmed |
| C-003 | Peach et al., Appl. Phys. Lett. 115, 072102 (2019), doi:10.1063/1.5115835 | abstract | confirmed |
| C-004 | Peach et al., Adv. Quantum Technol. 1, 1800038 (2018), doi:10.1002/qute.201800038 | abstract | confirmed |
| C-005 | Holmes et al., Phys. Rev. Mater. 3, 083403 (2019), doi:10.1103/PhysRevMaterials.3.083403 | abstract | confirmed for its scope only (abstract; the 64 % figure is not verified) |
| C-006 | Claverie et al., Appl. Phys. A 76, 1025 (2003), doi:10.1007/s00339-002-1944-0 | metadata | unverified |
| C-007 | Chu, Mayer and Nicolet, Backscattering Spectrometry (Academic Press, 1978) | metadata | unverified |
| C-008 | Schroder, Semiconductor Material and Device Characterization (Wiley, 2005), doi:10.1002/0471749095 | metadata | unverified |

## Appendix C: Limits of this review

- Refs. 31 and 35 could not be read beyond the abstract and the record; the 64 % activation attributed to [31] and the end-of-range sink statement of [35] are unchecked. Refs. 29, 33, 36 and 42 were read at abstract level only. Ref. 39 (XPS knowledge-base page) is on a host this session could not reach.
- No raw RBS, Hall or PL data were available; values were read off figures at 300–400 dpi, with the reading uncertainties stated. My depth conversions use estimated stopping powers (± 15 %).
- The XPS spin–orbit splitting and the XPS and SIMS detection and quantification limits are from recollection and no verdict rests on them.
- The Hall-artefact discussion (mixed conduction, graded layers) is a hypothesis about alternatives; the review does not show it applies.
- The Raman and PL interpretations were judged from the figures and abstracts; no independent source for the Bi D0X line energy was reached.
- A person has not checked this review.
