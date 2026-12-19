# Phase 1: Checklist and reference triage

## Part A: Checklist

Technique and claim cards: no technique cards installed (ablation). All techniques used in the paper count as techniques with no card: arc and RF melting plus annealing of Cu-Nb; SEM microstructure statistics; dc SQUID magnetometry (M(T), M(H)); ac susceptibility; four-probe R(T) and I-V transport with a voltage criterion for Ic; Hall-probe field calibration; fitting of Ic(H) with an effective-medium model of random 3D Josephson arrays; analytic estimates of coherence length, penetration depth, kappa and resistivity.

Concerns from intake: none (standard review, intake stated in the request).

Dropped card item: C-CONTROLS item 2 (randomized allocation and blinding), because it does not apply to measurements of one specimen with an instrument. Its "analysis fixed in advance" element is covered by P-21.

### Core card items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Whole paper; data and code statement |
| P-2 | Is the analysis code available, or is the analysis described well enough to repeat (fit of Eq. 45, reading of Tc, TcJ, Hc values, Ic criterion)? | C-AVAILABILITY 2 | Secs. II.II, II.III, III |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Tc, TcJ, Hc1J, Hc2J, Hc1, Hc2, Ic, Jc, period 24 Oe, xi, lambda, kappa |
| P-4 | Are uncertainties carried into derived quantities (xi, kappa, E_J, a, d, Jc)? | C-UNCERTAINTY 2 | Eqs. 6-18, 30-37, 57-62 |
| P-5 | Is the calibration of each instrument described (SQUID field and remanence, PPMS field, Hall sensor, thermometry, ac coil)? | C-UNCERTAINTY 3 | Secs. II.II, II.III |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown to be absent (for example a sample without coupled Nb grains, a different ac amplitude, or a normal-state Ic(H))? | C-CONTROLS 1 | Ic(H) oscillations, double transition |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | Double transition, oscillations, Tc depression |
| P-8 | Is each processing step between raw data and plotted or quoted result described (reading Tc, TcJ, Hc values; Ic extraction; baseline offsets; normalization; fit)? | C-PROCESSING 1 | Figs. 1-18; Eqs. 45-56 |
| P-9 | For the headline results, are unprocessed data shown or available alongside the processed version (raw I-V, raw M)? | C-PROCESSING 2 | Ic(H) oscillations |
| P-10 | Do the features a claim rests on survive reasonable changes in processing choices (voltage criterion, baseline, fit exponent)? | C-PROCESSING 3 | Ic(H) oscillations; Eq. 45 against Eq. 55 |
| P-11 | For tier-3 or novelty claims ("unprecedented"), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Ic(H) oscillations; novelty statement |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Sec. III; double transition; array interpretation |
| P-13 | Does each conclusion in the abstract and final sections correspond to a specific result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; Secs. IV, V |
| P-14 | Does any quoted or plotted value lie beyond an established limit or far beyond the best values reported by others, and is it accounted for? | C-EVIDENCE 4 | Hc2 = 15 kOe at 2 K; Hc1; Tc; kappa; rho; Jc |
| P-15 | Does each quantity have the same value and units wherever it appears? | C-CONSISTENCY 1 | Grain size, spacing, annealing time, TcJ and Tc values, sample labels |
| P-16 | Can the statistics and derived numbers be reproduced from the values given? | C-CONSISTENCY 2 | Eqs. 3, 5, 8, 10, 13-14, 17-20, 26, 32-37, 48-52, 59-62; Jc |
| P-17 | Does each figure show what the text says, with labelled axes, units and legends? | C-CONSISTENCY 3 | Figs. 7-18 |
| P-18 | Where two figures or panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 9, 12, 13; Figs. 17, 18; both panels of Fig. 18 |
| P-19 | Is the number of independent samples stated for each result, with the unit of replication? | C-STATISTICS 1 | All results rest on 1 or 2 specimens; one specimen per composition |
| P-20 | Are conclusions based on effect sizes with uncertainties and not only on thresholds or appearance? | C-STATISTICS 2 | "Oscillations", "excellent agreement" |
| P-21 | Were analysis choices (which data to show, how features were selected, which compositions reported) fixed in advance or disclosed? | C-STATISTICS 3 | Compositions chosen (10, 20 of 3-20 wt%); field and temperature points; fits |
| P-22 | Is the spread in the data what the measurement should give, and are calculated curves marked as such? | C-STATISTICS 4 | Figs. 1-6, 17, 18; the model curves in the missing Ic(H) figure |

