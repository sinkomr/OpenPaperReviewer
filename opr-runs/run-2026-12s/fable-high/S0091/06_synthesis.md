# Review of "Operando Surface Probe Microscopy Reveals Electrochemical Origins of Reliability Variability in Hafnia Ferroelectrics"

| | |
|---|---|
| Paper | arXiv:2609.37516, version v1 (29 September 2026); Tullibilli, Biswas, Parate and Nukala |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-20) |
| Review | standard; 2026-12-20 to 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper scans the bare surface of epitaxial Y-doped HfO2 films on LSMO electrodes with a biased AFM tip and reports two responses: beside a leaky capacitor the surface roughens and blisters at about 9 V, with a tip current that appears only while the surface deforms; beside a ferroelectric capacitor the surface stays smooth and rises uniformly by 2–3 nm. From cross-sectional STEM and EELS it attributes the first to oxygen evolution triggered by an inhomogeneous oxygen content of the LSMO, and the second to wake-up by homogeneous oxidation of the LSMO, and it reports that a changed cooling profile gave a film with ten ferroelectric capacitors out of ten. The observations hold: the contrast in roughness is large, the height change is confirmed by two techniques and located at the interface, and the LSMO in the scanned region is more oxidized. The explanations do not yet follow from them. Each rests on one region, one lamella or one film per case; the scans apply 9–13 MV/cm, in the range where comparable films break down, so ordinary electroforming with gas evolution is not excluded; the current measured is orders of magnitude larger than the charge the proposed reaction could release; oxidation shrinks LSMO and cannot by itself raise the surface; and the optimized film was not characterized at all, so nothing connects its yield to the mechanism. No headline claim fails outright, and eight of the nine have to be narrowed. The single most important reason is that the paper's design compares one example of each kind and never tests its mechanism on the film made to confirm it.

**In plain language.** The authors pressed a tiny electrified needle against thin films used for a new kind of computer memory and watched the surface. Films that later made bad devices bubbled and roughened; films that made good devices stayed smooth and swelled slightly. That difference is real and interesting. The paper's account of why it happens, and its claim to have fixed the problem, rest on too few samples and leave simpler explanations open, so they should be read as proposals to be tested and not as findings.

## 2. What the paper establishes

