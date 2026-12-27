# Review of "Effect of molybdenum content on phase transformations during continuous heating of metastable β Ti-Mo alloys"

| | |
|---|---|
| Paper | arXiv:2611.04858v1 (submitted 3 Nov 2026) |
| Notices on the paper | none found on the arXiv page (2026-12-18). Reference [16], which the paper leans on, carries a correction notice (doi:10.1007/s10853-025-11753-1, 4 Nov 2025) whose text could not be read. |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: the publisher sites were not reachable from the review environment, so only abstracts or bibliographic records of outside sources were read. Statements that rest on sources not opened are marked as unverified below.

## 1. Summary

The paper heats three solution-treated β Ti-Mo alloys (12, 15 and 18 wt.% Mo) at 5 °C/min and follows them with electrical resistance, DSC and dilatometry, with SEM and TEM of specimens quenched from selected temperatures. It reports the same sequence in all three (loss of athermal ω, growth of isothermal ω, ω dissolution near 545–570 °C, then α precipitation), a systematic weakening of the signals and a narrowing of the ω interval with Mo, and "excellent agreement" among the four techniques. The sequence, the growth and dissolution of ω, and the larger α amount in Ti-12Mo are well supported by the images and curves. The statements that go beyond this are not: the signals do not weaken monotonically in every technique (Ti-15Mo is strongest for several resistance and DSC features), the narrowing of the ω interval from Ti-15Mo to Ti-18Mo is shown by one technique and within its uncertainty, the first step (partial dissolution of athermal ω) is a literature attribution for another alloy and is not shown here, and the agreement of the techniques is good above about 540 °C but only qualitative below, and the "kinetics" of Conclusion 2 rests on one heating rate. The single most important reason is that no uncertainties, repeats, baselines or characteristic-temperature table are given, so every comparison between alloys of a few tens of degrees or tens of per cent has to be taken as the authors' reading of one curve per alloy.

**In plain language.** The authors heated three titanium-molybdenum alloys slowly and watched how their electrical resistance, heat flow and length changed, and looked at them in electron microscopes at chosen temperatures. The main picture is credible: tiny ω particles grow, dissolve, and then the α phase forms, and more molybdenum makes all this weaker. But the paper says more than its figures show in places: some effects are not weaker in the 15 % alloy than in the 12 % one, the first step is borrowed from earlier work, and the way the different measurements are said to "agree excellently" is not backed by a table of numbers. One plot also has a unit that cannot be right.

## 2. What the paper establishes

- **ω growth and dissolution, and α formation (F-02, F-03, F-04).** TEM at 400, 500 and 540 °C shows ω particles coarsening and thinning (Figs. 7–9), α laths appear at 600 °C in all alloys (Figs. 5, 10), and DSC, dilatometry and resistance show matching events. The end of ω dissolution agrees within about 25 °C across resistance minimum (568, 560, 543 °C), return to linear expansion (570, 570, 560 °C), DSC endotherm (552, 554 °C) and TEM at 540 °C; for Ti-15Mo it also agrees with ω reflections vanishing at 560 °C in earlier diffraction work (abstract only, C-003).
- **Mo weakens ω evolution and α precipitation (G-01, G-02, E-03).** ω density at 500 and 540 °C falls from Ti-12Mo to Ti-18Mo (Figs. 8, 9); the dilatometric deviation weakens (about −40, −27, −10 µm at 450–500 °C); α at 600 °C is far more abundant in Ti-12Mo. The ordering of the middle alloy is qualitative and Ti-15Mo came by a different route.
- **Same sequence in all alloys (G-05)** and the standard account that Mo is a β stabiliser (G-07, sources not opened).
- **Benefit of combining techniques (H-02).** Each technique contributes something the others do not: the early ωath process only in resistance, the sign of heat effects in DSC, the ω-related lattice change in dilatometry, phase identity in TEM.
- **Done well.** The four in-situ and ex-situ techniques use one programmed heating rate and atmosphere; scale bars and conditions are on every image; the paper itself notes that ω formed on quenching from 600 °C is athermal (E-11), that a missing maximum in Ti-18Mo is not evidence that a process is absent (p. 6), and that the origin of the intermediate resistance decrease and the interface mechanism are not established (p. 15–16).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: "Less pronounced" in "all in-situ methods" and a "narrower" interval are not borne out by the paper's own numbers (G-03, G-06, C-05)

