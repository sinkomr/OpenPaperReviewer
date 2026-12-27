# Group E: Mechanism and interpretation

Passages, figures and the cited references were re-read for each block below. Fig. values read from plots carry a reading uncertainty of roughly 0.5 K (Tc) or 2% (R).

### E-01: Vacancy formation energies

**Check.** Ref. 7 (Hartman et al., Phys. Rev. Mater. 3, 114806) is a DFT and STEM study of apical oxygen vacancies in optimally doped YBCO; the abstract says isolated vacancies are equally favorable in the chain and apical sites [C-003]. The abstract does not give the 1.35-1.91 eV figures and the full text could not be reached, so the numbers are unchecked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** The full text of ref. 7.

### E-02: Formation energies are in the visible range, so light excites vacancies

**Claim (verbatim).** "Notably, these formation energies fall into the visible light energy range, meaning that laser illumination can energetically induce the excitation of oxygen vacancies." (p. 2)

**Internal evidence.** A formation energy is the energy cost of creating a vacancy by removing an atom to a reservoir; it is not the energy of an optical transition and does not by itself mean that a photon of that energy excites or creates vacancies. The paper offers no mechanism for the photon-to-vacancy step and no measurement of vacancy density. Photon energies of 400-900 nm are 3.10-1.38 eV (1240/wavelength in nm); the cited range of 1.35-1.91 eV corresponds to 918-649 nm, so it covers 700, 800 and 900 nm alike.

**Literature.** Ref. 7 is about the site preference of vacancies, not photoexcitation [C-003]; the photoinduced-oxygen picture of refs. 9-11 rests on oxygen vacancies acting as defect centers that change conductivity [C-009], which is a different statement from vacancy creation by the formation energy.

**Alternatives.** Energetic coincidence without a coupling path; thermal vacancy motion is negligible at the temperatures used.

**Standard practice.** Photoinduced vacancy formation is shown with a wavelength threshold and a direct measure of oxygen content. (Checklist: P-8, P-12, P-26.)

**Strongest reading.** The photon energies used overlap the range of computed formation energies; this does not show that light creates or excites vacancies.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-003
- **Would settle it:** A wavelength-threshold measurement of vacancy-related change (for example persistent photoconductivity versus photon energy) in the same films.

### E-03: Dome I is oxygen optimization

**Claim (verbatim).** "The initial Tc enhancement in Dome Ⅰ is likely attributed to laser-induced oxygen diffusion and optimization of the oxygen content (δ) in YBa2Cu3O7-δ, which strongly modulates superconductivity3–5." (p. 10)

**Internal evidence.** No oxygen content, c-axis change on illumination or persistent change after the light is removed is shown. The paper states that the films are "optimally doped" (A-05), so further oxygen optimization should not raise Tc; and the 1.0 K (or 0.4 K) rise is itself not distinguished from noise (C-01, C-05). Laser-induced oxygen diffusion at 86 K is not described or estimated, and the paper's own statement that the films have a low concentration of oxygen defects (D-04) cuts against it.

**Literature.** Refs. 3-5 concern Tc and Jc versus oxygen content. The photoinduced-superconductivity literature reports persistent photodoping by charge transfer, not diffusion, with relaxation over days [C-008, C-009]; the laser-writing literature reports that laser irradiation changes oxygen content irreversibly at high power [C-004]. These sources support the idea that oxygen-related effects exist, not that they cause the 1 K change here.

**Alternatives.** Noise or baseline drift (about 1 K between runs); thermal offset; history from the previous power steps.

**Standard practice.** The doping mechanism is shown by persistence after the light is removed, wavelength threshold, and an independent doping measure (P-25, P-27). (Checklist: P-8, P-12, P-25, P-27.)

**Strongest reading.** Oxygen-related photodoping is known in YBCO; its role in a 1 K rise here is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; p. 4 (optimally doped); p. 7 (low oxygen defects); C-008
- **Would settle it:** A dark re-measurement after each illumination step and an oxygen-content probe.

### E-04: Pair breaking and thermalization in Dome I

**Claim (verbatim).** "Concurrently, laser excitation induces Cooper pair breaking and electron thermalization, leading to superconducting suppression, collectively accounting for the balance of effects in Dome Ⅰ." (p. 10)

**Internal evidence.** Nothing measured in the paper (no time-resolved signal, no quasiparticle measurement) gives access to pair breaking or electron thermalization, and no quantitative balance between the two mechanisms is computed. A rise followed by a fall is described by two opposing terms, which fits any data with a maximum.

**Literature.** No source is cited here; the benchmark found shows that for films thicker than the penetration depth only thermal effects were observed in a laser study of Pb films [C-007].

**Alternatives.** Heating (an ordinary cause of Tc suppression under light); noise at the low-power end.

**Standard practice.** Pair-breaking contributions are separated from heating by time-resolved or intensity-modulated measurements. (Checklist: P-8, P-13, P-24.)

**Strongest reading.** Light can break pairs and heat the sample; the paper gives no measurement that apportions the two.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-007
- **Would settle it:** Intensity-modulated or time-resolved photoresponse across Tc.

