# Review of "Pelletization Pressure Engineering of the Superconducting Properties of Fluorine-Doped PrFeAsO"

| | |
|---|---|
| Paper | arXiv:2611.10083, version v1 (published version: J. Alloys Compd. 1087 (2026) 192424, not read) |
| Notices on the paper | none found (arXiv page; Crossref record of the published version lists no correction or retraction; the publisher page could not be reached) |
| Review | standard; 2026-12-16 to 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplementary Information (Tables ZT1-ZT3, Figs. Z1-Z14) was not available and could not be assessed.

## 1. Summary

The paper presses a single PrFeAsO0.7F0.3 precursor batch at seven pressures from 174 to 1131 MPa, releases the pressure, anneals all pellets by the same two-step route and compares seven samples (one per pressure). It reports that the resistive Tc onset rises from 39.5 K to 44.1 K between 174 and 870 MPa and falls to 37.7 K at 1131 MPa, that relative density peaks at 870 MPa, and that structure, EDX-derived fluorine content, Raman modes, ZFC response, Jc and flux-flow activation energy follow related trends, from which it concludes that 870 MPa is the most favorable pressure and that pelletization pressure is a relevant processing parameter. What holds: the Tc, density and transition-width pattern across the series, the tetragonal phase identification and the small lattice and Raman shifts as measured. What does not: the identification of 870 MPa as the optimum (S6 at 1044 MPa is not distinguished from it, and S3 is as sharp), the quoted magnetic Tc of S5 (the paper's own ZFC curves disagree with it), the "order of magnitude" Jc gain (1.4 to 3 times in the paper's figures), the claim that the high-pressure deterioration coincides with larger lattice parameters and more secondary phase (true for S7 only), and the claim that pressure is established as a processing parameter from one unreplicated sample per pressure. The single most important reason is the design: with one sample per condition the paper cannot separate a pressure effect from sample-to-sample variation, and its own series shows steps of 1 to 6 K between neighbouring samples.

**In plain language.** The authors squeezed powder into discs at seven different pressures, then baked all the discs the same way, and found the disc squeezed at 870 MPa to be the best superconductor of the seven, with a transition about 4.6 K higher than the least-squeezed disc. That pattern is real in their data. But they made only one disc per pressure, the disc squeezed harder (1044 MPa) is about as good, and several of the numbers they give for the best disc do not match their own figures. The study therefore shows that pressure may matter, not that 870 MPa is the optimum.

## 2. What the paper establishes

- **Samples and measurements as described (A-01, A-02, A-05).** One precursor batch, pressure released before heating and a stated relative-density method; the relative-density ranking (A-06, S5 = 54.3 % against 50.8 % for S6 and 37.6 % at the lowest pressure) is larger than plausible dimensional uncertainty (reading uncertainty 0.2 points, Phase 3 group A).
- **The Tc pattern (C-01, C-02, C-03).** Tc onset is about 39.5 K at 174 MPa, 44.0-44.1 K at 870 MPa, 43.4 K at 1044 MPa and 37.7 K at 1131 MPa (Fig. 5c, reading uncertainty 0.2 K); the gain over the lowest-pressure sample is 4.6 K, not the "5-6 K" of p. 15. The transition is narrower than that of the lowest-pressure sample (C-04: 2.6 K against 7.4 K), and the RRR of S5 is the largest (4.8; C-06 narrows the trend to a single peak).
- **Phase identification and Raman (B-01, B-05, B-09, B-10).** All patterns index to tetragonal P4/nmm PrFeAs(O,F); fluorine substitution contracts the lattice [C-012, C-010]; the Raman modes shift by 0.6-0.9 % of their frequency and the assignments agree with the Sm and La literature [C-120 to C-122].
- **Vortex dynamics and Jc as measured (D-04, D-05, D-07).** The activation energy of S5 is 1.45-1.62 times that of S6 at all fields (Fig. 7c); S5 has the highest Jc from about 2.3 T to 8 T, by 1.3-1.4 times over the next sample, at about 100 A/cm2 (Figs. 8b, 9c). The paper labels these effective, not intrinsic, values and says so repeatedly.
- **Methods done well.** The paper states its own limits clearly: xact is "a comparative compositional indicator", the Bean values are "effective", the activation energy "cannot be interpreted as direct evidence of stronger intrinsic vortex-pinning", and "the present results consequently establish a processing–structure–composition–property correlation, rather than an intrinsic pressure effect" (pp. 10, 20, 24, 28). Magnetization and transport are measured on the same series, and the ZFC and Jc data show a degraded S7 in agreement with its resistive Tc. The lattice contraction in a between S1 and S6 (0.0021 A) matches in size the change expected from the EDX fluorine rise using a two-point slope from [C-012] (-0.0023 A), although c and V do not follow it (B-08).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every narrower form its evidence supports.

