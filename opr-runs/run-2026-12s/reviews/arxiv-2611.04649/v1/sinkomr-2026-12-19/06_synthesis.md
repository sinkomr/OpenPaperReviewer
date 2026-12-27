# Review of "Hydrogen-induced modification of the local charge density in MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2611.04649v1 |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: five outside sources were read (two in full text from the publisher, one from the authors' arXiv copy, two as abstracts), and eleven remain unverified (see Appendix B). Statements that rest on an unverified source are marked as such where they occur: the gap comparison with [35] (B-04), the Mn 2p assignment from [8, 36] (F-01), the charge states and defect types attributed to [9] (B-03, B-05, G-03), the MnBi2Te4 antisite numbers (B-01) and the benchmark practice named for P-24 to P-27. No Critical severity and no Contradicted verdict that matters to a headline claim rests on an unverified source (D-02 is Contradicted on the paper's own numbers).

## 1. Summary

The paper compares photoemission spectra (ARPES at 25 and 95 eV, resonant photoemission at the Mn L3 edge, trARPES with a 6.2 eV probe, and XPS) of as-grown and HCl-treated MnSb2Te4 crystals of two compositions (Mn0.93Sb2.07Te4 and Mn0.77Sb2.25Te4), and concludes that hydrogen binds near Mn- and Te-related defect sites, redistributes charge, reshapes the valence-band spectral weight and acts as a "selective dopant", with a stoichiometry-dependent conduction-band response. The measurements are real data of good instrumental pedigree, and several are clear: the valence band crosses E_F, the slow trARPES decay is ≈ 2.4 ps in both crystals, the Sb 3d component at +1.2 eV weakens after treatment, and the E2-region transient signal changes in opposite directions in the two crystals. The conclusions about what hydrogen does go well beyond these data. Hydrogen is never detected and no control separates it from other effects of 46–93 h in aqueous HCl; every comparison is one as-grown and one treated spectrum with unstated normalisation; the as-grown and hydrogenated trARPES data appear to have been taken at different pump fluences; the two crystals also differ in treatment time; and the paper's own data show no doping signature. The most important reason is the absence of any hydrogen probe or control: the paper's link to hydrogen is the earlier work [18].

**In plain language.** The authors soaked two magnetic crystals in dilute acid, which is known from earlier work to push hydrogen in, and then looked at the electrons with light-based spectroscopies. The spectra change, and the changes look different in the two crystals. What the paper does not do is measure the hydrogen itself, show that the same changes do not happen without hydrogen, or repeat the measurements on more crystals, so the explanation (hydrogen sitting at particular defects) is a reasonable idea that is not yet demonstrated by these data.

## 2. What the paper establishes

- The as-grown FM crystal has a valence band crossing E_F at 25 eV (C-01), and resonant photoemission shows Mn-resonating features near −0.5, −3.2 and −8 to −9 eV (C-05).
- The slow (CBM-region) trARPES decay is ≈ 2.4 ps in both as-grown crystals (D-04); the fits carry uncertainties.
- In the printed data, the E2-region ΔI/I0 falls by a factor 0.5–0.7 in the FM crystal and rises by a factor 2.2–3.2 in the AFM crystal after treatment (E-02, E-03, E-04 in its narrower form): a real, large, sign-changing difference between one pair of crystals.
- The Sb 3d component at ≈ +1.2 eV is strongly weaker after treatment (F-03, as an observation), and the Mn 2p3/2 line is weaker and lower in binding energy by roughly 0.5 eV (F-01, as an observation).
- The claims taken from the literature about [18] (reversible hydrogen intake, carrier reduction, FM→AFM switch, binding at Mn–Te sites) match [18] (B-02, B-03); the hydrogenation protocol is the published one (A-01).
- Methods done well: the instrumentation is described with resolutions and temperatures, the raw spectra and the difference curves are shown (Figs. 1g, 4, 5), fit uncertainties are given for lifetimes, and the paper itself flags that the mechanism it proposes cannot explain the opposite trends and that transient surface effects exist.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports; six headline claims are established only in narrower forms (section 9).