### E-05: 900 nm photon energy matches a vacancy level

**Check.** The photon energy is right: 1239.84/900 = 1.378 eV. But 700 nm (1.77 eV) and 800 nm (1.55 eV) also lie within the cited 1.35-1.91 eV range, so a match to that range does not single out 900 nm, and a formation energy is not an excitation level (E-02). The 'anomaly' is a 0.14 K change at one point (B-05). The sentence is labelled a conjecture by the authors.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; Fig. 2d
- **Would settle it:** Finer wavelength scan around 800-950 nm with error bars.

### E-06: Dome II from carriers and lattice

**Claim (verbatim).** "With further increases in laser intensity, the subsequent Tc recovery and re-suppression form Dome Ⅱ, whose origin is presumably driven by the competition between nonequilibrium carriers and lattice dynamics, insights gleaned from magnetic field experiments (Fig. 4)." (p. 10)

**Internal evidence.** Fig. 4 is a resistive field experiment at one power; it does not probe lattice dynamics or carrier dynamics. The paper says that "the precise interplay ... remains unclear, particularly the origin of the second recovery in Dome Ⅱ" (p. 11), which contradicts the confident wording of the abstract (E-10). The dips in Fig. 4 are interpreted through D-08, which is itself unsupported.

**Literature.** Refs. 22 and 23 are cited for the vortex part (C-005, C-006); no source is cited for 'carrier-lattice competition' in YBCO under cw illumination.

**Alternatives.** A power-dependent thermal offset; sample history; noise.

**Standard practice.** Lattice and carrier dynamics are probed by Raman, time-resolved optical or diffraction measurements; none is made. (Checklist: P-8, P-13, P-24.)

**Strongest reading.** The origin of the second recovery is unknown, as the paper itself says on p. 11.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10 and p. 11 (origin 'remains unclear'); Fig. 4
- **Would settle it:** A measurement that probes lattice or carrier dynamics directly under the same illumination.

### E-07: Heating and thermal artifacts excluded

**Claim (verbatim).** "ensuring the observed double-dome structure reflects genuine nonequilibrium dynamics rather than thermal artifacts" (p. 10 (with "preventing cumulative heating"))

**Internal evidence.** The paper gives no measurement of film temperature under illumination. The incident power density is up to 833.0 mWcm-2 over a spot of radius 5.9 mm (area about 1.09 cm2), a beam power of about 0.17 W at 155.9 mWcm-2 and about 0.9 W at 833.0 mWcm-2 (uniform spot assumed), a large heat load for a cryostat stage. Rn at 90 K rises by about 15% at 155.9 mWcm-2 and up to 32% at about 242 mWcm-2 for the 300 nm film, and by 4-8% for the 15 nm film (Figs. 2f, 3d). Using the slope of the normal-state R(T) in Fig. 1f (about 0.0125 ohm/K near 2 ohm, roughly 0.6-0.8% per kelvin), these increases correspond to temperature rises of order 10-40 K if heating alone, the same order as the Tc suppression (up to 15 K at 417 mWcm-2); this is an order-of-magnitude comparison, not a measurement, since Rn can also change by photocarriers, and Rn(P) peaks at 242 mWcm-2 where Tc partly recovers, which a uniform temperature offset would not give. The I-V curves in Fig. 2h are hysteretic, and the paper itself names hot spots (D-01, D-02). The Tc suppression is stronger in the 300 nm film, which absorbs more of the light, than in the 15 nm film, as heating would give. The same paper states (p. 11) that "the possibility of localized laser-induced heating or hotspot effects cannot be quantitatively excluded". Fast electronic relaxation does not remove a steady offset between film and thermometer, which depends on the heat load and the thermal link; the 0 T curve in Fig. 4a shows the whole film thickness being suppressed, not only the top quarter (D-08). A recovery of Tc with rising power is the authors' best argument against heating, since a monotonic heat load gives a monotonic rise of film temperature; but the offset between film and thermometer need not be monotonic in the incident power (the heat transfer to the sample stage and the cryostat's regulation are not), Rn(P) is itself non-monotonic in the same range, and the paper gives no film-temperature record to show that the offset is monotonic.

**Literature.** A laser study of Pb films found that thermal effects accounted for the change in films thicker than the penetration depth [C-007]; known photoinduced effects in YBCO films are persistent rather than reversible [C-008].

**Alternatives.** Heating of the film and stage by the absorbed light (not tested); local hot spots (conceded); nonlinear thermal link of the cryostat stage; history dependence. None is excluded by a measurement.

