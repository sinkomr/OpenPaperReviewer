# Group F: Interpretation and mechanism

### F-01: Electron-phonon interactions play an important role

**Claim (verbatim).** "These results suggest that electron–phonon interactions play an important role in the anomalous temperature dependence of the optical band gap in TiNCl" (Abstract)

**Internal evidence.** The inference is by exclusion: expansion cannot account for the shift (C-04), so the remaining intrinsic temperature dependence of an interband gap is electron-phonon renormalization (the standard description, with the Fan and Debye-Waller terms, F-05). It carries most weight for the +26 meV rise above 50 K, which appears in the raw PL peak, the fitted edge and the DR edge (B-04, B-05). No electron-phonon quantity is calculated or measured (the paper leaves "a quantitative evaluation" to future work, p. 6). The hedge "suggest" matches this evidence. The non-phonon routes (localization, bound excitons, B-05) apply to the emission band; they do not attach to the gap as such, so they bear on whether the PL tracks the gap (Group B) and not on this inference.

**Literature.** C-003 and C-004 show that anomalous Eg(T) in other materials is described this way; C-005 supports the Fan/DW decomposition.

**Alternatives.** See B-05; for the rise above 100 K no other intrinsic mechanism is offered.

**Strongest reading.** If the PL-derived Eg tracks the gap, an electron-phonon contribution is the expected cause of its change beyond expansion; the claim is worded as a suggestion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4, p. 4-5; C-003; C-004
- **Summary:** By exclusion of expansion, electron-phonon renormalization is the expected cause; the wording is a suggestion.

### F-02: Low- and higher-energy phonons drive the decrease and the increase

**Claim (verbatim).** "with low- and higher-energy phonons contributing to the low-temperature decrease and the higher-temperature increase, respectively" (Abstract; also Sec. III D, Sec. IV)

**Internal evidence.** The sign assignment is read from the fit: the term with the larger effective energy has A > 0, the smaller A < 0. Three things stand between that and a statement about phonons. (1) The energies are loosely set or unset (D-02, D-05): E1 ≈ 4-12 meV, E2 anywhere up to ≈ 6 meV, so the fit does not choose the DOS features named. (2) Features exist near the fitted values (E-04, E-05): a Cl double peak 1-2 meV above E1, and a spike at 1.2 meV, whose match to E2 is not informative. At 100-300 K kBT = 8.6-25.9 meV, so all modes up to ≈ 25 meV, including the 23-24 meV Ti/Cl peak, contribute; E1 is a weighted average with unknown weights. (3) No electron-phonon coupling is calculated; the paper leaves the Fan and Debye-Waller evaluation to "future work".

Size check (order of magnitude; DOS read from Figs. 6c, 7b, ± 50 %): in the classical limit a mode group contributes a slope ∝ N g²/E² (N modes, coupling g, energy E). The 0-6 meV continuum holds ≈ 0.03 states (0.0045 states/meV × 6 meV) against ≈ 1.5-2 states in the Cl band, N1/N2 ≈ 50-70; the fitted slope ratio is 0.207/0.344 = 0.60, so g2²/g1² ≈ 0.60 × 60 × (1.24/8.93)² ≈ 0.7. Comparable couplings suffice, so the assignment is plausible, not established.

**Literature.** C-004 compares fitted energies with DOS peaks as a correlation, with the order of regimes reversed. C-003 used isotope substitution on CuCl (+364 µeV/amu for Cl mass, −76 µeV/amu for Cu mass); that test is available here (35Cl/37Cl, 14N/15N) and is not made.

**Alternatives.** The same curve with other effective energies assigned to other mode groups; or a localization curve (C-001) written as two terms.

**Standard practice.** A fitted oscillator is assigned by isotope substitution, Raman or neutron measurement, or a computed mode-resolved renormalization (P-29).

**Strongest reading.** The fit needs a positive term with energy of order 5-11 meV and a negative term below ≈ 6 meV; the DOS has a Cl band at 10-11 meV and a small spike at 1.2 meV on a low-energy continuum. That these groups carry these terms is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Table I, Fig. 3, Fig. 6(c), Fig. 7(b), p. 5-6; C-003; C-004
- **Would settle it:** Isotope substitution (35Cl/37Cl) shifts of Eg(T), or a mode-resolved electron-phonon calculation for TiNCl.
- **Summary:** Fit needs opposite signs; which phonons carry them is untested (E1 ≈ 4-12 meV, E2 free).

