# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (automated standard review). Core cards: all seven are used; no core item was dropped. The paper shows processed data (decomposed and corrected intensities), so C-PROCESSING applies; it reports measured quantities, so C-UNCERTAINTY applies.

Techniques the paper uses: continuous-wave X-band EPR with temperature dependence (headline); spectral simulation and decomposition with EasySpin (headline); intensity normalisation by Q(T) and temperature (headline); cavity Q-factor as a contactless measure of microwave loss (headline); thermal annealing in a controlled atmosphere (headline). Ad hoc items were written for all of them (grouped below under EPR, Q-factor and annealing). The unrelated sample-handling steps (quartz tube, packing) are covered under the Q-factor items.

### Core items

| Item | Question (short form) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; no statement |
| P-2 | Is the analysis described well enough to repeat, or is code available? | C-AVAILABILITY 2 | Sec. 2 (simulation, correction) |
| P-3 | Does each headline quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Table 1, Figs. 4 and 5, Table 2 |
| P-4 | Are uncertainties carried into derived quantities (DI_corr, relative conductivity)? | C-UNCERTAINTY 2 | Fig. 4, Table 2 |
| P-5 | Is calibration described (field axis, g, Q, temperature)? | C-UNCERTAINTY 3 | Sec. 2 |
| P-6 | Is there a control in which the effect should be absent, and is it shown absent? | C-CONTROLS 1 | initial powder; empty tube; Figs. 1, 5 |
| P-7 | Were steps taken against expectation (blind or fixed analysis)? | C-CONTROLS 2 | spectral decomposition |
| P-8 | Is each ordinary alternative tested by a measurement, not only argued? | C-CONTROLS 3 | assignments; V_O+ increase; Q interpretation |
| P-9 | Is every processing step described well enough to repeat? | C-PROCESSING 1 | decomposition, double integration, normalisation |
| P-10 | Are unprocessed data shown or available next to the processed ones? | C-PROCESSING 2 | Figs. 2 and 4 |
| P-11 | Do the features survive reasonable changes in the processing? | C-PROCESSING 3 | Zn_i non-monotonicity; V_O+ increase; Q correction |
| P-12 | Is evidence proportional to the claim (tier 3)? | C-EVIDENCE 1 | no tier-3 claim registered; checked and found not applicable beyond Tier 2 items |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | assignments; charge redistribution |
| P-14 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-15 | Does any value lie beyond established limits, and is that discussed? | C-EVIDENCE 4 | g-values; Q values |
| P-16 | Are the same samples and values given everywhere? | C-CONSISTENCY 1 | all sample lists; Q(297 K); Table 1 |
| P-17 | Can quoted and derived numbers be recomputed? | C-CONSISTENCY 2 | Table 1 g_av; DI_corr from Fig. 5 |
| P-18 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 1-5 |
| P-19 | Do separate panels show different data? | C-CONSISTENCY 4 | Fig. 1 vs [5]; Fig. 5 vs [5] |
| P-20 | Is the number of independent samples stated? | C-STATISTICS 1 | one sample per condition |
| P-21 | Are effects given with size and uncertainty, not only qualitatively? | C-STATISTICS 2 | Fig. 4, Table 2 |
| P-22 | Are analysis choices disclosed (which spectra shown, which temperatures)? | C-STATISTICS 3 | Fig. 3 (only 5 and 50 K shown) |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS 4 | Fig. 4b Zn_i; Fig. 5 empty tube |

### Ad hoc items

