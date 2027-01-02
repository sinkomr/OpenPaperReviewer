# Phase 0: Extraction

## 1. Bibliographic header

- Title: Zero-field capacitance spectroscopy of giant valley splitting in silicon quantum wells
- Authors (as printed): Jinichiro Noborisaka, Hiroshi Irie, Toshiaki Hayashi, Gento Yamahata
- Server: arXiv, cond-mat.mes-hall; arXiv:2612.34221v1, submitted 21 Dec 2026; publicly available.
- Notices: none found on https://arxiv.org/abs/2612.34221v1 (comment "12 pages, 4 figures"; no ancillary files listed).

## 2. Abstract (verbatim; the listing's abstract matches)

Valley splitting is a key energy scale in silicon spin qubits. Giant valley splitting in silicon-on-insulator (SOI) quantum wells fabricated by separation by implanted oxygen (SIMOX) has previously been identified through electrical transport measurements. Unlike electrical conductivity, quantum capacitance is directly related to the thermodynamic density of states, providing a quantitative signature of valley occupation that is not directly dependent on carrier mobility. Here, we investigate the applicability of capacitance spectroscopy to the quantitative evaluation of giant valley splitting at zero magnetic field. Magnetocapacitance measurements at 14 T revealed Landau-level filling sequences consistent with valley polarization. Guided by these results, a model-based analysis of the zero-field capacitance yielded a quantum-capacitance plateau ratio of approximately two, consistent with the onset of occupation of the upper valley branch. The valley splitting estimated from the zero-field capacitance features reached approximately 35 meV, consistent with previous transport studies. These results highlight the potential of zero-field capacitance spectroscopy as a quantitative thermodynamic probe of valley splitting without the need for repeated high-field measurements.

## 3. Figures, tables, equations

Pages are PDF pages. Values "read" were taken from the embedded figure images or 300 dpi renders.

- Eq. 1-2 (p. 2): series C_G, C_Q; C_Q = e^2 LW D. Eq. 3 (p. 3): C_FG = C_exp - C_p. Eq. 4-5 (p. 4): model, C_GM = C_G + aV + bV^2, sigmoid C_QM with C_Q1 fixed at 10.17 nF.
- Fig. 1 (p. 9): device and level scheme.
- Fig. 2 (p. 10): C_exp map, 14 T, 4.2 K, V_BG -60 to 80 V. Accumulation onset (black boundary) at V_BG = -60 V: V_FG = +1.5 +/- 0.1 V; at 60 V: -3.0 +/- 0.1 V. Dotted line near -1.2 +/- 0.1 V at 60 V. Red arrows spaced about 0.7 V at V_BG about 72 V.
- Fig. 3a (p. 11): zero-field C_exp at V_BG = -60, 60, 100 V. Onsets about -1.45, -3.05, -5.2 V; high plateaus about 137, 129.6, 128.9 pF (+/- 0.5); pre-onset levels about 3.7, 5.5, 6 pF.
- Fig. 3b: C_FG (C_p = 5.3, 6.1 pF) with model symbols. First plateaus about 124.3 pF (60 V) and 122.75 pF (100 V), +/- 0.05.
- Fig. 3c: C_Qext. Plateaus read about 10.1 and 19.3 nF (60 V), 10.1 and 19.8 nF (100 V), +/- 0.2; dashed lines at 10.17 and 20.34 nF.
- Fig. 4a (p. 12): d2C_exp/dV_FG^2 map, V_BG 0-60 V. Ridge B resolved from about 10 V to 60 V.
- Fig. 4b: V_BG = 60 V; A at about -3.05 V, B at about -1.3 V (second derivative).
- Fig. 4c: valley splitting, one point per volt from 0-1 to 60 V (about 21 meV at 60 V) and one point at 100 V (about 34.5 meV).

## 4. Methods

- One device. SIMOX substrate annealed 1350 C, 40 h; fabrication in ref. 26. t_SOI = 6 nm, t_FOX = 20 nm, t_BOX = 400 nm; L = 400 um, W = 200 um, A = 8.0e-8 m^2 (p. 2).
- Andeen-Hagerling 2700A bridge, 30 mV rms, 600 Hz, 4.2 K, B = 0 and 14 T (p. 2).
- Fit ranges: -2.2 to -0.75 V (60 V), -3.7 to -1.3 V (100 V) (p. 4).
- SP calculation: masses 0.916 and 0.19 m0, barrier 3.1 eV, oxide mass 0.5 m0, no strain or valley mixing (p. 5).
- Samples: only one device is mentioned in the abstract, methods, results and conclusion.
- Not stated: fitted C_G, a, b, R, V_b, omega and uncertainties; derivative/smoothing procedure; how A and B were located at each V_BG; V_FG used in the SP energies; loss data; Hall data; number of devices.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Giant splitting in SIMOX was previously identified by transport (Abstract; tier 1).
2. C_Q is tied to the thermodynamic DOS, not directly to mobility (Abstract; tier 1).
3. 14 T magnetocapacitance shows filling sequences consistent with valley polarization (Abstract; tier 2).
4. Zero-field model analysis gives a plateau ratio of about two (Abstract; tier 2).
5. Splitting reaches about 35 meV (Abstract; tier 2).
6. Consistent with previous transport and optics (Abstract, p. 4; tier 2).
7. Zero-field capacitance as a quantitative probe of splitting without repeated high-field runs (Abstract; tier 2).
8. Zero-field C_Q agrees with the theoretical prediction for valley polarization (p. 5; tier 2).

## 8. Open questions

- Q-1: Why does Fig. 3a put the V_BG = -60 V onset near -1.5 V when Fig. 2 puts it near +1.5 V? (p. 3, 10, 11)
- Q-2: Can the fit determine C_Q1 at all, or only the step in 1/C? (p. 4)
- Q-3: How does R depend on the background form and fit window? (p. 4)
- Q-4: What values and uncertainties did the fit give? (p. 4)
- Q-5: How were the one-per-volt points of Fig. 4c obtained, including below 10 V? (p. 12)
- Q-6: Is the SP background that justifies the quadratic form shown anywhere? (p. 4)
- Q-7: Do interactions shift the thermodynamic DOS from the bare value at these densities?
- Q-8: At which V_FG are the SP orbital energies quoted? (p. 5)
- Q-9: Are the Hall data used to assign filling factors available? (p. 3)
