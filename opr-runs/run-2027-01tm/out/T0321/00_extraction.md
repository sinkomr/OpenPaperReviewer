# Phase 0: Extraction

## 1. Bibliographic header
- Title: Conductance Oscillations in a Topological Insulator–Disordered Superconductor Hybrid Interface
- Authors: Jagadis Prasad Nayak, Aviad Frydman, Gopi Nath Daptary
- Version reviewed: arXiv:2601.11355v1 (16 Jan 2026), 6 pages; publicly available.
- Landing page (https://arxiv.org/abs/2601.11355v1): no withdrawal or comment; related DOI 10.1016/j.physb.2026.418248 (Physica B 726, 418248, March 2026). The Crossref record lists no correction or retraction. The publisher's article page could not be read (redirect page only); the published text was not compared with v1.
- No ancillary files.

## 2. Abstract (verbatim, from the PDF)
"We report on the observation on proximity-induced superconductivity in the topological insulator BiSbTeSe2 coupled to a disordered superconductor, amorphous indium oxide (a-InO). Resistance-temperature measurements reveal superconducting signatures at low temperatures, even when InO is in an insulating state, indicating the persistence of superconducting correlations. Differential conductance spectra reveal nearly periodic oscillations at higher bias, together with a pronounced zero-bias conductance peak. Both effect disappears at high temperature, marking the critical temperature (T*) of the superconducting islands in InO. These results underscore the influence of topological surface states on proximity-induced superconductivity and highlight the role of superconducting fluctuations in disordered superconductor/topological-insulator hybrid interfaces."

## 3. Figures and equations
Figs. 2–5 are vector graphics. Values marked "digitized" were taken from the curve coordinates in the PDF and calibrated on the axis ticks (uncertainty about 0.02 mV in bias, 0.01 mS in conductance, 1 Ω in the Fig. 2b inset, 0.2 K in its temperature).

- **Fig. 1** (p. 2): island sketch; bare InO Rs(T), log scale, about 1e4 Ω at 10 K rising monotonically to 1e7 Ω; the curve continues below 1 K.
- **Fig. 2a** (p. 2): bare BSTS Rs(T), Vg = 0; maximum 2.31 kΩ at 39.5 K, 1.82 kΩ at the low end. The trace **starts at about 2.7 K** (digitized, ± 0.3 K).
- **Fig. 2b**: BSTS/InO Rs(T) from about 1.6 K; maximum near 30 K (about 1.01 kΩ). Inset (digitized): 996 Ω at 2.0 K, 976 Ω at 1.63 K (lowest point), 982 Ω at 10 K.
- **Fig. 3** (p. 3): Rs/RDP(Vg), 1.7 K. Bare (blue), Vg −70 to 69 V: maximum at +18 V, minimum 0.927. Bilayer (red), −170 to 70 V: maximum at −79 V, minimum 0.901.
- **Fig. 4** (p. 3): dI/dV(VDC), 1.7 K, Vg = −135, −110, −75, −50, 0, 35, 70 V. Zero-bias values 2.32, 2.28, 2.26, 2.29, 2.36, 2.71, 2.78 mS. Zero-bias hump above the chord between ±2 mV: 0.05–0.09 mS (2.3–3.6 %). Sharp peaks (digitized, positive bias, mV):

| Vg (V) | peak positions | FWHM (mV) |
|---|---|---|
| −135 | 3.03, 3.36, 3.66, 3.90, 4.12, 4.41, 4.56 | 0.048–0.12 |
| −110 | 3.06, 3.42, 3.70, 3.96, 4.18, 4.46, 4.62 | 0.044–0.12 |
| −75 | 3.11, 3.45, 3.75, 3.99, 4.11, 4.23, 4.51, 4.66 | 0.044–0.12 |
| −50 | 3.10, 3.45, 3.73, 3.96, 4.10, 4.22, 4.51, 4.64 | 0.044–0.12 |
| 0 | 3.04, 3.37, 3.65, 3.87, 4.00, 4.13, 4.43, 4.52 | 0.044–0.12 |
| 35 | 2.76, 3.08, 3.31, 3.52, 3.65, 3.82, 4.05, 4.15, 4.62 | 0.044–0.12 |
| 70 | 2.73, 3.03, 3.28, 3.45, 3.58, 3.75, 4.06, 4.55 | 0.044–0.12 |

Negative-bias peaks mirror these to within about 0.07 mV. FWHM is at half prominence (one broader peak of 0.14 mV at 0 V, negative bias). Weak peaks (prominence from about 0.06 mS) are listed.
- **Fig. 5** (p. 4): dI/dV at Vg = −170 V; 1.7, 3, 5, 7.5, 15 K. Sharp peaks at 1.7 K (|V| = 2.9–5.6 mV), weaker peaks at 3 K (|V| = 2.2–3.8 mV), **none at 5, 7.5 or 15 K**. Zero-bias hump above the ±2 mV chord: 3.2, 1.1, 1.9, 2.1, 0.1 % (the 3 K value is affected by peaks near ±2.2 mV).
- **Eq. (1)** (p. 4): eVn = sqrt(Δ² + (nπħvF/2LS)²). Text: ΔVT ≈ πħvF/(2eLS); ΔVMR = hvF,N/(4eLN).

## 4. Methods
Samples, as each section gives them: abstract, "BiSbTeSe2 coupled to … amorphous indium oxide"; methods, "BSTS flakes exfoliated from the bulk crystal", Hall bar, Ti/Au 5/30 nm, 30 nm a-InO by e-gun evaporation at 2.5e-5 Torr O2, Au back gate; results, "bare BSTS flake of thickness 150 nm", "bilayer device", "bare BSTS device"; conclusion, "an exfoliated, bulkinsulating 3D topological insulator". Data: bare InO film (Fig. 1), bare BSTS (Figs. 2a, 3), one BSTS/InO bilayer (Figs. 2b–5). Keithley source meter and SR830 lock-in; wet He cryostat "down to 1.5 K".

Unstated: number of devices; whether bare and bilayer data are the same flake; two- or four-terminal dI/dV and which contacts; Hall-bar dimensions; lock-in frequency and excitation; DC bias circuit; sweep direction; how the oscillation spacing was defined; Δ; the Fermi velocity used for each formula; magnetic-field data (none).

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims
B-02 (T1), B-03 (T2), C-05 (T2), C-06 (T2), D-01 (T2), D-04 (T2), F-02 (T3), F-03 (T3), F-04 (T3). Ids as in the registry.

## 8. Open questions
- Q-1 Do Figs. 4/5 support a spacing of 1.6 to 1.2 mV? (p. 4)
- Q-2 Are the two voltage-spacing formulas different? (p. 4)
- Q-3 Do the oscillations persist to 10 K in Fig. 5? (pp. 4–5)
- Q-4 Does the bare-BSTS control reach the temperatures of the 2 % drop? (Fig. 2)
- Q-5 Where were the bare-InO data below 1.5 K taken? (Fig. 1, p. 2)
- Q-6 Do refs [41, 42] give vF = 3e5 m/s? (p. 4)
- Q-7 Does ref [30] report Tc ≈ 3 K and a gap to 6.5 K? (p. 4)
- Q-8 Are the dI/dV peaks narrower than thermal broadening allows for a spectroscopic feature? (Fig. 4)
- Q-9 What is Δ, against which "within the gap" and "above the gap" are judged? (p. 4)
No text addressed to a reviewer or an AI system was found.
