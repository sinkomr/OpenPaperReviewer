# Review of "Sign changing pairing in single layer FeSe/SrTiO3 revealed by nonmagnetic impurity bound states"

| | |
|---|---|
| Paper | arXiv:2611.16679, version v1 (submitted 12 Nov 2026) |
| Notices on the paper | none found on the arXiv page or on the linked journal page (checked 2026-12-18). The arXiv page lists a Related DOI (10.1038/s42005-020-0351-1), a paper of the same title and authors in Communications Physics (2020); this review is of the arXiv v1 PDF only |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0-6). Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

**Limits stated first.** None of the paper's 19 supplementary figures (S1-S19) was available: the arXiv listing has no ancillary files and the publisher's supplementary files were on a host this environment's network policy refused. Eleven claims therefore receive Cannot Evaluate. Two outside sources the review mentions (refs. 22 and 28) were not opened and are marked unverified (Appendix B); two others (refs. 20 and 33) were opened in Phase 7. Citation verification is partial.

## 1. Summary

The paper reports STM/STS data on dumbbell defects in single-layer FeSe/SrTiO3: in-gap resonances at about −2.7 to −8.3 meV, no resolved shift of the resonance energy with field up to 9 T, a two-fold hole-like and a four-fold electron-like conductance pattern at ±4.4 meV for one defect, and a phase-referenced defect-bound-state QPI (DBS-QPI) signal that is negative at −4.4 meV. From these it concludes that the pairing is sign-changing and that plain s-wave is ruled out ("unambiguous evidence"). What holds: the resonances, the field-independence of their energy within about 0.3 meV for one defect of each type, and the complementary electron and hole patterns are shown and are internally consistent. What does not hold as written: the step from these observations to "unambiguous" sign change. The main reason is that the argument rests on the premise that only a sign-changing gap gives in-gap states at a nonmagnetic defect, which the cited review qualifies for resonant scatterers, while the DBS-QPI analysis, which is meant to be the independent confirmation, integrates over a low-q region, has no simulation or control, and gives a sign pattern that the measured bound-state profiles alone could produce. The data are compatible with, and mildly favour, a sign-changing gap; they do not rule out the alternatives.

**In plain language.** The authors look at single atoms that are missing or swapped in a one-atom-thick iron-selenide superconductor and measure small energy levels that appear inside its superconducting gap. They argue that the pattern of those levels, and a more elaborate analysis of how electrons scatter off the defect, can only arise if the superconducting pairing changes sign between different parts of the material. The measurements themselves look sound, but the argument that nothing else could cause these levels is not made convincingly, and the more elaborate analysis lacks the checks that earlier papers using it applied.

## 2. What the paper establishes

- **In-gap resonances at Fe-site dumbbell defects (B-01, B-02).** Fig. 1e-f, 2e, 3d show resonance peaks at negative energies between −1.7 and −8.3 meV on many defects; the type A state is well inside the gap, the type B state is near the inner coherence peak, as the paper says.
- **No field shift of the resonance (B-03).** For one type A and one type B defect the peak energy changes by less than about 0.3 meV between 0 and 9 T (reading uncertainty), below the roughly 0.5-0.6 meV that a free spin-1/2 moment with g ≈ 2 gives in the comparison system (ref. 31). This is evidence against a polarisable free moment (not a proof of "not magnetic", see I-2). The 400 mK series is in missing material.
- **Electron-hole contrast of the pattern (C-01, C-02, C-06).** For one type A defect the −4.4 meV conductance sits on the vacancy with two-fold elongation and the +4.4 meV conductance sits in four lobes about a dark centre; the peak heights are complementary between the two sites (Fig. 2e-f).
- **Energy and local doping (D-01, D-03).** The normal-state peak shifts by up to about 20 meV near type A defects, in the direction stated, and the three example defects are ordered consistently with their bound-state energies.
- **Fig. 5i itself (E-04).** The phase-referenced integrated signal has a minimum of about −15 a.u. at −4.4 meV and, by construction, a maximum at +4.4 meV.
- **Context (F-02, F-03, F-07, F-08, E-09, E-10, A-03).** The description of the Fermi surface, of ref. 13, of ref. 26's result and of ref. 37 is accurate; the limitation that s± and nodeless d are not separated by this method is stated by the paper; the preparation is described in enough detail.
- **Method definitions (E-02 in part).** Eqs. (1)-(2) are the phase-referenced Fourier transform of the cited method.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The DBS-QPI analysis does not isolate a sign change (E-05, E-06)

