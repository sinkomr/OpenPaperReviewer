# Group E: Atomistic simulation

Values "read" from Fig. 8 are contour bins sampled by pixel from the panels rendered at 300 dpi; a bin is a factor of about 1.2 wide on the logarithmic colour scale of panel a, 0.1 wide in panel b and 0.025 g cm^-3 wide in panel c.

### E-01: Incorporated Ar concentration

**Claim (verbatim).** "the average incorporated Ar concentration remains nearly constant at 1.23 ± 0.37" (Sec. II C, p. 13; units nm^-3, "across all stoichiometries")

**Internal evidence.** The number is stated; no figure or table shows Ar content. The maps cover flux ratios from 0 (no ions, hence no Ar) to 1, so an average "across all stoichiometries" must be taken over some set of ion doses that is not specified. A spread of 30 % is quoted as "nearly constant". The inference drawn from it (that structural changes are governed by the network response and not by Ar uptake) depends on the Ar content being similar across x at equal dose, which is not shown.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** The Ar content as a map like Fig. 8, or its definition (P-3).

**Strongest reading.** Some average of retained Ar over the simulated cells is 1.23 nm^-3 with a 30 % spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II C p. 13
- **Would settle it:** Retained Ar density against x at fixed flux ratio.
- **Summary:** The value is stated without data or a definition of the average, so its constancy across stoichiometry cannot be checked.

### E-02: Three defect types separated by an order of magnitude each

**Claim (verbatim).** "occupy systematically distinct density scales, approximately separated by one order of magnitude each." (Sec. II C, p. 13-14; said of Si dangling bonds, non-bridging oxygen and oxygen vacancies)

**Internal evidence.** Read from Fig. 8a over the whole map: dangling bonds 2.1-10.4 nm^-3, non-bridging oxygen 0.5-4.7 nm^-3, vacancies 0.05-0.9 nm^-3. The order dangling bonds > non-bridging oxygen > vacancies holds at every point sampled. The separations at equal x and flux ratio are smaller than a decade in most of the map: dangling bonds to non-bridging oxygen about 1.5 (x = 2.0, ratio 1) to 8 (x = 1.5, ratio 1e-3), typically 3-5; non-bridging oxygen to vacancies about 3 (x = 1.25, ratio 0.1) to 18 (x = 2.0, ratio 1), typically 3-5. A further check: 2.1-2.5 dangling bonds per nm^3 in the unbombarded x = 2.0 cell is about 10 % of its Si atoms (22 nm^-3 at 2.2 g cm^-3) counted as under-coordinated with the 1.8 Å cutoff, a large fraction for a reference glass; the sensitivity of the counts to the cutoffs is not reported (P-11, P-14).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Not at issue.

**Strongest reading.** The three defect counts are ordered everywhere and separated by factors of about 3-5 each, a decade or more only in parts of the map.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Would settle it:** The ratio maps n_DB/n_NBO and n_NBO/n_VO.
- **Summary:** The ordering holds everywhere, but the separations read from Fig. 8a are typically factors of 3-5, not one order of magnitude each.

### E-03: "Comparable range" of vacancy densities as cross-scale consistency

**Claim (verbatim).** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency" (Sec. II C, p. 14)

**Internal evidence.** The ranges overlap: MD vacancy counts span 0.05-0.9 nm^-3 (Fig. 8a), the device-model values 0.03-6 nm^-3 (Fig. 6a), the map 0.09-1.1 nm^-3 (Fig. 6b). This, the paper's only forward-reverse comparison, compares ranges, not profiles; the reviewer compared profiles. Fig. 7 gives the radial path: centre x = 1.71 with flux ratio near 1 (D-04); edge x = 1.26 with the ion flux at 7 % of its central value, so a flux ratio between 0.07 (uniform Si flux) and 1 (Si flux falling with the ion flux; its profile is not shown). Fig. 8a along that path reads: vacancies 0.61-0.73 nm^-3 at the centre and 0.49-0.90 nm^-3 at the edge, a ratio of 0.7-1.5; dangling bonds 9.0-10.4 then 7.3-10.4 nm^-3; non-bridging oxygen 2.1-2.5 then 1.7-3.1 nm^-3. The reverse map rises 3- to 9-fold (C-05). The MD defect counts are thus flat along the path, the fall in ion flux offsetting the fall in oxygen content. The MD ion energy also exceeds the simulated one (E-08).

**Literature.** The device-model values were chosen, not inferred [C-001], and are not "direct physical concentrations" (p. 26).

**Alternatives.** Coincidence of two quantities each spanning one to two decades; nothing excludes it.

