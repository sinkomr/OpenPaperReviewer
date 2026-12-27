# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: scanning electron microscopy of grain size and spacing; arc/RF melting and annealing; dc magnetization M(T) and M(H) (SQUID); ac susceptibility of a granular superconductor; four-terminal (assumed) magnetoresistance R(T,H,angle); I(V) curves with a voltage criterion for Ic(H,T); Hall-sensor calibration of the applied field; interference (Fraunhofer-type) analysis of Ic(H); an effective-medium model (Ref. [23]) and standard Ginzburg-Landau/London estimates of xi, lambda and kappa. Ad hoc items were written for the techniques that carry a headline claim: the Ic(H) interference analysis, ac susceptibility of granular samples, the I(V) criterion, M(H) loop critical fields, the microstructure statistics and the Hall-sensor field calibration. None was written for arc/RF melting, which carries no headline claim of its own.

### From the core cards

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat (extraction of Tc, TcJ, Hc values, Ic, the Ic(H) fit)? | C-AVAILABILITY 2 | pp. 10-24, 29-33 |
| P-3 | Does each reported quantity (Tc, TcJ, Hc1, Hc2, Hc1J, Hc2J, Ic, Jc, xi, lambda, kappa, period) carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | abstract; pp. 13-24, 32-33 |
| P-4 | Are uncertainties carried into derived quantities (xi, kappa, E_J, <a>, <d>)? | C-UNCERTAINTY 2 | pp. 17-19, 26-27, 32-33 |
| P-5 | Is the calibration of each instrument described (Hall sensor, magnet residual field, SQUID, ac coil, current source)? | C-UNCERTAINTY 3 | pp. 10-12, 20, 23-24 |
| P-6 | Is there a comparison in which the claimed effect should be absent (second sample, other composition, other temperature, field orientation, a measurement without the interference feature)? | C-CONTROLS 1 | pp. 21, 29-33 |
| P-7 | Is every ordinary alternative to the interference interpretation tested by a measurement and not argued only? | C-CONTROLS 3 | pp. 29-33 |
| P-8 | Is each step between raw data and plotted or quoted result (background subtraction, definition of onset, normalisation of chi', fitting) described? | C-PROCESSING 1 | pp. 8-24, 31-33 |
| P-9 | Is raw data shown or available for the key results (the Ic(H) points, I(V) families)? | C-PROCESSING 2 | pp. 23-24, 31-33 |
| P-10 | Do the features a claim rests on (the oscillations) survive reasonable changes in processing (criterion voltage, binning, exponent in the fit)? | C-PROCESSING 3 | pp. 31-33 |
| P-11 | For each tier-3 claim (interference; "unprecedented") is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | pp. 25, 31-33 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | abstract |
| P-13 | Does each conclusion correspond to a specific result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract; pp. 33-34 |
| P-14 | Does any quoted value lie beyond established limits (Nb xi, lambda, kappa, Hc2, Jc, resistivity of the superconducting state) and is that accounted for? | C-EVIDENCE 4 | pp. 17-19, 21-24 |
| P-15 | Does each quantity have one value in abstract, text, figures and captions (Tc(0), TcJ, sample labels, grain size, Hc values, Ic)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can the derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | Eqs. 5, 8-10, 13-14, 17-18, 20, 26, 32-37, 56-62 |
| P-17 | Does each figure show what the text says, with labelled axes, units and scales? | C-CONSISTENCY 3 | Figs 3-6, 9, 12-13, 16-18 |
| P-18 | Where two figures or panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs 9/12/13, 17/18, 14/15 |
| P-19 | Is the number of independent samples behind each result stated and enough? | C-STATISTICS 1 | whole paper |
| P-20 | Are conclusions based on effect sizes with uncertainties, not only on a visual impression? | C-STATISTICS 2 | pp. 31-33 |
| P-21 | Are the choices that affect the result (which curves to show, which field range, exponent in the fit, which sample) fixed in advance or disclosed? | C-STATISTICS 3 | pp. 23-24, 31-33 |
| P-22 | Is the scatter in the data what the measurement should give (not smaller than noise allows, not larger than error bars)? | C-STATISTICS 4 | Figs 11, 14-18 |

Dropped core-card item: C-CONTROLS 2 (randomisation and blinding), which does not apply to a single-sample physical measurement. Whether the analysis was fixed in advance is asked under P-21.

### Ad hoc items

| Id | Question | Technique | Benchmark | Where |
|---|---|---|---|---|
| P-23 | When an Ic(H) period is attributed to flux quantisation in a grain network, is the period compared with a loop area obtained independently from the structure (dH = Phi0 / area), and does the period scale with field orientation, temperature and junction size as that picture requires? | interference analysis of Ic(H) | J. Rosenblatt, P. Peyral, A. Raboutou, AIP Conf. Proc. 58, 273 (1980), doi:10.1063/1.32153 (abstract only opened); Rosenblatt, Rev. Phys. Appl. 9, 217 (1974), doi:10.1051/rphysap:0197400901021700 (abstract only opened). Judgement of what an expert expects is unverified beyond those abstracts | pp. 31-33 |
| P-24 | For a granular sample, is the intergranular transition TcJ in chi(T) defined by a stated criterion, and shown to depend on the ac amplitude and frequency as an intergranular response does (here h_exc = 5 Oe exceeds the 1 to 5 Oe dc fields)? | ac susceptibility | F. M. Araujo-Moreira, W. A. Ortiz, O. F. de Lima, J. Appl. Phys. 80, 3390 (1996), doi:10.1063/1.363204 (abstract only opened) | pp. 10-12, 26-28 |
| P-25 | Is the Ic criterion stated as an electric field (voltage per tap spacing), are tap spacing, noise and baseline offset given, and is self-heating at 0.1 to 0.2 A excluded? | I(V) critical current | Standard Ic criteria for superconducting wire, such as IEC 61788-3 (not opened). Unverified judgement | pp. 23-24 |
| P-26 | Are Hc1/Hc2-type fields from M(H) loops extracted by a stated criterion after demagnetisation and background correction, and is the intergranular penetration (critical-state) field distinguished from a lower critical field? | M(H) loops | D. X. Chen, R. B. Goldfarb, J. Appl. Phys. 66, 2489 (1989), doi:10.1063/1.344261 (record only). Unverified judgement | pp. 14-17 |
| P-27 | Are grain size and spacing quantified by a stated procedure (number of grains, field of view, scale bars) and shown in this paper? | SEM microstructure | the paper's own earlier SEM statistics, arXiv:2309.06385 (Ref. [16]), opened in Phase 4 | pp. 4-6, 32-33 |
| P-28 | Is the residual field of the superconducting magnet and the Hall-sensor calibration documented against a reference at the 1 to 20 Oe level, and how is the field known during current sweeps with the sensor in series? | Hall-sensor field calibration | Quantum Design application notes on low-field use of PPMS magnets (not opened). Unverified judgement | p. 20 |

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` (Crossref and arXiv records) and by Crossref and OpenAlex searches for references with no identifier. "Not checked" means no way to look the record up (books, proceedings, web pages). Priority follows the rule in the phase file.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Onnes, Leiden Commun. 120b, 124c (1911); 159 (1922) | source of a number: Tc(Nb bulk) = (9.25 +/- 2.02) K, and of "since the discovery of superconductivity" | pp. 1, 3, 30 | not checked (Leiden Communications not in Crossref); whether the 1911/1922 communications report Nb is unverified | not checked | medium |
| [16] de Almeida, Aguiar, Passos, J. Electr. Electron. Eng. 3(2), 1-10 (2024), doi:10.33140/JEEE | source of every structural result (SEM images, d_m, D_m, rho) and of the preparation route | pp. 1, 4-6, 24, 32-33 | partial: the DOI given is a journal prefix, not a work. Crossref lists the same title as an SSRN preprint (doi:10.2139/ssrn.4797006, 2024); OpenAlex links it to arXiv:2309.06385, whose title and author list match. Journal record itself not seen | none found | high |
| [23] Rosenblatt et al., Inhomogeneous Superconductors 1979, AIP Conf. Proc. 58, 33 (1980), with (a) to (f) | theoretical basis (Eqs. 38-46, lambda_c, Ic(H) form) | pp. 1, 26-34 | (c) doi:10.1051/rphysap:0197400901021700 matches; (a) doi:10.1016/0375-9601(70)90698-5 matches; (b) doi:10.1016/0038-1098(72)90024-5 found; (e) doi:10.1063/1.32153 matches; (f) doi:10.1016/0921-4526(88)90073-7 matches; the main entry (AIP Conf. Proc. 58, 33) and (d) not found by search | none found | high |
| [34] H. H. Wen et al., Phys. Rev. Lett. 82, 410 (1999) | one of two supports for the Josephson explanation of a double transition (HTSC); also the sole citation for the "Exponential State Model Critical (MEEC)" | pp. 8, 27 | matches (doi:10.1103/PhysRevLett.82.410, Wen, Yang, Zhao, Ni, 1999) | none found | medium; deep-dive done because of the MEEC citation |
| [35] de Lima et al., Europhys. Lett. 51, 174 (2000) | second support for the same explanation | p. 8 | matches (doi:10.1209/epl/i2000-00528-3) | none found | medium |
| [36] Deutscher and de Gennes, in Superconductivity (ed. Parks), 1969 | source of v_F, of the xi(T) relation, of "two peaks - two drops", of rho(superconductor) | pp. 8, 15, 17, 21 | not checked (book chapter) | not checked | medium |
| [38] Lynton, Superconductivity (Methuen, 1969); [39] Blatter et al., Rev. Mod. Phys. 66, 1125 (1994) | source of Table 2 (lambda0) | p. 19 | [39] matches (doi:10.1103/revmodphys.66.1125); [38] not checked | none found for [39] | medium |
| [42] Larrimore, "Low Temperature Resistivity", sccs.swarthmore.edu | source of rho_Cu = 2.12e-9 ohm cm (temperature not stated) | p. 22 | not checked (URL incomplete) | not checked | medium |
| [41] Maxwell, Treatise (1873); [43] Kittel | basis of the mixing rule (Eq. 21); Debye-law statement | pp. 22-23 | not checked (books) | not checked | medium |
| [44] Lawrence and Doniach, Proc. 12th Int. Conf. Low Temp. Phys. (1971) | cited for the Hamiltonian of Eq. 27 | p. 26 | not found by search (proceedings) | not checked | medium |
| [45] Chen and Goldfarb, J. Appl. Phys. 66, 2489 (1989); [46] Araujo-Moreira et al., J. Appl. Phys. 80, 3390 (1996) | critical-state background for the chi discussion | p. 27 | both match | none found | medium |
| [47] Bean and Livingston, Phys. Rev. Lett. 12, 14 (1964) | cited for "The Bean Model [47]" | p. 27 | record matches the work cited, but the work is "Surface Barrier in Type-II Superconductors" | none found | medium; deep-dive done |
| [18] Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | cited for intrinsic granularity and the intrinsic Josephson effect in layered perovskites | p. 3 | record matches the cited work (doi:10.1016/j.ijhydene.2012.09.141), which is titled "Mixed ionic electronic conducting perovskite anode for direct carbon fuel cells"; mismatch with the use | none found | medium; deep-dive done because of the mismatch |
| [21] Itzler et al., Phys. Rev. B 49, 6815 (1994) | background on network susceptibility; "show an evolution of the response with the applied magnetic field" | p. 3 | matches | none found | low |
| [24] Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977); [14] Fihey et al., J. Mater. Sci. 11, 2307 (1976); [25]-[26] | source of Cu-Nb solubility and microstructure numbers | pp. 4-5, 19 | [24] and [14] match; [25], [26] not found (search rate-limited) | none found | low (numbers used only as background) |
| [13], [15] | phase diagram sources (books) | pp. 3-5 | not checked | not checked | low |

Background references, low priority. Records that match: [3] (doi:10.1103/PhysRevLett.120.247001), [4] (doi:10.1103/PhysRevB.96.020506), [5] (arXiv:cond-mat/0306639), [6] (doi:10.1016/j.physc.2016.04.001), [7] (doi:10.1038/ncomms6731), [8] (doi:10.1142/9789812705556_0065), [11] (doi:10.1038/nmat4302), [17] (doi:10.1007/BF01303701), [20] (doi:10.1103/physrevlett.83.5102). Not bibliographic works: [9] (a conference talk), [10] (a news item), [12] (a newsletter item). Not checked: [2], [19] (not looked up), [22] (a thesis, not cited in the text), [27]-[33], [37], [40]. Refs [3] to [8], [11] to [12] concern nanostructured or Fe-based superconductors and Cu/Nb thin films; none is used for a numerical result.

### Incomplete or placeholder citations in the text

- "Ref. [XX]" (pp. 13, 29-31) used for the Cu20wt%Nb H x T diagram and for the Ic(H) oscillation figure; no entry exists.
- "Shown in Ref. [18]" in the captions of the SEM images (pp. 4-6): [18] is a fuel-cell paper; the SEM work is [16]. No image appears.
- "figure 26", "figure 19", "graph 25", "graph 15", "the graphic of the 5 and 6": no such figure exists in the PDF (it has 18).
- [16] gives only a journal prefix as DOI.
- [22] is in the list but is not cited in the text; [34] is cited for the exponential critical-state model (p. 27), which is the subject of [46].
- "see for example ... ??in the references [36] [40]" (p. 21): a leftover marker.

### Relevant work not cited

- J. Rosenblatt, P. Peyral and A. Raboutou, AIP Conf. Proc. 58, 273 (1980), is cited as [23(e)] but the paper does not compare its own Ic(H) result with it. Its abstract states that critical currents of an assembly of about 10^6 Josephson-linked grains were measured as a function of field and compared with a random-orientation model, with the critical-current peak at H = 0 reproduced. The paper's "unprecedented" statement (p. 25) calls for that comparison. This source was opened at abstract level in this run.
- C. P. Bean, "Magnetization of hard superconductors", Phys. Rev. Lett. 8, 250 (1962), is the original of the critical-state model that the paper attributes to Ref. [47]. Cited from recall; not opened; unverified.