*What is wrong.* The sign of the phase-referenced signal at −E_B is the paper's second line of evidence. In the cited method it is applied to one scattering channel and interpreted with a simulation for the band structure, the defect type (magnetic or nonmagnetic) and the pairing state; one channel that keeps its sign acts as an internal control [C-002, C-003]. In the cited work, a negative intra-band signal is expected for magnetic defects, and inter-band negativity for sign-changing states. Here (i) the annulus of integration, 0.24-0.64 π/a (about 0.2-0.5 Å⁻¹ for a = a_Se, 0.3-0.7 Å⁻¹ for a = a_Fe; the paper gives both), covers the central q1 ring of Fig. 4f (radius about 0.45-0.5 Å⁻¹) and lies well below the q2 and q3 features (about 1.6 and 2.2 Å⁻¹ if the bright spots are Bragg peaks, which the 1:√2 spacing of the spots supports; the FFT axes are unlabelled), contrary to the stated aim of covering large-q inter-band scattering (low-q scattering between the overlapping opposite-sign pockets of Fig. 5j-k is covered, but the text does not argue this); (ii) no simulation or channel resolution is given; (iii) at −4.4 meV the state is a compact blob at the vacancy, and at +4.4 meV four lobes about a dark centre; the product of the real parts of their Fourier transforms is negative above q of about 0.3 Å⁻¹ (rough estimate; its net sign over the annulus depends on the lobe positions and on a, within the reading uncertainty), so a negative signal can arise from the real-space e-h asymmetry that Fig. 2 already shows, and Fig. 5 is not shown to be independent of it; (iv) no control analysis (a defect or energy without sign change, a mock map) and no uncertainty on Fig. 5i; (v) the positive peak at +4.4 meV is positive by Eq. (1) and carries no sign information. Calculations for three annuli (S15) test only the area and were not available.
*Evidence.* Fig. 4f, Fig. 5e-i, Fig. 2b-c, Eqs. (1)-(3), pp. 8-9, 11; C-002; C-003; C-008; C-010. E-01 (the conditional rule of Eqs. (1)-(3)) is Minor: the rule holds for the inter-band channel with a nonmagnetic defect and its use is judged under E-05.
*What would resolve it.* A simulation of g_pr for the Fe-vacancy defect on the FeSe/SrTiO3 band structure for s++, s± and nodeless d, with channel-resolved integration, a control analysis, and labelled q axes.

#### I-2: The field test does not establish "not magnetic" (B-06, B-08)

*What is wrong.* "These results show unambiguously that the dumbbell defects ... are not magnetic" rests on the absence of a shift above about 0.3 meV in one spectrum per field for one defect of each type. That excludes a free polarisable spin-1/2 with g ≈ 2 (the case of ref. 31 [C-004], where the single-resonance shift at 9 T is about 0.6 meV, not 1 meV as written, B-07). It does not exclude a screened moment or a state that does not follow a free-spin law. The cited framework of ref. 21 says a nonmagnetic spin-degenerate bound state in a sign-changing gap should split in a field and a magnetic one shift [C-006]; for g μB B = 1.04 meV at 9 T neither is seen, and the paper does not discuss why. The 400 mK series that could settle it is in missing material (S6). The abstract's "consistent with a sign-changing order parameter" (B-08) connects a null field response to the sign of the gap only through the premise in I-3.
*Evidence.* Fig. 1e-f, p. 5; C-004; C-006.
*What would resolve it.* S6 with fitted slopes on many defects, an estimate of the expected splitting, and a calculation or measurement of the vacancy's local moment.