### 3.2 Major

#### I-1: Hydrogen is not detected, and nothing separates it from other effects of the HCl immersion (G-01, G-04, F-05)

The abstract and conclusions say that "hydrogen binds near specific lattice sites" and "preferably binds to defects related to Mn and Te lattice sites", and that XPS "provide[s] direct evidence". Fig. 5 shows only that core-level spectra of one hydrogenated crystal differ from those of one as-grown crystal (Mn 2p3/2 lower and weaker, Te 3d narrower and weaker, Sb 3d component weaker). XPS and ARPES do not detect hydrogen. No spectrum after the release anneal, no HCl-free control, and no Cl 2p or O 1s spectrum is shown, so leaching, Cl or O uptake, or surface changes after 46–93 h in aqueous HCl are not excluded. The link to hydrogen and to the binding sites is [18] (full text, C-001: XPS, DFT and transport on its crystals), which supports the Mn–H–Te picture; the same group's [26] (C-002) shows what a hydrogen probe looks like (ToF-SIMS peaks one mass unit above Te isotopes, a Te 3d component about 1 eV higher, no Cl). Nothing comparable is shown here. A site preference ("preferably") is not compared across Mn, Te and Sb sites either. What would resolve it: a hydrogen probe on the same crystals, the spectra after the release anneal, and a non-hydrogen control.

#### I-2: "Selective dopant" and charge compensation are asserted, while the data show no doping signature (G-02, G-03, C-08)

A dopant would shift the chemical potential; the paper sees no evident shift of the valence band (C-07), and explains this by a "pinned" chemical potential because H+ "is distributed into the bulk and thus, no macroscopic field is built up at the surface". A surface dipole field and a bulk Fermi-level change are different things: if H+ donates electrons in the bulk ([18], C-001), E_F relative to the bands should move by an amount set by the change in hole density, and [18] itself says the crystals stay p-type, which fits a small shift. A parabolic-band estimate (Topic 3 of the methods; assumed m* = 0.3 m_e, p = 10^19–10^21 cm^-3) gives 4–36 meV for a 10–20 % fall of hole density at 10^19–10^20 cm^-3, below what a visual comparison of 95 eV maps can resolve. So the missing shift neither shows doping nor excludes it; the "pinning" explanation is untested; "interacts strongly with the intrinsic defects", "selective" and "compensating for their excess negative charge" are not measured. The paper's own text states that its defect mechanism "alone, is insufficient to explain the opposite trends". What would resolve it: k_F or EDC-edge positions with uncertainties at 25 eV before and after, a Hall measurement of the same crystals, and a defect-concentration measurement.

#### I-3: The valence-band spectral-weight changes rest on single spectra with unstated normalisation, and the Mn 3d assignment is by energy coincidence (C-02, C-06, E-01)

Fig. 1g (95 eV, 77 K) and Fig. 4a, b (6.2 eV) each compare one as-grown and one hydrogenated spectrum. The differences are 10–25 % of local intensity (≈ +0.2 on a scale of 1–3 at V1 and V2; ≈ −0.4 near −8.5 eV); the AFM crystal also loses weight at −2.8 to −1.9 eV, which the text ("increase of spectral weight in the low energy band structure") does not say. The normalisation is not described, how many cleaves or spots were compared is not stated, and no spread is shown. The three spectra show the increase at V1 and V2 in the same direction with two set-ups and two crystals, which makes a one-cleave artefact less likely but supplies no normalisation or spread. "A1 + A2 + A3 = 0" follows from equal-area normalisation and is presented as conservation of spectral weight (my reading of the areas gives a sum near −0.3 to −0.6 in arbitrary units, consistent with zero only at the reading uncertainty); no other conclusion depends on that sentence, so it is a Minor point (C-03, section 4). "The bands affected by hydrogen are the ones related to the Mn 3d states" is inferred from the match of the energies of the changes (≈ −0.8, −1.8, −8.7 eV) with Mn resonances of the as-grown crystal in Fig. 2; resonant photoemission was not taken on the hydrogenated crystal, and the change at −1.8 eV falls between the named Mn maxima in a region of mixed Te 5p–Mn 3d weight. What would resolve it: replicate cleaves with a stated normalisation, and resonant photoemission on the hydrogenated crystal.