**Standard practice.** Forward and reverse results compared along the same coordinate (P-12, P-16); the claim needs it.

**Strongest reading.** The MD vacancy counts and the device-model values overlap in order of magnitude. Their radial profiles, which the paper does not compare, do not agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; Fig. 7; Fig. 8a; Sec. V B p. 26; C-001
- **Would settle it:** The MD vacancy density evaluated along the simulated x(r) and flux-ratio(r), with the simulated Si flux profile, overlaid on Fig. 6b.
- **Summary:** The ranges overlap, but along the simulated radial path the MD defect counts stay flat while the reconstructed map rises three- to ninefold.

### E-04: Topological transition near x ≈ 1.7

**Claim (verbatim).** "the Si-Si to Si-O bond ratio identifies a stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes." (Sec. II C, p. 14)

**Internal evidence.** Fig. 8b, drawn with ten contour levels, reads: ratio below 0.1 for x >= 1.7, 0.2-0.3 at 1.5, 0.5-0.6 at 1.25, 0.9-1.0 at 1.0, almost independent of ion dose. It rises smoothly; x ≈ 1.7 is where it crosses the lowest level. Reviewer's check: bond counting in a fully coordinated network gives n_Si-Si/n_Si-O = (2 - x)/(2x), which reaches 0.1 at x = 1.67 with no transition. The bond ratio therefore identifies none. Fig. 8a does show a change of behaviour there: at the lowest dose the vacancy count rises about fourfold from x = 2.0 to 1.7 (0.05-0.06 to 0.21-0.26 nm^-3) and 1.5-fold from 1.7 to 1.0; dangling bonds behave alike. Cautions: one chain of cells (p. 28) without error bars (P-3, P-29); smoothing as wide as the composition step (p. 30; P-11); and ratios for x <= 1.25 about twice the bond-counting value (0.9-1.0 against 0.5 at x = 1.0), implying about six neighbours per Si under the stated cutoffs (P-14).

**Literature.** Ref. [43], cited for a transition near x ≈ 1.5, was confirmed only as a record [C-011].

**Alternatives.** A crossover produced by the vacancy definition (Si pairs at 2.7-3.2 Å are vacancies, closer pairs Si-Si bonds; p. 29).

**Standard practice.** An order parameter with a change of slope and uncertainties from independent samples (P-29).

**Strongest reading.** The counted vacancy and dangling-bond densities grow quickly with oxygen loss down to x ≈ 1.7-1.8 and slowly below; a topological transition is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; Fig. 8b; Sec. V C p. 28-30
- **Would settle it:** Line plots of the defect and bond densities against x at fixed dose, unsmoothed, with error bars from independent cells.
- **Summary:** Defect counts do change slope near x ≈ 1.7-1.8, but the bond ratio varies smoothly and 1.7 is simply its lowest contour level.

### E-05: Simulated density and stress within experimental ranges

**Claim (verbatim).** "remain within experimentally reported ranges for ion-assisted sputtered silica, including densities of 1.91–2.38" (Sec. II C, p. 15; simulated density and residual stress "between −53.48 MPa and −456.45 MPa" against densities of 1.91-2.38 g cm^-3 and stresses of -1 to -440 MPa [38] and -90 to -300 MPa [39])

**Internal evidence.** Density: Fig. 8c reads 2.20-2.30 g cm^-3 at x = 2.0 over all doses, inside 1.91-2.38. Stress: the simulated extreme of -456 MPa lies just outside the quoted -1 to -440 MPa and well outside -90 to -300 MPa; and the SI states that stress differs by "up to 166.56 %" between the two relaxation protocols (SI p. 10), so stress values quoted to 0.01 MPa are not meaningful to that precision.

**Literature.** Refs. [38] and [39] could be confirmed only as records [C-009], [C-010]; the quoted ranges were not checked.

**Alternatives.** Not applicable.

**Standard practice.** A validation states the uncertainty of the simulated value (P-29).

**Strongest reading.** The simulated density of the x = 2 cells lies inside the quoted experimental range; the simulated stress is of the quoted order but protocol-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c; Sec. II C p. 15; SI p. 10
- **Would settle it:** Stress from the equilibrated cells with its spread, set against the cited ranges.
- **Summary:** Density lies inside the quoted range; the stress extreme slightly exceeds it and stress varies by up to 166 % with the relaxation protocol.

### E-06: Density trend "consistent with" experimental reductions

**Claim (verbatim).** "consistent with experimentally observed reductions in density and increasing open volume with increasing oxygen deficiency in SiOx" (Sec. II C, p. 15; said of the simulated mass density below x ≈ 1.7)

