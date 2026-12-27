# Group E: Interpretation and mechanism

Re-read for this group: p. 4–5, Fig. 4, SI IV (p. 17–18), SI V (p. 19–22, Eqs. 24–40, p. 22 rendered and viewed).

### E-01: Not resolution, not thermal broadening

**Claim (verbatim).** "This contrasting temperature dependence cannot be explained by the temperature-independent instrumental resolution nor by the thermal broadening commonly present in standard ARPES, as the latter should decrease as the temperature is lowered." (p. 4–5)

**Internal evidence.** The argument is about sign: a temperature-independent resolution cannot produce a temperature-dependent width, and thermal (Fermi-function) broadening shrinks on cooling, while the observed width grows. The logic is sound for the effect as measured (D-01). D-03's conversion also shows the 8.5 K width exceeds the expected resolution along E− while the 70 K width is about at it. Resolution could in principle vary between datasets if conditions changed (flux, space charge, sample charging), but nothing suggests such changes and none is expected for metallic Bi-2212.

**Literature.** Not needed.

**Alternatives.** Covered by the claim: resolution and thermal broadening. Others (ageing, fit artefacts) bear on D-01, not on this logical exclusion.

**Standard practice.** Show the resolution was unchanged between datasets, e.g. by a Fermi-edge width at each temperature (P-27, P-33). Optional for this argument.

**Strongest reading.** As stated, applied to the width change found in D-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Not static disorder

**Claim (verbatim).** "This anomalous behavior cannot be explained by instrumental resolution, static disorder or thermal broadening" (Abstract; the static-disorder part)

**Internal evidence.** Static disorder is not discussed in the main text or the SI. The paper elsewhere invokes "electronic inhomogeneity [41–43]" as what makes fluctuations effective (p. 5). A static inhomogeneity of the gap does not produce a temperature-independent broadening: its effect on any gap-dependent quantity scales with Δ(T), which grows on cooling. Whether such a distribution would broaden E− in pair emission is not worked out in the paper, so neither inclusion nor exclusion is shown.

**Literature.** The cited inhomogeneity works [41], [42] were not opened in this run; the statement above uses only the paper's own description of them.

**Alternatives.** Static, spatially varying gap or pairing amplitude over the 200 µm spot, whose spread grows with Δ(T).

**Standard practice.** An argument or calculation for the exclusion stated in the abstract (P-9, P-12).

**Strongest reading.** Not addressed.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; p. 4–5 (no discussion); p. 5 [41–43]
- **Would settle it:** a model of E− broadening from a static distribution of gaps (with the measured d-wave gap) compared with the observed temperature dependence.

### E-03: Points to scattering involving collective excitations

**Claim (verbatim).** "and instead points to scattering processes involving collective excitations of the superconductor." (Abstract)

**Internal evidence.** The paper offers two scenarios. SI IV is qualitative (diagrams, no calculation; detailed investigation "reserved for future work"). SI V derives that delayed scattering of one outgoing electron off a fluctuating bosonic field gives an E− profile controlled by a phenomenological damping Γd (Eqs. 35–40; Eq. 40 rechecked, E-07). Neither is fitted to the data, and SI V itself concludes the broadening "is therefore indicative of enhanced damping/dephasing of the outgoing high-energy electrons and/or a temperature-dependent reweighting of the contributing scattering processes" and that conclusions about the mode need "independent information about the temperature dependence of SΦ, which is beyond the scope of this work" (p. 22). Neither scenario explains why the E+ width stays constant (D-02): in SI IV energy is transferred between photoelectron and electronic system, which would also spread E+; in SI V the E+ dependence enters through SΦ(Q, E+ − Ω) and is not evaluated.

**Literature.** Collective spin and charge excitations in Bi-2212 are cited [35]–[37] (not opened in this run); they establish that such modes exist, not that they cause this broadening.

**Alternatives.** Static disorder (E-02); ageing or analysis artefacts (D-01); other temperature-dependent reweighting of channels, as SI V itself lists.

**Standard practice.** A quantitative model fitted to the E− and E+ profiles at several temperatures (P-9).

**Strongest reading.** If the E− broadening is intrinsic, scattering of the outgoing electrons off fluctuating modes is one mechanism that can produce E− broadening without E+ broadening in a simplified model; it is not shown to be the operative one.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: SI IV p. 18; SI V p. 22; Fig. 4d,e
- **Would settle it:** a fit of the SI V model (Γd, SΦ) to the full (E+, E−) maps at all temperatures, with an independent estimate of the mode spectrum.