### Ad hoc items (techniques without a card)

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-23 | Do the two steps behave as intergranular and intragranular steps should: the lower step moves strongly with dc field and ac amplitude while the upper step stays near the intragranular Tc, and is the upper-step temperature consistent with the transport Tc(0)? | ad hoc | Wen et al., Phys. Rev. Lett. 82, 410 (1999); de Lima et al., Europhys. Lett. 51, 174 (2000) (two transitions, upper one shifting slowly and lower one quickly with field; abstracts opened) | Figs. 1-6, 14-15; H1 |
| P-24 | Is the depression of the grain Tc from the Nb value to 8.2 K attributed to a cause by composition or structure data, and is the reference Tc of Nb given with its source and uncertainty? | ad hoc | Dhavale et al., arXiv:1201.3857 (Nb Tc 9.12-9.34 K across samples, 9.25 ± 0.01 K for the first; Hc2(0) about 0.42-0.44 T; first-penetration field 0.188 T; opened) | Sec. II.II (p. 19), Sec. III |
| P-25 | Is the microstructure (contact between grains, width of the Cu gap, connectivity of the Nb network) shown to support Josephson coupling through Cu and not a connected Nb network, and is the coupling strength plausible for the gap and temperature? | ad hoc | Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) (continuous Nb chains, percolation; abstract opened); Dubos et al., Phys. Rev. B 63, 064502 (2001) (Ic decays as exp(-L/L_T) in Nb-Cu-Nb junctions; full text opened) | Secs. II.I, III; H2 |
| P-26 | Is Ic(H) shown as data points, with field step finer than the claimed period, the voltage criterion, the baseline offset and error bars, so oscillations of a given period and amplitude can be told from noise and from the monotonic background? | ad hoc | Unverified judgement (no source opened) | Figs. 16-18; missing Ic(H) figure; H4-H7 |
| P-27 | Are the parameters of the model fitted to Ic(H) fixed from independent measurements, so that the fit is a test, and is the period the model predicts the one observed? | ad hoc | Source of the model: Ref. [23] (record checked; text not reached), so unverified judgement | Eqs. 45-56 |
| P-28 | Is the field at the sample, including magnet remanence, known to better than the field scale of the features claimed (1-5 Oe for the ac data; the Oe scale for Ic(H)), and is the ac drive small against the dc fields? | ad hoc | Unverified judgement (no source opened) | Secs. II.II, II.III; Figs. 3-6, 16-18 |
| P-29 | Are xi, lambda and kappa derived with definitions that give mutually consistent values, and do they compare with known values for Nb? | ad hoc | Dhavale et al., arXiv:1201.3857 (as P-24) | Eqs. 6-18 |
| P-30 | Is the normal-state resistivity obtained from the measured resistance and the actual geometry and used for the comparison with the effective-medium estimate, and is the claimed temperature dependence of normal-metal resistivity in line with the Bloch-Grueneisen law? | ad hoc | Hwang and Das Sarma, arXiv:1811.05862 (T^5 at low T for phonon-limited resistivity of a 3D metal; opened) | Eqs. 19-26 |
| P-31 | Are grain sizes, spacings and densities reported with the method used (number of grains, section or volume) and mutually consistent with the nominal volume fraction? | ad hoc | None needed: arithmetic on the paper's own numbers | Sec. II.I; Eq. 62; Sec. IV |

## Part B: Reference triage

References are numbered as in the paper. "Record check" was done with the Crossref and arXiv records through `scripts/verify_citations.py` (28 identifiers, all matched on first author and year; no correction, concern or retraction notice on any of them) and by Crossref bibliographic lookup for the others. The identifiers for entries with no DOI in the paper's list were found by lookup, not taken from the paper. Where the table says "text not reached", no full text or abstract was read at this stage.

