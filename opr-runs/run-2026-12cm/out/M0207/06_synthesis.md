# Review of "Texture Control for Uniform Ferroelectric Switching at the Nanoscale"

| | |
|---|---|
| Paper | arXiv:2612.19466v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that bipolar field cycling at 140 °C crystallizes 10 nm Hf0.5Zr0.5O2 capacitors, giving higher remanent polarization and a narrower switching peak than a 500 °C anneal, a [001] out-of-plane texture seen by 4D-STEM and X-ray diffraction, and abrupt, uniform switching in transistors down to 100 nm wide. The crystallization and the electrical gains of the capacitors are shown. The texture is real but less sharply established than stated: the orientation shift in 4D-STEM is moderate, the two methods disagree about how textured the annealed film is, and the diffraction maxima do not sit where a sharp normal axis would put them. The most important problem is at the nanoscale: two of the three narrow field-crystallized transistors in Extended Data Fig. 4 switch through intermediate states, and no population of annealed devices is shown, so reduced variability is not demonstrated. No finding is Critical; each headline claim survives in a narrower form.

**In plain language.** The authors make a memory material crystallize using voltage pulses at low temperature, and it stores more charge and switches more sharply than the heat-treated version. They explain this by the crystals lining up in one direction, which is partly supported. They also say very small memory transistors made this way behave uniformly, but their own extra figure shows that several of the smallest ones do not.

## 2. What the paper establishes

- Field cycling at a 140 °C stage temperature turns a largely amorphous HZO film into a crystalline ferroelectric (B-01, B-02), and the loop persists over 14 days (B-11).
- For the capacitors shown, remanent polarization is higher (B-06), the switching-current peak about 40% narrower (B-08), and polarization changes little up to 10^8 cycles (B-10), with a square loop also at 5 nm (B-09). Endurance and pulsed switching data back the loop measurements.
- The annealed and field-crystallized films have the same diffraction peak positions (D-01); the field-crystallized one has a clearly modulated azimuthal intensity and the annealed one a nearly flat one (D-02), with similar TiN texture (D-05).
- The phase-fraction change measured is too small to explain the polarization change on its own (C-04).
- Wide field-crystallized transistors switch over a much narrower voltage range than the one wide annealed device, and one narrow device switches in a single step (within E-03).
- Precession averaging in 4D-STEM, an as-deposited diffraction control and six devices shown in an extended figure are sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Narrow devices do not switch uniformly, and variability is not measured (E-05, E-06, E-07, F-02)

Extended Data Fig. 4 shows three narrow (100 nm) field-crystallized transistors. Device 4, also shown as Fig. 4j, switches in one step. Device 5 has plateaus near 3 and 1 µA; device 6 near 10.5 and 6 µA. These are at least as clear as the one intermediate level of the annealed narrow device in Fig. 4h. The high-state current also spans about 7 to 14 µA. The text's "strong suppression of the intermediate conductance states" and the caption's "All size devices show an abrupt increase" do not hold for these data; a similar switching voltage does. Only one annealed device per width is shown, so no reduction of device-to-device variability can be measured. A 100 × 80 nm channel holds of order 80 grains of 10 nm, so "approach the size of individual grains" is also loose.

![Narrow-device switching curves](figures/ed_fig4_narrow.png)

*Look at the plateaus in e and f. From Extended Data Fig. 4 of Jacobs et al., arXiv:2612.19466v1; cropped to panels d-f.*

Resolve with threshold, window and step statistics for many narrow annealed and field-crystallized devices.

#### I-2: The transistor comparison and the scaling claim rest on unmatched and limited data (E-03, F-01)

The Methods describe only field-crystallized transistors; how the annealed ones were made is not stated. The read at 0.5 V is far above turn-on for the annealed devices (on/off 1.1-1.3) and near it for the others (5-8). This read point alone cannot explain the roughly threefold narrower transition of the wide devices (a linear versus exponential current map changes the width by about 15%), but a different channel or interface could. "Area-independent" operation "down to previously unachievable dimensional scales" is not shown: there are two widths at one length, and single-domain or discrete switching in scaled HfO2 FeFETs was reported before [C-014] [C-005] (abstracts read). Resolve with the annealed-device process, matched read points and a comparison with published scaled devices.

#### I-3: The texture is weaker and less well pinned down than stated (C-05, D-04, D-06)

Digitized from Fig. 2f, the mean |G·P| is 0.83 (field) against 0.71 (anneal). Random orientation would give a flat histogram with mean 0.50, so the annealed film is itself strongly oriented in these sections, yet its X-ray profiles are nearly flat. No grain count is given and tall isolated bins suggest few grains dominate. In Fig. 3g the (020)/(002) maxima are near 70° and 108°, not at 90°, pointing to c-axes leaning about 20° or broadly spread; no pole-figure fit is given. The X-ray samples also differ in more than crystallization: as the Methods order the fabrication steps, annealed film outside the capacitor pads crystallizes without a top electrode, while unfielded film in the other sample is not crystallized by any field; the beam is wider than a capacitor, so such film is probably in the annealed signal (the Methods do not say how many rows the beam covers). The narrower statement that stands: field-crystallized capacitors have a moderate out-of-plane preference that exceeds the annealed one. Resolve with grain-counted 4D-STEM statistics and texture fits on capped blanket or large-electrode films.