Conclusion 3 and the abstract say that Mo narrows the ω interval and that the signatures in all in-situ methods become less pronounced; the caption of Fig. 2 says "the intensity of all thermal effects decreases".
- From the temperatures quoted in the text, the width of the ω-related interval is 392, 320 and 295 °C (resistance, from the end of the initial decrease to the minimum), 380, 310 and 360 °C (DSC broad exotherm) and 440, 390 and 390 °C (dilatometry) for Ti-12Mo, Ti-15Mo and Ti-18Mo. Each edge has about 10–20 °C reading uncertainty. All three methods show Ti-15Mo narrower than Ti-12Mo by 50–70 °C; only resistance puts Ti-18Mo below Ti-15Mo, by 25 °C, within the uncertainty (against Ti-12Mo, Ti-18Mo is narrower by 97, 20 and 50 °C in resistance, DSC and dilatometry, the DSC difference being within the uncertainty), and the resistance start is not an onset of ω evolution (the paper says the onset "cannot be determined", p. 6). Onsets are not monotonic in Mo for DSC (120, 180, 160 °C) or dilatometry (130, 180, 170 °C).
- The initial resistance decrease is 0.0136, 0.0232 and 0.0132 in R/R_min (Fig. 1), and the following rise 0.0108 and 0.0256 for Ti-12Mo and Ti-15Mo, so Ti-15Mo is strongest, not weakest; the Ti-15Mo DSC low-temperature peak (8.0 mW/mg against 5.9 and 5.7) and endotherm (−4.2 against −3.6) are the largest, and the 110–500 °C DSC integrals are 1570, 1054 and 1149 mW/mg·°C (±10 %); between Ti-12Mo and Ti-18Mo alone the sharper DSC peak is equal (5.9 and 5.7 mW/mg).
- Dilatometry and the α-related signals do weaken monotonically.
- Ti-15Mo differs in route and grain size from the other two (Sec. 2.1, Fig. 4), so the middle alloy cannot separate Mo from processing.
Resolve with a table of characteristic temperatures and amplitudes from each technique by one stated criterion, with uncertainties and repeats, and a Ti-15Mo made by the same route.

#### I-2: The first step, partial dissolution of athermal ω, is attributed but not shown (F-01)

The abstract and Conclusion 1 state that all alloys "exhibited… partial dissolution of athermal ω phase". The only evidence in the paper is the resistance decrease up to 180–250 °C and ωath at room temperature (Fig. 6). The paper calls the process "completely reversible" (p. 14), so water-quenched TEM specimens could not show it. For Ti-15Mo, earlier work (abstract only, C-004) attributes the decrease to ωath dissolution and shows reversibility "up to 100 °C", narrower than the paper's range; no source examined covers Ti-12Mo or Ti-18Mo. Defect recovery after quenching, which the paper's own Sec. 2.2 lists among the processes detectable in resistance, is not discussed, and the size of the decrease does not follow the amount of ωath the Introduction predicts. Resolve with a cool-and-reheat resistance cycle from about 200 °C or in-situ diffraction.

#### I-3: "Excellent agreement" between the techniques is stronger than the evidence (F-08)

Agreement is good at the high-temperature end (see Section 2) and qualitative below it. The initial process appears only in resistance, the early DSC process has no counterpart in resistance (p. 15), the Ti-12Mo events are paired differently in Sec. 3.3 and Sec. 4.1 (D-04), the order of the broad and sharp DSC events reverses in Ti-18Mo (p. 8), and no table of temperatures or uncertainties is given. Resolve by the same table as in I-1.

#### I-4: "Kinetics" is concluded from one heating rate (G-04)

Conclusion 2 says that Mo "significantly affected the transformation temperatures and transformation kinetics". The temperatures at 5 °C/min do shift with Mo (end of ω dissolution 568, 560 and 543 °C; sharper DSC event 235, 326 and 444 °C), and the stabilising effect of Mo on β is established background (G-07; [6] abstract only, [40] and [41] not opened). But one heating rate, with no rate series, activation energy or isothermal data, shows that the apparent behaviour changes and not how the kinetics change, and a shift of a dissolution temperature is thermodynamic as much as kinetic. This claim is stated in the conclusions, so it is a headline claim and the narrower form that stands makes it Major. Resolve by two or three heating rates.