### E-04: "can only arise" from collective degrees of freedom

**Claim (verbatim).** "it suggests that the double-photoemission process is subject to an energy redistribution that can only arise from its interaction with the collective degrees of freedom of the superconductor itself." (p. 4–5)

**Internal evidence.** "Can only arise" is an exclusion of all other explanations; only resolution and thermal broadening are excluded (E-01). Static disorder (E-02), measurement artefacts (D-01) and the reweighting that SI V itself names (p. 22) are not excluded.

**Literature.** None beyond E-03.

**Alternatives.** As E-03.

**Standard practice.** P-9.

**Strongest reading.** Resolution and thermal broadening are excluded; uniqueness of the collective-mode explanation is not.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4–5; SI V p. 22
- **Would settle it:** exclusion of static-disorder and analysis explanations by measurement or calculation.

### E-05: Unique access to excitations

**Check.** The sentence is conditional on E-04 ("would imply"), which is Unsupported. Nothing else in the paper shows that P(2)(E1, E2) gives access to excitations that other probes do not.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: p. 5
- **Would settle it:** a quantitative extraction of a mode property from the maps, compared with neutron or RIXS data.

### E-06: (E1, E2) distribution is a direct probe of collective modes (SI IV)

**Claim (verbatim).** "This implies that the distribution of the photo-electron energies in the (E1, E2) plane is a direct probe for collective modes in the cuprate superconductors." (SI IV, p. 18)

**Internal evidence.** SI IV argues by diagrams (Supp. Fig. S6) that intermediate-state Coulomb scattering, summed in RPA, can be represented as exchange of collective modes. No expression for the resulting (E1, E2) distribution is derived; the section ends "The detailed investigation … is reserved for future work." "Direct probe" requires showing that the distribution maps onto a mode property in a way that can be inverted, which is not done.

**Literature.** Not needed.

**Alternatives.** Other scattering channels (phonons, single-particle excitations) also redistribute energy.

**Standard practice.** A calculation of the distribution for a given mode spectrum.

**Strongest reading.** Collective modes can contribute to intermediate-state scattering; how they shape the (E1, E2) map is not derived.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI IV p. 17–18
- **Would settle it:** the computed P(2)(E1, E2) for a model mode spectrum.

### E-07: SI V model result

**Claim (verbatim).** "Thus, the broadening is controlled by the effective high-energy-electron damping/dephasing rate Γd, as well as by the spectral weight of the collective mode through SΦ, as shown by Eq. (35)." (SI V, p. 22)

**Internal evidence.** Eq. 38, e^{iE1τ} + e^{iE2τ} = 2e^{iE+τ/2} cos(E−τ/2), is an identity. Recomputing Eq. 37 at resonance: ∫₀^∞ e^{−Γdτ/2} cos(E−τ/2) dτ = (Γd/2)/[(Γd/2)² + (E−/2)²] = 2Γd/(Γd² + E−²); squared, 4Γd²/(Γd² + E−²)², which is Eq. 40. The statement follows from the model as derived, within its stated assumptions (equal matrix elements and propagators for the two scattering amplitudes; perturbative order Veff²Λ²; only the cross term kept). Note that Eq. 40 is a squared Lorentzian in E−, whereas the data were fitted with Lorentzians (Fig. 4); the model is not connected to the fitted widths.

**Literature.** The two-step framework follows [19] (abstract read, [C-006]) and [33] [C-002].

**Strongest reading.** As stated, as a model result.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-08: Strengthening condensate overcomes thermal suppression

**Check.** No calculation or measurement supports this sentence: the temperature dependence of the mode spectrum SΦ is not known (SI V says so, p. 22), and no link between condensate amplitude and Γd is derived. It is a hypothesis stated as an explanation.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p. 5; SI V p. 22
- **Would settle it:** a model of Γd(T) or SΦ(T) compared with Fig. 4f.

### E-09: Cuprate features make fluctuations effective

**Check.** "can make … particularly effective" is a plausibility statement without a criterion that could be tested; no estimate is made of how coherence length, gap anisotropy or inhomogeneity would set Γd. The cited works [41]–[43] (not opened) document inhomogeneity, not its effect on outgoing photoelectrons. To be testable it would need a predicted dependence of the E− width on, e.g., doping or disorder.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** measurements of the E− width on samples of different doping or disorder.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (F-03)
- Registry changes made in this phase: none
