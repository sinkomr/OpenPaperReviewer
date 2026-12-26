# Scrutiny, group D: Interpretation and significance

### D-01: DFT supports coupling

**Claim (verbatim).** "Density-functional-theory-based phonon calculations further support the interpretation of CF-phonon coupling in ErFeO3." (Abstract)

**Internal evidence.** The calculation is phonon-only: no CF levels or magnetoelastic term (II, p. 4), so it cannot show coupling. Against the measured TA energies (Fig. 2a, ±0.1 meV) the DFT branch reads 5.3 vs 3.3 meV at q = 0.1, 8.7 vs 5.8 at 0.2, 8.95 vs 7.7 at 0.3, 8.5 vs 8.85 at 0.4 and 9.5 vs 9.75 at 0.5. The first two differ by 2 to 3 meV, and the calculated maximum near q = 0.25 is absent from the data. Longitudinally, the DFT value at q = 0.1 is 6.9 meV against an assigned 3.7 meV.

**Literature.** The benchmark study combines ab initio phonons with neutron spectroscopy to identify coupling [C-007], read in abstract only.

**Alternatives.** The discrepancy could come from the functional, U values, magnetic configuration or supercell; these are not stated. Nothing shows it is caused by coupling, which would have to shift the TA by 3 meV far from the CF energies.

**Standard practice.** DFT is validated on branches away from the coupling before use (P-15).

**Strongest reading.** The calculation indicates acoustic phonons exist in the 0–12 meV window where the CF levels lie, so coupling is kinematically possible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 4a
- **Would settle it:** A calculation reproducing the measured acoustic branches, with a CF-phonon coupling term.
- **Summary:** DFT places acoustic branches in the CF energy range, but includes no coupling and misses measured energies by up to about 3 meV.

### D-02: temperature trend

**Claim (verbatim).** "The coupling effects become more prominent as the temperature increases from 300 K to 650 K, while a slight suppression is observed at 750 K." (Abstract)

**Internal evidence.** No quantity measuring 'prominence' is defined. Between 300 and 650 K the second CF softens by about 0.7–1.6 meV (transverse) and narrows at q = 0.3–0.5. Between 650 and 750 K, transverse widths are 2.05/2.15, 1.45/1.9 and 1.5/1.55 meV and intensities 1.15/0.65, 1.45/1.3 and 1.55/1.55k for q = 0.3–0.5, differences within the bars. Longitudinal values (Fig. 4) move in both directions.

**Literature.** No cited source bears on it.

**Alternatives.** Thermal population, Debye–Waller factor, Bose growth of overlapping phonons, ordinary temperature shift of CF levels and loss of Fe order between 300 and 650 K all change with temperature. None is separated.

**Standard practice.** Compare with population and Bose factors (P-12).

**Strongest reading.** The high-temperature spectra differ from those at 300 K in second-CF position and, transversely, width; 650 and 750 K are not distinguishable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4
- **Would settle it:** A stated coupling measure with uncertainty at three or more temperatures.
- **Summary:** Spectra differ between 300 and 650 K; the 750 K suppression is within uncertainties.

### D-03: renormalisation on both directions

**Claim (verbatim).** "Significant renormalization of the first and second CF excitations, located near 5 meV and 12 meV, respectively, was detected along both transverse and longitudinal directions" (Abstract)

**Internal evidence.** Second CF: 12.0–12.9 meV at 300 K against 10.9–12.3 meV at 650–750 K in both directions, so a shift of up to about 1.6 meV is seen. In the transverse data it is present at every q, including q = 0.1 where the phonon is far below, which points to a temperature effect more than to proximity. First CF: transverse 300 K values are 5.0–5.35 meV with no dispersion, and Fig. 2a has no high-temperature points. Longitudinally the only departure is about 7 meV at q = 0.3 (C-05).

**Literature.** Excited-state transitions near 5.2, 7.0 and 12.2 meV follow from the published level scheme [C-002].

**Alternatives.** Temperature dependence of CF parameters (lattice expansion), loss of the Fe exchange field, and excited-state transitions. None is excluded.

**Standard practice.** Define the bare energy and compare (P-13).

**Strongest reading.** The peak assigned to the second CF level lies about 1 meV lower at 650–750 K than at 300 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 4a
- **Would settle it:** Low-temperature reference energies and finite-temperature CF simulation at the same Q.
- **Summary:** Only the second CF shifts clearly; the first has no high-temperature transverse data and one disputed longitudinal point.

### D-04: weakened CF peaks re-emerge

**Claim (verbatim).** "CF excitation peaks that are strongly weakened by thermal population effects re-emerge in specific momentum regions through interaction with phonon modes." (Abstract; IV)

