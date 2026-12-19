# Phase 1: Checklist and reference triage

## Part A: Checklist

The seven core cards apply as follows. All seven items of the paper's kind are kept; the sample-size and significance items (P-20 to P-22) are kept because the paper makes quantitative statements about reproducibility and about the agreement between values, but the paper has no hypothesis tests. Nothing was dropped. There were no user concerns (standard review), so no `user` items.

### Core cards

| # | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis described well enough to repeat (Hc readings, ac normalisation, Ic criterion, model fit)? | C-AVAILABILITY 2 | Sec. II.II, II.III, III |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | all quantities in Abstract, Figs 1-18 |
| P-4 | Are uncertainties carried into derived quantities (ξ, λ, κ, E_J, <a>, <d>)? | C-UNCERTAINTY 2 | Eqs 8-18, 31-37, 56-62 |
| P-5 | Is calibration described (SQUID, ac option, Hall sensor, residual field, voltage criterion)? | C-UNCERTAINTY 3 | p. 20, 24 |
| P-6 | Is there a control in which the effect should be absent (pure Nb, pure Cu, sample below percolation, Hall sensor alone)? | C-CONTROLS 1 | oscillations, double transition |
| P-7 | Protection against expectation (blinding, fixed fit procedure, fixed criteria)? | C-CONTROLS 2 | Hc reading, oscillation fit |
| P-8 | Is every ordinary alternative tested by a measurement (percolative Nb path, surface Nb shell, instrument artefact)? | C-CONTROLS 3 | double transition, oscillations |
| P-9 | Is each processing step described (Hc reading, ac scaling, field correction, Ic criterion, curve fit)? | C-PROCESSING 1 | Figs 1-18, Eq. 45-55 |
| P-10 | Is unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Ic(H) |
| P-11 | Do the features survive reasonable processing choices (voltage criterion, fit exponent)? | C-PROCESSING 3 | Ic(H) oscillations |
| P-12 | Is the evidence for each tier-3 claim proportionate? | C-EVIDENCE 1 | oscillation and "quantum fluctuations" claims |
| P-13 | Is there more than one independent line of evidence for each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-15 | Does any value lie beyond established limits or far from known values (Nb parameters, resistivity)? | C-EVIDENCE 4 | Hc2, Hc1, rho, J_c |
| P-16 | Same value of the same quantity throughout? | C-CONSISTENCY 1 | Tc, TcJ, sample names, grain size |
| P-17 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | Eqs 5, 8-18, 20, 26, 32-37, 52, 59-62 |
| P-18 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs 7-9, 12-13, 16-18 |
| P-19 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs 3-6, 16-18 |
| P-20 | Number of independent samples and unit of replication stated? | C-STATISTICS 1 | whole paper |
| P-21 | Effect sizes with uncertainty, not only a threshold? | C-STATISTICS 2 | oscillation amplitude |
| P-22 | Analysis choices disclosed (which curves shown, how Hc points chosen)? | C-STATISTICS 3 | Figs 9-13, 16-18 |
| P-23 | Scatter consistent with measurement (data vs fit, noisy loops)? | C-STATISTICS 4 | Figs 11, 14, 17, 18 |

### Ad hoc items

Techniques the paper uses: arc and RF melting with annealing (Sec. II.I); SEM of grain size and spacing; dc magnetisation M(T), M(H) and ac susceptibility; PPMS resistance R(T,H,theta); V(I) curves with a voltage criterion; a micro-Hall field calibration; modelling of Ic(H) with a Josephson-coupled random-orientation model (Rosenblatt); coherence-length, penetration-depth and resistivity estimates by simple formulas. Ad hoc items were written for five of these: the granular magnetic response, Nb benchmark parameters, the Cu-Nb alloy connectivity question, the Ic(H) measurement, the Josephson-array model and the "quantum fluctuations" claim. No ad hoc items were written for the arc-melting and annealing procedure itself or for SEM imaging, because no headline claim turns on a technique-specific standard for them beyond P-16 and P-17.

