# Group F: Mechanism and interpretation

Passages and figures were re-read before this group was judged. Checklist items (P-n) are in `01_checklist_and_references.md`. Claim ids look like C-01; citation ids (C-001 and so on) have three digits.

### F-01: Synergistic mechanism

**Claim (verbatim).** "The observed non-monotonic superconducting behavior is attributed to the synergistic effects of oxygen stoichiometry modulation, nonequilibrium carrier dynamics, and lattice dynamics." (Abstract; pp. 10-11)

**Internal evidence.** The data are resistance against temperature, I-V and dR/dT. None measures oxygen content, carrier dynamics (no time-resolved or optical probe) or lattice dynamics (no phonon or structural probe under light). The discussion (pp. 10-11) says the 'precise interplay ... remains unclear, particularly the origin of the second recovery', and that heating 'cannot be quantitatively excluded'. The three-part attribution is thus a list of candidates, not a result of the experiments. The oxygen element also conflicts with the claim of optimal doping (A-06).

**Literature.** Refs 3-5 support that Tc depends on oxygen content (record verified; ref. 3 abstract not reachable). Refs 7 and 14 do not give the energetics stated for them (G-04, F-09, F-05). C-005 and C-012 report persistent photodoping effects in underdoped YBCO, whose relevance to an optimally doped film is not argued. C-006 and C-007 show that continuous illumination can act thermally.

**Alternatives.** Heating of the film relative to the thermometer (not excluded; the I-V loops show self-heating at mA currents); bolometric response; instrument or calibration features that coincide in two films; photodoping persistence and order effects.

**Standard practice.** Mechanism claims in photo-excited superconductors rest on a probe of the proposed degree of freedom (time-resolved optical, THz or X-ray, oxygen content, Raman), and on a quantitative thermal control (P-10, P-11, P-27 to P-30).

**Strongest reading.** Apparent Tc in single runs depends non-monotonically on nominal laser power. Which mechanism, thermal or otherwise, produces that is open.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 10-11, 'the precise interplay ... remains unclear'; paper: p. 11, heating 'cannot be quantitatively excluded'; paper: Figs. 2-4, only R(T) and I-V data
- **Would settle it:** A quantitative film-temperature measurement under light and a persistence test; then a probe of the proposed mechanism, for example Raman for the O(4) line, which would be sensitive to oxygen changes.

### F-02: Dome I from oxygen optimisation

**Claim (verbatim).** "The initial Tc enhancement in Dome Ⅰ is likely attributed to laser-induced oxygen diffusion and optimization of the oxygen content" (p. 10)

**Internal evidence.** The mechanism is asserted. The paper says the films are optimally doped (A-06), but increasing Tc by 'optimisation' needs a film below the optimum. The enhancement is about 1 K, similar to baseline spread (C-01). The paper does not show that oxygen can move at the measurement temperature (70-90 K), or that the change persists after the light is off, both of which a photodoping explanation implies.

**Literature.** C-005 (abstract): photodoping effects in oxygen-deficient YBCO are persistent, with relaxation unobservable below 250 K. C-002 (abstract): laser writing changes oxygen content, at power densities of about 10^5 W/cm2 and with heating, far above those here. The cited refs 3-5 give the oxygen dependence of Tc, not photo-induced oxygen change.

**Alternatives.** Baseline scatter; heating-related change; persistent photodoping, which the paper does not test.

**Standard practice.** Photodoping claims test persistence and recovery after annealing or time (P-30).

**Strongest reading.** Candidate explanation; no data bear on it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 ('optimally doped') vs p. 10; paper: Fig. 2g, about 1 K
- **Would settle it:** Dark R(T) after illumination and after warm-up, Raman O(4) line, and a film of known underdoping.

### F-03: Pair breaking and thermalisation balance

**Check.** 'Balance' of an assumed Tc-raising effect (F-02) and an assumed Tc-lowering effect cannot be tested, because the paper gives no magnitude for either and the same words would describe a monotonic result. Standard alternatives, heating and bolometric response (C-006, C-007, abstracts), are not quantified. Would settle it: a calculation of expected Tc shifts from absorbed power, against the measured ones.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium

### F-04: Thermal artifacts excluded

**Claim (verbatim).** "The fast energy relaxation within the YBCO electronic system further mitigates thermal perturbations, ensuring the observed double-dome structure reflects genuine nonequilibrium dynamics rather than thermal artifacts." (pp. 10-11)