- **The films.** The film characterized in Fig. 1 is (111)-oriented with the four-variant texture known for this stack, a smooth surface and sharp interfaces (A-01, A-02, A-03, A-06, A-07), and its unit cell is rhombohedrally distorted (A-04, A-05 in their narrower forms).
- **The variability.** Capacitor yields of 0 of 9, 4 of 9 and 6 of 8 on three kinds of film, with a remanent polarization of about 8.5 µC/cm² in a working device (A-09, A-10, A-11), and 10 of 10 on one later film (F-04).
- **The contrast under biased scanning.** Beside a leaky electrode the roughness rises from about 1.2 Å to 15–22 Å at 9 V; beside a ferroelectric electrode it stays below 4 Å through six scans at 10 V (B-02, B-03, B-08). This headline observation stands as written for the two regions shown. The comparison is in the ferroelectric region's disfavour, since it received the higher bias.
- **Current where the film is deforming.** In the strip experiment of Fig. 2I–K, tip current of 30–50 nA appears almost only where the film is being roughened for the first time (B-04). The design, a fresh strip inside an already-roughened area, is a good internal control.
- **A real height change at the interface.** The scanned ferroelectric region is 2–3 nm higher by AFM and 2.8 nm thicker in cross-section, with a new dark layer about 2 nm thick at the YHO/LSMO interface (C-01, D-01, D-02). Two independent techniques agree on size and STEM gives the location.
- **Different sub-surface changes for the two surface responses.** A continuous interfacial layer in one case, blisters with interfacial cavities in the other (D-01 and the observation in D-03). Following the scans with cross-sectional microscopy is among the checks the scanning-probe literature names for bias-induced changes [C-007].
- **Oxidation of the LSMO where scanned.** Eight of nine scanned regions have a lower Mn L3/L2 ratio than every pristine region (the narrower form of D-06); the spread persists in the scanned leaky sample (D-10).
- **Weak wake-up.** The capacitors need a few cycles or a high first voltage, unlike the wake-up-free behaviour reported for related films (C-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The leakage current is read as transient and as the product of the reaction (B-05, E-06)

The paper concludes from one c-AFM map that leakage is transient and that the electrons released by oxygen evolution carry it. The map (Fig. 2K) shows current only on freshly deforming film. Two readings of its disappearance are open. The paper's reading is that the film becomes insulating again. The other is that the tip loses electrical contact with the bottom electrode: the paper's own cross-sections (Fig. 5C, Fig. S7A) show the roughened film lifted off its electrode over cavities. The same frame shows current on the fresh strip, so the tip itself still conducts. No current–voltage curve or electrode deposited on a roughened area is reported. At device level the behaviour is the opposite of transient: all nine capacitors of the leaky films gave leakage loops and the leaky devices of the moderate film "remained leaky" (p. 5).

On the source of the current, a charge balance (reviewer's estimate, E-06) is decisive in direction if not in detail. Releasing every oxygen atom from 10 nm of film under the whole 6.5 µm² strip would supply 30 nA for about 0.04 s; a 1% loss, for 0.4 ms; counting all the oxygen of the LSMO as well lengthens these about fourfold. Scanning the strip takes far longer than that on any ordinary settings, which the paper does not state. The capacitor loop of Fig. S2A corresponds to 0.7% of the film's oxygen per cycle. The established picture of forming in oxides is that the current flows through vacancy-rich conducting channels [C-009, abstract], that is, ordinary electronic conduction. What stands is the coincidence of current and deformation. Resolved by: the scan rate and integrated charge of Fig. 2K set against the oxygen actually lost; point I–V curves on roughened areas; leakage of a leaky capacitor followed over many cycles.

#### I-2: The height rise is read as wake-up by homogeneous oxidation of the LSMO (C-05, E-03)

Three facts are established for the scanned region: it is higher, it has a new interfacial layer, and its LSMO is more oxidized. The paper joins them into a mechanism and identifies it with the wake-up of capacitors. Neither step is shown. No capacitor was measured for height or cross-sectioned after wake-up; the abstract's statement about "devices exhibiting wake-up" rests on a bare surface scanned in air. The PFM loop on the raised area is of a kind that also occurs on non-ferroelectric HfO2 films [C-007; C-008, abstract], and the point sweep to ±13 V on the pristine area, a higher voltage than any scan, did not start switching (Fig. 4C), which suggests that the scan does something a voltage alone does not.

Oxidation of the LSMO cannot itself be the source of the height. Oxygen-deficient LSMO is expanded, by 2.1% in a strongly deficient film [C-010], so oxidizing a 25–30 nm layer shrinks it, by about 0.5–0.6 nm on that scale, while the surface rises by 2–3 nm. The height must come from the new interfacial layer, which the paper links to the height (p. 10) and whose composition is not reported. The oxygen needed to oxidize the LSMO is 4–19% of all the oxygen in the YHO for Δδ of 0.05–0.25 (reviewer's estimate), and the open surface under a biased tip is a possible source that a capped capacitor lacks. The height grows cumulatively under alternating bias (Fig. 4B), against the "reversible" of the Fig. 6B caption. Resolved by: a line profile of composition and Mn valence across the interfacial layer; a step-height and cross-section of a capacitor before and after electrical wake-up.

#### I-3: Inhomogeneous LSMO oxidation state as the origin of leakage and of device variability (D-12, E-04)

The evidence is that one lamella from the leaky sample shows more region-to-region scatter in the Mn L3/L2 ratio (SD 0.27 over six regions, much of it from one region) than one lamella from the ferroelectric sample (SD 0.09 over nine), and a wider lattice-parameter distribution in one image. This is an association across two samples. The two samples also differ in the mean ratio (2.42 against 2.78), so a higher average oxygen content of the leaky sample's LSMO is not separated from its inhomogeneity; on the paper's own argument that oxidized LSMO cannot accept oxygen, the mean should matter. Lamella thickness, preparation damage and dose are not controlled, and the bands in the lattice map of Fig. 5H follow the image rows as scan distortion would (D-11). The paper's XRD puts the LSMO c parameter at 3.86 Å in both films, the value of oxidized LSMO [C-010], against 3.92 Å in STEM (D-08).

For variability between devices (E-04) there is no evidence at all: no measurement under individual capacitors, and none on the moderate film where good and bad devices coexist. Inhomogeneity on the scale of a lamella would be present many times over under every 30–150 µm electrode, whether the electrode responds to its average or to its worst region, so it cannot by itself tell one capacitor from the next. Resolved by: EELS under leaky and ferroelectric capacitors of the same moderate film, at matched thickness, with more than one lamella per case, and on the optimized film.

#### I-4: Oxygen evolution at the LSMO interface is not separated from ordinary electroforming (E-05)

Blisters with cavities at the interface are shown, and gas evolution is a reasonable cause. But the scans apply 9 V across 7–10 nm, which is 9–13 MV/cm: the paper's reference [34] puts the breakdown of typical Hf0.5Zr0.5O2 at 4–5 MV/cm and of its LSMO-based stack at 10–18 MV/cm [C-003], and the paper's own capacitors are cycled to 6–8.5 MV/cm (Fig. S2). Oxygen evolution at the anode with deformation and Joule heating is the standard account of an oxide film driven this hard [C-009, abstract], with no special role for the electrode's oxygen state. Three of the paper's own observations fit that account at least as well as the proposed one: the roughening starts on a negative-bias scan (Fig. 2E, 2H), when the LSMO is the cathode and the written reaction would run at the tip; the ferroelectric region also begins to roughen at 10 V (Fig. 3G, 3H); and Mn in the blister is attributed to Joule heating (p. 10). The film thickness of each region is not given, and 7 nm against 10 nm is a 40% difference in field. Resolved by: thresholds at each polarity on several regions of films of measured thickness, with the blister location in cross-section for each polarity.

#### I-5: The optimized process is one film with no characterization (F-03, F-05)

The abstract says the modified process "reproducibly" yields 100% ferroelectric devices, without altering the phase and by suppressing the competing pathway. The body reports ten capacitors on one film. Ten of ten has a 95% interval of 69–100% and is not distinguishable from the best earlier film's 6 of 8 (p = 0.18); the earlier films are themselves the paper's evidence that one film does not predict the next. No diffraction, EELS, lattice map or biased scan of the optimized film is shown, so the statement that its Mn oxidation state is more homogeneous (F-03) has no data, and the film cannot serve as a test of the mechanism. The conditions before optimization are not given: the Methods list only the final ones, and the conclusion calls the remedy an oxygen anneal where the discussion calls it a cooling profile. Resolved by: several films under old and new conditions, in interleaved order, with the EELS and biased-scan measurements repeated on the new ones.

#### I-6: The diagnostic claim rests on one region of each kind (F-06)

The contrast between the two regions is strong and STEM confirms that it reflects different interfacial changes, which makes biased-scan topography a promising probe for this stack. To be "established" as a diagnostic it needs what the paper lacks: several regions and films, a test in which the scan result is obtained before or blind to the device result (here the regions were chosen because the neighbouring electrode's behaviour was already known), the moderate and optimized films, and at least one other hafnia system. "Operando" also overstates the measurement, which is on bare film beside the devices. Resolved by: scans on several regions of several films before the capacitors are tested, with the rate at which the scan predicts the device outcome.

## 4. Minor and cosmetic points

- **D-05 (Contradicted, Minor).** The text gives the L3/L2 ratio as falling from 3.45 ± 0.22 to 2.91 ± 0.07; Fig. 5D shows pristine values of 2.62–2.92 and scanned values of 2.22–3.07, on an axis that ends near 3.3. The direction is the same; the numbers are not. The sentence cites no figure, so it may summarize spectra that are not shown; the paper does not say so. This is the most direct internal inconsistency in the paper and should be corrected before the EELS result is relied on.
- **B-01.** The text says nothing changes up to scan 5 and that roughening starts at +9 V in scan 6; Fig. 2E and 2H show it starting in scan 5 at −9 V.
- **B-06, B-09.** The ferroelectric region's roughness starts at 1.24 Å, not about 1.8 Å, and is still rising at scan 14. Fig. 3I plots the ferroelectric trace against an index that is not the scan number of Fig. 3H and leaves out scans 12–14.
- **B-07.** The null current map of the ferroelectric region (Fig. S4) carries no bias.
- **C-02.** The height grows by a further 42% between scans 4 and 9, which is not "marginal", and is 0.25 nm at "scan 0".
- **C-04.** The PFM loop is consistent with ferroelectric switching and does not by itself confirm it.
- **C-07 (Unsupported).** The late roughening of the ferroelectric region is attributed to leakage with no current data.
- **D-03, D-04.** Gas evolution is inferred from blister shape; Sr is not evident in the EDS map; Joule heating is asserted.
- **D-06, D-07.** Oxidation by scanning is shown; one of nine scanned regions is not oxidized, which makes "homogeneous" depend on eight regions of unstated size and position.
- **D-08, D-09, D-11.** The lattice-parameter maps lack a scale reference and a precision; the STEM mean disagrees with XRD by 1.6%; the leaky sample's EELS scatter rests on six regions of one lamella.
- **E-01, E-02.** Oxygen exchange is cited from work on Hf0.5Zr0.5O2 capacitors and applied to YHO as fact. That the as-grown LSMO is oxygen deficient is supported by EELS for the ferroelectric sample only and not by XRD.
- **E-07 (Unsupported).** The design rule that leakage suppression "requires" suppressing oxygen evolution is a deduction from I-3 and I-4 and was not tested.
- **A-04.** The out-of-plane (111) spacing from the stated 29.80° is 3.00 Å, not 2.98 Å.
- **A-05.** The data show a rhombohedral distortion; the paper's own reference [8] assigns Y-doped HfO2 films with the same signature to distorted orthorhombic Pca21 [C-006].
- **A-08, F-02.** The growth conditions shared by the leaky, moderate and best films, and the conditions tried during optimization, are not stated.
- **F-01, F-07.** The opening statement on variability in the field has no citation; the closing claim of a route for hafnia devices in general rests on one film of one epitaxial stack.
- **C-03 (Cosmetic).** The sentence on Fig. 4C lacks a verb and appears to say the opposite of what the figure shows.
- **Other presentation points (Methods Topic 7).** Fig. S3 has non-monotonic axis labels and a current scale inconsistent with Fig. S2; coercive fields differ twofold between Fig. S5B and Figs. S2B and S3; the text cites "Figure 4A" for a bias sequence shown in Fig. 3A; Fig. 6 has no panel E; Fig. 1G plots two broken-down devices as leakage; references [1]/[7], [16]/[32] and [28]/[29] are duplicates, [2] has no title and [25] no journal; the text points to the Methods for the STEM-EELS sampling, which the Methods do not describe.

## 5. Concerns raised at intake

None: this is a standard review.

## 6. References

All 33 distinct references with a DOI match their records, and none carries a correction or retraction notice. Six were read for content.

- **[25] Nukala et al., Science 2021** (abstract only) and **[34] Shao et al., Nano Lett. 2024** (full text of the preprint): both support oxygen exchange between LSMO and a hafnia layer under bias, for Hf0.5Zr0.5O2 capacitors. The paper applies this to YHO and to tip-scanned surfaces: supports in part. [34] also supplies the breakdown fields against which the scan fields are judged in I-4.
- **[37] Varela et al., Phys. Rev. B 2009** (abstract only): the abstract confirms a calibrated procedure for Mn valence from the L2,3 edge. Whether the paper's procedure matches it could not be judged: could not access.
- **[10] Wei et al., Nat. Mater. 2018** and **[11] Nukala et al., Ferroelectrics 2020** (full text of preprints): support the rhombohedral reading and the "wake-up free" description for Hf0.5Zr0.5O2: support in part.
- **[8] Yun et al., Nat. Mater. 2022** (full text of the preprint): the closest prior work. It assigns Y-doped HfO2 on LSMO to an orthorhombic phase with a rhombohedral distortion, reports a remanent polarization about four times that of the present paper, and in the preprint does not use the "wake-up free" description it is cited for: supports in part.

Six further sources were brought in by the review and read: C-007 and C-008 on PFM loops in non-ferroelectrics, C-009 on electroforming, C-010 on the lattice parameter of oxidized and reduced LSMO, C-011 and C-012 on the scale and precision of the L3/L2 ratio. The paper cites none of them; C-007 or C-008, and C-009, are sources a reader would expect.

## 7. Methods

- **Films and their record (Topic 1).** The structural characterization of the Fig. 1 film is thorough. The record of which film was grown how, and how thick each is, is missing.
- **Capacitors and yield (Topic 2).** Counts are given with denominators and PUND is used for the polarization. Classification rules, electrode sizes and cycling are not given; one film per condition.
- **Biased scanning and c-AFM (Topic 3).** The stepped-bias series, the strip experiment and the STEM follow-up are sound designs. Scan settings, polarity analysis, replication and the field relative to breakdown are missing.
- **PFM (Topic 4).** The contrast between the two locations is clear; the measurements that separate ferroelectric from other hysteretic responses are absent.
- **STEM-EELS (Topic 5).** Several regions per condition and a side-by-side lamella are strengths. No spectra, no region definitions, no calibration, one lamella per sample, and text values that differ from the figure.
- **Lattice mapping (Topic 6).** A good second indicator in principle; uncalibrated, without stated precision, and at odds with XRD.
- **Text against figures (Topic 7).** Nine quantities differ between text and figure by more than the reading uncertainty.
- **Availability (Topic 8).** No data or code statement.

## 8. What would settle the open questions

There are no Critical findings. The smallest set that would resolve the Major findings is items 1 to 4.

1. Repeat the biased-scan, c-AFM and EELS measurements on the optimized film, and report yields for several films under the old and the new conditions (I-5, I-3, I-6).
2. EELS at matched thickness under a leaky and a ferroelectric capacitor of the same moderate film, with more than one lamella each (I-3).
3. Roughening thresholds at each polarity separately, on several regions of films of measured thickness, with point I–V curves before and after roughening and the scan rate and integrated charge of each current map (I-1, I-4).
4. A composition and Mn-valence profile across the dark interfacial layer, and a step-height and cross-section of a capacitor before and after electrical wake-up (I-2).
5. PFM loops against a.c. amplitude and read voltage on the raised region (C-04).
6. The substrate's lattice map and the in-plane map from the images of Fig. 5E and 5H (D-08, D-11).
7. A corrected set of EELS numbers with spectra and region positions (D-05), and a pass through the text against the figures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-08: the ferroelectric region stays at the ångström scale while the leaky region roughens | established |
| B-05: conduction is transient | established in part |
| C-05: the height increase is the topography of wake-up | established in part |
| D-12: leakage and roughening are fundamentally related to inhomogeneous oxygen vacancies in LSMO | established in part |
| E-03: oxidation of the LSMO is manifested as the uniform height increase | established in part |
| E-05: a competing oxygen evolution reaction arises at the interface | established in part |
| E-06: the reaction's electrons contribute directly to the leakage current | established in part |
| F-05: modified processing reproducibly yields 100% ferroelectric devices | established in part |
| F-06: operando surface evolution is established as a diagnostic | established in part |

"Established in part" means, in each case, the narrower statement given as the strongest reading in the claim's block: for B-05 and E-06, that tip current coincides with first deformation in one map; for C-05 and E-03, that height rise, an interfacial layer and LSMO oxidation co-occur in a tip-scanned region; for D-12, a two-sample association; for E-05, interfacial blistering consistent with gas evolution; for F-05, one film with ten of ten; for F-06, a strong contrast between two regions.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Out-of-plane orientation | 1 | Supported | none | High |
| A-02 | No additional peaks | 1 | Supported | none | Medium |
| A-03 | Twelve poles at χ ≈ 69° | 1 | Supported | none | High |
| A-04 | d-spacings of the out-of-plane and inclined {111} planes | 1 | Partially Supported | Minor | High |
| A-05 | Rhombohedral phase | 2 | Partially Supported | Minor | Medium |
| A-06 | Surface roughness of the as-grown film | 1 | Supported | none | Medium |
| A-07 | Sharp interfaces in the pristine stack | 1 | Supported | none | Medium |
| A-08 | Films processed under identical optimized conditions | 2 | Partially Supported | Minor | Medium |
| A-09 | All nine capacitors on the leaky films were leaky | 1 | Supported | none | Medium |
| A-10 | Yields of the moderate and best films | 1 | Supported | none | Medium |
| A-11 | Remanent polarization from PUND | 1 | Supported | none | Medium |
| B-01 | No change up to scan 5 | 1 | Partially Supported | Minor | High |
| B-02 | Roughness rises to about 1.5 nm at 9 V | 2 | Supported | none | High |
| B-03 | The unscanned strip deforms when scanned | 1 | Supported | none | High |
| B-04 | Current only where the surface is deforming | 2 | Supported | none | Medium |
| B-05 | Conduction is transient | 2 | Partially Supported | Major | Medium |
| B-06 | Roughness of the ferroelectric region | 1 | Partially Supported | Minor | High |
| B-07 | No current in the ferroelectric region | 1 | Partially Supported | Minor | Medium |
| B-08 | The ferroelectric region stays at the ångström scale | 2 | Supported | none | Medium |
| B-09 | Fig. 3I plots both regions against scan number | 1 | Partially Supported | Minor | Medium |
| C-01 | The scanned area is about 2 nm higher | 1 | Supported | none | High |
| C-02 | The height rises sharply, then marginally | 1 | Partially Supported | Minor | High |
| C-03 | PFM response of the pristine region | 1 | Partially Supported | Cosmetic | High |
| C-04 | PFM on the raised region confirms switchable polarization | 2 | Partially Supported | Minor | Medium |
| C-05 | The height increase is the topography of wake-up | 2 | Partially Supported | Major | Medium |
| C-06 | Wake-up-free in the literature, weak wake-up here | 1 | Supported | none | Medium |
| C-07 | Later roughening of the ferroelectric region is leakage | 2 | Unsupported | Minor | High |
| D-01 | A dark layer about 2 nm thick at the interface after scanning | 1 | Supported | none | High |
| D-02 | The dark layer matches the AFM height increase | 2 | Supported | none | Medium |
| D-03 | Blisters indicate electrochemical reactions and gas evolution | 2 | Partially Supported | Minor | Medium |
| D-04 | Mn and Sr in the blister, from Joule heating | 2 | Partially Supported | Minor | Medium |
| D-05 | The L3/L2 ratio falls from 3.45 ± 0.22 to 2.91 ± 0.07 | 2 | Contradicted | Minor | High |
| D-06 | Scanning oxidizes the LSMO | 2 | Partially Supported | Minor | Medium |
| D-07 | Uniform ratio means homogeneous oxidation | 2 | Partially Supported | Minor | Medium |
| D-08 | A narrow lattice-parameter distribution about 3.92 Å | 2 | Partially Supported | Minor | Medium |
| D-09 | Variable L3/L2 ratio in the pristine leaky sample | 2 | Partially Supported | Minor | Medium |
| D-10 | The variability persists after scanning | 1 | Supported | none | Medium |
| D-11 | Wider lattice-parameter spread reflects oxidation-state inhomogeneity | 2 | Partially Supported | Minor | Medium |
| D-12 | Leakage and roughening are fundamentally related to inhomogeneous oxygen vacancies in LSMO | 2 | Partially Supported | Major | Medium |
| E-01 | YHO and LSMO form a coupled redox system | 2 | Partially Supported | Minor | Medium |
| E-02 | The as-grown LSMO is oxygen deficient | 2 | Partially Supported | Minor | Low |
| E-03 | Oxidation of the LSMO shows up as a uniform height increase | 2 | Partially Supported | Major | Medium |
| E-04 | Local oxygen content explains device-to-device variability | 2 | Unsupported | Major | Medium |
| E-05 | A competing oxygen evolution reaction at the interface | 2 | Partially Supported | Major | Medium |
| E-06 | The reaction's electrons are the leakage current | 3 | Partially Supported | Major | Medium |
| E-07 | Suppressing leakage requires suppressing oxygen evolution | 2 | Unsupported | Minor | Medium |
| F-01 | Variability is a major obstacle for hafnia ferroelectrics | 1 | Partially Supported | Minor | Low |
| F-02 | The cooling profile was optimized using the mechanistic insight | 2 | Partially Supported | Minor | High |
| F-03 | The optimized film has a more homogeneous Mn oxidation state | 2 | Unsupported | Major | High |
| F-04 | Ten of ten capacitors ferroelectric on the optimized film | 2 | Supported | none | Medium |
| F-05 | Simple process changes reproducibly yield 100% ferroelectric devices | 2 | Partially Supported | Major | High |
| F-06 | Operando surface evolution is established as a diagnostic | 2 | Partially Supported | Major | Medium |
| F-07 | A practical route to reliable hafnia devices | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [37] Varela et al., Phys. Rev. B 79, 085117 (2009) | abstract | corrected |
| C-002 | [25] Nukala et al., Science 372, 630 (2021) | abstract | confirmed |
| C-003 | [34] Shao et al., Nano Lett. 24, 1231 (2024), read as arXiv:2106.10837 | full text | corrected |
| C-004 | [10] Wei et al., Nat. Mater. 17, 1095 (2018), read as arXiv:1801.09008 | full text | confirmed |
| C-005 | [11] Nukala et al., Ferroelectrics 569, 148 (2020), read as arXiv:2005.01809 | full text | confirmed |
| C-006 | [8] Yun et al., Nat. Mater. 21, 903 (2022), read as arXiv:2109.05071 | full text | confirmed |
| C-007 | Vasudevan et al., Appl. Phys. Rev. 4, 021302 (2017), read as arXiv:1701.01128 | full text | confirmed |
| C-008 | Balke et al., ACS Nano 9, 6484 (2015) | abstract | confirmed |
| C-009 | Yang et al., Nanotechnology 20, 215201 (2009) | abstract | confirmed |
| C-010 | Yin et al., arXiv:2508.21023 (2025) | full text | corrected |
| C-011 | Guo et al., Sci. Rep. 7, 7693 (2017) | full text | confirmed |
| C-012 | Schönewald et al., arXiv:2007.04217 (2020) | full text | confirmed |

## Appendix C: Limits of this review

- Four sources were read as abstracts only: the paper's references [25] (C-002) and [37] (C-001), and C-008 and C-009. The publishers' pages refused automated requests and no open full text was reachable. Statements taken from them are limited to what the abstracts say. In particular, whether the paper's EELS procedure matches reference [37] was not checked.
- The paper's references [34], [10], [11] and [8] and the outside source C-007 were read as arXiv preprints, not in their published versions. C-010 and C-012 are preprints with no journal version checked.
- The remaining references of the paper were checked for their bibliographic records only.
- Values read from figures carry the reading uncertainties stated in the extraction. The figures are embedded at 200 ppi; the Mn L3/L2 values were read to ±0.02 and the roughness values to ±0.03–0.3 Å.
- The charge balance in E-06, the oxygen budget in E-03 and the statistical tests in D-06 and F-05 are the reviewer's calculations from values in the paper and handbook constants. The scan rate and the fraction of time current flows are not in the paper, so the charge balance is an order-of-magnitude statement.
- No raw data were available. The paper has no data-availability statement.
- The polarity argument in I-4 reads the Methods sentence on c-AFM biasing, and the "Sample Voltage" axis of Fig. 2A, as a bias applied to the LSMO with the tip grounded.
- Phase 7 was done by a separate agent that had the phase files and not the reasoning behind them. It changed no verdict or severity. It corrected three statements attached to sources (C-001, C-003, C-010; see `07_verification.md`) and tightened the wording of findings I-1 to I-4.
- No search was made for other reviews of this paper or for information about its authors.
- The run was automated: the intake question was not asked, and no person has checked this review.
