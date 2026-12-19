# Phase 1: Checklist and reference triage

## Part A: Checklist

Standard review: no user concerns, so no `user` items.

Techniques the paper uses: (T1) optical-pump THz-drive third-harmonic generation with electro-optic sampling and bandpass filtering; (T2) estimating photoexcited carrier density from pump fluence; (T3) assigning a spectroscopic feature to a quasiparticle (excitons) from delay, drive-field and density dependence; (T4) Fourier analysis and power-law fitting. Ad hoc items were written for T1, T2 and T3 (the three the headline depends on). T4 is covered by the core cards C-PROCESSING and C-STATISTICS.

Items dropped as plainly not applicable: C-CONTROLS item 2 (randomization and blinding: the measurements are physical scans of delay, field and fluence on one wafer, not allocations). All other core items are kept.

### Core cards

| Item | Card | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY.1 | Are the data behind Figs. 2 to 4 available, and where? | whole paper |
| P-2 | C-AVAILABILITY.2 | Is the analysis (separation of the two THG components, integration, fits) described well enough to repeat? | Figs. 2 to 4 |
| P-3 | C-UNCERTAINTY.1 | Does each reported quantity (exponent 2.9, densities, peak fluence, spectral positions) carry an uncertainty and a stated way of obtaining it? | p. 3 to p. 4 |
| P-4 | C-UNCERTAINTY.2 | Are uncertainties carried into the densities and the comparison with the Mott density? | p. 4 |
| P-5 | C-UNCERTAINTY.3 | Are the calibrations of drive field, pump fluence, detector response and spectral filters described? | p. 2, Fig. 1b |
| P-6 | C-CONTROLS.1 | Is there a comparison in which the claimed excitonic response should be absent, and is it shown absent there? | claims on excitons |
| P-7 | C-CONTROLS.3 | Is each ordinary alternative to the excitonic reading (cooled free carriers, plasma screening and reabsorption of the drive and of the 3f emission, equilibrium partial ionization, surface or trapped-carrier effects) tested by a measurement? | Sec. on excitonic THG, Mott crossover |
| P-8 | C-PROCESSING.1 | Is each step from raw traces to integrated I_3f described (windows, filtering, normalization, Fourier analysis)? | Figs. 2 to 4 |
| P-9 | C-PROCESSING.2 | Are unprocessed traces shown alongside the processed values for the headline results? | Figs. 1 to 4 |
| P-10 | C-PROCESSING.3 | Do the features (separation of (3f)_P and (3f)_E, the maximum at 12.4 uJ/cm2) survive other window and integration choices? | Figs. 3, 4 |
| P-11 | C-EVIDENCE.1 | Is the evidence for the tier-3 claims (transient excitons at room temperature, nonthermal) strong enough to exclude ordinary explanations? | H1 to H3 |
| P-12 | C-EVIDENCE.2 | Does more than one independent kind of measurement support the excitonic assignment? | H1, H2 |
| P-13 | C-EVIDENCE.3 | Does each abstract and conclusion statement correspond to a result in the body, stated no more strongly? | Abstract, Conclusion |
| P-14 | C-EVIDENCE.4 | Does any quoted value lie beyond an established limit or beyond what others report (densities, Mott density, formation times)? | p. 4 |
| P-15 | C-CONSISTENCY.1 | Does each quantity have the same value everywhere (perturbative or not, 8 ps, 30 ps, delays 37.4 and 38.7 ps)? | whole paper |
| P-16 | C-CONSISTENCY.2 | Can the derived numbers (170 K, n at 12.4 and 120 uJ/cm2, exponent) be recomputed? | pp. 1, 3, 4 |
| P-17 | C-CONSISTENCY.3 | Do the figures show what the text says, with labelled axes and units? | Figs. 1 to 4 |
| P-18 | C-CONSISTENCY.4 | Where panels are presented as separate measurements (Fig. 1c-e vs Fig. 4, Fig. 3b vs Fig. 4, Fig. 2a vs 2b), do they show different data? | Figs. 1 to 4 |
| P-19 | C-STATISTICS.1 | How many independent samples, scans and spots stand behind each result? | Figs. 2 to 4 |
| P-20 | C-STATISTICS.2 | Are conclusions based on effect sizes with uncertainties (exponent, peak position) and not on visual impression? | Figs. 2 to 4 |
| P-21 | C-STATISTICS.3 | Are the choices that affect the result (which delays, which fluences, which traces are shown) disclosed? | Figs. 1 to 4 |
| P-22 | C-STATISTICS.4 | Does the scatter fit the measurement (plasma points in Fig. 3b scatter about +-15%; exciton points in Fig. 2b)? | Figs. 2, 3 |

### Ad hoc items

