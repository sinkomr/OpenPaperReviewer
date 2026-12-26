# Group C: R_N and thickness dependence

### C-01: Lineshape evolves with R_N to a larger gap

**Claim (verbatim).** "As RN is progressively reduced, however, the spectral lineshape changes dramatically, developing a much larger fully opened superconducting gap." (p. 4, Fig. 2(a))

**Internal evidence.** Fig. 2(a,b): peak energies move from about ±1.1 to ±1.85 meV as R_N falls. S4 shows the same trend in three films; in the 30.6 and 5 nm films the low-R_N gap is broad and not clearly fully opened, so "fully opened" is established for the thicker films.

**Literature.** None needed.

**Alternatives.** The observation itself is not in doubt; its cause is judged in C-03 to C-05.

**Standard practice.** R_N series shown (P-14).

**Strongest reading.** As written, for the 78 nm film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,b)
- **Summary:** The evolution is plainly visible in the 78 and 37 nm films.

### C-02: Low-R_N Dynes gap 1.4 ± 0.1 meV, comparable to bulk

**Claim (verbatim).** "a superconducting gap of 1.4  0.1 meV obtained from an isotropic s-wave Dynes fit to the top spectrum in Fig. 2(a). This value appears to be larger than Δs and is comparable to the bulk superconducting gap" (p. 4)

**Internal evidence.** No fit curve, Γ or effective temperature is shown for this spectrum (P-7). The half peak separation of the same spectrum is 1.87 meV, so the gap value depends strongly on the extraction method.

**Literature.** The paper quotes 1.1-1.2 meV for the bulk; ref. [34] gives 2Δ/kBTc ≈ 4.90, i.e. 1.16 meV [C-004]. 1.4 ± 0.1 meV lies 2-3 stated uncertainties above this. 2Δ/kBTc with 1.4 meV and 5.5 K is 5.9.

**Alternatives.** Thin-film or strain differences; a junction contribution to the width (C-05).

**Standard practice.** Fit shown with parameters (P-2, P-7).

**Strongest reading.** The low-R_N gap is larger than Δs and of the same order as, but above, the reported bulk value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-004
- **Would settle it:** Show the fit with its parameters and the basis of ± 0.1 meV.
- **Summary:** The value is about 20 % above the quoted 1.1-1.2 meV bulk gap, and the fit is not shown.

### C-03: The larger gap is the bulk superconducting state

**Claim (verbatim).** "We therefore attribute it to the bulk superconducting state and term it as Δb." (p. 5)

**Internal evidence.** For: the feature weakens in much lower field than Δs (Figs. 3, S5, S6), and its size falls as films get thinner (Fig. 2d). S6(c) shows R_N-independent spectra at 0.30 T down to 0.1 MΩ, which argues against a field-independent junction artefact in that range. Against or open: the stated mechanism (a shorter distance samples "the more spatially extended bulk states") has no calculation or I(z) data; in vacuum tunneling the change of R_N from 200 to 10 MΩ is only about 1.4 Å of approach (κ ≈ 1.1 Å^-1 assumed). At 5-10 kΩ, used for thin films and Fig. 3(c), the conductance exceeds 2e^2/h = 77.5 μS, i.e. contact, not tunneling [C-005]. The temperature dependence of the large gap is not reported.

**Literature.** Bulk SrSn3 is itself reported to need two gaps [C-003]. A preprint on SrSn3 films reports a tip-lowering-dependent zero-bias anomaly in the normal state and fits the gap spectra with dissipation-dressed two-gap forms, assigning the larger gap to the bulk as a natural but not proven reading [C-006].

**Alternatives.** (i) Two bulk bands with different tunneling weights; (ii) point-contact and Andreev processes at kΩ resistances (not the explanation for the 78 nm crossover, which occurs near 10 MΩ); (iii) dynamical Coulomb blockade reshaping the spectrum [C-006]; (iv) material picked up by the tip giving a superconductor-superconductor junction (speculation: 1.4 ≈ 2 × 0.68 meV; the flat, peak-free zero bias at 0.1 MΩ argues against it). None of (i), (iii) or (iv) is tested.

**Standard practice.** Tunneling-regime proof, reversibility, I(z), Tc of each feature (P-19, P-20, P-21).