**Internal evidence.** Peaks near 11 meV are visible at q = 0.3–0.5 (Fig. 1b,c). Thermal population does weaken CF transitions strongly relative to base temperature, but from 300 K, the comparison made here, the ground population falls by only about 30% (B-05). The fitted intensities (Fig. 2b) are 0.3–0.65 of the 300 K values, at or below that expectation, so no revival is needed to explain a visible peak. 'Visible at large q but not small q' may also reflect that the q = 0.1–0.2 peaks sit on a large tail of the strong phonon and elastic signal.

**Literature.** The benchmark study separates CF from phonon by |Q| and temperature dependence [C-006].

**Alternatives.** A CF transition at its thermally reduced strength; a phonon branch at 9–13 meV (Fig. 5a) growing with the Bose factor, which is about twice as large at 750 K as at 300 K at 11 meV; excited transitions near 12.2 meV. Nothing excludes them.

**Standard practice.** P-11 and P-12 are not done.

**Strongest reading.** A peak near 11 meV is observable at 650 and 750 K at larger q.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2b; C-002
- **Would settle it:** |Q| dependence of the 11 meV peak: CF intensity follows the form factor, phonon intensity rises with Q².
- **Summary:** An 11 meV peak is visible at high T and q = 0.4–0.5, but a phonon-induced revival beyond what thermal population allows is not shown.

### D-05: renormalisation signature of hybridisation

**Claim (verbatim).** "The coupled excitations exhibit characteristic signatures of hybridization, including energy renormalization" (Abstract)

**Internal evidence.** Shifts of the second CF peak are seen (D-03). Hybridisation predicts shifts that grow as the phonon approaches the CF energy. In the transverse data at 650 K the shift from the 300 K value is largest at q = 0.3 (about 1.6 meV), smaller at q = 0.4 (0.85) and 0.5 (0.5), while the TA comes closest at q = 0.5. That is the opposite trend to the one expected.

**Literature.** A coupled Hamiltonian is how the benchmark study establishes hybridisation [C-006].

**Alternatives.** Temperature shift of CF levels; unresolved excited transitions. Not excluded.

**Standard practice.** No coupling constant or model (P-14).

**Strongest reading.** The peak energy changes with temperature and, weakly, with q.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 4a
- **Would settle it:** Coupled CF-phonon model fitted to both branches.
- **Summary:** Energy shifts exist but are not shown to come from hybridisation.

### D-06: intensity enhancement signature

**Claim (verbatim).** "intensity enhancement" (Abstract; III.C)

**Internal evidence.** Transverse fitted intensity (Fig. 2b, ±0.1k): 2.35–2.5k at 300 K, 1.15–1.55k at 650 K, 0.65–1.55k at 750 K for q = 0.3–0.5. Longitudinal (Fig. 4b): 300 K 1.45, 1.85, 2.0k; 650 K 1.75, 1.1, 1.7k; 750 K 1.4, 2.5, 1.2k for q = 0.3–0.5. Only scattered points exceed 300 K, without trend. Peak height in Fig. 1 is larger at transverse q = 0.4–0.5 because the fitted width halves (B-09), not because weight grows. Normalised to the 0.72 fall in ground population, the transverse ratios 0.3–0.65 still show no gain.

**Literature.** No cited source supplies intensities for these scans.

**Alternatives.** The authors can point to the taller peak at q = 0.4–0.5 (p. 5, Fig. 1b,c). Heights computed as 2A/(πW) from Figs. 2b and 2c reproduce those in Fig. 1, so Fig. 2b behaves as integrated area and the extra height is the narrowing already counted (B-09). It is not added intensity. The narrower peak could also be a different excitation, such as a phonon.

**Standard practice.** State what 'intensity' is (P-6).

**Strongest reading.** At q = 0.4–0.5 the high-temperature peak is taller than at 300 K only because it is narrower.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4b
- **Would settle it:** Integrated, normalised intensities with uncertainties.
- **Summary:** The fitted CF intensities fall on heating in the transverse data and show no consistent rise in the longitudinal data.

### D-07: spectral-weight transfer

**Claim (verbatim).** "Such behaviour strongly suggests a transfer of spectral weight from the phonon branch to the CF excitations through mode hybridization." (III.C, p. 10; IV)

**Internal evidence.** The inference rests on CF features becoming more prominent. Their fitted intensity is lower at 650–750 K than at 300 K along the transverse line (Fig. 2b) and mixed along the longitudinal (Fig. 4b). Phonon intensities are not plotted or compared with the Bose factor, so no loss is shown either.

**Literature.** No cited source bears on it.

**Alternatives.** Thermal depopulation accounts for a fall of the size seen (B-05); a phonon branch near 11 meV would add weight without any transfer.

**Standard practice.** P-12 and P-14 are not done.