| # | Question | Source | Where | Benchmark |
|---|---|---|---|---|
| P-24 | Do the grain transition T_c(H) and the intergranular transition T_cJ(H) shift with field at very different rates, as in other systems with two transitions? Does T_c(H) of the grains (H_c2(2 K) = 15 kOe) shift by only milli-kelvin over 1 to 5 Oe? | ad hoc (granular M(T), chi(T)) | Figs 1-6, 7-8 | Wen et al., PRL 82, 410 (1999) (abstract read in this run: T_c1 "shifts very slowly", T_c2 "shifts dramatically") |
| P-25 | Is the ac susceptibility on a stated scale (full shielding = -1, or -1/(1-N) with the demagnetising factor of the strip), with the field orientation to the strip given, and is the intergranular step identified in both chi' and chi'' (peak in chi'')? | ad hoc | Figs 3-6 | none; unverified judgement |
| P-26 | Are T_c, H_c1, H_c2, xi, lambda and kappa of the Nb grains consistent with pure Nb and with the amount of disorder implied by the suppressed T_c and the large H_c2? | ad hoc (Nb benchmark) | Eqs 6-18; Figs 9, 12 | Alekseevskii et al., arXiv:2506.01330, Table III (full text read); McFadden et al., PRB (2026) (abstract read) |
| P-27 | Is the superconducting connection between Nb grains through Cu Josephson coupling, as claimed, and not through a continuous Nb network (percolation), a Nb surface shell ("cocoon"), or both? Is the connectivity of the measured strips shown? | ad hoc (Cu-Nb alloy) | Sec. II.I, Figs 1-6, 14-18 | Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) (abstract read); Parab et al., Supercond. Sci. Technol. (2017) (abstract read) |
| P-28 | Are the Nb fraction and grain statistics established for the strips that were measured, and not only for a separate SEM piece? | ad hoc | Table 1, p. 5-6 | none; unverified judgement |
| P-29 | Is I_c from a stated criterion, and can J_c quoted in the text be recomputed from the plotted V(I) curves and the sample cross-section? Are contact geometry and self-heating described? | ad hoc (transport I_c) | Figs 16-18, p. 24 | none; unverified judgement |
| P-30 | Is the I_c(H) curve shown with several points per claimed period, over enough periods, with error bars, and reproduced on a second cooldown or sample? | ad hoc (transport I_c) | I_c(H) figure (missing) | none; unverified judgement |
| P-31 | Does the cited Josephson-array model predict periodic oscillations of I_c(H) for a randomly oriented three-dimensional assembly of contacts, or a central peak with decay? Are its parameters fixed independently of the fit? | ad hoc (model) | Eqs 38-55 | Raboutou, Peyral and Rosenblatt, AIP Conf. Proc. 58, 272 (1980) (abstract read: the model reproduces "the critical current peak at H=0") |
| P-32 | In converting an oscillation period to a junction size, is the effective junction area (including penetration depth) used, and is the size compared with an independent measurement of the same quantity (a contact diameter, not an inter-grain distance)? | ad hoc (model) | Eqs 57-62 | none; unverified judgement (standard flux-quantisation argument) |
| P-33 | For "quantum fluctuations": is any quantity measured that depends on the charging energy or on quantum phase slips (for example E_C/E_J, or low-temperature saturation of the resistive transition), and not only a classical comparison k_B T = E_J? | ad hoc | Title, Abstract, Eq. 31 | Fazio and van der Zant, Phys. Rep. 355, 235 (2001) (record found; content not opened in this run; unverified judgement) |

## Part B: Reference triage

The paper has 47 references. Record check was done through Crossref and arXiv with `scripts/verify_citations.py` for every reference that has, or could be given, a DOI or arXiv identifier (26 records, all returned `matches` on first author, year and title where a title is given; for refs 19, 20, 21, 27, 30, 31, 34, 39, 45, 46 the paper gives no title, so only author, year and venue could be compared). For several of these the identifier was found by a Crossref search on the reference text, not given by the paper. Records that could not be found or do not exist as DOI records: [1], [2], [13], [15], [22], [23] as a whole (the sub-items (a) to (f) exist in print; (e) was found as AIP Conf. Proc. 58, 272), [28], [29], [33], [35], [36], [37], [38], [40], [41], [42], [43], [44]. Notices on records: none found for the records that were opened.