**Strongest reading.** A second, larger-gap, field- and thickness-sensitive spectral feature appears at low R_N; bulk origin is a plausible and consistent interpretation, not a demonstrated one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, S1, S4, S6; C-003; C-005; C-006
- **Would settle it:** Temperature dependence of the low-R_N gap (closing at 5.5 K would be strong support; closing at 4.2 K would refute), with normal-state R_N series and a normal-metal or Pb control over the full 0.005-50 MΩ range.
- **Summary:** Field and thickness sensitivity are consistent with an interior origin, but other causes of a setpoint-dependent gap are not excluded and Tc of the feature was not measured.

### C-04: Two coexisting channels with R_N-tuned weights

**Claim (verbatim).** "This behavior provides direct evidence for the coexistence of two distinct superconducting channels, Δs and Δb, whose relative spectral weights can be continuously tuned by RN." (p. 5)

**Internal evidence.** Fig. 2(b) shows two plateaus and a smooth crossover of one peak position; no spectrum is decomposed, and no weight is extracted. A continuous shift of a single peak can come from a broadened two-component sum (the reviewer's numerical test with Dynes forms reproduced it only for thermal broadening near 3 K equivalent), but also from one gap or line shape that changes with the junction.

**Literature.** A preprint does fit a two-gap, dissipation-dressed model to 37.6 nm SrSn3 spectra (Δ ≈ 0.76 and 1.44 meV) [C-006], which supports a two-component reading but with junction dressing that the present paper does not include.

**Alternatives.** A junction-dependent modification of one condensate (tip-induced gating, pressure or heating); not excluded by plateaus.

**Standard practice.** Two-component fit with fixed gaps (P-21).

**Strongest reading.** The spectra pass reproducibly between two regimes with different apparent gaps as R_N changes; this is consistent with two channels.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a-c); C-006
- **Would settle it:** Fit every spectrum of the R_N series with a fixed pair of gaps and report weights and residuals.
- **Summary:** Two limiting regimes are shown; no decomposition into two components with weights was made.

### C-05: Homogeneity indicates the evolution is intrinsic

**Claim (verbatim).** "together with the excellent spatial homogeneity of the characteristic dI/dV spectra over the entire RN range [Fig. S3 [32]], indicates that the observed spectral evolution is intrinsic to SrSn3." (p. 5)

**Internal evidence.** S3 shows uniformity over 40 nm at five R_N from 100 to 0.625 MΩ, so not the entire range. A junction effect set by R_N would be spatially uniform too. At 0.30-0.70 T the 0.01 MΩ spectra of Fig. 3(c) stay deeper and broader than the 50 MΩ ones (D-07), so R_N independence in field is shown only down to 0.1 MΩ. The Pb control (S1b) is labelled 0.1-50 MΩ, while SrSn3 data reach 0.01 MΩ (Fig. 3c) and 0.005 MΩ (S4).

**Literature.** Contact sets in near 2e^2/h (12.9 kΩ) [C-005]. A preprint reports on SrSn3 films that a normal-state zero-bias valley deepens as the tip is lowered and states that its junctions, over its own setpoint range, stayed below point contact [C-006].

**Alternatives.** Point contact below about 13 kΩ; dynamical Coulomb blockade; tip change.

**Standard practice.** Control over the same range (P-5, P-19).

**Strongest reading.** The evolution is uniform in space and absent on Pb between 0.1 and 50 MΩ; S6(c) adds that it vanishes at 0.30 T down to 0.1 MΩ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S1, S3, S4, S6; C-005; C-006
- **Would settle it:** A control (Pb, Ag, or SrSn3 above Bc2) over the whole 0.005-200 MΩ range, with reversibility and I(z) records.
- **Summary:** Homogeneity excludes local contamination, not junction effects; the Pb control stops two decades in resistance above the lowest values used.

### C-06: Two-gap behaviour in all films

**Claim (verbatim).** "Remarkably, the two-gap behavior is universally observed across all films investigated [Fig. S4 [32]]" (p. 5)

**Internal evidence.** R_N series or Δb values appear for 78, 37.6, 30.6 and 5 nm. Fig. 2(d) has Δs but no Δb for 6.6 and 15.1 nm.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** All samples named with data (P-12).

**Strongest reading.** The crossover is seen in the four films shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Fig. S4
- **Would settle it:** Show R_N series for the 6.6 and 15.1 nm films, or name the films included.
- **Summary:** Δb is shown for four of the six film thicknesses used elsewhere.

### C-07: Surface gap independent of thickness

**Claim (verbatim).** "remains nearly unchanged over the entire thickness range, consistent with its surface origin." (p. 5, Fig. 2(d))

