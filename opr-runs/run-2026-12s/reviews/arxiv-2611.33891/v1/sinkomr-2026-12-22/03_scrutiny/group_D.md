# Group D: Eu emission, dynamics and site

### D-01: bright red RT emission, host suppressed

**Check.** Fig. 2a,b shows dominant Eu lines and weak host emission in the 3.7e19 film. 'Bright' is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** Spectra and photograph show it.

### D-02: 80% in two red lines

**Check.** Fig. 3b at 300 K: (2.9e4 + 6.5e3) of (2.9e4 + 6.5e3 + 3.1e3 + 3.4e3) = 85% of the lines plotted; minor lines not plotted would lower this towards 80%. Integration method and spectral-response correction are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Consistent with Fig. 3b integrals.

### D-03: ultrahigh colour purity

**Internal evidence.** Fig. 2b shows sharp lines with most intensity near 622 and 634 nm and others from about 540 to 665 nm. No CIE coordinates, purity value or linewidth is reported, and no comparison with other red emitters is made on a common metric.
**Strongest reading.** Room-temperature PL is dominated by narrow red Eu3+ lines.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Title, Fig. 2b
- **Would settle it:** CIE coordinates and colour purity from a response-corrected spectrum.
- **Summary:** Narrow Eu lines dominate, but no colour-purity metric is given.

### D-04: relaxation to 5D0, 622 nm emission

**Check.** The 622 nm 5D0→7F2 emission is shown. Nothing measures population of 5D3 or its relaxation; feeding route is inferred.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Table 1
- **Would settle it:** Time-resolved rise at 5D2, 5D1, 5D0.
- **Summary:** The emission is shown; the route from 5D3 is not observed.

### D-05: slow 5D0 time 252 µs

**Check.** Mean of 255.32, 251.39, 254.20, 249.45 is 252.6 µs, half-range 3 µs. No fit uncertainties or ranges are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** Table values agree.

### D-06: single dominant Eu site

**Internal evidence.** 622 and 665 nm both start from 5D0, so for any one centre they share one total lifetime, not a 'radiative lifetime' of each transition. Equal slow times show at most that both windows are dominated by centres of similar 5D0 lifetime (the paper's cited site lifetimes span only 207-290 µs); they cannot count centres. The fast-component share differs (32% against 54-67%), so the two windows sample different mixtures. In Fig. 5a,b, across the plotted family, the 620.7 nm line falls from strongest to nearly absent while 620.0 nm remains, and 663.7 nm does the same against 662.8 nm. 5D0 is a single level (J = 0), so one centre's zero-phonon lines should keep nearly fixed ratios. Fig. 5 has no legend; the colours match Fig. 3a's temperatures. Suppl. Fig. S5, which the paper says shows consistent splitting across excitation wavelengths and powers, was not supplied.
**Literature.** OMVPE-grown GaN:Eu has several sites whose share of emission differs strongly from their abundance [C-007] (abstract).
**Alternatives.** Two or more centres with different quenching. Thermal broadening would not remove one narrow line and keep its neighbour.
**Standard practice.** Site number is tested by combined excitation-emission spectroscopy (P-16).
**Strongest reading.** Both 5D0 windows have a common slow component near 250 µs.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 11, Table 1, Fig. 5a,b; C-007
- **Would settle it:** Combined excitation-emission spectroscopy at low temperature, assigning each Fig. 5 line to an excitation spectrum and lifetime.
- **Summary:** Equal 5D0 lifetimes cannot count sites, and the line ratios in Fig. 5 vary as expected for more than one centre.

### D-07: fast component marks minority site

**Check.** A two-exponential fit with no uncertainties does not identify what the fast part is (cross-relaxation, a second centre, non-exponential decay). A1/(A1+A2) is not a calibrated non-radiative fraction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13, Table 1
- **Would settle it:** Site-selective decays and concentration dependence.
- **Summary:** Amplitude fraction is not shown to measure non-radiative loss.

### D-08: slow 634 nm decay is radiative 5D1

**Internal evidence.** The paper states that the main 5D1 channel is 5D1→5D0 at about 2 µs. A level emptying in 2 µs cannot also show a 168 µs lifetime for the same ions. A 168 µs 5D1 feeding 5D0 would also give a slow rise at 622 nm, but all rise times are 0.90 µs, about the pulse width. Intensity relative to 5D1→7F1 says nothing about which process sets the lifetime.
**Alternatives.** The 634 nm window contains 5D0 emission of another centre, or ions whose 5D1 does not relax quickly.
**Standard practice.** Assign the level by its rise and decay together (P-16).
**Strongest reading.** The 634 nm window has a slow component near 168 µs.
**Weight.** Neither the abstract nor the Summary (p. 16) uses this lifetime; no conclusion changes if the assignment is dropped.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13; Table 1
- **Would settle it:** Decay and rise at 543 nm (also from 5D1) compared with 634 nm.
- **Summary:** It conflicts with the ~2 µs 5D1 depopulation the paper itself cites.

### D-09: 7F2 exceeds other 5D0 lines by over 10×

**Check.** Fig. 3b: 622 against 665 nm is 1.55e5/1.75e4 = 8.9 at 5 K and 8.5 at 300 K; against 600 nm about 9.7. The dominance stands; 'over one order of magnitude' does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Fig. 3b shows about 9×.

### D-10: five maxima in 5D0→7F2

**Check.** Arrows in Fig. 5a mark maxima at the quoted wavelengths; the recomputed separations (18.2, 23.3, 22.2, 36.0 cm^-1) agree. The last is a broad band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Five maxima are visible at the stated positions.

### D-11: reduced symmetry, off-axis EuGa-VN

**Internal evidence.** J = 2 gives three levels in C3v, so five lines mean lower symmetry or more than one centre (D-06), and line counting cannot tell which. 7 lines for J = 3 exceeds the five of C3v, with the same ambiguity. The labelling mJ = 0, ±1, ±2 does not apply in C1h. The VN assignment rests on the defect models and on excluding oxygen (A-04).
**Alternatives.** Several C3v centres; a centre with another nearby defect or impurity.
**Standard practice.** Polarization or magneto-optical data on a single selected site (P-6, P-16).
**Strongest reading.** The emission does not come from a single unperturbed C3v Ga site.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: p. 14, Fig. 5; p. 21
- **Would settle it:** Site-selective, polarization-resolved spectra of each centre.
- **Summary:** Extra lines show the emission is not one ideal C3v site; the defect assignment does not follow.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06, D-10
- Registry changes made in this phase: D-04 set to non-headline
