# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

All seven core cards apply (the paper reports measured and fitted quantities, so C-UNCERTAINTY and C-PROCESSING apply). No card item was dropped. C-CONTROLS item 2 (blinding, randomization) is kept but is rarely addressed in µSR papers; its absence is noted, not weighed.

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the µSR data behind Figs. 2–8 and Table I available, with an identifier? | C-AVAILABILITY 1 | whole paper; ISIS proposals RB2510553, XB2590019 (p. 11) |
| P-2 | Is the fitting (WiMDA settings, constraints, fixed parameters) and the MEOWN calculation available or described well enough to repeat? | C-AVAILABILITY 2 | pp. 3, 7, 8–9; Ref. [35] code "protected by a copyright agreement" |
| P-3 | Do the fitted amplitudes, rates, Abg, Hloc, τc, ν and dipolar fields carry uncertainties? | C-UNCERTAINTY 1 | Figs. 3, 6–8; Table I; p. 9 |
| P-4 | Are uncertainties carried into derived quantities (A1/A2, Hloc, τc, ν, dipolar fields from moments with their own errors)? | C-UNCERTAINTY 2 | Fig. 4; Table I; p. 9 |
| P-5 | Is calibration described (α, background, instrument time resolution)? | C-UNCERTAINTY 3 | p. 3 |
| P-6 | Is there a control in which the claimed inhomogeneity signatures should be absent, analysed the same way? (The Gd compound is offered as one; is it analysed with the same model?) | C-CONTROLS 1 | pp. 3–5 |
| P-7 | Were analysis choices fixed before seeing the data, or blinded? | C-CONTROLS 2 | whole paper |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement: multiple muon sites; paramagnetic Ho3+ single-ion fluctuations; fit degeneracy; static fields too large to decouple at 3 kG; fields beyond the ISIS frequency cutoff; impurity phases? | C-CONTROLS 3 | pp. 3–11 |
| P-9 | Is every step from raw spectra to plotted parameters described (binning, first good bin, fit windows, fixed/free parameters, Abg)? | C-PROCESSING 1 | pp. 3–7 |
| P-10 | Are raw spectra shown for the results that carry the headline? | C-PROCESSING 2 | Figs. 2, 5, 8 |
| P-11 | Do the features (two components, A1/A2 behaviour, λ2 decoupling, 46 K anomaly) survive other reasonable fit models? | C-PROCESSING 3 | Figs. 3, 4, 6, 7 |
| P-12 | Does the evidence match the claimed strength ("confirm", "establish", "perfect match", "excellent quantitative agreement")? Tier-3 items: none registered at tier 3 except as noted in Phase 2. | C-EVIDENCE 1 | abstract, pp. 5, 9, 11 |
| P-13 | Is there a second, independent kind of measurement for each headline claim (beyond µSR)? | C-EVIDENCE 2 | headline claims |
| P-14 | Does each abstract/conclusion statement match a result in the body at the same strength? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-15 | Does any value lie beyond an established limit (e.g. fitted parameters that cannot reproduce the plotted rates; field scales inconsistent with observed relaxation)? | C-EVIDENCE 4 | Table I, Fig. 7, p. 9 |
| P-16 | Are the same samples, values and temperatures given consistently (TN values, Abg, figure numbering, site multiplicities vs expected ratios)? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can derived numbers be recomputed (ν = 1/τc; λ(0) from Eq. 4 and Table I; field-to-frequency conversions)? | C-CONSISTENCY 2 | Table I, Eq. 4, Fig. 7, p. 9 |
| P-18 | Does each figure show what the text says (figure numbers, axis labels, "2 K" labels, basin plots)? | C-CONSISTENCY 3 | Figs. 2–9 |
| P-19 | Do panels presented as separate data show different data? | C-CONSISTENCY 4 | Fig. 9 (b)/(c), (e)/(f) |
| P-20 | How many independent samples per compound, and is the unit stated? | C-STATISTICS 1 | p. 2 |
| P-21 | Are conclusions based on effect sizes with uncertainties (e.g. A1/A2 deviation from 2:1, the 46 K anomaly)? | C-STATISTICS 2 | Figs. 3b, 4 |
| P-22 | Are all temperatures/fields measured shown, and how were the "selected temperatures" chosen? | C-STATISTICS 3 | Figs. 2, 5, 8 |
| P-23 | Is the scatter of fitted parameters consistent with their error bars? | C-STATISTICS 4 | Figs. 3a, 6, 8b |