#### I-3: In-gap states and the e-h pattern are not shown to need a sign-changing gap (F-01, C-08, C-09, C-10)

*What is wrong.* The inference rests on "only magnetic impurities can break the Cooper pairs [in conventional superconductors]". Ref. 1 states Anderson's theorem for isotropic s-wave pairing but also that "in s-wave superconductors, both magnetic and resonant non-magnetic impurities produce bound states inside the energy gap" [C-001]; ref. 21 states that intensity asymmetry between positive and negative resonance energies is general to s- and d-wave systems and that a single in-gap resonance on these defects "natural fits" the sign-preserving scenario with magnetic scattering [C-006]. An Fe vacancy is a strong scatterer (the paper says so on p. 7, and its normal-state peak moves by up to 20 meV near the defects), and no bound-state calculation for a sign-preserving gap is given. The resemblance to cuprate resonances is qualitative (zero-energy, on-neighbour pattern there; −4.4 meV on the vacancy here). The introduction's "unambiguous evidence" from the asymmetry alone (C-10) is stronger than the paper's own "strongly suggest" (C-09) for the same data.
*Evidence.* p. 2, 3, 6, 7; Fig. 2; C-001; C-006.
*What would resolve it.* A local-density-of-states calculation of the Fe vacancy on this Fermi surface for each pairing state, compared with Fig. 2.

#### I-4: The headline conclusions go beyond I-1 to I-3 (F-05, F-09)

*What is wrong.* "Unambiguous evidence for a sign-changing pairing symmetry" and "the possibility of plain s-wave can be ruled out" depend on I-1 to I-3. In the form the evidence supports, the data are compatible with a sign-changing gap and, given the null field response, favour it over a plain s-wave state with a weak scatterer; sign-preserving cases with a resonant or a weakly magnetic defect remain. Much of the control material (S6, S9, S15-S17) is in supplementary files that were not available, so the case may be stronger than this review can see.
*Evidence.* pp. 1, 9-10; Figs. 1, 2, 5; C-001; C-006.
*What would resolve it.* The items listed under I-1 to I-3 and the supplementary figures.

## 4. Minor and cosmetic points

- C-04, C-05: two sentences (p. 6, p. 7) swap the symmetry of the electron and hole states relative to Fig. 2 and the abstract (Contradicted, Minor).
- B-07: ref. 31's single-resonance shift at 9 T is about 0.6 meV; the paper's "≈ 1 meV" is the type A-B separation or g μB B.
- A-06, A-05: the assignment of type A to Fe vacancy rests on missing S4; ref. 21 assigns the dumbbell with an in-gap state at about 3 meV and persistence through a 450-480 °C anneal to Se_Fe. The abstract's "Fe-vacancy defects" is stated for both types although type B is labelled Se_Fe in Fig. 1d.
- F-04: ref. 21 reports no clear bound state for K adatoms and does not infer sign reversal; ref. 22 (Pb) was not opened.
- F-06: "three possible pairing symmetries" is one of several lists; ref. 21 lists more.
- D-04: the histogram of "up to 70" defects covers −7.5 to −1.7 meV, so type B (−8.3 and −9.0 meV) is excluded or the population is unstated; D-05: Fig. 3g has about 11-12 points and no statistic.
- E-03: the negative region of Fig. 5g is a band along q_x, not the whole annulus; map symmetrisation not stated.
- E-06: two lattice constants (Fe-Fe on p. 8; a_Se on p. 9 and in the caption) for the same q range; the p. 9 range is also written without the π.
- E-01: the sentence "If there is a sign change between the initial and final state, the phase shift would be π" (p. 11) is a true conditional for the inter-band channel with a nonmagnetic defect; the cited papers show other channels and magnetic defects can also give negative signals (Partially Supported, Minor).
- A-01, A-02, A-04, B-04, B-05, C-03, C-07, D-02, E-07, E-08: evidence in missing supplementary material or unopened references (Cannot Evaluate, Minor).
- F-10: "critical insight" is not testable.
- The arXiv listing's abstract lacks the last two sentences of the PDF abstract (the QPI sentence and "unambiguous evidence").
- Fig. 4 caption does not give the map energies; Figs. 4-5 have no q axes; temperatures of Figs. 1e-f, 2, 3, 5 are not in the captions.
- The data statement is "on request" and no code is stated.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated.

