# Review of "Demonstration of a scalable all-solid-state refrigerator exploiting diffusion geometries and limiting interfacial conductances at temperatures below 1 Kelvin"

| | |
|---|---|
| Paper | arXiv:2608.17125v3 |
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

The paper reports a flip-chip NIS refrigerator (1121 SINIS pairs, about 9000 bumps) that cools thermometers on a 3.9 mm silicon chip below the bath temperature. That result stands: raw sweeps at several bath temperatures and the optimum-cooling curve show it, reaching 76 mK below a 250 mK bath. Several headline and summary numbers are stronger than, or different from, the paper's own data. The 70 mK figure is one sample of a noisy sweep; the paper's other points put the chip at about 87 to 110 mK near a 120 mK bath. The 97 mK figure includes a hot-side temperature inferred from another chip pair. The summary states 1.55 uW of heat lift where the body has 370 nW of lift for 1.55 uW of input. The most important single reason for caution is that the headline coldest temperature and the summary's heat lift are not what the paper's own figures show. The full-coverage projection is also a factor of two high. No finding is Critical: the demonstration itself remains.

**In plain language.** The authors built a chip-sized electronic cooler with no moving parts, and it does make a small silicon chip colder than its surroundings at temperatures a fraction of a degree above absolute zero. Some of the quoted best numbers are larger than the data shown support. The projections of much higher cooling power contain an arithmetic factor of two.

## 2. What the paper establishes

- A bump-bonded array of the stated counts was built, with a gap of about 100 nm (A-02, A-03).
- The floating thermometer island should follow the chip phonons in thermal balance (B-01, B-02).
- The cooler cools its thermometers below the bath: Andreev and cooling features are visible in raw sweeps (B-03, B-06), and electrons cool more than phonons (B-07).
- Hot-chip warming with power follows a T^4 law (D-02; Fig. 11, with a constant of about 0.51 mW/K^4).
- No earlier NIS cooling of a whole silicon chip was found in a brief search (F-02); a smaller silicon chip had been cooled with semiconductor-superconductor junctions.
- Cited comparison values from Mykkänen and Hätinen match those sources (F-04, F-06).

Methods done well: raw thermometer sweeps at nine bath temperatures are shown, limitations such as thermometer heat leaks and the epoxy short are disclosed, and cross-sections document the assembly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: 70 mK rests on one sample (C-01)

Fig. 8b reaches 70 mK only at one point near 0.22 uA, between neighbours at about 102 and 90 mK. The sustained readings are 87 to 96 mK. Fig. 12a gives about -17 mK at 120 mK bath, and Fig. 10 gives about -14 to -22 mK at 125 mK. What stands: the chip thermometer read below the bath. Repeated, averaged sweeps would settle it.

