# 05 Methods deep-dive

## Topic 1: Two-frequency capacitance and trap density

**What the paper does.** Zero-bias C at 10 kHz and 1 MHz, averaged per group; Dit = ΔC/(qA), Eq. (1) (pp. 18–19, Fig. 8).

**What standard practice requires.** The high–low difference is read as interface-state capacitance [C-002]. That reading needs series resistance and conduction loss to be negligible or corrected, and a stated area.

**Assessment.** Gap. Series resistance is named as a possible contribution but not measured; A, device count, C circuit model and averaging rule are absent. The plotted capacitances do not reproduce the quoted ratio.

**Claims affected.** E-05, E-06, E-07.

**What would close it.** C–f and G–f with an equivalent-circuit fit; per-device values and areas.

For the reader's own estimate, with C = 5.09 pF read out as a parallel capacitance at 1 MHz, Cp = C/[1+(2πfRsC)²] (calculated for this review; valid for one series resistor and a loss-free junction):

| Rs (kΩ) | 1 | 5 | 20 | 53 | 150 | 500 |
|---|---|---|---|---|---|---|
| Cp at 1 MHz (pF) | 5.09 | 4.96 | 3.61 | 1.30 | 0.21 | 0.020 |

The result depends on the product Rs·C, so it is equally sensitive to both. Non-ohmic contacts make Rs depend on bias and frequency, so a DC value from Fig. 8b gives only the order of magnitude. A pure resistor of 10⁵ Ω or more would in fact predict a lower 1 MHz value (0.45 pF or less) than the 1.30 pF measured, so this is a check of plausibility, not a fit.

## Topic 2: TLM

**What the paper does.** Ti/Au, 650 °C N₂, ±0.5 V, linear fit of R against spacing (p. 23).

**What standard practice requires.** Fits, geometry and uncertainty shown; specific contact resistivity or transfer length needs more than the two resistances [C-009].

**Assessment.** Gap: one set per condition, no geometry or fits. Sound: the three samples were annealed alike.

**Claims affected.** D-01, D-02, D-04.

**What would close it.** Replicate patterns and membranes with fits and ρc.

## Topic 3: Controls

**What the paper does.** Unetched nucleation surface as control; one membrane per etch time.

**What standard practice requires.** A comparison in which the claimed cause is absent.

**Assessment.** Gap: the control differs from the treated sample in both depth and O₂/CF₄ plasma exposure. Sound: a thickness series with several intermediate times, and the growth face as a second reference.

**Claims affected.** D-02, E-08, F-04.

**What would close it.** A short plasma exposure that changes termination with little removal.

## Topic 4: Device-to-junction consistency

**What the paper does.** Junction electrodes are Au with a 250 °C anneal; TLM electrodes Ti/Au with 650 °C (pp. 23–24).

**What standard practice requires.** Series elements characterised on the contact stack actually used.

**Assessment.** Gap: the two-terminal curves of Fig. 8b are orders of magnitude more resistive than the TLM values imply.

**Claims affected.** E-03, E-05.

**What would close it.** TLM with the device contact stack.

## Topic 5: Structure, spectroscopy and optics

**What the paper does.** SEM grain sizing, XRD, XPS, Raman/PL, UV–vis.

**What standard practice requires.** Stated processing steps; Raman with visible light as a relative sp² measure [C-011]; caution with Tauc extrapolation [C-012].

**Assessment.** Sound: grain histograms show about 100 grains per surface, and SEM and Raman agree in trend. Gap: sizing procedure, Raman fitting, α formula, Tauc window and XPS signal-to-noise are not given.

**Claims affected.** A-04, B-02, C-01, C-05, C-06.

**What would close it.** Disclosure of procedures and the Supporting Information figures.

## Topic 6: Availability

**What the paper does.** Data on request; Figures S1–S3 referred to, not available with the preprint.

**Assessment.** Gap.

**Claims affected.** C-01, C-06.

**What would close it.** Deposit raw I–V, C–V, TLM data and the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated and carried | departs | Topics 1, 2 |
| P-3 | Plasma-only control | departs | Topic 3 |
| P-4 | Blinding and exclusion rules | not enough detail to tell | Topic 5 |
| P-5 | Processing described | departs | Topic 5 |
| P-6 | Evidence proportional | departs | claims E-07, F-04 |
| P-7 | Internal consistency | departs | claims A-06, E-03, E-06 |
| P-8 | Independent sample numbers | departs | Topics 2, 3 |
| P-9 | TLM geometry and fits | departs | Topic 2 |
| P-10 | Series resistance in C–V | departs | Topics 1, 4 |
| P-11 | Area and Dit arithmetic | departs | Topic 1 |
| P-12 | Raman depth and fitting | not enough detail to tell | Topic 5 |
| P-13 | Tauc validity | departs | Topic 5 |

## Effect on verdicts

No verdict changed in this phase. Later changes made in verification are logged in 07_verification.md.