### Techniques and ad hoc items

Techniques the paper uses: (1) ZF and LF µSR on polycrystalline magnets at a pulsed source (headline); (2) Redfield analysis of LF-dependent relaxation (headline); (3) machine-learning-assisted muon-site and dipolar-field calculation, MEOWN (headline); (4) results imported from neutron powder diffraction [18, 20] (supporting); (5) solid-state synthesis (not shown). Ad hoc items were written for (1)–(3). None for (4) and (5): the paper presents no data from them.

| Id | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | In a polycrystal with static order, about 2/3 of the asymmetry dephases in the local field and 1/3 (the tail) relaxes only through dynamics. Does the analysis say which fitted component is the tail, so that a component's shape is read as static or dynamic correctly? | ad hoc (µSR) | Blundell, Contemp. Phys. 40, 175 (1999), arXiv:cond-mat/0207699 (C-001) | Figs. 3, 4; pp. 3–5 |
| P-25 | Before residual LF relaxation is read as dynamics, does the applied LF reach many times the static field width Δ/γµ? | ad hoc (µSR) | C-001 (LF modifies the Kubo-Toyabe function; large BL in units of Δ/γµ needed) | Figs. 5–8; pp. 5–7 |
| P-26 | At a pulsed source, precession above a cutoff set by the pulse width is not observable. Is the absence of oscillation shown to be diagnostic, given the expected fields? | ad hoc (µSR) | C-001 (pulse width "leads to an upper limit on precession frequencies") | p. 3; Conclusion |
| P-27 | Is the Redfield (motional-narrowing) form used only where γµHlocτc ≪ 1, and do the fitted Hloc and τc reproduce the plotted rates? | ad hoc (Redfield) | C-001 (fast fluctuation gives exponential relaxation, motional narrowing); Eq. (4) of the paper itself | Table I, Fig. 7 |
| P-28 | Are multi-component fits shown to be unique: same model tried on both compounds, goodness of fit, covariance between amplitudes and rates? | ad hoc (µSR) | unverified judgement (no benchmark source opened) | Figs. 3, 6, 8; p. 8 |
| P-29 | Is the muon-site method validated against DFT+µ or known sites for this structure type, with inputs (crystal structure, magnetic structure, moments) stated? | ad hoc (muon sites) | Pandey et al., arXiv:2609.17063 (C-004): DFT+µ is called "the goldstandard first-principles approach" | pp. 8–9; Fig. 9 |
| P-30 | Are computed static dipolar fields compared with a measured static quantity (precession frequency, static width, lost asymmetry), and not with a fitted fluctuating rms field? | ad hoc (muon sites) | none needed: logic of comparing like with like | p. 9; p. 11 |

## Part B: Reference triage

