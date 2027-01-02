# Group D: Temperature and chemical potential

### D-01: Dirac point shifts by 50 meV

**Check.** Fig. 4(e) puts the largest Δμ at 0.049 eV; S6 gives −240 to −190 meV. It is one temperature series, and how EDP and EF were determined is not stated (P-4). The cause is D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(a-c), 4(e), S6
- **Summary:** The arrows and the Δμ axis agree on about 50 meV.

### D-02: Shift is a thermal change of μ

**Claim (verbatim).** "The shift of the DP relative to EF indicates a T -induced decrease in the chemical potential (µ), consistent with the energy-dependent density of states near EF through Fermi-Dirac statistics" (p. 4)

**Internal evidence.** DP shift of 50 meV (D-01). No density of states, carrier density or calculation is given. Fig. 4(e) shows about 15 meV of the shift at its first step above 20 K.

**Literature.** Temperature-dependent shifts are reported in other materials [C-008, C-009] and μ(T) for n-type Bi2Se3 and p-type Bi2Te3 [C-007, abstract only]. None gives the size for this crystal.

**Alternatives.** Surface band bending that changes with time since cleaving, adsorption or UV exposure moves the bands relative to EF too; in a related telluride-selenide a low-temperature shift was traced to UV-assisted hydrogen adsorption [C-005]. The order of the temperature series and a return measurement are not reported.

**Order of magnitude (reviewer's estimate).** For a degenerate parabolic band, Δμ ≈ π²(kT)²/(12 E_F). With E_F = 20 to 100 meV above the band edge: 0.1 to 0.8 meV at 50 K and 1 to 5 meV at 130 K, against about 15 and 49 meV observed. Non-degenerate carriers, impurity ionization or several bands can give more, so this does not exclude a thermal origin; it shows the origin needs a demonstration.

**Standard practice.** Temperature cycling, or a fresh cleave measured in the other order (P-17).

**Strongest reading.** In this series the bands moved up by about 50 meV relative to EF between 20 and 130 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e), Note IV; C-005, C-007
- **Would settle it:** Repeat the series on cooling and on a fresh cleave: a thermal μ shift returns; aging does not.
- **Summary:** The band shift relative to EF is shown; that it is the intrinsic temperature dependence of μ is not.

### D-03: Feature and node fade with temperature

**Claim (verbatim).** "the resonant spectral feature and the intensity node progressively disappear with increasing T ." (p. 4)

**Internal evidence.** Fig. 4(d): clear minimum at 20 to 70 K, plateau at 90 to 110 K, monotonic fall at 130 and 150 K. The maximum is slightly higher at 90 K than at 20 K, so the loss is not strictly monotonic. Fig. S7 shows a weak remnant for kx > 0, as stated.

**Literature.** None.

**Alternatives.** Not applicable to the observation.

**Standard practice.** One series; repeats are not reported (P-13).

**Strongest reading.** As written. The text's "Above 130 K … no longer observed [Fig. 4(c)]" and "vanishes at 150 K" should be made consistent, since Fig. 4(c) is at 130 K and marks the feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4(d), S7
- **Summary:** The EDCs show the progressive loss.

### D-04: Suppression from loss of occupation

**Claim (verbatim).** "This suppression can be understood in terms of the decrease in µ, which reduces the occupation of the initial TSS states involved in resonant excitation" (p. 4)

**Internal evidence.** The paper argues it qualitatively (Note IV).

**Literature.** None needed.

**Alternatives.** Faster dephasing or scattering at higher temperature could also weaken a resonance.

**Reviewer's check.** Gaussian feature (FWHM 60 meV, centre E − EDP = 0.205 eV) cut by a sharp edge at 0.240 − Δμ eV. Predicted remaining weight at Δμ = 15, 17, 21, 35, 49 meV: 86, 83, 77, 55, 32 %. Read from Fig. 4(e): 72, 89, 84, 50, 23 %. The agreement is fair for so simple a model.

**Strongest reading.** As written ("can be understood"); this holds whatever moved EF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,e), Note IV
- **Summary:** A Fermi cutoff moving by the measured shift reproduces the loss approximately.

### D-05: Difference spectra show paired gain and loss

**Claim (verbatim).** "The difference spectra relative to 150 K [inset of Fig. 4(d)] resolve these features as a positive component associated with the resonant pathway and a negative component corresponding to the intensity node near E − EDP ≃ 0.15 eV." (p. 4)

**Internal evidence.** Read from the inset (±0.001): the 20 K difference is lowest, about −0.011, near 0.11 eV; about −0.004 at 0.155 eV; about −0.003 at the node, 0.16 eV. It is still about −0.009 at the inset's left edge, 0.09 eV. In the main panel the 150 K curve lies above the 20 K curve from roughly 0.07 eV, where no node or resonance is claimed.

**Literature.** None.

**Alternatives.** The 150 K spectrum has a stronger tail of the Dirac-point peak (thermal broadening, scattering, or a changed surface). Subtracting it gives a negative lobe with no suppression at low temperature. Nothing excludes this.

**Standard practice.** Show the full difference range and test other references and backgrounds (P-7, P-8).

**Authors' reply considered.** The difference is negative at the node (about −0.003 to −0.004 at 0.155 to 0.16 eV), and the 20 K curve lies below the 150 K curve there (Fig. 4(d)). That, and the positive component, stand; that the negative lobe corresponds to the node does not, since most of it lies below the node.

**Strongest reading.** Relative to 150 K, lower temperatures have more intensity near 0.2 eV and less at 0.07 to 0.17 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(d) and inset
- **Would settle it:** The difference over the whole range after removing the temperature dependence of the Dirac-point tail, measured for instance where no resonance exists.
- **Summary:** The positive part is shown; the negative part is largest well below the node and may reflect the reference tail rather than node suppression.