#### I-4: Core-level interpretation lacks fits and has unexplained intensity changes (F-01, F-02)

Fig. 5 shows raw spectra; no component is fitted or drawn, no binding-energy reference is stated, and the intensities of different lines change by factors 0.65 (Mn 2p), 0.75 (Te 3d) and 1.4 (Sb 3d) after treatment, which suggests different normalisation or a change of surface composition. The Te 3d spectra are said to "decompose into two peaks" that "shift relative to one another", but no decomposition is shown; the narrower line could come from resolution or charging. The Mn 2p peak assignment (Mn2+ in Mn–Te and reduced-valence Mn) cites [8, 36]; [36] was not opened (a binary MnTe study by title; C-007). The +1 eV Te 3d component that [26] reports for H–Te binding in Bi2Te3 is not seen. What would resolve it: constrained fits with uncertainties, the instrument resolution and a Cl 2p, O 1s survey on the same crystals.

#### I-5: The "stoichiometry-dependent" conduction-band response is confounded and is read as a density-of-states change without support (A-03, E-04, E-05, G-05)

The sign change of the E2-region ΔI/I0 is in the data (E-04, one FM pair and one AFM pair). The Methods say two fluences (20 and 400 µJ/cm2) were used and that the hydrogenated samples got the lowest; the fluence of the as-grown datasets and of each figure panel is not stated, so Figs. 3 and 4c, d may compare datasets 20× apart in excitation density. The two crystals also differ in hydrogenation time (46 versus 93 h), growth batch, thickness (not stated) and perhaps surface photovoltage (a population below E_F at E1 is "not considered further"). The paper says "the only distinction between the two as-grown samples is their stoichiometry" (p. 5), which concerns the as-grown crystals; the effect to be explained is the change on hydrogenation, and for it the Methods give further distinctions (dose, and fluence as far as stated). Percentage changes of a transient intensity relative to an equilibrium intensity I0 that is small at 0.5–0.6 eV above E_F are not a measure of the number of states ("indicate a change in the number of states", E-05), and the neighbouring paragraph explains the same data as more hot electrons from fewer defects, which is a population effect (D-07). The attribution of the sign change to the link between Mn content and Mn–Sb defects (G-05) is called incomplete by the paper itself, but only as to the defect-binding mechanism; the abstract still reports a "striking stoichiometry-dependent response" without the dose and fluence caveats. A lower fluence for the hydrogenated data could lower ΔI/I0 in both crystals but would not raise it in the AFM one, so the sign change is not a simple fluence artefact if the as-grown fluences were equal (not stated). The factors ("half", "three times") match the Fig. 3 traces; the Fig. 4c, d peaks give 0.7 and 2.2. What would resolve it: equal-fluence data with a fluence series, ≥ 2 crystals per composition at equal H dose.

#### I-6: The significance statement reaches beyond what was measured (G-06)

"A spectroscopic basis for using hydrogen as a tool for the control of the electronic and magnetic properties in layered 2D materials": the paper measures no magnetic property (spectra are taken in the paramagnetic phase, p. 5), studies one compound in bulk form, and shows no carrier-density change (C-07); the control of magnetism and of carriers is shown in [18] and [26], not here. What would resolve it: the same spectroscopy tied to measured magnetic or transport changes of the same crystals, and a second material.

## 4. Minor and cosmetic points