### Priority high or medium

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Kamerlingh Onnes, Leiden Commun. 120b, 124c (1911); 159 (1922) | Source of a number: "T_c Nb-bulk = (9.25 ± 2.02) K [1]" | Sec. II.I (p. 3), Sec. III (p. 30); also "discovery of superconductivity [1,2]" | not checked (no identifier; early Leiden communications) | not checked | high (key number) |
| [16] de Almeida, Aguiar, Passos, J. Electr. Electron. Eng. 3(2), 01-10 (2024), "DOI: 10.33140/JEEE" | Sole support for synthesis route, SEM structure, "cocoon effect" images and statistics | Intro (p. 2); Secs. II.I, II.II (nine places) | mismatch: the DOI as cited is incomplete; no record with this venue was found. A record with the same title, authors and year exists as an SSRN preprint, doi:10.2139/ssrn.4797006 | none found | high |
| [18] A. Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | Cited for "intrinsic Josephson effect" between CuO2 planes (Intro) and, in six captions, as where SEM images are shown | Intro (p. 2); captions pp. 4-6 | matches the record, but the record is a fuel-cell anode paper, doi:10.1016/j.ijhydene.2012.09.141 | none found | high (microstructure evidence points to it) |
| [23] J. Rosenblatt et al., AIP Conf. Proc. 58, 33 (1980), with sub-items (a)-(f) | Theoretical basis of the model (Eqs. 38-46) and of the Ic(H) fit | Intro, Secs. III, V (seven places) | matches: AIP Conf. Proc. 58, 33-41 (1980), "Phase ordering and structural disorder in bulk granular superconductors", doi:10.1063/1.32127. Sub-items (a), (b), (c), (d), (e), (f) all found as Crossref records (item (e) at pp. 272-277 rather than 273; authors listed in a different order for (e)) | none found | high (theoretical basis) |
| [24] Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) | Cooling-rate dependence of microstructure; solubility numbers | Secs. II.I, II.II | matches, doi:10.1063/1.323725 | none found | high (key numbers; abstract bears on the origin of superconductivity in Cu-Nb) |
| [14] Fihey et al., J. Mater. Sci. 11, 2307 (1976) | One of several supports for Nb-particle size depending on cooling rate | Secs. I, II.I | matches, doi:10.1007/BF00752095 | none found | medium |
| [25] Li et al., Acta Mater. 46, 3849 (1998) | One of several supports for solubility and phase diagram | Sec. II.I | matches, doi:10.1016/S1359-6454(98)00063-9 | none found | medium |
| [26] Tsuei and Newkirk, J. Mater. Sci. 8, 1307 (1973) | Cu solubility in Nb (0.07 wt%) | Sec. II.I | matches, doi:10.1007/BF00549346 | none found | medium |
| [13] Prokoshkin and Vasil'eva, Alloys of Niobium (1965) | Early Cu-Nb alloy studies | Intro | not checked (book) | not checked | medium (supports a tier-1 background claim) |
| [15] Chakrabarti and Laughlin, in Binary Alloy Phase Diagrams, 2nd ed. (1992), p. 144 | Phase diagram (monotectic, "peritectic") | Sec. II.I | not checked (book chapter) | not checked | medium |
| [34] H. H. Wen et al., Phys. Rev. L 82, 410 (1999) | One of two supports for explaining a double transition as Josephson coupling between regions | Sec. II.II (p. 8) | matches, doi:10.1103/PhysRevLett.82.410; the record is about Bi2Sr2-xLaxCuO6 single crystals | none found | medium |
| [35] O. F. de Lima et al., Europhys. Lett. 51, 174 (2000) | Same as [34] | Sec. II.II (p. 8) | matches, doi:10.1209/epl/i2000-00528-3; about Bi2Sr2CaCu2O8 crystals | none found | medium |
| [36] Deutscher and de Gennes, in Superconductivity, ed. Parks (1969), p. 1005 | Source of v_F = 1e8 cm/s, xi ~ 1/Tc, "two peaks - two falls", E_J relation, proximity-effect remarks | Secs. II.II, III (nine places) | not checked in detail (a Crossref record exists for the chapter, reprinted 2018) | none found | medium |
| [38] E. A. Lynton, Superconductivity (Methuen), [list says 1969; Table 2 caption says 1962] and [39] Blatter et al., Rev. Mod. Phys. 66, 1125 (1994) | Source of London depth values in Table 2 (Nb 470 angstrom) | Sec. II.II (p. 19) | [39] matches, doi:10.1103/RevModPhys.66.1125; [38] not checked (book; year differs between the list and the caption) | none found for [39] | medium (source of a number) |
| [40] V. V. Schmidt, The Physics of Superconductors (1997) and [36] | Source of rho ~ 1e-24 ohm cm (upper bound on superconducting resistivity) | Sec. II.III (p. 21) | not checked (book) | not checked | medium (source of a number) |
| [41] Maxwell, Treatise on Electricity and Magnetism (1873) | Basis of the effective-medium formula (Eq. 21) | Sec. II.III | not checked (book) | not checked | medium (basis of a method) |
| [42] L. M. Larrimore, "Low Temperature Resistivity", a web page (sccs.swarthmore.edu) | Source of rho_Cu = 2.12e-9 ohm cm | Sec. II.III (p. 22) | not checked (web page, no date, not a scholarly record) | not checked | medium (source of a number) |
| [43] Kittel, Introduction to Solid State Physics | Cubic T-dependence of low-temperature resistivity "by Debye's theory" | Sec. II.III (p. 23) | not checked (book) | not checked | medium |
| [44] Lawrence and Doniach, Proc. 12th Int. Conf. Low Temp. Phys. (1971), p. 361 | Basis of the Josephson Hamiltonian (Eq. 27) | Sec. III (p. 26) | not found by lookup of the proceedings volume | not checked | medium (basis of a method) |
| [47] C. P. Bean and J. D. Livingston, Phys. Rev. Lett. 12, 14 (1964) | Cited for "The Bean Model [47] ... assumes that the profile of the field in the sample is linear" | Sec. III (p. 28) | matches the record, doi:10.1103/PhysRevLett.12.14, "Surface Barrier in Type-II Superconductors" | none found | medium (supports a tier-1/2 statement; subject looks different) |
| [21] Itzler et al., Phys. Rev. B 49, 6815 (1994) | Background on wire networks: "ac susceptibility ... networks of superconducting aluminum" | Intro (p. 2) | matches, doi:10.1103/PhysRevB.49.6815 | none found | medium (a tier-1 citation claim with a specific detail) |