### D-06: Both components linear in Δμ

**Claim (verbatim).** "Both components depend linearly on ∆µ, which showcases the correlation of the resonant contribution and the intensity node." (p. 4)

**Internal evidence.** Six temperatures. Read from the panel, the positive values are 100, 72, 89, 84, 50, 23 % with bars of about ±4 (±16 for the last). Positive bars are about ±3.5 to ±5, and ±11 for the last. My weighted straight-line fit gives χ² = 19 for 4 degrees of freedom with the vertical bars alone and about 12 with the Δμ bars added, if the bars are one standard deviation (their definition is not given). The negative values carry bars of ±25 to ±33 %, which cannot tell a line from many other shapes.

**Literature.** None.

**Alternatives.** Two quantities that both fall with temperature correlate without being linked; the negative part may be the reference tail (D-05).

**Standard practice.** Error definition and goodness of fit (P-3, P-14).

**Authors' reply considered.** Both sets fall overall, and the node and the resonant maximum vanish together in the EDCs (p. 4, Fig. 4(d); D-03). No conclusion needs the fall to be a straight line, so the finding calls for a caveat only.

**Strongest reading.** Both integrated differences decrease as the shift grows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e)
- **Would settle it:** State the error bars' meaning, repeat points, and test the correlation with a node measure that does not use the 150 K reference.
- **Summary:** Both fall with Δμ; linearity is not established and the negative part is poorly defined.

### D-07: Competition tunable by temperature-induced μ shifts

**Claim (verbatim).** "This competition is tunable via temperature-induced shifts of the chemical potential" (Abstract)

**Internal evidence.** The near-EF maximum and the minimum fade between 20 and 150 K while the bands move up (D-03, D-01), on both branches (Fig. S7). The loss of weight agrees with a moving Fermi edge (D-04).

**Literature.** As D-02.

**Alternatives.** The shift may come from the surface and not from thermal statistics (D-02); temperature also changes lifetimes and dephasing. Only temperature was varied, so μ was never changed on its own.

**Standard practice.** Change one variable at a time: gating, surface dosing at fixed temperature, or a reversible cycle (P-6, P-17).

**Strongest reading.** The relative weight of the near-EF, intermediate-state-like feature fell on heating, consistent with its initial states emptying as EF moved down relative to the bands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Figs. 4, S7
- **Would settle it:** Dose the surface at 20 K to move EF, and separately cycle the temperature.
- **Summary:** Temperature changes the near-EF feature; competition and a thermal μ origin are not shown.

### D-08: Selective effect on the resonant channel

**Claim (verbatim).** "which selectively modify the resonant channel" (Abstract)

**Internal evidence.** EDCs normalized at the Dirac-point peak change most near E − EDP = 0.2 eV. They also change by roughly 20 % between 0.07 and 0.15 eV (150 K against 20 K, read from Fig. 4(d)), in the region assigned to the off-resonant tail. Normalization hides any change of the peak itself.

**Literature.** None.

**Alternatives.** A lower Fermi edge removes initial states in its energy window for every pathway. The effect falls on the resonant feature because that feature lies near EF.

**Standard practice.** Absolute or flux-normalized intensities (P-7).

**Authors' reply considered.** Note IV states the mechanism: the μ shift empties the initial states in the resonant window, while off-resonant excitation continues from lower-energy states. The data bear this out. Near E − EDP = 0.2 eV the Voigt term is several times the polynomial term (Fig. S1(b)), so what a lower Fermi edge removes there is mostly the resonant feature, which falls severalfold, against roughly 20 % changes in the tail, themselves of the opposite sense (150 K higher). The objection that the edge acts on every pathway therefore does not narrow the claim. Whether the shift is thermal is judged in D-02 and D-07.

**Strongest reading.** As written: heating removes the near-EF, intermediate-state-like feature and leaves the Dirac-point region.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(d), S6
- **Summary:** The shift empties the initial states where the resonant feature dominates, as the paper explains; normalization to the Dirac-point peak limits this to a relative change.

### D-09: Gating could do the same

**Claim (verbatim).** "The strong µ sensitivity suggests that similar pathway control could be achieved electrically through electrostatic gating." (p. 5)

**Internal evidence.** No gated measurement.

**Literature.** Refs. [10], [49]-[51] were not opened.

**Alternatives.** If part of the temperature effect is not due to EF, gating would reproduce less of it.

**Standard practice.** An outlook may be stated as such.

**Strongest reading.** Moving EF by gating would be expected to change the occupation of the states involved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Would settle it:** A gated or dosed 2PPE measurement.
- **Summary:** A reasonable, hedged extrapolation that is not tested.

### D-10: Node shifts upward at 130 K

**Claim (verbatim).** "Upon increasing T to 130 K, both the DP and the node shift upward" (p. 4)

**Internal evidence.** Note I defines the node energy as the intensity minimum between the two features. The 130 K curve of Fig. 4(d) falls monotonically. Figs. 4(c) and S6(b1) nevertheless mark a node "determined by the EDC analysis", and Note IV quotes −20 meV.

**Literature.** None.

**Alternatives.** The marker may be the 20 K energy shifted rigidly by the DP shift.

**Standard practice.** Report a position only where the feature is resolved (P-12).

**Strongest reading.** The minimum can be followed up to about 70 to 90 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d), Note I
- **Would settle it:** Say how the 130 K node and resonance energies were obtained.
- **Summary:** The 130 K curve has no minimum, so the stated way of finding the node cannot give its energy.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: D-01 split into D-01 and D-10