**Standard practice.** A claim of non-thermal origin needs a calibrated film temperature under illumination (for example from the film's own resistance, or an on-film sensor) and a comparison at matched temperature, intensity-modulated or time-resolved response, or a second substrate (P-24, P-26). (Checklist: P-6, P-8, P-12, P-13, P-24, P-26.)

**Strongest reading.** The paper shows that Tc and Rn at a nominal temperature change under illumination; it does not show whether the film temperature, rather than a non-thermal parameter, changed.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 3 (spot radius 5.9 mm; power densities); Fig. 2f; Fig. 3d; Fig. 2h; p. 11 (heating cannot be excluded); C-007
- **Would settle it:** A film-temperature calibration under illumination at the powers used, or an intensity-modulated or time-resolved measurement, with repeated sweeps.

### E-08: Tc-Rn inverse trend corroborates the mechanism

**Claim (verbatim).** "Notably, the inverse trend between Tc (Fig. 2(d)) and normal-state resistance (Rn, Fig. 2(c)) also corroborates this mechanism, as photon-induced quasiparticle excitations and oxygen vacancy formation (in the visible laser range14) alter Rn while suppressing superconductivity." (pp. 10-11)

**Internal evidence.** The inverse Tc-Rn trend (B-02) is also what a small temperature offset gives, since the normal-state resistance of YBCO rises with temperature while Tc is read against a nominal temperature (see E-07). The trend therefore does not discriminate between the paper's mechanism and heating.

**Literature.** Ref. 14 (Tolpygo, Phys. Rev. B 53, 12462) studies electron irradiation at 20-120 keV of YBCO films and reports displacement energies of 8.4 eV for in-plane oxygen and at most 2.8 eV for chain oxygen [C-002]. It does not report vacancy formation by visible light; knock-on displacement by keV electrons is a different process. The abstract settles the point for what the source is about.

**Alternatives.** Heating; absorption differences between wavelengths.

**Standard practice.** A mechanism is corroborated by a measurement that heating would not reproduce. (Checklist: P-8, P-13, P-24.)

**Strongest reading.** Tc and Rn move oppositely across wavelengths; this does not select a mechanism.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-d; C-002
- **Would settle it:** A measurement in which heating and the proposed mechanism predict different Tc-Rn relations.

### E-09: Phonon-mode driving of transient superconductivity

**Check.** The general statement agrees with the literature: Mankowsky et al. (Nature 516, 71, 2014) report resonantly driven lattice modes in YBa2Cu3O6.5 favouring superconductivity [C-010]. Refs. 12 and 13 (Kaiser; Hu) were not opened beyond their records (C-015, C-016). Ref. 14 (Tolpygo 1996) is about electron irradiation damage, predates this literature, and is the wrong source for the phonon statement [C-002].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010; C-002
- **Would settle it:** Cite Mankowsky et al. or the original driving experiments for the phonon-mode statement.

### E-10: Attribution to oxygen, carriers and lattice

**Claim (verbatim).** "The observed non-monotonic superconducting behavior is attributed to the synergistic effects of oxygen stoichiometry modulation, nonequilibrium carrier dynamics, and lattice dynamics." (Abstract; pp. 10-11)

**Internal evidence.** None of the three named mechanisms is measured: no oxygen content, no carrier dynamics (no time-resolved data) and no lattice measurement (no Raman, diffraction or phonon data) is presented. The body text hedges every link ("likely", "presumably", "preliminary conjecture") and states that the interplay "remains unclear" (p. 11), while the abstract states the attribution without qualification. The sub-claims it rests on are each Unsupported (E-03, E-04, E-06), and heating, the most ordinary alternative, is not excluded (E-07).

**Literature.** The photoinduced-superconductivity literature supports that oxygen-related and lattice effects exist in YBCO [C-008, C-009, C-010]; none of the cited work reports the present dependence or tests these mechanisms in these films.

**Alternatives.** Heating; sweep-order history; thermal-link nonlinearity; sample-to-sample variation.

**Standard practice.** A multi-mechanism attribution needs a measurement for each mechanism, or a quantitative model that reproduces the dome positions and widths. (Checklist: P-8, P-12, P-13, P-14, P-24.)

**Strongest reading.** Oxygen-related, carrier and lattice effects are possible contributors to a photoresponse of YBCO; the data do not show that they cause the observed structure.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract; pp. 10-11 ('remains unclear'); Figs. 2-4 are resistive only; C-008
- **Would settle it:** A direct measurement of at least one of oxygen content, carrier dynamics or lattice response under the same illumination, correlated with the Tc structure.

### E-11: Photoinduced Tc enhancement by oxygen migration

**Check.** Federici et al. (ref. 10) support an oxygen-vacancy defect model of photoinduced persistent conductivity and superconductivity [C-009]; Nieva et al. (not cited) report Tc increases with decreasing resistivity and relaxation over days [C-008]. Refs. 9 and 11 were not opened beyond their records [C-011, C-017]. Whether the cited works describe oxygen migration and chain-to-plane charge transfer, rather than defect-centre excitation, could not be checked from abstracts.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-008
- **Would settle it:** The full texts of refs. 9-11.

### E-12: Oxygen content and Tc

**Check.** The abstract of ref. 7 states that Tc peaks near x of about 0.07 [C-003]. Ref. 3 (Cava et al., Physica C 156, 523) could be confirmed as a record only (C-012), so the 92 K figure and the delta above 0.55 threshold are unchecked.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003; C-012
- **Would settle it:** The full text of ref. 3.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 8 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-07, E-10
- Registry changes made in this phase: none