## 6. References

Opened in full or in the relevant parts: refs. 1, 13, 21, 24, 25, 26, 27, 29, 31, 37, and (in Phase 7) 20 and 33. Ref. 13 and ref. 26 support their use; refs. 24, 25, 27 support the method but not its use without channel resolution and simulation; ref. 31 supports the comparison with a quantitative correction (the shift is about half the quoted figure); ref. 21 does not support the statement about K adatoms and contains the dumbbell assignment and the field-splitting framework that bear on A-06 and B-06; ref. 1 supports the Anderson-theorem statement and also states the resonant-scatterer exception. Ref. 20 supports the three-way list of F-06 and ref. 33 supports the LiFeAs statement of D-06 (both opened in Phase 7). Refs. 22 and 28 were not opened (metadata only); statements resting on them (F-04 in part, A-02) are unverified. The 37 reference records all exist as cited (one is a print-year difference; ref. 5 carries an erratum, not examined, background only).

## 7. Methods

Sound: preparation description (A-03); Eqs. (1)-(2) as the cited phase-referenced transform; the field test's design for a free moment (peaks stable within about 0.3 meV, B-03); the maps of Fig. 2 as a record of the e-h contrast; the intent to calibrate resolution on Pb (S5, unseen). Gaps: temperature and modulation per figure, one defect per type for the field test, no fit or uncertainty on Fig. 3g and Fig. 5i, no channel resolution, simulation or control for the DBS-QPI, labelled axes, number of films, data on request only. Details in `05_methods.md`.

## 8. What would settle the open questions

