# Methods deep-dive

## Topic 1: Spectroscopy and coupling extraction

**What the paper does.** Scans Q across the two C-bus modes by flux and reads |S21|; extracts mode frequencies and effective couplings (Figs. 2, 3).

**What standard practice requires.** Avoided-crossing fits with stated procedure and uncertainties; coupler spectroscopy compared with a circuit model [C-002].

**Assessment.** Sound in design: raw spectra are shown for two bias points and the data follow the model over a wide range. Gap: no fit procedure, error bars, flux calibration or data release.

**Claims affected.** A-05, A-06, B-01.

**What would close it.** Fit description, parameter covariance, residuals and data.

## Topic 2: Model parameters

**What the paper does.** Takes all Hamiltonian parameters from spectroscopy of the same sample; solves an inverse problem for f'Q, f'C, f'bus.

**What standard practice requires.** Say which data fix which parameter and test on the rest.

**Assessment.** Gap: independence of the comparison is not stated. n_bus is not defined; the C-bus coupling used in Eqs. (5), (6) is not stated. The frequency-range minima do not follow exactly from the quoted EJ values.

**Claims affected.** A-04, A-05, A-06.

**What would close it.** A parameter table with data sources and uncertainties.

## Topic 3: Dressing calculation

**What the paper does.** Computes D by projection (type 1) or from two-mode reductions (types 2, 3).

**What standard practice requires.** Participation weights per eigenstate with all couplings [C-002]; recovery of the (g/Delta)^2 limit [C-003].

**Assessment.** Type 1 is a sound diagonalisation and is reproducible from the paper's numbers. Gap: D(type 1) is a sum over two computational states; types 2 and 3 omit the direct Q-C coupling, which gives a ratio 1/(1 + (7.861/14.675)^2) = 0.78 at large detuning. Near the critical point types 2 and 3 are very sensitive to the input frequencies.

**Claims affected.** C-03, D-01 to D-06, E-05.

**What would close it.** Per-state weights, reduced models that include gQ-C, and a signed error table.

## Topic 4: Uncertainty and availability

**What the paper does.** Quotes couplings to four figures and D to two, without uncertainties; no data or code statement.

**What standard practice requires.** Propagated uncertainties and available data.

**Assessment.** Gap. It matters most for D near 50%, where the two-mode inversion diverges in slope.

**Claims affected.** C-05, C-07.

**What would close it.** Uncertainty bands on Fig. 4a.

## Topic 5: Coherence

**What the paper does.** Discusses coherence and gate error without measuring T1, T2 or a gate.

**What standard practice requires.** Measured coherence of hybridised modes against coupler bias [C-002].

**Assessment.** Gap for any coherence conclusion.

**Claims affected.** E-04, E-05, E-07.

**What would close it.** T1 and Tphi against coupler bias.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 4 |
| P-2 | Code or analysis description | not enough detail to tell | Topic 4 |
| P-3 | Uncertainties stated, propagated | departs | Topic 4 |
| P-4 | Frequency and flux calibration | not enough detail to tell | Topic 1 |
| P-5 | Far-detuned comparison | complies | claims B-03, B-04 |
| P-6 | Alternative explanations of shift | complies | claim B-07 |
| P-7 | Fitting steps described | departs | Topic 1 |
| P-8 | Raw spectra shown | complies | Figs. 3b-c |
| P-9 | Conclusions match results | departs | claims D-04, D-06, E-05 |
| P-10 | Second line of evidence for D | departs | claim C-01 |
| P-11 | Values beyond limits | complies | two-mode limits, claim B-06 |
| P-12 | Same values everywhere | departs | claims B-04, B-05, B-08, C-08 |
| P-13 | Numbers recomputable | complies | claims C-04 to C-07; A-04 partly |
| P-14 | Figures show what text says | departs | claims B-04, D-02, D-04 |
| P-15 | Separate panels, separate data | complies | Fig. 4b-d are stated illustrations |
| P-16 | Sample size stated | complies | one device, Sec. II |
| P-17 | Scatter consistent | not enough detail to tell | claim B-01 |
| P-18 | Parameters independently constrained | not enough detail to tell | Topic 2 |
| P-19 | Participation per eigenstate | departs | Topic 3 |
| P-20 | Dispersive limit | complies | claim C-07 (type 1) |
| P-21 | Coherence measured | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