### 3.2 Major

**M-1. The 870 MPa optimum (E-01, C-05, D-06; headline).** S5 has the highest Tc onset, by 0.7 K over S6 (reading uncertainty 0.3 K), while the series shows 1.3 K reversals between neighbours (S3 to S4). S3, S5 and S6 have the same transition width (2.5-2.6 K, Fig. 5d). S6 is higher in low-field Jc (about 430 against 370 A/cm2 at 0.5 T, Fig. 9c, peak about 1600 against 570 A/cm2) and in ZFC sharpness (Fig. 8a). S5 leads S6 clearly only in relative density, Jc above about 2.3 T and activation energy. (The paper itself says that S6 has the highest low-field Jc, pp. 27-28; it does not say that S6 has the sharper ZFC shielding.) The abstract's "~900 MPa" is not a sampled pressure. The companion paper's x = 0.30 sample, pressed at about 20 MPa, has onset Tc 48.3 K and Jc about 2.3 times that of S5 [C-010], so the series does not show pressure to be needed to reach the best Tc of this route. Established: S5 and S6 (870-1044 MPa) are the best of this series, S3 close behind. Would settle it: two or three independent samples at each of 870, 1044 and 1131 MPa.

**M-2. Magnetic Tc of S5 (D-01).** The text and Fig. 9b give Tc mag(S5) = 42.6 K and S6 = 40.3 K, defined as the ZFC onset (p. 21). In Fig. 8a the S5 curve leaves its baseline at 38.0 K (0.02 criterion), 37.0 K (0.05) or 36.1 K (tangent), 4.6-6.5 K below the quoted value against a reading uncertainty of 1 K; S6 has the highest onset (39.6 K) and the sharpest, most complete shielding; S4 disagrees as well (about 28 K in Fig. 8a against 38.1 K in Fig. 9b). The paper itself says the magnetic Tc values lie 1-2 K below the transport ones (p. 22): that is true of the quoted 42.6 K (1.5 K below 44.1 K) but not of the plotted S5 curve. Would settle it: the ZFC data with the onset rule applied to each curve.

**M-3. Size of the Jc gain (D-08; D-06, D-09).** "Approximately an order of magnitude higher than ... S1 and S2" (p. 24) is contradicted by Figs. 8b and 9c: S5/S1 is 1.4-2.2 and S5/S2 is 2.1-3.0 at every field; the "~10^3 A/cm2" maximum belongs to S6 at low field, S5 peaks at about 570 A/cm2. The abstract's "favorable ... at high fields" (D-05) stands as a rank statement. The activation-energy claim (D-06) compares only S5 with S6; "relatively large" has no other comparator, and S3 (same transition width) was not analysed. The companion pellet of [C-010] has U0 of about 440 K at 1 T against about 1520 K for S5, so S5 is large against that sample too, but the paper does not make that comparison and the batch, the pressure (20 MPa) and the windows differ.