**Internal evidence.** The paragraph (p. 10) argues from the fast electronic relaxation time and heat dissipation of YBCO. It gives no absorbed power, thermal resistance, sample size or temperature rise. The next page says 'the possibility of localized laser-induced heating or hotspot effects cannot be quantitatively excluded'. Rn at 90 K increases with power in both films (Fig. 2f: about 1.42 to 1.89 ohm at 242 mW/cm2; Fig. 3d: 37.5 to 40.7 ohm at 833 mW/cm2), as a hotter film would show, although Rn also changes with disorder. Fig. 2h shows hysteretic I-V loops, which the paper itself ascribes to hot spots. Electronic relaxation times (picoseconds) set the response to pulses; a continuous beam of up to 0.9 W (B-01) heats the lattice and substrate, and the film temperature then depends on the thermal path to the thermometer. Rough scale: 0.15 W absorbed in a 5 mm x 5 mm area against a thermal resistance to the puck of the order of 10-50 K/W would give a few to several kelvin; these are my assumptions, not paper data, and show only that the effect cannot be dismissed. Non-monotonic apparent Tc with power cannot arise from a smooth heating law alone, so heating would need an additional ingredient (F-01 and C-03 alternatives).

**Literature.** C-006 (abstract): at 0.6 Tc a YBCO film responds identically to thermal and to continuous-wave optical stimulation. C-007 (abstract): for 15-50 nm films the optical response contains a bolometric component with a thickness-dependent decay. Both are consistent with the need to treat heating quantitatively; neither is a test of this sample.

**Alternatives.** Film-thermometer offset, bolometric response, hot spots, contact heating.

**Standard practice.** Film temperature measured under light (second sensor or the film's own R(T)), a heater substitution test, and an estimate of absorbed power (P-27, P-28, P-29).

**Strongest reading.** Thermal contributions are neither measured nor bounded; the paper itself leaves them open.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 11, 'cannot be quantitatively excluded'; paper: Fig. 2f, 3d (Rn rises with power); paper: Fig. 2h (hysteretic loops); paper: p. 6 (thermometer offset control)
- **Would settle it:** Calibrate the film's own normal-state R(T) as a thermometer under light, or replace light by a resistive heater of equal power and compare the shifts.

### F-05: Tc-Rn inverse trend corroborates mechanism

**Check.** Rn is read 3 K above the onset (B-05), so the inverse trend follows from the Tc shift and does not need a mechanism. The sentence continues that 'oxygen vacancy formation (in the visible laser range14)' alters Rn; ref. 14 (C-003, abstract) reports electron irradiation at 20-120 keV and an 8.4 eV displacement energy for plane oxygen, not formation by visible photons. Only the abstract was read. Would settle it: Rn from a temperature clearly above the fluctuation range, and an independent measure of vacancies.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

### F-06: Dome II origin

**Check.** Fig. 4 shows resistance and derivative curves in field; it does not probe the lattice or nonequilibrium carriers. The paper itself writes (p. 11) that 'the precise interplay ... remains unclear, particularly the origin of the second recovery in Dome II'. The sentence is a hypothesis. Would settle it: a lattice-sensitive probe under light, for example Raman or diffraction, and a dark 9 T control (D-06).

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06

### F-07: 15 nm: weaker vortex effects

**Check.** The 15 nm transition is already about 14 K wide at 0 T (Fig. 1g), so a second feature would be hard to see. The absence of a second bump is not a measurement of vortex effects or of carrier-lattice coupling, which is not probed at all. Would settle it: field and angle dependence at several powers.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

### F-08: Heating cannot be excluded

**Check.** This caveat is accurate. Nothing in the paper measures or bounds the film temperature under light. It conflicts with the earlier statement in the same discussion (F-04) that thermal artifacts are ensured not to occur.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-09: Formation energy equals visible photon energy

**Check.** A vacancy formation energy is the energy cost of removing an oxygen atom to a reservoir; matching it to a photon energy does not give a coupling that would create vacancies at 70-90 K. The same sentence relies on the 1.35-1.91 eV values of ref. 7 (G-04), not verified. Photon energies at 400-900 nm are 1.38-3.1 eV, so such an energy match is not selective. Would settle it: a measured wavelength threshold for a persistent oxygen-related change in the films.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-04

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 8 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