**Internal evidence.** Read values: 0.95 to 1.10 meV over six thicknesses, about 14 % spread, the lowest at 5 nm; error bars of order 0.06 meV. One film per thickness is shown. For 78 nm, Fig. 2(c) gives 0.92 meV against 1.10 meV in Fig. 2(d) and 1.12 in Fig. 2(b); the difference is not explained and is taken up in the methods review (Topic 3).

**Literature.** None needed.

**Alternatives.** A weak thickness dependence within scatter.

**Standard practice.** Number of films and spread stated (P-16).

**Strongest reading.** No strong thickness dependence of the large-R_N gap.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. S4
- **Summary:** Δs^pp stays within about 0.95-1.10 meV from 5 to 78 nm.

### C-08: Larger gap decreases in thinner films

**Claim (verbatim).** "demonstrating a pronounced thickness dependence of the bulk superconducting state." (p. 5, Fig. 2(d))

**Internal evidence.** Fig. 2(d): 1.90, 1.67, 1.56, 1.45 meV at 78, 37.6, 30.6, 5 nm, with error bars up to 0.13 meV. S4 low-R_N plateaus (1.68, 1.56, 1.52) show the same order. For the two thinnest, the plateau is reached only at junctions of 5-30 kΩ, which tempers confidence. The "bulk" label is judged in C-03.

**Literature.** None.

**Alternatives.** Different junction regimes per film.

**Standard practice.** Same R_N for all films would be the cleaner comparison.

**Strongest reading.** The low-R_N apparent gap is smaller in thinner films.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. S4
- **Summary:** The low-R_N gap falls monotonically from 1.90 to 1.45 meV over four films.

### C-09: Decrease of about 31 %

**Claim (verbatim).** "decreases by approximately 31% as the film thickness is reduced from ~ 78 nm to ~ 5 nm" (p. 5)

**Internal evidence.** From Fig. 2(d): (1.90 - 1.45)/1.90 = 24 % (about ± 8 % from the error bars); 1.90/1.45 = 1.31. From the plateaus of Fig. 2(b) and S4(f), (1.86 - 1.52)/1.86 = 18 %.

**Literature.** None.

**Alternatives.** Different input values than plotted.

**Standard practice.** Derived numbers reproducible (P-13).

**Strongest reading.** A decrease of roughly 20-25 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)
- **Would settle it:** State the two values used.
- **Summary:** The plotted values give a 24 % decrease; 31 % is the increase from 5 to 78 nm.

### C-10: Crossover resistance Rc falls with thickness

**Claim (verbatim).** "Furthermore, Rc decreases significantly with decreasing film thickness." (p. 5, Fig. 2(d))

**Internal evidence.** Midpoints read: 78 nm ≈ 10 MΩ, 37.6 nm ≈ 15 MΩ, 30.6 nm ≈ 0.08 MΩ, 5 nm ≈ 0.01 MΩ. So 78 and 37.6 nm do not follow a decrease, and 30.6 and 37.6 nm differ by a factor of order 100 for a 7 nm change. Rc is not defined and Fig. 2(d) shows only a smooth grey curve.

**Literature.** None.

**Alternatives.** Tip-to-tip differences between films.

**Standard practice.** Data points for derived quantities (P-14).

**Strongest reading.** The two thinnest films shown cross over at R_N about two to three orders lower than the two thickest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), Fig. S4(d-f), Fig. 2(d)
- **Would settle it:** Define Rc, plot its values with uncertainties on a labelled axis.
- **Summary:** Thin films cross over at far lower R_N, but the trend is not monotonic and the curve has no data points.

### C-11: Rc trend reflects reduced bulk spectral weight

**Claim (verbatim).** "This behavior is consistent with the progressively reduced spectral weight of the bulk superconducting channel in thinner" (p. 5)

**Internal evidence.** No estimate links thickness to tunneling weight. STM samples states at the surface; a change of thickness from 37.6 to 30.6 nm has no stated route to a hundredfold change in required conductance.

**Literature.** Contact physics at kΩ resistances [C-005].

**Alternatives.** Different tips, interface scattering, or contact.

**Standard practice.** Quantitative model (P-6).

**Strongest reading.** The trend is compatible with the idea but does not test it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-005
- **Would settle it:** Measured I(z) and a model of the bulk weight against thickness.
- **Summary:** No weight is measured or modelled, and the abrupt step between 37.6 and 30.6 nm is not what gradual weight loss suggests.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04, C-07, C-08
- Registry changes made in this phase: none
