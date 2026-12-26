# Extraction

## 1. Bibliographic header

- Title: States dressing analysis in a transmon-transmon-bus system
- Authors as printed: P.A. Gladilovich, R.A. Migdisov, A.V. Sabluk, P.S. Burtsev, N.N. Abramov, N.Y. Rudenko, V.I. Chichkov, N.A. Maleeva
- Identifier and version: arXiv:2607.11514v1 (13 July 2026), 7 pages; publicly available (CC BY-NC-ND 4.0 on arXiv)
- Journal reference on the arXiv listing: JETP Letters 123 (2026), doi:10.1134/S002136402660120X (Crossref: vol. 123, issue 12, pp. 873-880)
- Notices: none on the arXiv listing; Crossref record shows no update or retraction. The publisher page returned HTTP 503 (tried twice), so the published text was not read. Ancillary files: none listed.

## 2. Abstract (verbatim)

"The multi-qubit gates fidelity of superconducting quantum processors can be limited due to the dressing of computational states by noncomputational ones. Here, we experimentally and analytically investigate a transmon-transmon-bus system where the computational states dressing is tunable over a broad range. We estimate the dressing using three methods: a full three-element model, an effective mode approach, and an unperturbed mode approach. The obtained results highlight the importance of the accurate estimation and control of the computational states dressing in order to optimize gates on superconducting platform."

## 3. Figures, tables, equations

- Fig. 1 (p.2): circuit and micrograph. Qubit Q (Xmon), coupler C (Xmon), half-wave bus.
- Eq. (4) (p.2): full Hamiltonian. ωbus/2π = 4.238 GHz; EC = 285 MHz (both); EJ^Q = 4.7, Ej^Q = 9.1, EJ^C = 4.4, Ej^C = 8.8 GHz; fQ in [2.821, 5.307], fC in [2.834, 5.185] GHz; gQ-C = 7.861, gC-bus = 14.675, gQ-bus = 0.234 MHz (no uncertainties).
- Fig. 2 (p.2): lower mode fL vs upper mode fU; points and dashed model. Inset: fL from about 4.224 at fU = 4.252 to 4.238 GHz at 4.40.
- Fig. 3(a) (p.3): geff Q-U and Q-L vs fU (points, dashed model). Read from the panel at 300 dpi: at 4.40 GHz model Q-L ≈ 0.45 ± 0.1 MHz, Q-U ≈ 7.85 MHz; at 4.240 GHz Q-L ≈ 7.4, Q-U ≈ 1.0 ± 0.1 MHz; crossing ≈ 5.3 ± 0.2 MHz near fU ≈ 4.251-4.253 GHz. Q-L data span about 4.242-4.288 GHz; Q-U data about 4.244-4.397 GHz.
- Fig. 3(b),(c) (p.3): avoided-crossing spectra, |S21|, at fU ≈ 4.245 and 4.261 GHz.
- Eqs. (5), (6) (p.5): 3x3 effective and 2x2 effective Hamiltonians.
- Fig. 4(a) (p.4): D vs fU for three methods. Read from the vector paths of the PDF (corrected in Phase 7): type 1 / 2 / 3 at fU = 4.245: 17.9 / 27.4 / 16.1 %; 4.2525: 50.4 / no curve / 37.1 %; 4.261: 31.5 / 48.2 / 27.0 %; 4.270: 19.7 / 20.3 / 16.6 %; 4.2725: 17.5 / 17.4 / 14.7 %; 4.30: 6.30 / 5.34 / 5.09 %; 4.36: 1.73 / 1.39 / 1.38 %. Type 2 has no curve between fU ≈ 4.2464 and 4.2608 GHz. Type 1 reaches 1% at 4.240 and 4.400 GHz; types 2 and 3 reach 1% at 4.240 and 4.379 GHz. Type 3 peaks at 37.3%.
- Fig. 4(b-d) (p.4): schematic of the three methods.
- Values in text (pp.4-5): fUc ≈ 4.252 GHz; geffc ≈ 5.2 MHz; at fU = fC = 4.261, fL = fbus = 4.229 GHz, geff Q-U = 6.867, Q-L = 4.172 MHz; D = 31% (full), 49% (effective), 26% (unperturbed).

## 4. Methods

- Sample: one device (Fig. 1(b)). Every list of samples in the paper refers to this one device.
- Measurements: |S21| transmission through readout line; flux bias and microwave drive of Q and C; Q used to scan the upper and lower C-bus modes (pp.2-3).
- Model: Hamiltonian (4); parameters "extracted from spectroscopic measurements"; inverse problem for f'Q, f'C, f'bus in Eq. (5) (p.5).
- D: full method by projection of dressed |C> onto |e,g,0> and |g,g,1>; effective and unperturbed methods from the 2x2 Eq. (6) (p.5).
- Unstated: cryostat temperature and wiring; drive powers; flux calibration; fitting procedure for avoided crossings; fit procedure and uncertainties of the Hamiltonian parameters; number of fit parameters; normalisation of n_bus; gC-bus value used in Eqs. (5), (6); coherence times (T1, T2) of any element; how data points were selected.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Gate fidelity can be limited by dressing (abstract; tier 1).
2. Dressing is tunable over a broad range in this system (abstract, p.5; tier 2).
3. Excellent agreement of model and spectroscopy (p.1; tier 1).
4. D rises from 1% to 50% at fUc and falls again (p.5; tier 2).
5. Critical dressing coincides with mode-order inversion and equal couplings (p.1, p.5; tier 2).
6. Effective-mode method is a good upper estimate; unperturbed-mode method reliable only at low D (p.6; tier 2).
7. Results highlight importance of estimating and controlling dressing (abstract, p.7; tier 1).

## 8. Open questions

- Q-1: Is D a weight per computational state or summed over |Q> and |bus>? (p.4-5)
- Q-2: Do the plotted type-2 and type-1 curves support "good upper estimate" and "fairly accurate at low D"? (p.6, Fig. 4a)
- Q-3: Why does the type-2 curve stop between 4.2464 and 4.2608 GHz? (Fig. 4a)
- Q-4: Do the quoted limiting couplings (geff ≈ gQ-bus) agree with Fig. 3(a)? (p.3-4)
- Q-5: "critical point is fCc = ωbus/2π + gC-bus": is this fU rather than fC? (p.3)
- Q-6: Why is the reverse projection said not to work for several couplers? (p.5)
- Q-7: fQ and fC minima differ although |Ej - EJ| = 4.4 GHz for both. (p.2)
- Q-8: No uncertainties on couplings, frequencies or D.
- Q-9: D returns to 1% at fU ≈ 4.238 GHz (text) although Fig. 4(a) shows 4.240 GHz. (p.5)
- Q-10: "shown by circles in Fig. 3(b)": the circles are in Fig. 4(b). (p.5)
- Q-11: Is the fit an independent verification of Eq. (4) if the parameters come from the same spectroscopy? (p.2)
- Q-12: No text addressed to a reviewer or AI system was found.