**EPR with temperature dependence and spectral decomposition (benchmark source: the authors' own study [5], opened in this run as C-001, which treats the same material; and the shallow-donor identification of Hofmann et al. [9], C-002).**

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-24 | Was microwave-power saturation checked for each component over the temperature range, so that intensity changes with T are not relaxation effects? | C-001 (reports saturation behaviour of the composite spectrum at 0.015-15 mW); unverified judgement for the general practice | Sec. 2, Fig. 4 |
| P-25 | Is the Curie-law multiplication and the Q(T) normalisation valid for these centers, and is the cavity coupling kept constant? | C-001 (reports non-Curie behaviour of these centers and loss of critical coupling above 80 K for a conducting sample) | DI_corr equation, Fig. 4 |
| P-26 | Is the decomposition unique: are linewidths, lineshapes and g-values shown, fixed or free, with fit uncertainties? | unverified judgement (standard practice); EasySpin [12] is metadata only | Fig. 3, Table 1 |
| P-27 | Is a microscopic assignment (H, Zn_i, V_O+) backed by something beyond g-values, such as hyperfine data or ENDOR? | C-002 (D1 assigned to H by ENDOR with a 1.4 MHz H interaction and 50 shells of 67Zn) | Table 1, Sec. 3 |
| P-28 | Are g-values given at a stated temperature with calibrated field and measured frequency, and compared with literature values to the stated precision? | unverified judgement; C-001 for the earlier values | Table 1 |

**Cavity Q-factor as microwave-loss or conductivity proxy (benchmark: C-001, which describes the method and extracts a conductivity from Q).**

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-29 | Are sample mass, volume, filling factor and tube kept equal for the samples compared (and for the data taken from [5])? | C-001 (same-volume statement for N2 and initial); unverified judgement | Sec. 2, Fig. 5, Table 2 |
| P-30 | Is Q reported with its reproducibility, and is the difference between samples larger than it? | unverified judgement | Fig. 5 |

**Annealing in a controlled atmosphere (benchmark: Janotti and Van de Walle 2007, C-003, on how native-defect energies depend on chemical potential and Fermi level).**

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-31 | Are the anneal conditions for every sample stated (temperature, time, gas, purity, cooling), so that atmosphere is the only variable? | unverified judgement | Sec. 2 |
| P-32 | Are the defect species claimed plausible for the anneal, for example Zn_i after 1000 °C in air, given defect energetics? | C-003 (Zn_i is a shallow donor with high formation energy in n-type ZnO and a migration barrier as low as 0.57 eV) | Sec. 3 |

## Part B: Reference triage

Record checks were done with `verify_citations.py` on all 14 references (all have DOIs). Result: 14 of 14 match on first author, year and title. The lookup reported no correction or retraction on any record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [5] Savchenko et al., Sci. Rep. 10, 17347 (2020) | source of the g-values and assignments; basis of the method; comparison sample (H2) used in Figs. 1, 5 and Tables 1, 2; support for "donor-related paramagnetic defects ... correlate with enhanced n-type conductivity" | p. 2, 3, 4, 5, 8, 10 | matches | none found | high |
| [9] Hofmann et al., PRL 88, 045504 (2002) | one of two supports for "thermal depopulation ... in agreement with previous spectroscopic studies of H-related shallow donors"; one of two supports for the donor role of H and Zn_i | p. 2, 3, 7 | matches | none found | high |
| [13] Hofmann et al., Appl. Phys. A 88, 147 (2007) | source of two key numbers (VO level 530 meV, VO2+ level 140 meV, green band 2.45 eV) used to support the V_O+ interpretation | p. 3, 8 | matches | none found | high |
| [14] Cox et al., PRL 86, 2601 (2001) | second support for the depopulation statement | p. 7 | matches | none found | medium |
| [11] Neves et al., Mater. Lett. 400, 139170 (2025) | motivation and the stated gap: "studies of ZnO nanoparticles annealed in air, oxygen, and argon revealed atmosphere-dependent changes" | p. 3 | matches | none found | medium |
| [12] Stoll and Schweiger, J. Magn. Reson. 178, 42 (2006) | basis of the simulation method | p. 4 | matches | none found | medium |

Background, low priority, record matches and no notice: [1], [2], [3], [4] (general ZnO properties and applications, p. 2); [6] (V_O deep donor, p. 2); [7] (native defects and EPR, p. 2, 3); [8] (magnetic resonance of ZnO; Zn_i and H as donors, p. 2, 3); [10] (annealing alters defects, p. 2, 3). Priority for [8] was set to low because its only use is the statement that Zn_i and H "have also been considered as possible donor centers".

Reference [5] is by the authors of the paper under review. Its priority follows only from how much the argument leans on it.

**Incomplete or placeholder citations in the text:** none found. All numbers [1]-[14] cited in the text have entries. Reference [13] is cited in the introduction for EPR as "[5,7,13]" and again on p. 8 for photoluminescence levels; the second use is the one reviewed.

**Relevant work the paper does not cite (each opened in this run at abstract level; each goes through Phase 7):**
- Sann et al., Phys. Rev. B 76, 195203 (2007), doi:10.1103/PhysRevB.76.195203, "Zn interstitial related donors in ammonia-treated ZnO powders": EPR of Zn_i-related donors in a treated ZnO powder. Ref. [5] (opened) says the D1 and D2 centers were observed in such a powder "in the temperature interval from 5 to 300 K". A reader would expect it next to the sentence saying that "little attention has been given to the thermal evolution of individual defect-related EPR components over a broad temperature range" (p. 3).
- Janotti and Van de Walle, Phys. Rev. B 76, 165202 (2007), doi:10.1103/PhysRevB.76.165202, "Native point defects in ZnO": formation energies of Zn_i and V_O in n-type ZnO. A reader would expect it where Zn_i and V_O+ are said to be produced by anneals in N2 and in air at 1000 °C.

## Reading list for Phase 4

[5] (full text), [9], [13], [14], [11] (abstract or metadata, as far as reachable); [12] is a record check only.