| Item | Technique | Question | Benchmark | Status |
|---|---|---|---|---|
| P-23 | T1 | Is the field scaling of the 3f intensity compared with the perturbative law I_3f proportional to I_f^3, and is "perturbative or nonperturbative" used consistently? | C-001 (Zhu et al., PRL 134, 196503, Fig. 3 caption: dashed line "perturbative power-law dependence I_3f proportional to I_f^3"; I_f^2.3 called nonperturbative) | opened, full text |
| P-24 | T1 | Is the drive field that acts on the photoexcited layer the same at all pump fluences, or does absorption by the plasma change it? | C-001 (Fig. 4 and its caption: with pump fluence the drive-frequency peak "drops concomitantly with the broadening of the emission spectrum") | opened, full text |
| P-25 | T1 | Is the "plasma THG" a harmonic process, or a broadband response to the sudden change of conductivity, and is it distinguished from the filtered 3f window? | C-001 (text: "sudden absorption by the electron-hole plasma ... corresponds to a broadband THz emission") | opened, full text |
| P-26 | T2 | Is the photoexcited density derived from stated reflectivity, absorption coefficient, depth profile and spot sizes, and is the sample thin enough for a uniform density? | C-002 ("n is determined from the excitation pulse energy flux and the absorption coefficient"; 22 um sample thinner than the penetration depth so "density was distributed almost uniformly") | opened, full text |
| P-27 | T3 | Is the exciton identity tested by a signature independent of the density dependence under test (1s-2p intraexcitonic absorption, a temperature dependence, a model of the nonlinear response)? | C-002, C-003 (both identify excitons through the 12 meV 1s-2p transition) | opened, full text |
| P-28 | T3 | If carriers are called nonthermal, is a carrier temperature or distribution measured at the delays used? | C-003 (carrier temperature from the Saha equation and the Drude-Lorentz analysis; thermalization times 100 to 400 ps at 30 to 60 K lattice) | opened, full text |

Every ad hoc benchmark is a source opened in this run.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 31 records after a Crossref bibliographic lookup (no DOIs are printed in the paper, so each DOI was found by lookup, and the script then compared first author, year and title with the printed reference). 31 of 31 match. Ref. [18] is a book volume (Landolt-Boernstein III/41A1beta) and was not looked up.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] Zhu et al., PRL 134, 196503 (2025) | basis of method (same technique, same drive and pump, Cu2O); comparison on the perturbative law and the plasma component | p. 2 (drive generation) | matches | none found | high |
| [17] Suzuki, Shimano, PRL 109, 046402 (2012) | theoretical basis of the Mott-crossover reading; Mott density | p. 4 ("Mott phase [17, 30]") | matches | none found | high |
| [31] Norris, Bajaj, PRB 26, 6706 (1982) | source of the number n_Mott = 4.4e17 cm^-3 (by extrapolation) | p. 4 | matches | none found | high |
| [15] Suzuki, Shimano, PRL 103, 057401 (2009) | source of the 1S-2P "at least 50 ps" and "relatively long lifetime of excitons" | pp. 1 to 3 | matches | none found | high |
| [16] Suzuki, Shimano, PRB 83, 085207 (2011) | comparison for nonthermal and exciton formation time; context for "previous studies were at liquid-helium temperatures" | p. 1 | matches | none found | medium |
| [18] Madelung et al., Landolt-Boernstein III/41A1beta (2002) | theoretical basis (band non-parabolicity "crucial for efficient nonlinear THz emission") | Fig. 1 caption, p. 3 | not checked (book volume, no identifier) | not checked | medium (not reachable; no chapter, page or data given) |
| [14] Shaklee, Nahory, PRL 24, 942 (1970) | source of a number (14.7 meV) | p. 1 | matches | none found | medium (number also printed in [17], Fig. 1a) |
| [30] Shah, Combescot, Dayem, PRL 38, 1497 (1977) | one of two supports for the Mott picture | p. 4 | matches | none found | medium |
| [32] Rogers, Graboske, Harwood, PRA 1, 1577 (1970) | input to the Mott-density extrapolation | p. 4 | matches | none found | medium |
| [27] Kira, Koch, Prog. Quantum Electron. 30, 155 (2006) | theory review cited for "fully bound pair ... manifested by resonant absorption in linear THz probe" | p. 3 | matches | none found | medium |
| [28] Hammond, Silver, APL 36, 68 (1980) | exciton lifetime in high-purity Si | p. 3 | matches | none found | medium |
| [23] Wu, Zhang, APL 67, 3523 (1995) | method (EO sampling) | p. 2 | matches | none found | low |
| [21] Zhu et al., PRB 109, L201111 (2024) | method (THz generation) | p. 2 | matches | none found | low |

Background, low priority, all records match and no notice found unless named: [1] to [13] (Butov; Morita; del Aguila; Cercellier; Ma; Qi; Su; Wilson; Kazimierczuk; Huber; Kira; Kaindl; Koch), [19] (Moriyasu et al., Opt. Commun. 554, 130139; the record carries a corrigendum, doi:10.1016/j.optcom.2024.130405, title only read, content not opened; cited only for slow photocarrier dynamics), [20] (Li et al.), [24] to [26] (Meng et al., THG in boron-doped silicon), [29] (Butler-Caddle et al.). Ref. [6] is cited as "Nat. Phys. (2026)" without volume or pages; the record found is Nat. Phys. 22, 514 (2026), which matches the title and authors.

Incomplete or placeholder citations: none in the text. Ref. [6] lacks volume and pages. Ref. [18] gives a volume of a handbook without chapter or pages. The 1.55 eV pump is supported in the text by "[15-17, 19, 20]", which are THz spectroscopy papers and not sources for a photon energy; this looks like a citation placed for the excitation scheme and is not a placeholder.

Relevant work not cited: none named.

## Reading list (fixed in Phase 2)

[22], [17], [16], [15], [31]. [31] can be reached at abstract level only; [15] at abstract level only.