### F-03: The higher-energy oscillator represents the Cl-dominated modes

**Claim (verbatim).** "we interpret the anomalous high-energy shift of Eg above 50 K as arising from the combined contribution of these Cl-dominated phonon modes over a finite energy range, effectively represented by the higher-energy oscillator (i = 1)" (Sec. III D, p. 6)

**Internal evidence.** The only evidence is the proximity E-04 (8.9 against 9.7-11 meV), within a fit-allowed range of ≈ 4-12 meV (D-02). The 23-24 meV Ti/Cl peak and other modes are not excluded as contributors above 100 K, where they pass into the classical regime. Plausibility: weight per mode group goes as DOS/ω, so a band with the largest DOS peak (≈ 1.6 states/meV at 10.6 meV) is a natural leading contributor, which is a reason to expect it and not a test of it.

**Literature.** C-004 compares in the same manner.

**Alternatives.** A coupling dominated by Ti-N modes at 23-60 meV or by the low-energy continuum, represented by the same effective energy.

**Strongest reading.** A Cl-dominated band lies close to the fitted E1 and, by its large DOS, is a plausible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 6(c), Table I, p. 6
- **Would settle it:** Mode-resolved electron-phonon coupling from first principles, or Cl-isotope dependence of Eg(T).
- **Summary:** Proximity of E1 to the Cl band, inside a wide allowed range, is not a test of the assignment.

### F-04: The lower oscillator reflects acoustic phonons at the 3D-2D crossover

**Claim (verbatim).** "the lower one reflects low-energy acoustic phonons in the crossover region between three-dimensional and quasi-two-dimensional behavior" (Sec. IV, p. 7; Sec. III D, p. 6-7)

**Internal evidence.** Text and Fig. 7(b): the DOS rises roughly quadratically at the lowest energies (3D acoustic), then linearly above ≈ 1.5 meV (quasi-2D), with the spike at 1.2 meV between them; the paper reads this as the crossover. E2 itself is "an effective low-energy scale" with no fit constraint below ≈ 6 meV (D-05), so a link to the specific crossover energy is not made by the data. No calculation shows that the 0-6 meV modes couple to the gap, and the sign is read only from the fit. The low-energy interlayer physics is also the part of the PBE phonon calculation most sensitive to the treatment of van der Waals binding, and the paper does not state it (E-03, P-30), so the position of the crossover itself is uncertain. The DOS from Fig. 7(b) is consistent with a crossover shape, which is a statement about the calculation.

**Strongest reading.** The calculated DOS below ≈ 6 meV shows a crossover from steeper to slower growth near 1.2-1.5 meV; whether the fitted negative term reflects those states is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, D-05
- **Basis:** paper: Fig. 7(b), p. 6-7
- **Would settle it:** Low-temperature Raman or inelastic neutron scattering of the interlayer modes, with a calculation using a stated van der Waals treatment and a mode-resolved coupling.
- **Summary:** E2 is unconstrained from near 0 to ≈ 6 meV, so tying it to the crossover states is not shown.

### F-05: Fan and Debye-Waller description

**Check.** The statement is the standard description of electron-phonon gap renormalization. C-005 (Allen and Cardona, abstract opened) reports a calculation that includes "Debye-Waller (DW) terms and also self-energy terms", the latter being the Fan terms. Ref. [12] was not opened (book chapter, no identifier; not checked).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Allen and Cardona treat the Debye-Waller and self-energy (Fan) terms; [12] not opened.

### F-06: Precedents of competing contributions

**Check.** C-003 (CuCl, abstract opened): a two-oscillator lattice-dynamics model gives rates "consistent with the anomalous increase of the band gap with increasing temperature" and the gap responds with opposite sign to Cu and Cl mass. C-004 (chalcopyrites, abstract opened): "a rather peculiar nonmonotonic temperature dependence" analysed by "two Bose-Einstein oscillators with weights of opposite sign leading to an increase at low temperatures and a decrease at higher temperatures". Both support the sentence. In C-004 the order is opposite to that in TiNCl (rise then fall, against fall then rise here), which does not affect the statement as written. Abstracts only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Summary:** Both cited abstracts describe opposite-weight oscillator terms for anomalous Eg(T).

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02 (none beyond the synthesis)
- Registry changes made in this phase: none