## 4. Minor and cosmetic points

- **DSC unit and baseline (C-01).** Fig. 2 plots 4–25 mW/mg. At 5 °C/min that is about 12 600 to 18 800 J/g over 110–500 °C, 60–85 times the sensible heat of the sample over that range, and 100–500 times the heat-capacity signal (about 0.05 mW/mg; Cp recalled, not verified), so the label cannot be right. Calibration, baseline subtraction and the "vertical shift" are not described; all curves start and end at zero.
- **Dilatometry (D-01, D-02).** The Ti-12Mo baseline starts at the quoted onset; those of Ti-15Mo and Ti-18Mo start at 100 °C. The baselines imply 6.2, 4.5 and 4.9 × 10⁻⁶ K⁻¹ for 40 mm, below the usual 8–10 × 10⁻⁶ K⁻¹ (recalled, unverified). The mechanism (Mo partitioning lowers lattice parameters) rests on [35] and [36], which could not be opened; the volume change of ω formation is not considered (D-02, Cannot Evaluate).
- **Resistance (B-02, B-05, A-03).** The decrease does not diminish with Mo in the plotted range (B-02, Unsupported); the minimum marks complete ω dissolution only for Ti-15Mo, where it agrees with diffraction (B-05); the Ti-18Mo minimum is a dip of 0.0006 in R/R_min, and the Ti-12Mo minimum coincides with the start of the α exotherm (A-03).
- **DSC intensity and event separation (C-04, D-04, F-05, F-06, F-07).** The α-exotherm order of Ti-15Mo and Ti-18Mo depends on the baseline; the pairing of events across DSC and dilatometry agrees within 10–50 °C for two alloys; "must be" in F-06 and "strongly suggests" in F-05 are worded more strongly than the unfitted features allow; F-07 is offered as plausible and is untested, as the paper says.
- **Microscopy (E-02, E-05, E-08, E-09, E-10).** One field per alloy and condition, no counts; lamellae are visible in Fig. 5 for Ti-12Mo only; Figs. 6 and 7 are at different magnifications; the Ti-18Mo diffraction pattern at 540 °C is "not shown"; at 540 °C the Ti-12Mo and Ti-15Mo DSC curves are as endothermic as Ti-18Mo's yet still contain ω.
- **Ranking (H-01).** "Most sensitive" has no common scale.
- **Mo and processing.** Mo content, route, heat treatment and grain size are confounded for Ti-15Mo; compositions are nominal, with no O or N values. The 12-versus-18 comparison is clean.
- **Data availability.** The Zenodo DOI returned "DOI Not Found" on 2026-12-18; the data could not be opened. No analysis code or processing description.
- **Reference record.** Correction notice on [16] unread. [36] has no year (1951), [39] has a misspelt author and truncated title, [28] is dated 2006 against 2007, [34] has a shortened title. Cosmetic: Sec. 3.4 refers to "Section 2.2" for processing described in Sec. 2.1; journal names misspelt in [3] and [8].
- **Uncited related work.** A DSC study of ω in Ti-12Mo (C-011, record only; two of its three authors are authors of [18]) and a resistometric study of ω precipitation in a β alloy (C-012, abstract).

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated.

## 6. References