### Background, low priority

[2] Onnes and Tuyn, not checked (no identifier). [3] Flokstra et al., matches. [4] Chen et al., matches. [5] Gedik, matches (arXiv:cond-mat/0306639). [6] Barba-Ortega et al., matches. [7] Drees et al., matches (a cobalt-oxide magnetic-excitation paper cited among nanoscale-superconductor references). [8] Bozat and Gedik, matches. [9] Palau, conference talk, not checked. [10] Nanowerk news item, not scholarly, not checked. [11] Miyata et al., matches (FeSe films, cited for technological potential of granular materials). [12] IEEE/CSC news forum item, not scholarly, not checked. [17] Bednorz and Mueller, matches. [19] Buisson et al., matches. [20] Abilio et al., matches. [22] Cardoso, PhD thesis (2001), not checked, and not cited anywhere in the text. [27] Meissner and Ochsenfeld, matches. [28] London and London, not checked. [29] Ginzburg and Landau, not checked. [30] Josephson, matches. [31] Giffard et al., matches. [32] Bardeen et al., matches. [33] Gor'kov, not checked. [37] Abrikosov, not checked. [45] Chen and Goldfarb, matches. [46] Araujo-Moreira et al., matches.

No record that was looked up carries a correction, expression of concern or retraction notice.

### Incomplete or placeholder citations in the text

- "Ref. [XX]" appears 11 times (pp. 13, 30-33) for the Cu20wt%Nb phase diagram and for the Ic(H) oscillation figure; there is no entry [XX].
- Six figure captions (pp. 4-6) say "Shown in Ref. [18]" for SEM images and photographs, while the body text (pp. 5-6) says the images are in Ref. [16].
- [16] has an incomplete DOI ("10.33140/JEEE").
- [22] is in the list and is not cited in the text.
- "graph 25", "figure 19", "figure 26", "graphs 20 and 21" are cited and do not exist in the PDF; "the graphic of the 5 and 6" and "additional information containing statistical analysis" do not exist either.
- The year of [38] differs between the Table 2 caption (1962) and the list (1969).
- The "Supplementary material" section holds a note to a co-author instead of material.

### Relevant uncited work

- Dubos, Courtois, Pannetier, Wilhelm, Zaikin and Schoen, "Josephson critical current in a long mesoscopic S-N-S junction", Phys. Rev. B 63, 064502 (2001), arXiv:cond-mat/0008146. It reports Nb-Cu-Nb junctions, shows Ic falling as exp(-L/L_T) with L_T set by the diffusion constant and temperature, and a reader would expect Josephson coupling of Nb grains through Cu to be discussed against it. Full text was opened in this run.
- Roberge and Fihey [24] is cited, but not for the point a reader would expect it for: its abstract attributes superconductivity in as-cast Cu-Nb alloys to continuous Nb chains, with the proximity effect only bridging gaps. Abstract opened in this run.