**Strongest reading.** Features persist at high temperature with reduced fitted weight.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4b
- **Would settle it:** Sum-rule style comparison of CF and phonon integrated weight against T after Bose and Boltzmann correction.
- **Summary:** The CF-assigned weight goes down, not up, and no phonon loss is measured.

### D-08: linewidth narrowing and both branches

**Claim (verbatim).** "These signatures were observed for both transverse and longitudinal acoustic phonon branches and become considerably more pronounced at elevated temperatures." (IV, p. 11)

**Internal evidence.** 'These signatures' are renormalisation, linewidth narrowing, intensity redistribution and phonon-like dispersion. Fig. 4c longitudinal widths: 300 K 3.15, 2.85, 3.55, 3.8 meV for q = 0.2–0.5; the two high-temperature sets are 3.55/4.55, 3.5/4.0, 5.3/3.0, 2.85/3.65 meV. Five of eight are above the 300 K values, one is about equal and two are lower, the lower ones by about 0.6–1 meV against 300 K bars of about ±0.8–1.5 meV. The legend of Fig. 4c swaps the colour-temperature pairing used in 4a,b, which does not affect this. Longitudinal intensity is not systematically different (Fig. 4b), and phonon-like dispersion rests on a loose comparison (C-07).

**Literature.** None relevant.

**Alternatives.** Not applicable to the absence of narrowing.

**Standard practice.** P-10.

**Strongest reading.** A shift of the second CF peak is seen in both directions; narrowing only along the transverse line at q = 0.3–0.5. The narrower statement stands; 'all signatures for both branches' does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 4b
- **Would settle it:** Show longitudinal widths that fall on heating, or restrict the statement to the transverse line.
- **Summary:** Energy shifts appear in both directions, but Fig. 4c shows no longitudinal linewidth narrowing.

### D-09: modifications caused by coupling

**Claim (verbatim).** "Pronounced modifications of the excitation spectra, including energy shifts, intensity redistribution, and linewidth changes, were observed as a consequence of CF-phonon coupling." (Abstract)

**Internal evidence.** Temperature- and q-dependent changes are visible (B-09, D-03). No control at another |Q| or on a non-magnetic analogue, and no model.

**Literature.** CF-phonon coupling is well documented elsewhere [C-006, C-007], which makes it possible but does not show it here.

**Alternatives.** Temperature dependence of CF levels and populations; excited transitions [C-002]; Bose-enhanced phonons; fit-model choices on broad overlapping peaks.

**Standard practice.** P-4, P-11–P-14 are not met.

**Strongest reading.** The spectra near (2,0,4) change with temperature and q in ways that could include CF-phonon coupling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1–4; C-002
- **Would settle it:** |Q|-dependent and low-temperature reference measurements with a coupled model.
- **Summary:** Changes in position and width are observed; coupling as their cause is not demonstrated.

### D-10: compelling evidence for strong coupling

**Claim (verbatim).** "The overall experimental and theoretical results therefore provide compelling evidence for strong CF-phonon coupling in ErFeO3." (IV, p. 11)

**Internal evidence.** 'Strong' has no number: no coupling constant, gap or splitting is given. The intensity-enhancement and weight-transfer arguments disagree with Figs. 2b and 4b (D-06, D-07), and no transverse phonon-like dispersion is established (B-11). The longitudinal peak does fall from about 12.2 to 11.0 meV between q = 0.3 and 0.5, loosely like the calculated LA branch (C-07), and transverse widths halve (B-09); neither is compared with a model or a control.

**Literature.** In the benchmark study a pronounced anticrossing is seen even with small coupling constants [C-007], so strong coupling needs a measured size.

**Alternatives.** See D-09.

**Standard practice.** P-8, P-14.

**Strongest reading.** Some spectral changes are compatible with CF-phonon interaction; its strength is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4
- **Would settle it:** An observed anticrossing or a fitted coupling constant from a coupled model with |Q| controls.
- **Summary:** No coupling strength, anticrossing or control is shown, and several listed signatures fail against the figures.

### D-11: generalisation to orthoferrites

**Check.** One crystal of one orthoferrite was measured, near one reciprocal-lattice point, and strong coupling is not established there (D-10).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-10
- **Basis:** paper: IV
- **Would settle it:** Restrict to ErFeO3 and measure a second compound.
- **Summary:** One compound and unestablished coupling cannot demonstrate a family-wide property.

### D-12: model system

**Check.** 'Promising model system' has no stated criterion. It would become testable with a measured coupling strength and a tuning parameter that moves the levels, such as field or temperature, with resolvable branches.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: IV
- **Would settle it:** State what property makes it a model system.
- **Summary:** Too vague to test as written.

## Group D summary

- Verdicts: 0 Supported, 7 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