- A-02: the compositions and the FM/AFM labels are asserted; neither a composition method nor magnetometry of these crystals is given (Minor).
- B-01: the MBT antisite numbers (below 5 % and 20 %) were not found in [10]; [11] not opened (Minor). B-04: [35] was not opened; the sentence "the gap in FM MST is slightly smaller" does not match the printed gaps, FM 0.554 and AFM 0.487 eV (Minor). B-05: "only" is stronger than [18] and [26] (Minor).
- C-03: the zero sum of the areas follows from equal-area normalisation, which is not stated; "conservation" is not shown (Unsupported, Minor after the Phase 7 re-rating: no other conclusion rests on it).
- C-04: the Mn 3d peak height and position are unchanged in Fig. 1g, but the text also reports it as "slightly broader" with no width given (Minor). C-07: no shift is measured, only seen by eye (Minor).
- D-01, D-06: the printed gaps (0.554/0.487; changes of ≈ 20–30 meV) follow from 0.1 eV windows, carry no uncertainty and lie below the 100 meV resolution; the Fig. 4c, d peaks give separations 0.06 eV larger for AFM (Minor). D-02: the text gives a "100 meV difference" in the gaps; its own numbers give 67 meV (Contradicted, Minor). D-03: attributing it to Mn content from one pair is unsupported (Minor). D-05: "slower by 1 ps" in AFM is 0.7 ± 0.2 ps in the printed values, and the FM fast decay changes by 70 % while the text says "unchanged" (Minor). D-07: the defect-healing explanation does not cover the FM sign and the paper says it is insufficient (Minor). D-08: "only minor changes" holds for the gap and the slow decays (Minor).
- E-02, E-03: the quoted factors depend on how they are extracted (Minor).
- F-03: the attribution of the Sb 3d component to SbMn is tentative by the paper's own wording; O 1s overlaps the Sb 3d5/2 region and was not looked at (Minor). F-04: both XPS modes probe the top one to three septuple layers, so neither is "bulk sensitive" in the sense claimed (Minor).
- G-07: priority cannot be established by a limited search; [18] already reports XPS of hydrogenated MST (Minor).
- The "thermalises within ≈ 150 fs" statement (p. 4) is not shown and is near the ≈ 100 fs time resolution; energies above E_F are called "binding energy" (cosmetic).
- Presentation (cosmetic): the Fig. 3 legends label the blue trace E1 and the black E2, opposite to the brackets and to the text; the Fig. 5 caption lists panels in a different order from the figure; "Coming back to Fig. 1c" (meant Fig. 1g), "absorption edge in b" (unresolved reference) and "transients shown in Fig. 4" (meant Fig. 3) are slips; the notation "SbMn" for antisites differs from [18]'s; there is no data availability statement; the temperatures in the Fig. 1 caption (16 K, 77 K) and in the Methods (15–20 K, 75 K) differ slightly.

## 5. Concerns raised at intake

Not applicable: this is a standard review and the intake question was not asked (automated run).

## 6. References