Records were checked with `verify_citations.py` on 42 references to which an identifier could be assigned (identifiers found by Crossref bibliographic search; the paper's reference list prints none). Notices: none reported for any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Basu et al., PRB 102, 020409 (2020), doi:10.1103/PhysRevB.102.020409 | Source of TN1 ≈ 50 K, of K1 and K2 and their coexistence, of the moments used in the dipolar sums; main outside support for "phase coexistence" | pp. 1, 3, 5, 8, 9 | matches | none | high |
| [35] Pandey et al., arXiv:2609.17063 (2026) | Basis of the MEOWN method behind a headline claim | pp. 2, 8, 10 | matches (v2, 9 Dec 2026, read) | none | high |
| [36] Slichter, Principles of Magnetic Resonance, 3rd ed. (Springer 1990) | Theoretical basis of Eq. (4) | p. 7 | not checked (book, no identifier printed) | n/a | medium (standard textbook form; checked against the paper's own data instead) |
| [21] Doi & Hinatsu, J. Mater. Chem. 12, 1792 (2002), doi:10.1039/b111504a | Synthesis method; TN of Gd compound | pp. 2, 4 | matches | none | medium |
| [20] Kushwaha et al., PRB 109, 224418 (2024), doi:10.1103/PhysRevB.109.224418 | Ho compound "unique in its family" (spin-driven FE, two phases); background on K2 | pp. 1, 10 | matches | none | medium |
| [22] Kumar et al., ACS Appl. Energy Mater. (2026), doi:10.1021/acsaem.6c00366 | Magnetocaloric response of Ho, Tb, Gd "very similar"; supports the claim that Gd isotropy is not the whole story | p. 10 | matches | none | medium |
| [37] Jeevan et al., PRB 84, 184405 (2011), doi:10.1103/PhysRevB.84.184405 | Precedent for amplitude redistribution between components | p. 8 | matches | none | medium |
| [38] Gill et al., PRB 106, 224410 (2022), doi:10.1103/PhysRevB.106.224410 | Same as [37] | p. 8 | matches | none | low (one of two supports for a methodological remark) |
| [41] Zorko et al., Nat. Commun. 5, 3222 (2014), doi:10.1038/ncomms4222 | Comparison: frustration-induced nanoscale inhomogeneity | p. 11 | matches | none | medium |
| [31] Giblin et al., NIM A 751, 70 (2014); [32] Lord et al., RSI 82 (2011); [34] Pratt, Physica B 289, 710 (2000) | Instruments and software | pp. 2–3 | matches | none | low |
| [42]–[46] µSR/multiferroic d–f studies | Background for the novelty statement "not reported in any d-f coupled magnetic systems" | p. 11 | matches | none | low |
| [16], [24]–[27], [15], [17], [19], [23] | Background on the Ba3LnRu2O9 family | pp. 1–2 | matches ([15] doi:10.1039/b105134m found by search) | none | low |

Background references, low priority, records checked: [1]–[14], [28], [33], [39], [40]. All match. [4] Trier et al. (Nat. Rev. Mater. 7, 258) is flagged by the script as a year mismatch: Crossref gives 2021 (online publication), the paper gives 2022 (volume year); this is not an error. [29] Blundell et al., Muon Spectroscopy: An Introduction (OUP 2021) and [30] Yaouanc and Dalmas de Réotier (OUP 2011) are books cited without identifiers: not checked. [47], [48] are ISIS proposal records without identifiers: not checked.

### Incomplete or placeholder citations

- [35] is cited with "the code and software are protected by a copyright agreement (SW-2026023675, Copyright Office, Govt. of India)": a statement of restricted access, not a placeholder.
- [6] Han et al., Nature Communications (2026): no volume or article number printed (record exists, doi:10.1038/s41467-026-69544-4).
- [22] ACS Applied Energy Materials (2026): no volume or page printed (record exists).
- No "[ref]" placeholders or citations without list entries were found.

### Relevant work not cited

- Hayano et al., Phys. Rev. B 20, 850 (1979), the standard treatment of zero- and longitudinal-field relaxation for static and dynamic field distributions (dynamic Kubo-Toyabe). A reader would expect it because the paper's central inference (incomplete LF decoupling implies dynamics) is exactly what this work defines. It is cited inside C-001, which was opened; the 1979 paper itself was not opened (unverified).
- The paper does not cite any DFT+µ study for muon sites in Ba3LnRu2O9 or related 6H perovskites, nor a benchmark of MEOWN independent of this paper (see Phase 4, ref 35).