1. (Smallest set for I-1) A simulation of g_pr(q,−E_B) for an Fe-site defect on the FeSe/SrTiO3 Fermi surface for s++, s± and nodeless d, with channel-resolved integration; the same analysis applied to a control (another defect, or an energy away from the bound state, or a synthetic map built from the measured bound-state profiles), with uncertainty.
2. (I-3) A local-density-of-states calculation of the Fe vacancy for sign-preserving and sign-changing gaps, compared with Fig. 2, including whether a resonant scatterer gives the observed in-gap state in an s-wave gap.
3. (I-2) S6 with fitted peak position against field for many defects, the expected splitting of a nonmagnetic state, and the local moment of the defect (calculation or spin-polarised STM).
4. Supplementary Figs. S1-S19 (S4 for the defect assignment, S9 for the normal-state control, S15-S17 for robustness).
5. Correction of the C2/C4 sentences, the lattice constant, and a repository with data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: in-gap resonances at the dumbbell defects | established |
| B-03: no shift or splitting of the peaks in field (4.3 K) | established |
| B-06: the defects are not magnetic ("unambiguously") | established in part |
| B-08: field response "consistent with a sign-changing order parameter" | established in part |
| C-01: two-fold hole and four-fold electron patterns | established |
| C-09: e-h asymmetry "strongly suggest[s]" a sign-changing order parameter | established in part |
| C-10: e-h asymmetry gives "unambiguous evidence" | established in part |
| E-04: positive and negative peaks at ±4.4 meV in Fig. 5i | established |
| E-05: those peaks indicate a sign-changing pairing parameter | established in part |
| F-05: plain s-wave ruled out, leaving s± and nodeless d | established in part |
| F-09: "unambiguous evidence for a sign-changing pairing symmetry" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fitting the histogram of the superconducting gaps by Gaussian funct… | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | The superconducting transition temperature (Tc) is 60 K from our ow… | 1 | Cannot Evaluate | Minor | Low |
| A-03 | The as-grown FeSe films were capped with 20 nm amorphous Se films, … | 1 | Supported | none | Medium |
| A-04 | defect density on as-grown single layer FeSe/STO film is low, at … … | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Accounting for 90% of all defects are of types A and B (Figs. 1c&d)… | 1 | Partially Supported | Minor | Medium |
| A-06 | comparison between our density functional theory calculations and S… | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Tunneling spectra taken at the center of dumbbell defects show stro… | 2 | Supported | none | High |
| B-02 | The resonance peak at the center of the impurity site can be up to … | 1 | Supported | none | Medium |
| B-03 | no shift or splitting of these peaks are observed up to 9 T out-of-… | 2 | Supported | none | Medium |
| B-04 | tunneling spectroscopy measurements at 400 mK with improved energy … | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | Magnetic-field dependent tunneling spectra of the dumbbell defects … | 2 | Cannot Evaluate | Minor | Medium |
| B-06 | These results show unambiguously that the dumbbell defects, both ty… | 2 | Partially Supported | Major | Medium |
| B-07 | in marked contrast to magnetic Fe vacancy defects in KFe2Se2 films3… | 1 | Partially Supported | Minor | High |
| B-08 | The bound states exhibit no energy shift or splitting under an appl… | 2 | Partially Supported | Major | Medium |
| C-01 | the hole-like (negative energy) bound state at −4.4 meV exhibits a … | 2 | Supported | none | Medium |
| C-02 | A strong electron-hole asymmetry is clearly seen here where the loc… | 2 | Supported | none | High |
| C-03 | the intensity of the hole state decreases from the defect site to t… | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | Overall, the spatial distribution at +4.4 meV shows a C2 symmetry, … | 1 | Contradicted | Minor | High |
| C-05 | particularly their spatial electron-hole asymmetry, i.e., a two-fol… | 1 | Contradicted | Minor | High |
| C-06 | the relatively bright four … fold region is along the Fe-Fe directi… | 1 | Supported | none | Medium |
| C-07 | measurements at 77 K indicate that there are no impurity states wit… | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | These observations of the in-gap bound states and spatial electron-… | 2 | Partially Supported | Major | Medium |
| C-09 | These observations of in-gap bound states induced by non-magnetic i… | 3 | Partially Supported | Major | Medium |
| C-10 | We observe robust in-gap bound states with strong spatial electron-… | 3 | Partially Supported | Major | Medium |
| D-01 | For type A, the peak shifts towards the Fermi level by as much as 2… | 1 | Supported | none | Medium |
| D-02 | In contrast, for type B defects, the peak moves away from the Fermi… | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | for the three type A defects I, II, and III (marked in Fig. 1b and … | 1 | Supported | none | Medium |
| D-04 | Analysis of up to 70 defects indicates that the bound state energy … | 1 | Partially Supported | Minor | Medium |
| D-05 | the normal-state peak energy shifts downward as the bound state shi… | 2 | Partially Supported | Minor | Medium |
| D-06 | this behavior deviates from that of LiFeAs, where the bound states … | 1 | Supported | none | Medium |
| E-01 | If there is a sign change between the initial and final state, the … | 2 | Partially Supported | Minor | Medium |
| E-02 | For unconventional superconductors with sign change between differe… | 2 | Partially Supported | Minor | High |
| E-03 | For positive energies (Figs. 5e&f), gpr(q,E) are positive everywher… | 2 | Partially Supported | Minor | Medium |
| E-04 | Clearly, a positive and negative peak is seen at + and − 4.4 meV, e… | 2 | Supported | none | High |
| E-05 | a positive and negative peak is seen at + and − 4.4 meV, energy pos… | 3 | Partially Supported | Major | Medium |
| E-06 | the integrated regions were carefully determined based on the topog… | 2 | Unsupported | Major | Medium |
| E-07 | Calculations were done for three different integrated areas … where… | 2 | Cannot Evaluate | Minor | Medium |
| E-08 | Similar analysis was done for another type A defect with bound stat… | 2 | Cannot Evaluate | Minor | Medium |
| E-09 | this defect bound states -QPI method was also applied to (Li1−xFex)… | 1 | Supported | none | Medium |
| E-10 | Typical nine-ring features in q space are observed, similar to prev… | 1 | Supported | none | Medium |
| F-01 | For conventional superconductors, only magnetic impurities can brea… | 1 | Partially Supported | Major | Medium |
| F-02 | Single layer FeSe/STO only consists of electron pockets at M point … | 1 | Supported | none | Medium |
| F-03 | has been suggested13 based on quasiparticle interference off adsorb… | 2 | Supported | none | High |
| F-04 | even for nonmagnetic surface K21 and Pb adatoms22, bound states nea… | 2 | Unsupported | Minor | Medium |
| F-05 | Thus, the possibility of plain s-wave can be ruled out, which leave… | 3 | Partially Supported | Major | Medium |
| F-06 | the three possible pairing symmetries are plain s-wave, nodeless d-… | 2 | Partially Supported | Minor | Medium |
| F-07 | in both cases, scattering between Fermi surfaces of different orbit… | 1 | Supported | none | Medium |
| F-08 | Our recent work shows that one-dimensional scattering where the mom… | 1 | Supported | none | Medium |
| F-09 | Our findings provide unambiguous evidence for a sign-changing pairi… | 3 | Partially Supported | Major | Medium |
| F-10 | Our findings provide critical insight into the pairing symmetry of … | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Balatsky, Vekhter, Zhu, Rev. Mod. Phys. 78, 373 (2006), arXiv:cond-mat/0411318 | full text | confirmed |
| C-002 | Chi et al., arXiv:1710.09089 (2017) | full text | confirmed |
| C-003 | Chi et al., arXiv:1710.09088 (2017) | full text | confirmed |
| C-004 | Li et al., Nat. Phys. 8, 126 (2012), arXiv:1108.0069 | full text | confirmed |
| C-005 | Fan et al., Nat. Phys. 11, 946 (2015), arXiv:1504.02185 | full text | confirmed |
| C-006 | Liu et al., Phys. Rev. B 97, 024502 (2018), arXiv:1712.06724 | full text | confirmed |
| C-007 | Huang et al., Nano Lett. 16, 4224 (2016), arXiv:1606.07057 | full text | confirmed |
| C-008 | Chen et al., Phys. Rev. B 99, 014507 (2019), arXiv:1810.06414 | full text | confirmed |
| C-009 | Ge et al., Nano Lett. 19, 2497 (2019), arXiv:1903.07670 | full text | confirmed |
| C-010 | Gu et al., Phys. Rev. B 98, 134503 (2018), arXiv:1803.10708 | full text | confirmed |
| C-011 | Liu et al., Phys. Rev. Lett. 123, 036801 (2019) (ref. 22) | metadata | unverified |
| C-012 | Chi et al., Phys. Rev. B 94, 134515 (2016), arXiv:1607.03192 (ref. 33) | full text | confirmed (opened in Phase 7) |
| C-013 | Yang et al., Nat. Commun. 10 (2019) (ref. 28) | metadata | unverified |
| C-014 | Huang and Hoffman, Annu. Rev. Condens. Matter Phys. 8, 311 (2017), arXiv:1703.09306 (ref. 20) | full text | confirmed (opened in Phase 7) |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S19 were not available: the arXiv listing has none, and the publisher's supplementary files (found through the Related DOI) are on a host the environment's network policy refused. Claims whose evidence is only there are Cannot Evaluate (A-01, A-04, A-06, B-04, B-05, C-03, C-07, D-02, E-07, E-08, and in part others).
- Refs. 22 and 28 were not opened; statements that rest on them (F-04 Pb half, A-02) are unverified.
- Values read from figures carry plot-reading uncertainty (about ±0.3 meV on peak positions, ±0.5 a.u. on Fig. 5i); the q scale of Fig. 4f was inferred from assuming that the bright spots are Bragg peaks, because the FFT axes are unlabelled; the instrumental-width and Fourier-transform estimates are order-of-magnitude (±30%) calculations from standard rules and the readings, not from a source opened in this run.
- The review judges arXiv v1 only; the published journal version of the same title (Related DOI) was not compared with it.
- This is an AI-assisted draft for a qualified person to check.