#### I-4: Texture's share of the electrical gain is not established (D-07)

If polarization scales with polar-phase fraction times mean |G·P|, the paper's own plots predict a ratio of (0.82/0.72)(0.83/0.71) = 1.33 ± 0.07 (reading uncertainty only). The measured ratio is 1.63, and about 1.9 between the uncycled states of Fig. 1e, which is nearer to the uncycled TEM samples. Orientation contributes about as much as the phase fraction. Temperature, field, time and poling all differ between the two processes, and residual amorphous material, vacancies and electrode interface oxidation are not tested. Resolve with a series that changes texture at fixed phase content.

## 4. Minor and cosmetic points

- A-04: prior field-assisted work is described incorrectly. The paper says that in refs 17-20 the field supplements a thermal anneal hot enough to crystallize the film alone. That fits refs 18 and 19 [C-003] [C-004] (abstracts). Ref 17 used a 450 °C, 60 s nucleation anneal that left Hf-rich films X-ray amorphous or semi-crystalline, then crystallized them by field cycling [C-001] (full text). Ref 20's abstract reports the discovery of field-induced crystallization [C-002]. What appears new here is the absence of a nucleation anneal, the 140 °C process and the texture analysis; the text should say so. No conclusion changes.
- A-03: the tunnel-magnetoresistance source (ref 15) could not be shown to use a field; its abstract mentions annealing only.
- B-03: an 80-180 °C process range is stated, with data only at 140 °C.
- B-04: no temperature or frequency dependence is shown; at the 100 s used, Pr in Extended Data Fig. 1c is about 77% of its 500 s value, and about 25 µC/cm² where Figs. 1c, d show about 33.
- B-07: annealed capacitors are still waking after 10^6 cycles.
- B-12: the field-crystallized loop labelled "after 10^6 cycles" (Fig. 1c) is the same trace as the one labelled "as-crystallized" (Extended Data Fig. 2e).
- C-02: phase fractions have no uncertainty, region count or annealed-sample thickness.
- C-03: the field-coupling mechanism is a stated hypothesis, not tested.
- D-03: maxima positions differ from the text.
- D-08: beam footprint given as 200 µm × 10 mm; slits and angle in the Methods give about 400 µm × 4.6 mm.
- E-04: the first-sweep shift is attributed to defects without a test.
- E-08: gate oxide 100 nm in the Methods, 110 nm in Fig. 4a (cosmetic).
- No data or code availability statement, uncertainties or sample sizes.

## 6. References

All 40 reference records match (identifiers found by bibliographic search where not printed). Ref 23, background only, has an author correction listed by the record lookup, not opened [C-015]. Ref 17 contradicts its use (A-04); ref 20 could not be judged from its abstract. Refs 2, 3, 16, 18, 19, 22 and 26 support their use at the level read; refs 12 and 27 in part. Refs 15 and 31 could not be read far enough. Most were read as abstracts only.

## 7. Methods

Sound: pulsed (PUND) peaks alongside loops, endurance to 10^8 cycles, as-deposited diffraction control, TiN reference rings, precession-averaged 4D-STEM, repeated sweeps. Gaps: no device or grain counts, no uncertainties, no annealed-transistor process, probably uncapped film in one diffraction sample, no texture fit, no single-variable control.

## 8. What would settle the open questions

1. Switching statistics for many narrow devices of both processes, with the annealed process stated and matched read points (I-1, I-2).
2. Texture fits on capped films, and grain-counted 4D-STEM with a random-orientation test of the pipeline (I-3).
3. A field-amplitude series with phase, texture and Pr on the same samples (I-4).
4. A corrected account of refs 17 and 20 (A-04).