- [18] Tamanna et al. (C-001, full text): supports every statement the paper attributes to it (reversible hydrogen intake, carrier reduction while remaining p-type, FM→AFM switch, binding at Mn on Sb sites with passivation of broken Mn–Te bonds). It is the paper's only link between the spectra and hydrogen. Its notation for the antisite is the reverse of the paper's.
- [26] Deng et al. (C-002, full text): supports the protocol and H–Te binding in a related compound (Bi2Te3); reports a direct hydrogen probe (ToF-SIMS), a Te 3d component about 1 eV higher, no Cl and an E_F that moves from the valence to the conduction band; it does not support "only at negatively-charged sites" (B-05).
- [10] Liu et al. (C-003, full text through the authors' arXiv copy): supports the MST antisite numbers (≈ 40 % and ≈ 15 %); the MBT numbers and the gap/Mn-content link were not found.
- [9] Xiong et al. (C-004) and [32] Zhao et al. (C-005): read as abstracts only; consistent with how they are used where the abstract speaks to it, undecided where it does not.
- [35] Xi et al. (C-006) and [36] Iwanowski et al. (C-007): only the bibliographic records were confirmed; the statements that rest on them (gap agreement, Mn 2p assignment) are unverified.
- Not on the reading list and not read: [8], [11], [19], [30], [31] (C-011 to C-015, records only) and the background references.

## 7. Methods

- Preparation and treatment (Topic 1): follows the published protocol; no composition method, thickness, control or hydrogen probe.
- Valence-band comparisons (Topic 2): one spectrum per condition, normalisation unstated; Fig. 1g and Fig. 4a, b agree broadly on where the changes lie.
- Doping test (Topic 3): the shift is not quantified; a parabolic-band estimate shows 4–36 meV for a 10–20 % change of hole density at 10^19–10^20 cm^-3, below visual resolution.
- trARPES (Topic 4): data and fits shown, lifetimes with uncertainties, a ≈ 2.4 ps value reproduced for two crystals; fluence of each dataset unstated, gaps from windows below resolution.
- XPS (Topic 5): clear raw spectra on the same beamline; no fits, no Cl or O survey, unexplained intensity changes.
- Detection of the agent (Topic 6): four spectroscopies, none detects hydrogen.
- Statistics (Topic 7) and availability (Topic 8): no replication stated; no data statement; no supplementary material.

## 8. What would settle the open questions

The smallest set that would resolve the Major findings on the headline claims is items 1, 2 and 3.

1. Detect hydrogen in the same crystals (ToF-SIMS, nuclear reaction analysis or equivalent), compare its depth with the photoemission probing depth, and show the spectra after the release anneal (I-1).
2. A non-hydrogen control immersion (for example in an HCl-free solution of the same pH history, or a different acid) measured identically, with Cl 2p and O 1s (I-1, I-4).
3. Equal-fluence trARPES on at least two crystals per composition, at equal H dose, with a fluence series, the fluence of every dataset stated (I-5).
4. Replicate cleaves and spots with a stated normalisation for Figs. 1g, 4a, 4b and 5, with the spread shown (I-3, I-4).
5. k_F or EDC-edge positions at 25 eV before and after, and a Hall measurement of the same crystals (I-2).
6. Resonant photoemission on the hydrogenated crystal (I-3).
7. Composition method, uncertainty and magnetometry of the crystals used (A-02).
8. Fitted XPS components with uncertainties and the instrument resolution (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-04: "H+ affects differently the FM and AFM samples, with opposing trends" in the conduction-band weight | established in part (the opposite signs are in the data for one crystal pair; "stoichiometry-dependent" is not shown) |
| G-01: "hydrogen binds near specific lattice sites, locally redistributing charge density and reshaping the valence band spectral weight" | established in part (spectra differ after treatment, consistent with [18]; hydrogen, sites and charge density are not measured) |
| G-02: "interacts strongly with the intrinsic defects … acting as a selective dopant" | established in part (consistent with [18]; no doping signature or defect measurement) |
| G-03: "hydrogen interacts with the acceptor-like defects in MST, compensating for their excess negative charge" | established in part (argued from [18]; compensation not measured) |
| G-05: different stoichiometry responded differently, "attribute[d]" to Mn content and Mn–Sb defects | established in part (two crystals differing in several ways responded differently; attribution untested) |
| G-06: "a spectroscopic basis for using hydrogen as a tool for the control of the electronic and magnetic properties in layered 2D materials" | established in part (spectra of one compound; magnetic and carrier control come from [18], [26]) |

No recommendation in a journal's terms is given; none was asked for.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The hydrogenation step was implemented according to the protocol established in… | 1 | Supported | none | Medium |
| A-02 | for the FM (Mn0.93 Sb2.07 Te4 ) and the AFM (Mn0.77… | 1 | Unsupported | Minor | Medium |
| A-03 | pumping with pulses centered 1.55 eV and with 20µJ/cm2 and 400µJ/cm2… | 1 | Partially Supported | Major | Medium |
| B-01 | In MBT, the concentration of MnBi and BiMn antisites generally remains… | 1 | Partially Supported | Minor | Medium |
| B-02 | Tamanna et al. [18] showed that hydrogen intake and release is… | 1 | Supported | none | High |
| B-03 | One type of defects, proposed in the work … of Tamanna… | 1 | Supported | none | Medium |
| B-04 | These values are consistent with the work of Xi et al.… | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Bond formation is possible only at negatively-charged sites, i.e. at acceptor-like… | 2 | Partially Supported | Minor | Medium |
| C-01 | The valence band crosses the Fermi level EF, indicating strong p-type… | 1 | Supported | none | Medium |
| C-02 | With the intake of H+, we observe a transfer of spectral… | 2 | Partially Supported | Major | Medium |
| C-03 | The total sum of the areas below the integrated profiles equals… | 2 | Unsupported | Minor | Medium |
| C-04 | Interestingly, the localized states forming the flat band at -3.2 eV… | 1 | Partially Supported | Minor | Medium |
| C-05 | These measurements reflect the partial DOS, projected on the Mn 3d… | 1 | Supported | none | Medium |
| C-06 | Coming back to Fig. 1c, it is now clear that the… | 2 | Partially Supported | Major | Medium |
| C-07 | Additionally, upon H+ intake, the valance band remains intact with respect… | 2 | Partially Supported | Minor | Medium |
| C-08 | In contrast, H+ is distributed into the bulk and thus, no… | 2 | Unsupported | Major | Medium |
| D-01 | The size of the band gap, defined here as the energy… | 2 | Partially Supported | Minor | Medium |
| D-02 | The 100 meV difference in the gap size of the FM… | 1 | Contradicted | Minor | High |
| D-03 | reflects the difference in Mn content and, consequently, the concentration of… | 2 | Unsupported | Minor | Medium |
| D-04 | phonon-assisted recombination follows on a time scale of ≈ 2.4 ps,… | 1 | Supported | none | Medium |
| D-05 | Regarding the effect of H+ intake, the recombination dynamics remain unchanged… | 2 | Partially Supported | Minor | High |
| D-06 | Regarding the gap size, a reduce by ≈ 30 meV is… | 2 | Partially Supported | Minor | Medium |
| D-07 | Considering that hydrogen heals intrinsic defects in MST, it is expected… | 2 | Unsupported | Minor | Medium |
| D-08 | While the band gap and picosecond carrier dynamics show only minor… | 1 | Partially Supported | Minor | Medium |
| E-01 | For both FM and AFM samples it is evident that hydrogenation… | 2 | Partially Supported | Major | Medium |
| E-02 | In the FM sample, hydrogenation leads to the decrease of spectral… | 2 | Partially Supported | Minor | High |
| E-03 | At a striking contrast, in the AFM case the effect is… | 2 | Partially Supported | Minor | High |
| E-04 | Remarkably, H+ affects differently the FM and AFM samples, with opposing… | 2 | Partially Supported | Major | Medium |
| E-05 | Such effects in the unoccupied states indicate a change in the… | 2 | Unsupported | Major | Medium |
| F-01 | Upon hydrogenation, the main components shift to lower binding energy, indicating… | 2 | Partially Supported | Major | Medium |
| F-02 | Upon hydrogen intake, these components shift relative to one another, leading… | 2 | Unsupported | Major | Medium |
| F-03 | This component is therefore tentatively attributed to SbMn antisites. … its… | 2 | Partially Supported | Minor | Medium |
| F-04 | the comparison with the 3d peaks detected in a more bulk… | 2 | Unsupported | Minor | Medium |
| F-05 | XPS measurements on the as-grown FM and hydrogenated MST samples (Fig.… | 2 | Partially Supported | Major | Medium |
| G-01 | we reveal that hydrogen binds near specific lattice sites, locally redistributing… | 2 | Partially Supported | Major | Medium |
| G-02 | These findings indicate that hydrogen interacts strongly with the intrinsic defects… | 2 | Partially Supported | Major | Medium |
| G-03 | we showed that hydrogen interacts with the acceptor-like defects in MST,… | 2 | Partially Supported | Major | Medium |
| G-04 | our results reveal that hydrogen preferably binds to defects related to… | 2 | Partially Supported | Major | Medium |
| G-05 | Samples of different stoichiometry responded differently to hydrogenation, an effect that… | 2 | Partially Supported | Major | Medium |
| G-06 | Our work provides a spectroscopic basis for using hydrogen as a… | 2 | Partially Supported | Major | Medium |
| G-07 | Here, we provide the first spectroscopic study of H+ intake in… | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. N. Tamanna et al., Transport chirality generated by a tunable tilt of Weyl nodes in a van der Waals topological magnet, Nature Communications 15, 9830 (2024) | full_text | confirmed |
| C-002 | H. Deng et al., Topological surface currents accessed through reversible hydrogenation of the three-dimensional bulk of the topological insulator, Nature Communications 13, 2308 (2022) | full_text | confirmed |
| C-003 | Y. Liu et al., Site Mixing for Engineering Magnetic Topological Insulators, Physical Review X 11, 021033 (2021) | full_text | confirmed |
| C-004 | J. Xiong et al., High Concentration Intrinsic Defects in MnSb2Te4, Materials 16, 5496 (2023) | abstract | confirmed |
| C-005 | L. Zhao et al., Stable topological insulators achieved using high energy electron beams, Nature Communications 7, 10957 (2016) | abstract | confirmed |
| C-006 | M. Xi et al., Relationship between Antisite Defects, Magnetism, and Band Topology in MnSb2Te4 Crystals with TC ≈ 40 K, Journal of Physical Chemistry Letters 13 (2022) | metadata | unverified |
| C-007 | R. J. Iwanowski, M. H. Heinonen, B. Witkowska, X-ray photoelectron study of NiAs-type MnTe, Journal of Alloys and Compounds 491, 13 (2010) | metadata | unverified |
| C-008 | J. A. Sobota, Y. He, Z.-X. Shen, Angle-resolved photoemission studies of quantum materials, Reviews of Modern Physics 93, 025006 (2021) | metadata | unverified |
| C-009 | G. Greczynski, L. Hultman, X-ray photoelectron spectroscopy: Towards reliable binding energy referencing, Progress in Materials Science 107, 100591 (2020) | metadata | unverified |
| C-010 | S. Hüfner, Photoelectron Spectroscopy: Principles and Applications, Springer (3rd ed. 2003) | none | unverified |
| C-011 | A. Kiyoi et al., Communications Materials 7 (2026), paper's ref. [19] | metadata | unverified |
| C-012 | H. Li et al., Science China Materials 65, 477 (2022), paper's ref. [8] | metadata | unverified |
| C-013 | X. Hu et al., ACS Nano 18, 738 (2024), paper's ref. [11] | metadata | unverified |
| C-014 | J. Q. Yan et al., Physical Review B 100 (2019), paper's ref. [30] | metadata | unverified |
| C-015 | S. V. Eremeev, M. M. Otrokov, E. V. Chulkov, Journal of Alloys and Compounds 709, 172 (2017), paper's ref. [31] | metadata | unverified |
| C-016 | JCGM 100:2008, Guide to the expression of uncertainty in measurement | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists or is referred to; nothing was missing on that account. The supplementary material of [18] and [26] (supplementary figures and tables, including the DFT and XPS on MST) was not opened.
- Sources not opened beyond a bibliographic record: [35] (C-006), [36] (C-007), and the three benchmark references behind the ad hoc checklist items (C-008, C-009, C-010, unverified judgement). [9] (C-004) and [32] (C-005) were read as abstracts only; [19], [8], [11], [30], [31] (C-011 to C-015; Crossref records only) and JCGM 100:2008 (C-016) were not opened, and the other background references were not looked up.
- [10] was read through the authors' arXiv copy, not the journal page, which was refused by this session's network settings.
- Values read from the figures (Figs. 1g, 3, 4, 5) were taken from crops at 300 dpi and carry reading uncertainties of about 3–5 percentage points or 0.02–0.05 eV, as stated (the Fig. 5 peak-height ratios ± 0.1, re-measured in Phase 7); fit uncertainties are those printed in the paper. The paper's raw data were not available.
- The parabolic-band estimate in Topic 3 uses assumed values (m* = 0.3 m_e; p = 10^19–10^21 cm^-3) and is illustrative; it is not a measurement and is not from the paper.
- A literature search for priority (G-07) was limited to Crossref and arXiv queries and cannot establish absence.