Only abstracts or bibliographic records could be reached; no reference was read in full.
- [15] (C-001), [17] (C-003), [23] (C-004), [34] (C-009): abstracts read. [15] supports the order of ω dissolution and α at 5 °C/min in Ti-15Mo (supports in part for the other two alloys); [17] gives ω reflections vanishing at 560 °C in Ti-15Mo and a link between ω and resistance (supports in part: it does not cover the initial decrease); [23] attributes the initial decrease to ωath dissolution in Ti-15Mo and shows reversibility up to 100 °C (supports in part: narrower than the paper's wording); [34] concerns a Zr-Nb alloy and does not settle the DSC precedent.
- [16] (C-002), [33] (C-005), [35] (C-006), [36] (C-007), [37] (C-008): not opened; [16] carries a correction notice of unknown content. Statements resting on them are unverified.
- [32] (C-010): abstract read (Ti-15Mo, in-situ diffraction and resistance, ω dissolution followed by α); it does not give the 250–300 °C ωiso onset the paper takes from it, which stays unverified.
- [6] (C-021): abstract read; an ab initio study of the β→ω energy barrier in Ti-Mo that gives no Mo trend in the abstract (supports in part). [8] (C-022), [11] (C-023), [40] (C-024), [41] (C-025) and [24] (C-026): bibliographic records only; statements resting on them (F-02, F-05, G-04, G-07) are unverified.

## 7. Methods

Resistance, DSC and dilatometry are standard probes used at one programmed rate, with images carrying scale bars, but none reports calibration, baseline or uncertainty, and none reports repeats (Topics 1–3, 6). DSC magnitudes are physically implausible as labelled (Topic 2). Dilatometric baselines are built differently per alloy (Topic 3). Ti-15Mo's route differs from the others (Topic 4). TEM is qualitative and ex-situ (Topic 5). The high-temperature agreement of the four techniques is a strength (Topic 7). Data location could not be verified (Topic 8). Details are in `05_methods.md`.

## 8. What would settle the open questions

Smallest set for the Major issues, most decisive first:
1. A table of onset, peak and end temperatures and of amplitudes (resistance, DSC enthalpy, dilatometric deviation) for the three alloys, by one stated criterion, with duplicate runs (I-1, I-3).
2. A cool-and-reheat resistance cycle from about 200 °C, or in-situ diffraction at 25–250 °C, for each alloy (I-2).
3. DSC with stated calibration, correct unit, second-run baseline and integrated enthalpies (I-1; C-01).
4. A Ti-15Mo made by the cast route and heat treatment of the other two, with measured compositions (I-1; G-01).
5. The same measurements at two or three heating rates (I-4).
Further: baseline rule and calibration for dilatometry; diffraction at 540 °C for Ti-18Mo; counts of ω and α at one magnification; opening [16], [35], [36] and [37].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-03: electron microscopy confirmed a decreasing amount of α with Mo | established (qualitatively; order of 15Mo and 18Mo not quantified) |
| F-01: partial dissolution of athermal ω | established in part |
| F-02: stabilisation and growth of isothermal ω | established |
| F-03: subsequent ω dissolution | established |
| F-04: precipitation of α phase | established |
| F-08: excellent agreement between the four techniques | established in part |
| G-01: Mo progressively suppressed ω evolution | established (TEM and dilatometry; not resistance or DSC amplitudes) |
| G-02: Mo suppressed subsequent α precipitation | established |
| G-03: Mo narrowed the ω interval | established in part |
| G-04: Mo stabilised β and affected transformation temperatures and kinetics | established in part (temperatures at one rate; no kinetic analysis) |
| G-06: signatures less pronounced in all in-situ methods | established in part |
| H-02: benefits of combining techniques | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The resulting microstructures were free of detectable α phase and… | 1 | Supported | none | Medium |
| A-02 | The forged Ti-15Mo alloy was solution treated at 810 °C for 20… | 1 | Supported | none | Medium |
| A-03 | The electrical resistance curves can therefore be compared in a… | 2 | Partially Supported | Minor | Medium |
| A-04 | Electrical resistance measurements, dilatometry and differential… | 1 | Supported | none | Medium |
| B-01 | The temperature interval over which this decrease occurs depends… | 1 | Supported | none | High |
| B-02 | The magnitude of the decrease gradually diminishes with increasing… | 1 | Unsupported | Minor | Medium |
| B-03 | This maximum is located at approximately 280 °C in Ti-12Mo and 360… | 1 | Supported | none | High |
| B-04 | Superimposed on the decrease in electrical resistance is another… | 1 | Supported | none | Medium |
| B-05 | The minima located at approximately 572 °C, 560 °C and 545 °C for… | 2 | Partially Supported | Minor | Medium |
| B-06 | In Ti-12Mo, a rapid increase in electrical resistance is observed… | 1 | Supported | none | Medium |
| C-01 | At intermediate temperatures (approx. 150 °C to 500 °C), broad… | 1 | Partially Supported | Minor | Medium |
| C-02 | Rather than a single peak, these regions appear to consist of two… | 2 | Supported | none | Medium |
| C-03 | The endothermic effect is well pronounced in Ti-12Mo and Ti-15Mo… | 1 | Supported | none | Medium |
| C-04 | The intensity of this high-temperature thermal effect therefore… | 1 | Partially Supported | Minor | Medium |
| C-05 | The intensity of all thermal effects decreases with increasing… | 1 | Partially Supported | Major | Medium |
| D-01 | The onset of this deviation occurs at approximately 130 °C in… | 1 | Partially Supported | Minor | Medium |
| D-02 | As reported previously [35, 36], partitioning of molybdenum… | 2 | Cannot Evaluate | Minor | Low |
| D-03 | A particularly interesting feature of the dilatometric data is the… | 2 | Supported | none | Medium |
| D-04 | Notably, the temperature intervals associated with the two… | 2 | Partially Supported | Minor | Medium |
| D-05 | In contrast to electrical resistance and DSC, dilatometry exhibits… | 1 | Supported | none | Medium |
| E-01 | Ti-12Mo and Ti-18Mo exhibit coarse prior-β grains characteristic… | 1 | Supported | none | High |
| E-02 | Ti-12Mo exhibits a high density of α lamellae distributed… | 1 | Partially Supported | Minor | Medium |
| E-03 | Electron microscopy confirmed a decreasing amount of α phase with… | 1 | Supported | none | Medium |
| E-04 | Dark-field (DF) imaging reveals a high number density of extremely… | 1 | Supported | none | Medium |
| E-05 | After heating to 400 °C and subsequent water quenching (Figure 7),… | 1 | Partially Supported | Minor | Medium |
| E-06 | Ti-18Mo exhibits a noticeably lower density of ω precipitates,… | 2 | Supported | none | Medium |
| E-07 | Their number density decreased markedly, particularly in Ti-18Mo,… | 1 | Supported | none | Medium |
| E-08 | In Ti-18Mo, almost no ω particles could be observed, although the… | 2 | Partially Supported | Minor | Medium |
| E-09 | This observation agrees remarkably well with the DSC results,… | 1 | Partially Supported | Minor | Medium |
| E-10 | The density of α laths decreases systematically with increasing Mo… | 1 | Partially Supported | Minor | Medium |
| E-11 | These particles were formed during quenching from 600 °C and… | 1 | Supported | none | Medium |
| F-01 | All alloys exhibited a sequence involving partial dissolution of… | 2 | Partially Supported | Major | Medium |
| F-02 | stabilization and growth of isothermal ω phase | 2 | Supported | none | Medium |
| F-03 | subsequent ω dissolution | 2 | Supported | none | Medium |
| F-04 | and precipitation of α phase. | 1 | Supported | none | High |
| F-05 | The fact that both techniques reveal transformation events within… | 2 | Partially Supported | Minor | Medium |
| F-06 | Therefore, this second event must be a process involving an… | 2 | Partially Supported | Minor | Medium |
| F-07 | A plausible explanation for the observed decrease in electrical… | 2 | Unsupported | Minor | Medium |
| F-08 | The excellent agreement between electrical resistance… | 2 | Partially Supported | Major | Medium |
| G-01 | Increasing molybdenum content progressively suppressed ω phase… | 2 | Supported | none | Medium |
| G-02 | and subsequent α precipitation | 1 | Supported | none | Medium |
| G-03 | narrowed the temperature interval associated with ω-related… | 2 | Partially Supported | Major | Medium |
| G-04 | Increasing molybdenum content progressively stabilized the β phase… | 1 | Partially Supported | Major | Medium |
| G-05 | Nevertheless, no evidence was found for a fundamentally different… | 1 | Supported | none | Medium |
| G-06 | the transformation signatures observed by all in-situ methods… | 1 | Partially Supported | Major | Medium |
| G-07 | Increasing Mo concentration lowers the thermodynamic driving force… | 1 | Supported | none | Low |
| H-01 | Electrical resistance proved to be the most sensitive technique… | 1 | Partially Supported | Minor | Medium |
| H-02 | demonstrated the benefits of combining complementary experimental… | 1 | Supported | none | Medium |
| H-03 | a systematic experimental comparison of phase transformations… | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [15] Zháňal et al., Materials 12, 3570 (2019) | abstract | confirmed |
| C-002 | [16] Zháňal et al., J. Mater. Sci. 53, 837 (2018), with correction notice doi:10.1007/s10853-025-11753-1 | metadata | unverified |
| C-003 | [17] Zháňal et al., J. Appl. Cryst. 52, 1061 (2019) | abstract | confirmed |
| C-004 | [23] Zháňal et al., Acta Phys. Pol. A 128, 779 (2015) | abstract | confirmed |
| C-005 | [33] Prima et al., J. Mater. Sci. Lett. 19, 2219 (2000) | metadata | unverified |
| C-006 | [35] Šmilauerová et al., Acta Mater. 61, 6635 (2013) | metadata | unverified |
| C-007 | [36] Hansen et al., JOM 3, 881 (1951) | metadata | unverified |
| C-008 | [37] Nejezchlebová et al., Acta Mater. 110, 185 (2016) | metadata | unverified |
| C-009 | [34] Veverková et al., J. Mater. Sci. 61, 577 (2026) | abstract | confirmed |
| C-010 | [32] Bartha et al., J. Alloys Compd. 867, 159027 (2021) | abstract | confirmed |
| C-011 | Sun, Laillé, Gloriant, J. Therm. Anal. Calorim. 101, 81 (2010) | metadata | unverified |
| C-012 | Prima et al., Mater. Trans. JIM 41, 1092 (2000) | abstract | confirmed |
| C-013 | Sochacka et al., Arch. Metall. Mater. (2017) | abstract | confirmed |
| C-014 | Kattner et al., NIST Special Publication 960-15 (2006) | metadata | unverified |
| C-015 | ASTM E228-22, linear thermal expansion by push-rod dilatometer | metadata | unverified |
| C-016 | [28] Hájek et al., Mater. Sci. Eng. A 462, 339 (2007) | metadata | unverified |
| C-017 | [25] Gubicza, in Defect Structure and Properties of Nanomaterials (2017) | metadata | unverified |
| C-018 | [29] Hunkel, Dilatometry (2018) | metadata | unverified |
| C-019 | [9] Ballor et al., Int. Mater. Rev. 68, 26 (2023) | metadata | unverified |
| C-020 | [39] Gornostyrev and Katsnelson, PCCP 17, 27249 (2015) | abstract | confirmed |
| C-021 | [6] Cao, Tian, Wang, Comput. Mater. Sci. 171, 109277 (2020) | abstract | confirmed |
| C-022 | [8] Devaraj et al., Acta Mater. 60, 596 (2012) | metadata | unverified |
| C-023 | [11] Li et al., Acta Mater. 106, 353 (2016) | metadata | unverified |
| C-024 | [40] Zhang et al., Mater. Charact. 106, 302 (2015) | metadata | unverified |
| C-025 | [41] Bania, JOM 46, 16 (1994) | metadata | unverified |
| C-026 | [24] Sabeena et al., J. Alloys Compd. 658, 301 (2016) | metadata | unverified |

## Appendix C: Limits of this review

- No reference was read in full: the publisher sites and the data repository were not reachable from this environment, so only abstracts or records were read for outside sources. References [16], [33], [35], [36], [37] could not be read at all (no abstract available), and the correction notice on [16] could not be read; claims that lean on them (D-02, F-01 in part) are marked accordingly.
- The Zenodo data record could not be opened (the DOI gave "DOI Not Found"). Values from the figures were read from the PDF (300 dpi crops, digitised by colour); they have reading uncertainties of about ±0.002 in R/R_min, ±10 °C, ±0.3 mW/mg, ±2–5 µm and ±10 % in integrals.
- Values for the heat capacity of titanium and for the expansion coefficient of β titanium alloys are recalled and unverified; the conclusions drawn from them hold for any value within a factor of two.
- No supplementary material was supplied or listed; the Ti-18Mo diffraction pattern at 540 °C is "not shown".
- The novelty claim (H-03) was checked by a limited search of Crossref records only.
- None of the digitised figure values was cross-checked by a second method.