No Critical findings, so no minimal set for them is marked.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: field crystallizes HZO below 200 °C | established |
| B-06: higher remanent polarization | established |
| B-08: narrower switching peak | established |
| C-05: pronounced preferred orientation by 4D-STEM | established in part |
| D-04: [001] fiber texture over large area | established in part |
| D-06: two methods independently verify | established in part |
| D-07: texture produces the gains | established in part |
| E-03: abrupt switching in field-crystallized FeFETs | established in part |
| F-02: uniformity maintained toward grain size | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | anisotropy and texture as a source of variability | 1 | Supported | none | Medium |
| A-02 | polar axis of Pca21 | 1 | Supported | none | High |
| A-03 | field annealing in other materials | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | how prior field-assisted work was done | 2 | Contradicted | Minor | High |
| B-01 | as-deposited film | 1 | Supported | none | Medium |
| B-02 | field-driven crystallization below 200 °C | 2 | Supported | none | Medium |
| B-03 | 80 to 180 °C range | 2 | Unsupported | Minor | High |
| B-04 | saturation time and its dependence | 1 | Partially Supported | Minor | High |
| B-05 | crystallization field versus switching field | 1 | Supported | none | Medium |
| B-06 | higher remanent polarization | 2 | Supported | none | Medium |
| B-07 | wake-up complete at 10^6 cycles | 1 | Partially Supported | Minor | Medium |
| B-08 | narrower switching peak | 2 | Supported | none | Medium |
| B-09 | 5 nm films | 1 | Supported | none | Medium |
| B-10 | little wake-up or fatigue | 1 | Supported | none | High |
| B-11 | 14-day stability | 1 | Supported | none | High |
| B-12 | cycling state of the Fig. 1c loops | 1 | Contradicted | Minor | High |
| C-01 | TEM thickness and grains | 1 | Supported | none | Medium |
| C-02 | larger orthorhombic fraction | 2 | Partially Supported | Minor | Medium |
| C-03 | field favours the polar phase | 2 | Unsupported | Minor | Medium |
| C-04 | phase fraction alone cannot explain the change | 2 | Supported | none | Medium |
| C-05 | preferred orientation from 4D-STEM | 2 | Partially Supported | Major | Medium |
| D-01 | same peak positions | 1 | Supported | none | Medium |
| D-02 | flat RTA versus modulated EFC profiles | 2 | Supported | none | Medium |
| D-03 | positions of the (020)/(002) maxima | 2 | Partially Supported | Minor | Medium |
| D-04 | [001] fiber texture over a large area | 2 | Partially Supported | Major | Medium |
| D-05 | TiN texture unchanged | 1 | Supported | none | Medium |
| D-06 | two independent methods agree | 2 | Partially Supported | Major | Medium |
| D-07 | texture produces the electrical gains | 2 | Partially Supported | Major | Medium |
| D-08 | beam footprint | 1 | Contradicted | Minor | High |
| E-01 | variability grows as area shrinks | 1 | Supported | none | Medium |
| E-02 | discrete switching in narrow RTA FeFET | 1 | Supported | none | Medium |
| E-03 | abrupt switching in EFC FeFETs | 2 | Partially Supported | Major | Medium |
| E-04 | first-sweep shift | 1 | Unsupported | Minor | Medium |
| E-05 | abrupt, suppressed intermediates at 100 nm | 2 | Contradicted | Major | High |
| E-06 | all devices abrupt at similar amplitude | 2 | Partially Supported | Major | High |
| E-07 | variability reduced near the grain size | 3 | Unsupported | Major | High |
| E-08 | oxide thickness | 1 | Contradicted | Cosmetic | High |
| F-01 | area-independent operation at unprecedented scales | 3 | Unsupported | Major | Medium |
| F-02 | uniformity maintained toward the grain size | 3 | Partially Supported | Major | High |
| F-03 | back-end-of-line temperatures | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lederer et al., Sci. Rep. 2021 (ref 17) | full_text | confirmed |
| C-002 | Lederer et al., PSS RRL 2021 (ref 20) | abstract | confirmed |
| C-003 | Gao et al., VLSI 2024 (ref 18) | abstract | confirmed |
| C-004 | Li et al., J. Materiomics 2025 (ref 19) | abstract | confirmed |
| C-005 | Shao et al., Nano Lett. 2025 (ref 22) | abstract | confirmed |
| C-006 | Ni et al., VLSI Technology 2019 (ref 2) | abstract | confirmed |
| C-007 | Phadke et al., IEDM 2025 (ref 3) | abstract | confirmed |
| C-008 | Yu et al., ACS AMI 2022 (ref 26) | abstract | confirmed |
| C-009 | Baucom et al., Small Methods 2024 (ref 31) | abstract | confirmed |
| C-010 | Zhao et al., IEEE TED 2025 (ref 12) | abstract | confirmed |
| C-011 | Wang et al., APL 2008 (ref 15) | abstract | confirmed |
| C-012 | Pappas et al., Commun. Mater. 2024 (ref 16; read as arXiv:2401.07415) | full_text | confirmed |
| C-013 | Saini et al., Adv. Electron. Mater. 2023 (ref 27) | abstract | confirmed |
| C-014 | Mulaosmanovic et al., ACS AMI 2017 (not cited by the paper) | abstract | confirmed |
| C-015 | Correction notice on ref 23 (Nat. Electron. 2018) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; plotted values were read or digitized from the PDF's embedded images, several of low resolution.
- Paywalled sources were read as abstracts; open copies were searched with OpenAlex and arXiv title search. The open publisher links for refs 19 and 27 did not return PDFs.
- Ref 17's supplementary file was not read.
- The geometry and random-orientation arguments are the review's own derivations, not sourced.
- Grain-size, domain and capacitor-footprint arguments depend on values as the paper states them.