**M-4. Deterioration at high pressure (E-02; headline).** The three coincidences (larger a and V, more secondary phase, lower density) hold only for S7 (1131 MPa). At S6 a and V are at their minimum (Fig. 2c, 9a; the text on p. 11 that they increase for S6 is contradicted by the paper's figures), the PrOF fraction equals that of S5 according to the paper's text, and only the density is lower. The phase fractions are in the unsupplied SI (B-02, B-03: Cannot Evaluate). Established narrower form: at 1131 MPa Tc, transition width, Jc and density fall together with a larger lattice parameter.

**M-5. Pressure as an established processing parameter (E-03; headline).** One sample per pressure; no replicate in the main text (Fig. Z8 not supplied); S6 to S7 is a step of 87 MPa (8 %) with a 5.7 K drop in Tc, about ten times the slope of the S1-S5 rise and of the opposite sign; the density hump over seven samples is marginal (p = 0.047) and a hump in Tc onset is not distinguishable from a random ordering (p = 0.37); density, secondary phase and fluorine indicator co-vary and the paper itself says their contributions cannot be separated. Established: a pattern in one series that is compatible with a pressure effect. Would settle it: replicate syntheses and a design that holds density or phase content fixed while the pressure varies.

## 4. Minor and cosmetic points

- A-03: "otherwise identical thermal-processing conditions" cannot be checked; one Ta-tube/quartz ampoule per pellet, no statement of furnace runs; the second compaction at the same pressure (p. 6) is omitted from the abstract.
- A-04, A-07, B-02, B-03: Cannot Evaluate for lack of the SI (reproducibility, other SEM images, phase fractions).
- B-04: a is lowest at S6 (1044 MPa) and V at S3, not "~900 MPa"; a falls 0.0021 A (0.053 %, 3.7 sigma) and rises 0.0027 A (4.8 sigma) at S7; V and c barely change.
- B-06, B-07, B-08, B-11, E-05: the EDX fluorine values (0.11-0.20 against nominal 0.30) are unvalidated (no standards stated; F K/Fe L overlap not confirmed from an opened source; porosity changes with pressure); a follows the size of the change but c and V do not (about 16 times too small in c); no Raman mode tracks xact; the F-in-PrOF idea rests on one sample (S7).
- C-05, C-06, C-08: RRR is flat (3.4-3.7) for S1-S4 and peaks only at S5; the S3 and S6 resistivity traces coincide within 3.5 % (0.09 mOhm cm) from 54 to 285 K although their densities and Tc differ, which needs a statement that they are independent measurements (S2 and S4 agree to 3-7 % below 200 K as well).
- D-02: the two-step ZFC feature is not absent in S4 and S7 (kink near 13 K).
- D-03: the Hc2 slopes (-14.9 and -14.2 T/K) are those of a criterion placed where the curves of all fields merge (about 0.80 of rho(55 K) rather than the stated 0.9); at 50 % the slope is -3.6 T/K; the paper itself disclaims the use of the slope.
- D-09, D-10: S5 leads in Jc only above about 2.3 T; Jc at 0.5 T does not track density (S3 has 40.7 % density and Jc about 320 A/cm2).
- E-04, E-05, E-07: the correlation claimed rests on co-varying single samples; [8] and [31] do not support the density-and-connectivity statement (E-07; the citation error is Minor).
- E-06: the transfer to "other iron-based superconductors" is untestable as written (Unsupported, Minor).
- F-02, F-03, F-05: [6] gives onset Tc 48.3 K at x = 0.30 (the paper writes "~45 K", which matches the magnetic and specific-heat values), the comparison of Jc with [6, 41] holds at order of magnitude only, and [21] and [22] could not be read beyond abstract or record level, and an earlier Sm1111 study that varied the pelletizing pressure and so the density (Ding et al., C-300) is not cited by the paper, so the novelty framing of F-03 and F-04 is not shown to be new.
- Citation form (Cosmetic): ref. [30] names Mezzi as first author while the record lists Kaciulis (Mezzi is a later author); ref. [4] gives 2020, the record 2021; the abstract's "5-6 K" (p. 15) against 4.6 K measured; claim texts "~0.13" for xact of S1-S3 against 0.11-0.13.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Read in full text from arXiv versions: [7] Rotundu (C-011, reports no lattice data), [8] Zhao (C-012, supports lattice contraction, says nothing on density or connectivity), [6] Singh et al., the companion paper (C-010; supports the phase diagram and slopes, optimum 0.3-0.4 with onset Tc 48.3 K at x = 0.30; the pellets were pressed at about 20 MPa), [37] Fujioka (C-015, slopes -8 to -46 T/K, supports "similar steep"), and the Raman references [33]-[35] (C-120 to C-122). Read at abstract or record level only: [21] Dong et al. (C-013, no mention of pelletization pressure in the abstract), [30] Kaciulis/Mezzi et al. (C-014, EDX and XPS used, no fluorine accuracy statement), [38] Maki (C-016, a Pauli-paramagnetism theory; its abstract says nothing on porous networks, so it does not support the statement it is cited for at that level; the full text was not opened). Also read in Phase 7: Ding et al. (C-300), an earlier Sm1111 pelletizing-pressure and density study not cited by the paper. Not opened: the published version of the paper and of [6], [22] beyond its record.

## 7. Methods

Nine topics were examined (05_methods.md). The weak points are design (one sample per pressure, no scatter at fixed pressure), EDX fluorine quantification, the criteria for Hc2 and magnetic Tc, and data availability ("upon request", SI missing). Sound points: the Tc, density and transition-width measurements are internally consistent between figures; the Jc and activation energies are labelled effective and hedged; the Raman and XRD identifications agree with the literature; the paper's own statement of its limits is explicit.

## 8. What would settle the open questions

1. (Smallest set that resolves the Major findings M-1 and M-5.) Two or three independently prepared samples at each of 174, 870, 1044 and 1131 MPa, annealed in the same run, with Tc, transition width, density and Jc as mean and spread; plus a pressure-free control.
2. The ZFC/FC data with the onset rule applied to every curve, and a reconciled Fig. 8a/9b (M-2).
3. A table of Jc at 0.2, 2 and 6 T for all samples with uncertainty, and the raw M-H loops (M-3).
4. U0(H) for all seven samples with a common fitting window, or a restriction of the claim to S5 against S6 (M-3).
5. The Supplementary Information in the preprint: Rietveld tables (ZT2), phase fractions (Fig. Z1), densities and dimensions (ZT3), reproducibility (Fig. Z8) (M-4, A-04).
6. Fluorine content by a validated bulk method and by phase-specific analysis; refinement of F/O occupancy (B-06 to B-08, E-05).
7. Raw rho(T) of S3 and S6 and a statement that they are independent measurements (C-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: relative density maximum at 870 MPa | established |
| C-01: Tc onset 44.2 K, ~5 K above the lowest-pressure sample | established (the gain read from Fig. 5c is 4.6 K) |
| C-02: non-monotonic dependence of the superconducting response on pressure | established as a pattern in this series |
| C-04: narrower transition | established against the lowest-pressure sample (S3 and S6 are as narrow) |
| D-05: favorable effective Jc at high fields | established (1.3-1.4 times the next sample, about 100 A/cm2) |
| D-06: relatively large effective activation energy | established in part (S5 against S6 only) |
| E-01: 870 MPa gives the most favorable overall properties | established in part |
| E-02: deterioration at higher pressure coinciding with larger a, more secondary phase, lower density | established in part (S7 only) |
| E-03: pelletization pressure established as a relevant processing parameter | established in part |

## Appendix A: Verdict for every claim

52 claims: 22 Supported, 22 Partially Supported, 2 Contradicted, 1 Unsupported, 5 Cannot Evaluate. Severities: 0 Critical, 7 Major (C-05, D-01, D-06, D-08, E-01, E-02, E-03), 23 Minor, 22 none. 9 headline claims: 5 Supported (A-06, C-01, C-02, C-04, D-05) and 4 Partially Supported with severity Major (D-06, E-01, E-02, E-03).

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | All pellets were prepared from the same precursor batch, ensuring identical n... | 1 | Supported | none | Medium |
| A-02 | After compaction, the applied pressure was completely released, and no extern... | 1 | Supported | none | High |
| A-03 | Pelletization pressure was therefore treated as the principal intentionally v... | 1 | Partially Supported | Minor | Medium |
| A-04 | to assess sample reproducibility, the measured normalized resistance curves f... | 1 | Cannot Evaluate | Minor | Low |
| A-05 | The relative density of each sample was calculated by normalizing the experim... | 1 | Supported | none | Medium |
| A-06 | The relative density increases rapidly with pelletization pressure, reaching... | 1 | Supported | none | Medium |
| A-07 | Sample S5, prepared at an intermediate pelletization pressure of 870 MPa, exh... | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | The major diffraction reflections are indexed to the tetragonal PrFeAs(O,F) p... | 1 | Supported | none | High |
| B-02 | The PrOF phase remains nearly unchanged over the applied pelletization pressu... | 1 | Cannot Evaluate | Minor | Low |
| B-03 | The FeAs impurity phase exhibits a slight increase with increasing pelletizat... | 1 | Cannot Evaluate | Minor | Low |
| B-04 | the lattice parameter a and unit-cell volume V decrease with increasing pelle... | 2 | Partially Supported | Minor | Medium |
| B-05 | Fluorine substitution for oxygen can produce lattice contraction because of d... | 1 | Supported | none | High |
| B-06 | The actual fluorine-content derived from energy-dispersive X-ray spectroscopy... | 2 | Partially Supported | Minor | Medium |
| B-07 | These observations suggest that, at higher pelletization pressures (> ~1000 M... | 2 | Partially Supported | Minor | Low |
| B-08 | Overall, the correlations among xact, lattice parameters, and phase compositi... | 2 | Partially Supported | Minor | Medium |
| B-09 | Raman spectra show only modest variations in the characteristic vibrational m... | 1 | Supported | none | High |
| B-10 | Three dominant signals are observed in the investigated spectral range at ~16... | 1 | Supported | none | Medium |
| B-11 | the concurrent evolution of the lattice parameters, the EDX-derived average f... | 2 | Partially Supported | Minor | Medium |
| C-01 | with a superconducting onset temperature of 44.2 K, ~5 K higher than that of... | 1 | Supported | none | Medium |
| C-02 | The superconducting response exhibits a non-monotonic dependence on the pelle... | 2 | Supported | none | Medium |
| C-03 | For samples S6 and S7, pelletized at 1044 and 1131 MPa, respectively, Tc decr... | 1 | Supported | none | High |
| C-04 | It also displays a narrower superconducting transition | 1 | Supported | none | Medium |
| C-05 | Thus, the evolution of ΔT provides additional evidence that S5, prepared at 8... | 2 | Partially Supported | Major | Medium |
| C-06 | The RRR increases from S1 toward S5, indicating a change in the normal-state... | 1 | Partially Supported | Minor | High |
| C-07 | The absolute normal-state resistivity exhibits a pronounced but non-monotonic... | 1 | Supported | none | Medium |
| C-08 | Temperature dependence of the electrical resistivity of PrFeAsO0.7F0.3 sample... | 1 | Partially Supported | Minor | Medium |
| D-01 | The magnetic transition temperature increases with pelletization pressure up... | 1 | Contradicted | Major | High |
| D-02 | With increasing pelletization pressure, the two-step feature becomes less pro... | 1 | Partially Supported | Minor | High |
| D-03 | are approximately -14.9 T K−1 for S5 sample and -14.2 T K−1 for S6 sample. | 2 | Partially Supported | Minor | Medium |
| D-04 | Sample S5 exhibits consistently higher … values than S6 over the investigated... | 2 | Supported | none | Medium |
| D-05 | a favorable effective magnetic critical current density at high fields | 2 | Supported | none | Medium |
| D-06 | a relatively large effective thermally activated flux-flow activation energy | 2 | Partially Supported | Major | High |
| D-07 | For S5 sample, two field regimes are observed: at fields up to ~7 T, η1~0.48,... | 2 | Supported | none | Medium |
| D-08 | This is approximately an order of magnitude higher than the values observed f... | 2 | Contradicted | Major | High |
| D-09 | S5, pelletized at 870 MPa, exhibits the most favourable Jc(H) performance ove... | 2 | Partially Supported | Minor | High |
| D-10 | The enhanced effective Jc of S5 coincides with its highest measured relative... | 2 | Partially Supported | Minor | High |
| E-01 | the sample pelletized at 870 MPa exhibits the most favorable overall supercon... | 2 | Partially Supported | Major | Medium |
| E-02 | At higher pelletization pressures, the superconducting response deteriorates,... | 2 | Partially Supported | Major | Medium |
| E-03 | These findings establish the pelletization pressure as a relevant processing... | 2 | Partially Supported | Major | Medium |
| E-04 | The present results consequently establish a processing–structure–composition... | 2 | Partially Supported | Minor | Medium |
| E-05 | the observed correlations suggest that increased fluorine incorporation into... | 2 | Partially Supported | Minor | Medium |
| E-06 | with potential relevance to the processing of other iron-based superconductor... | 1 | Unsupported | Minor | High |
| E-07 | The correspondence between the maximum relative density for the sample S5 pro... | 2 | Partially Supported | Minor | Medium |
| F-01 | The discovery of superconductivity at 26 K in fluorine-doped LaFeAsO [1] esta... | 1 | Supported | none | High |
| F-02 | Recent investigations of PrFeAsO1-xFx over a wide fluorine concentration rang... | 1 | Partially Supported | Minor | Medium |
| F-03 | A distinct approach is to apply pressure only during room-temperature pelleti... | 1 | Cannot Evaluate | Minor | Low |
| F-04 | their results do not directly establish how room-temperature pelletization pr... | 2 | Supported | none | Medium |
| F-05 | is comparable to previously reported values for PrFeAsO0.7F0.3 [6, 41] | 1 | Partially Supported | Minor | Medium |
| F-06 | Similar steep upper-critical-field slopes have also been reported for F doped... | 1 | Supported | none | Medium |
| F-07 | These values are considerably larger than the previously reported slope magni... | 1 | Supported | none | Medium |
| F-08 | A similar result has been observed for high pressure synthesis F-doped Sm1111... | 1 | Supported | none | Medium |
| F-09 | EDX analysis has previously been employed for compositional characterization... | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bean 1964, Rev. Mod. Phys. 36, 31 | abstract | confirmed |
| C-002 | Iida, Hanisch, Yamamoto 2020, Supercond. Sci. Technol. 33, 043001 (grain boundaries) | full_text | confirmed |
| C-003 | Hunte et al. 2008, Nature 453, 903 (Hc2 criteria) | full_text | confirmed |
| C-004 | Newbury and Ritchie 2013, Scanning 35, 141 (SEM/EDS accuracy) | abstract | confirmed |
| C-005 | Toby 2006, Powder Diffr. 21, 67 (Rietveld R factors) | abstract | confirmed |
| C-006 | Palstra et al. 1988, Phys. Rev. Lett. 61, 1662 (Arrhenius law) | abstract | confirmed |
| C-010 | [6] Singh et al. 2026, J. Alloys Compd. 1072, 188942 (arXiv:2602.07481) | full_text | confirmed |
| C-011 | [7] Rotundu et al. 2009, Phys. Rev. B 80, 144517 | full_text | confirmed |
| C-012 | [8] Zhao et al. 2008, Phys. Rev. B 78, 132504 | full_text | confirmed |
| C-013 | [21] Dong, Xu, Ma 2024, Natl. Sci. Rev. 11, nwae122 | abstract | confirmed |
| C-014 | [30] Kaciulis, Mezzi et al. 2010, Surf. Interface Anal. 42, 692 (cited as "Mezzi et al.") | abstract | corrected |
| C-015 | [37] Fujioka et al. 2014, Appl. Phys. Lett. 105, 102602 | full_text | confirmed |
| C-016 | [38] Maki 1966, Phys. Rev. 148, 362 | abstract | confirmed |
| C-020 | Kimber et al. 2008, Phys. Rev. B 78, 140503 (thermal expansion of PrFeAsO) | full_text | confirmed |
| C-050 | Kang et al. 2019, Prog. Supercond. Cryog. 21(2), 40 (MgB2 compaction) | abstract | confirmed |
| C-051 | [20] Azam et al. 2025, Cryogenics 150, 104125 | abstract | confirmed |
| C-120 | [33] Hadjiev et al. 2008, Phys. Rev. B 77, 220505 (arXiv:0804.2285) | full_text | confirmed |
| C-121 | [34] Marini et al. 2008, EPL 84, 67013 | full_text | confirmed |
| C-122 | [35] Zhang et al. 2010, J. Am. Chem. Soc. 132, 15223 | full_text | confirmed |
| C-140 | Ren et al. 2008, arXiv:0803.4283 (52 K Pr1111) | full_text | confirmed |
| C-180 | [31] Bhoi, Mandal, Choudhury 2008, Physica C 468, 2275 | full_text | confirmed |
| C-200 | [1] Kamihara et al. 2008, J. Am. Chem. Soc. 130, 3296 | abstract | confirmed |
| C-201 | [41] Meena et al. 2014, J. Supercond. Nov. Magn. 27, 687 | full_text | confirmed |
| C-202 | [16] Azam et al. 2025, Ceram. Int. 51, 13734 | full_text | confirmed |
| C-203 | [22] Marconi, Lung, Pop 2013, J. Alloys Compd. 579, 355 | metadata | unverified |
| C-204 | [29] Bhoi et al. 2011, Physica C 471, 258 | full_text | confirmed |
| C-205 | [23] Singh et al. 2025, Cryogenics 147, 104028 (arXiv:2501.06516) | abstract | confirmed |
| C-300 | Ding et al. 2011, arXiv:1110.4532 (pelletizing pressure and density, Sm1111; not cited by the paper) | full_text | confirmed |

28 sources: 26 confirmed, 1 corrected, 0 removed, 1 unverified. Access: 16 full text, 11 abstract, 1 metadata only. The unverified source is C-203 ([22], record only: the publisher withheld the abstract); statements resting on it are F-03 (Cannot Evaluate) and the novelty framing in Appendix C. Confirmed means the source was opened and supports what the review says of it (for abstract-level sources, only what the abstract shows). C-014 is marked corrected because the paper's reference list prints the wrong first author; the review uses the record's. Several full texts are arXiv versions; the journal versions were not opened.

## Appendix C: Limits of this review

- The Supplementary Information (Tables ZT1-ZT3, Figs. Z1-Z14) was not supplied: it is not in the arXiv files and the publisher page could not be reached. Claims that rest on it (A-04, A-07, B-02, B-03) are Cannot Evaluate, and the phase-fraction part of E-02 is unassessed.
- The published version of the paper (J. Alloys Compd. 1087, 192424) was not read; differences from v1 are unknown.
- Figure readings are made from the PDF images with the reading uncertainties given in the claim blocks; raw data are not available.
- Several sources were read at abstract or record level only (see Appendix B), or as arXiv versions rather than the journal versions. The F K/Fe L line overlap in EDX could not be confirmed from an opened source.
- The novelty framing ("A distinct approach...", F-03, F-04) was tested only by a limited search. Phase 7 found an earlier Sm1111 study in which the pelletizing pressure set the density (Ding et al., C-300) that the paper does not cite, so absence of earlier work is not shown; [21] and [22] were not read beyond abstract or record level.