### Priority table

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Kamerlingh Onnes (1911, 1922) | source of the number T_c(Nb, bulk) = (9.25 ± 2.02) K | p. 3, 29 | not found as a source for Nb (no DOI; the Leiden communications cannot be opened) | none known | high (key number used for the T_c suppression claim) |
| [16] de Almeida, Aguiar, Passos (2024) | sole support for SEM microstructure, "cocoon effect" and sample preparation results | p. 3, 5-6, 9 | matches an SSRN record (10.2139/ssrn.4797006); the venue given by the paper (J. Electr. Electron. Eng. 3(2), DOI 10.33140/JEEE) is incomplete, and 10.33140/JEEE resolves to the journal, not the article | none found | high |
| [23] Rosenblatt et al. (a to f) | theoretical basis of the whole Ic(H) analysis (Eqs 38-46) | p. 3, 28-31, 34 | (e) found: AIP Conf. Proc. 58, 272-277 (1980), authors Raboutou, Peyral, Rosenblatt; other items not found by Crossref | none found | high |
| [34] Wen et al. PRL 82, 410 (1999) | main outside support for explaining a double transition by Josephson coupling | p. 7 | matches (Bi2Sr2-xLaxCuO6 crystals) | none found | high |
| [36] Deutscher and de Gennes (1969) | source of v_F for Nb, xi proportional to 1/T_c, "two peaks, two drops", proximity-effect statements | p. 7, 8, 15, 17, 21, 25 | book chapter, no identifier | none known | high (several key numbers and statements) |
| [24] Roberge and Fihey (1977) | support for T_c suppression by solubility; Cu-Nb superconductivity | p. 4, 19 | matches | none found | high (also states an alternative mechanism) |
| [38] Lynton; [39] Blatter et al. | source of the Nb lambda(0) = 470 Å (Table 2) | p. 19 | [39] matches; [38] no identifier | none found | medium |
| [42] Larrimore (web page) | source of rho_Cu = 2.12e-9 Ohm cm | p. 22 | web page, not checked | not checked | medium |
| [40] Schmidt (1997); [36] | source of rho of about 1e-24 Ohm cm for superconductors | p. 21, 22 | book, no identifier | none known | medium |
| [14] Fihey et al. (1976); [25] Li et al. (1998); [26] Tsuei et al. (1973); [15] Chakrabarti and Laughlin (1992) | microstructure, solubility numbers (1 wt %, 0.1 wt %, 0.07 wt %), phase diagram | p. 3-4, 19 | [14], [25], [26] match; [15] no identifier | none found | medium |
| [47] Bean and Livingston (1964) | cited for "the Bean Model" | p. 27 | the record exists but is a paper on the surface barrier | none found | medium |
| [18] Kulkarni et al. (2012) | cited for intrinsic granularity in layered perovskites and Josephson effect between CuO2 planes; also used as a figure-source label under images | p. 2, 5, 6 | the record exists and is a fuel-cell anode paper | none found | low (background) but record is a mismatch in topic, so read |
| [45], [46] | critical-state models for susceptibility | p. 27 | match | none found | low |
| [32] BCS, [37] Abrikosov, [41] Maxwell, [43] Kittel, [44] Lawrence and Doniach | textbook or classic theory | various | [32] matches; others no identifier | none found | low |
| [35] de Lima et al., EPL 51, 174 (2000) | support for the double-transition explanation (with [34]) | p. 7 | not found by Crossref search | not checked | low (second support) |

Background references, low priority: [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13], [17], [19], [20], [21], [22], [27], [28], [29], [30], [31], [33]. Records of [3], [4], [5], [6], [7], [8], [11], [17], [19], [20], [21], [27], [30], [31] match. No mismatch in these records; [9], [10], [12] (talk, news item, newsletter) have no identifier and are marked not checked; [2], [13], [22], [28], [29], [33] were not checked. Note [22] is never cited in the text.

### Incomplete or placeholder citations in the text

- "Ref. [XX]" is used at least eight times (p. 13, 30, 31, 32) for the Cu20wt%Nb phase diagram and the Ic(H) figure; these are placeholders for unnumbered figures.
- "figure 19", "figure 20 and 21", "graph 15", "graph 25", "figure 26", "figure 12 ... (see ... figure 19)" refer to figures that do not exist in this version (it has Figs 1 to 18).
- "Shown in Ref. [18]" appears under photographs and SEM images (p. 5, 6); [18] is a fuel-cell paper, the intended source is presumably [16].
- "values ??" (p. 21) and "S Cu → Nb =¿0.07" (p. 19) are extraction or typesetting remnants; the quoted resistivity of about 1e-24 Ohm cm is given with the references "[36] [40]" and no page.
- "as discussed in chapter previous" (p. 6) and "this thesis" (Table 1 caption) indicate material taken from a thesis; no thesis is cited for the Cu-Nb material.

### Relevant uncited work

- P. Parab, V. C. Bagwe, B. A. Chalke, H. Muthurajan, P. Raychaudhuri, "Superconductivity in immiscible Nb-Cu nanocomposite films", Supercond. Sci. Technol. (2017), doi:10.1088/1361-6668/aa63c0. Its abstract (read in this run) reports two resistive transitions in Nb-Cu nanocomposites, ac susceptibility and "a random 3D network of Josephson junctions". It is the closest prior study of the same material class and system, and a reader would expect it to be cited, especially given the claim that the oscillations are an "unprecedented result for this type of arrangement" (p. 24).
- Roberge and Fihey is cited as [24] but only for solubility; its abstract states a different mechanism for superconductivity in Cu-Nb alloys (percolating Nb chains, proximity effect of "little contribution"), which bears on the interpretation (P-27).