**Internal evidence.** Fig. 8c shows the simulated density rising as oxygen is removed: at the lowest dose 2.20-2.22 g cm^-3 for x = 2.0 to 1.7, 2.23-2.25 at 1.5, 2.30-2.32 at 1.25 and 2.35-2.37 at 1.0; at flux ratio 1, 2.28-2.30 rising to 2.38-2.40. The SI says the same in words: "The reduced oxygen content together with the increasing mass density (see main text) results in noticeably smaller simulation cell volumes" (SI p. 5). The simulated trend is an increase of density with oxygen deficiency, the opposite of the "reductions in density" it is said to be consistent with. The SI's own material table uses 2130 kg m^-3 for SiO against 2200 for a-SiO2 (Table S1), the experimental direction.

**Literature.** Ref. [40]'s abstract reports, for plasma-deposited films, "an open volume fraction in the form of subnanometric cavities that are positively correlated with oxygen deficiency" [C-006]: more open volume at lower x, as the paper says of the experiment.

**Alternatives.** The sentence may intend only that density depends on composition in both simulation and experiment; read that way it is uninformative, and the opposite signs remain.

**Standard practice.** This is the one experimental comparison offered for the Si-rich cells (P-29); it does not validate them.

**Strongest reading.** Simulation and the cited experiment both show a composition dependence of density, with opposite sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c; SI p. 5; Table S1; C-006
- **Would settle it:** Simulated density against x beside measured densities of SiOx films of known composition.
- **Summary:** Fig. 8c and the SI show simulated density rising as oxygen is removed, opposite to the experimental reduction it is called consistent with.

### E-07: Robustness to the short relaxation

**Check.** The SI (p. 10) gives mean deviations between impact-series and additionally equilibrated cells of 3.22 % (dangling bonds), 1.80 % (non-bridging oxygen), 19.18 % (vacancies), 0.01 % and 1.92 % (bond densities) and 0.09 % (density), and up to 166.56 % for stress, which the paper excludes from the main maps for that reason. Against maps spanning factors of 5-20 these are small, so "largely unaffected" holds. The vacancy count, the descriptor the paper's argument uses, is the least robust of the structural ones, and 100 ps is still short for network relaxation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The SI's test shows structural descriptors changing by 0.01-19 % on further equilibration, small against the ranges of the maps.

### E-08: MD ion energy of 35 eV "based on the plasma simulations"

**Claim (verbatim).** "at random lateral positions with an impact energy of approximately 35 eV, based on the plasma simulations introduced in the preceding section." (Sec. V C, p. 29; Fig. 8 caption: "mean ion energies of 35 eV")

**Internal evidence.** The plasma simulation's mean Ar+ energy at the substrate is 26.5-28 eV at the centre and 16-17 eV at the edge (Fig. 7c; text p. 12: "25 − 27 eV" and "up to 17 eV"). The peak plasma potential is about 30 V (SI p. 4; colour bar maximum 32 V in Fig. S4), which bounds the energy an ion can gain on the way to the grounded substrate. A value of 35 eV is above every mean energy in Fig. 7c, by 25 % at the centre and a factor of two at the edge, and above the peak potential. The MD energy is therefore not the one the plasma simulation gives. At these energies, close to displacement thresholds, defect production depends strongly on energy, and the radial fall in energy is not represented in the MD at all.

**Literature.** None needed.

**Alternatives.** The 35 eV may include an allowance not described (a sheath at a floating substrate, for instance); the paper states that the substrate is grounded.

**Standard practice.** Inputs passed between scales should match (P-15, P-4).

**Strongest reading.** The MD used a single ion energy somewhat above the simulated range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c; Sec. II C p. 12; Sec. V C p. 29; Fig. 8 caption; Fig. S4
- **Would settle it:** MD maps recomputed at 17 eV and 27 eV.
- **Summary:** Fig. 7c gives mean ion energies of 16-28 eV, so the 35 eV used in the MD is not the plasma simulation's value.

### E-09: Electron heating not the primary origin

**Check.** The SI treats the full 25 eV of one electron as deposited at once in a single surface cell of a 6 nm film and finds the temperature spike gone within about 1-10 ps (Fig. S5, Eq. S1, Table S1), a deliberate upper bound. The inference that electron heating is not the main cause of structural change follows from that bound. The thermal parameters for SiO are given without a source, and "observed structural modifications" refers to simulated, not measured, structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An upper-bound heat estimate in the SI shows single-electron heating dissipating within picoseconds, which supports the statement.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04 (F-01, F-04)
- Registry changes made in this phase: none
