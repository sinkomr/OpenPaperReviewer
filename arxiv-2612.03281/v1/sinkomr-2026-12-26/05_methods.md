# Methods deep-dive

## Topic 1: Inelastic neutron scattering as used

**What the paper does.** Time-of-flight INS on 4SEASONS with several incident energies; maps along (H,1/2,0) and cuts at (1,1/2,0) at 15, 5, 0.4 K (Figs. 2, 3).

**What standard practice requires.** Stated sample mass and alignment, energy resolution, integration ranges, and more than one momentum direction for a dispersion model; earlier work on this compound shows (hh0), (00l) and (hhl) data [C-001].

**Assessment.** Sound for the observations: the three temperatures differ far beyond the noise, and the cuts carry error bars. Gap: resolution and sample details are not in the main text; integration ranges are in Table S1; one momentum direction is shown. Fig. 2(d–f) legends give Ei = 7.7 and 13.6 meV while the caption of Fig. 2(a–c) lists 6.1, 10.0 and 13.6 meV; the text does not say how the 7.7 meV data were obtained.

**Claims affected.** B-02, B-09, C-03.

**What would close it.** A short methods paragraph and dispersion along l.

## Topic 2: Thermodynamics

**What the paper does.** PPMS specific heat, LaAlSi phonon subtraction, entropy, two-level Schottky estimate (Fig. 1).

**What standard practice requires.** A model expression with level degeneracies that reproduces the plotted curve; comparison with the INS level scheme [C-002].

**Assessment.** The measurement agrees with an independent study [C-002]. The two-level analysis is in error as printed (no degeneracy factor; the red curve does not follow from the stated integral). A five-doublet calculation with the Fig. 2(g) PM energies gives a maximum of 8.5 J/mol K at 15.7 K against about 9.3 measured, which supports the INS scheme and would be a better comparison than the two-level model.

**Claims affected.** A-03, A-05.

**What would close it.** Plot C and S from the full level scheme.

## Topic 3: Modelling and parameter determination

**What the paper does.** Nine CEF terms, XXZ-type exchange, DM, RPA; four CEF terms changed for the ordered phases (Eq. 1, p.4–5). Values and fit procedure are in the SM.

**What standard practice requires.** A stated fit procedure, uncertainties and correlations, and a joint fit before concluding that parameters change; three perceptible levels alone do not fix nine CEF parameters [C-001].

**Assessment.** Gap. The model reproduces the spectra, but no parameter, uncertainty, χ² or rejected fixed-CEF calculation is in the main text. Because molecular fields themselves shift ground-state transitions upward by amounts of the observed order, the need for new CEF values depends on a quantitative comparison that is not shown. An earlier study fitted paramagnetic and commensurate data with one parameter set [C-001].

**Claims affected.** C-03, C-04, C-05, C-06, C-08, C-11.

**What would close it.** Global fit of the three temperatures with one CEF set, against the two-set fit, with parameter counts and χ².

## Topic 4: Data processing and quoted values

**What the paper does.** Maps assembled from several Ei; FWHM with errors for one mode; positions quoted in the text.

**What standard practice requires.** Positions and widths from a described fit, with uncertainties.

**Assessment.** Gap: the peak model behind the FWHM values is not described; dispersion end points (3.8, 4.4 meV) do not match the figures; a PM level is quoted as 6.3 meV and drawn at 6.78.

**Claims affected.** B-01, B-03, B-06.

**What would close it.** A table of fitted peak positions and widths.

## Topic 5: Samples, supplement and availability

**What the paper does.** Self-flux crystals; characterization in the SM; no data or code statement.

**What standard practice requires.** Data for the main results in a repository or a stated reason.

**Assessment.** Gap. The Supplemental Material carries the model parameters and could not be obtained for this review.

**Claims affected.** C-04, C-08, C-11.

**What would close it.** Deposit the INS data, the fit code and parameter files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement availability | departs | Topic 5 |
| P-2 | Uncertainties on values | departs | B-03, B-06; Topic 4 |
| P-3 | Comparison where effect absent | not enough detail to tell | C-04, B-02 |
| P-4 | Processing described | not enough detail to tell | Topic 1 |
| P-5 | Evidence in proportion | departs | C-06, D-03 |
| P-6 | Internal consistency | departs | A-03, A-05, B-01, B-03, B-07 |
| P-7 | Errors support shifts and widths | complies | B-05, B-06 |
| P-8 | CEF parameters unique | not enough detail to tell | Topic 3 |
| P-9 | Heat capacity against levels | departs | A-03, A-05; Topic 2 |
| P-10 | Renormalization separated from fields | departs | C-04, C-05 |
| P-11 | Prior INS work compared | departs | D-01 |
| P-12 | More than one Q direction | departs | C-03; Topic 1 |

## Effect on verdicts

No verdict changed.