![Enlarged low-current panel of the paper's Fig. 8: one data sample touches 70 mK](figures/fig8b.png)

*What to look at: the single downward point at the 70 mK line, and its neighbours. From Fig. 8b of Young et al., arXiv:2608.17125v3; cropped, otherwise unchanged.*

#### I-2: The 97 mK throw includes an inferred hot-side temperature (C-02, F-03)

Measured against the bath, the drop is 76 mK (174 mK from 250 mK). The 271 mK rejection temperature is computed from a calibration on a different, thermally shorted chip pair. Page 15 says so, but the abstract does not, and the p. 15 comparison sets it beside bath-referenced values. The comparison with "the best" coolers omits the paper's own ref 9, which reports about 100 mK of membrane phonon cooling against cryostat temperature [C-003]. A hot-chip thermometer on the working device would settle the throw.

#### I-3: Heat lift, COP and efficiency (D-04, D-05, D-06, D-07)

The summary's 1.55 uW is the work input; the lift in the body is 370 nW (D-05). The 370 nW is itself the whole electrical power of an over-biased junction heater. Far above the gap such a junction heats both electrodes, so by this review's estimate only about half need load the cold island (D-04, a calculation that assumes eV much larger than the gap). COP and second-law efficiency scale with it. The paper calls its efficiency estimate limited (p. 15), a caveat the summary drops. The 2.24 % efficiency is consistent with the Fig. 11 calibration and not with the rejection temperatures of Fig. 13a. A resistive heater on the cold chip would settle the lift.

#### I-4: Model agreement and the back-leak mechanism (E-01, E-03, E-08)

The model matches well only where the device is heating (above about 3 uA); in the cooling region it lies below the data, by about 38 mK at 0.1 uA and 10 to 20 mK from 0.3 uA up. It is compared at one bath temperature with one fitted parameter. The added electronic channel is about 5 % of the phonon channel at 120 mK by the paper's own values, so it is fixed mainly by the hot branch. The proposed improvements are not simulated apart from one 2D case. Fixed-parameter predictions of Fig. 12a would test the model.

#### I-5: Design and scalability claims lack controls (A-05, F-01)

One device with 80 % junction yield is shown; thermal cycling is reported without data. No second bump area or interface is measured, so the gain from geometry is modelled, not demonstrated.

## 4. Minor and cosmetic points

- The full-coverage projection is a factor of two high: 2242 junctions of 786 um^2 cover 11.6 % of the chip, giving about 21 uW/cm^2, not 42 (D-11).
- With 36.5 times lower resistance that is about 0.77 mW/cm^2, not "above 1 mW/cm^2", even with linear scaling that ignores Andreev heating, recombination and back-leak (D-12). Both are body-text projections that the abstract and summary do not quote.
- Summary gives 250 mK as the cold temperature; it should be 174 mK (C-03).
- The fit constant is quoted as 1.80 mW/K^4; Fig. 11 plots 0.51 (D-01).
- Fig. 13a rejection temperatures are 23 to 32 mK above what that constant gives, and its caption swaps the panels (D-08).
- Input power does not peak at the largest bath temperature, and Fig. 12b is labelled mW for nW (C-04).
- Nulling against the bath does not null the hot-cold gradient (D-03).
- The 12 mK runs are below the quoted 15 mK tungsten Tc (B-05); the SIS mechanism is untested (B-04).
- Thermal cycling, 50:1 area optimum, near-field estimate, phonon-only fits and recombination loss are stated without data or inputs (A-04, A-10, A-09, E-02, E-05).
- The mitigation stack is stated inconsistently (A-07); the yield cause is presumed (A-08).
- Flux of 2.43 uW/cm^2 inherits the lift uncertainty (D-10); the Peltier comparison is not like-for-like (D-09).
- In Eq. 2, T is the temperature, not the transition temperature (E-04).
- Could not be evaluated: Usadel result, electron-temperature maxima, Sigma source, Luukanen value (A-06, B-08, E-07, F-05).

## 6. References

Mykkänen, Nguyen and Hätinen support the statements they are cited for (read as preprints). Luukanen, the Sigma meeting abstract, and the sources of Eq. 2 and the AMM coefficient could not be read beyond abstract or record. All 36 references with a DOI match their records; refs 2/14, 21/27 and 23/42 are duplicates. Eq. 2's derivation is cited to an unpublished manuscript.

## 7. Methods

Thermometry uses a sensible secondary calibration but shows no curve or uncertainty (topic 1). No quantity carries an error bar (topic 2). The hot-side temperature is transferred from another chip pair (topic 3). The heater's deposited fraction is not addressed (topic 4). The model is not tested on independent data (topic 5). Data availability is not stated (topic 6).

## 8. What would settle the open questions

No finding is Critical. In order of weight for the Major findings:

1. Averaged, repeated phonon-thermometer sweeps at 120 mK bath with its V(T) calibration (I-1).
2. A thermometer on the hot chip of the working cooler during the maximum-throw run (I-2).
3. A resistive heater wholly on the cold chip for the load curve (I-3).
4. Fixed-parameter model against Fig. 12a, and a measured bump contact resistance (I-4).
5. A few devices, and two bump areas (I-5).
6. Correct the area calculation and run the low-resistance case in the model (D-11, D-12).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: mechanically robust and scalable | established in part |
| C-01: 70 mK from a 120 mK bath | established in part |
| C-02: 174 mK from 271 mK rejection, -97 mK | established in part |
| D-04: 370 nW heat lift | established in part |
| D-06: COP 0.239 | established in part |
| D-07: second-law efficiency 2.24 % | established in part |
| E-01: 3D model matches the data | established in part |
| E-08: extensions give large improvements | established in part |
| F-01: geometry and interface enhance cooling | established in part |
| F-02: first NIS cooling of an entire silicon chip | established |
| F-03: comparable to the best NIS coolers | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | prior NIS phonon cooling limited | 1 | Supported | none | Medium |
| A-02 | 1121 SINIS pairs in series | 1 | Supported | none | High |
| A-03 | 100 nm vacuum gap | 1 | Supported | none | Medium |
| A-04 | thermal cycling | 1 | Unsupported | Minor | High |
| A-05 | mechanically robust and scalable | 2 | Partially Supported | Major | Medium |
| A-06 | Al thickness against inverse proximity | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | proximity mitigation stack | 1 | Partially Supported | Minor | Medium |
| A-08 | 80.1 % junction yield | 1 | Partially Supported | Minor | Medium |
| A-09 | near-field radiation negligible | 1 | Unsupported | Minor | Medium |
| A-10 | 50:1 junction to bump area is best | 2 | Unsupported | Minor | High |
| B-01 | phonon thermometer tracks phonons | 2 | Supported | none | Medium |
| B-02 | thermometer reads warm | 1 | Supported | none | Medium |
| B-03 | no Andreev feature at 150 mK | 1 | Supported | none | High |
| B-04 | SIS attributed to mini-gap | 2 | Unsupported | Minor | Medium |
| B-05 | W Tc below coldest runs | 1 | Contradicted | Minor | High |
| B-06 | cooling at 125 mK | 1 | Supported | none | High |
| B-07 | electrons cooled more than phonons | 2 | Supported | none | Medium |
| B-08 | maxima at different bath temperatures | 1 | Cannot Evaluate | Minor | High |
| C-01 | 70 mK from a 120 mK bath | 2 | Partially Supported | Major | High |
| C-02 | 174 mK from 271 mK rejection | 2 | Partially Supported | Major | Medium |
| C-03 | summary gives 250 mK as cold temperature | 1 | Contradicted | Minor | High |
| C-04 | largest power at largest bath temperature | 1 | Contradicted | Minor | High |
| D-01 | sigma A = 1.80 mW/K^4 | 1 | Contradicted | Minor | High |
| D-02 | rejection above bath | 1 | Supported | none | High |
| D-03 | nulling removes hot-cold gradient | 1 | Contradicted | Minor | High |
| D-04 | 370 nW heat lift | 2 | Partially Supported | Major | Medium |
| D-05 | summary: 1.55 uW heat lift | 2 | Contradicted | Major | High |
| D-06 | COP 0.239 | 2 | Partially Supported | Major | Medium |
| D-07 | second-law efficiency 2.24 % | 2 | Partially Supported | Major | Medium |
| D-08 | plotted rejection temperatures | 1 | Contradicted | Minor | High |
| D-09 | COP comparable to Peltier | 2 | Partially Supported | Minor | Medium |
| D-10 | 2.43 uW/cm^2 | 1 | Partially Supported | Minor | Medium |
| D-11 | 42 uW/cm^2 at full fill | 2 | Contradicted | Minor | High |
| D-12 | above 1 mW/cm^2 with 17 ohm um^2 | 2 | Unsupported | Minor | High |
| E-01 | 3D model matches cooling data | 2 | Partially Supported | Major | High |
| E-02 | phonon-only model cannot fit | 2 | Unsupported | Minor | High |
| E-03 | electronic back-leak channel | 2 | Unsupported | Major | Medium |
| E-04 | definition of T in Eq. 2 | 1 | Contradicted | Cosmetic | High |
| E-05 | recombination below 1 % | 2 | Unsupported | Minor | Medium |
| E-06 | temperature jump at the bump | 1 | Supported | none | Medium |
| E-07 | Sigma and n for TiW | 1 | Cannot Evaluate | Minor | Medium |
| E-08 | extensions give large improvements | 2 | Partially Supported | Major | Medium |
| F-01 | diffusion geometry and limited interface enhance cooling | 2 | Partially Supported | Major | Medium |
| F-02 | first sub-1 K cooling of an entire silicon chip with NIS junctions | 3 | Supported | none | Medium |
| F-03 | comparable to the best coolers | 2 | Partially Supported | Major | Medium |
| F-04 | Mykkänen -83 mK at 244 mK | 1 | Supported | none | High |
| F-05 | Luukanen -97 mK at 220 mK | 1 | Cannot Evaluate | Minor | High |
| F-06 | 17 ohm um^2 barrier | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Giazotto et al., Rev. Mod. Phys. 78, 217 (2006) | full_text | confirmed |
| C-002 | Mykkänen et al., Sci. Adv. (2020) | full_text | confirmed |
| C-003 | Nguyen et al., Appl. Phys. Lett. 106, 012601 (2015) | full_text | confirmed |
| C-004 | Koppinen and Maasilta, Phys. Rev. Lett. 102, 165502 (2009) | full_text | confirmed |
| C-005 | Hätinen et al., Phys. Rev. Applied 22, 064048 (2024) | full_text | confirmed |
| C-006 | Lowell et al., Appl. Phys. Lett. 102, 082601 (2013) | abstract | confirmed |
| C-007 | Bardeen et al., Phys. Rev. 113, 982 (1959) | abstract | confirmed |
| C-008 | Swartz and Pohl, Rev. Mod. Phys. 61, 605 (1989) | abstract | confirmed |
| C-009 | O'Neil et al., Phys. Rev. B 85, 134504 (2012) | full_text | confirmed |
| C-010 | Clark et al., Appl. Phys. Lett. 86, 173508 (2005) | abstract | confirmed |
| C-011 | Luukanen et al., J. Low Temp. Phys. 120, 281 (2000) | metadata | unverified |
| C-012 | Stegen et al., APS March Meeting abstract (2017) | none | unverified |
| C-013 | JCGM 100:2008 | full_text | confirmed |
| C-014 | Wilkinson et al., Sci. Data 3, 160018 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

No raw data, calibration curves or supplementary material exist for this preprint. Values read from plots carry the reading uncertainties given in the claim blocks. Sources read as arXiv preprints: Mykkänen, Nguyen, Koppinen, Hätinen, O'Neil, Giazotto. Not read: Luukanen (no open copy), the Sigma abstract (host blocked), ref 16 (Usadel conference abstract), the unpublished manuscript for Eq. 2, the theses and blog. BRT and Swartz-Pohl were read as abstracts only, so the AMM coefficient is unchecked. Lowell, Clark and the FAIR principles paper were also read as abstracts. The statements on Luukanen (F-05) and the Sigma source (E-07) rest on unverified sources. The search for earlier chip cooling was brief.
