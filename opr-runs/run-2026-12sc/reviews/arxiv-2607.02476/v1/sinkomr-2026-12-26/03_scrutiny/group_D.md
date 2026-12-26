# Group D: π-mode coupling and multipacting

### D-01: 0-mode grows when the π-mode is pumped

**Claim (verbatim).** "as power was coupled into the π-mode, the 0-mode became excited after a short delay, with oscillations in the π-mode amplitude closely mirrored by delayed oscillations in the 0-mode amplitude" (p. 5)

**Internal evidence.** No trace, spectrum, input power, stored energy, delay or oscillation period is given. The qualitative report is consistent with the Fermilab observation of a weak 0-mode appearing under π drive (p. 4) and with the failure to measure π-mode Q0 at both sites.

**Literature.** Growth of a second mode under CW drive has been recorded in 9-cell cavities [C-004].

**Alternatives.** For the existence of the coupling: leakage through the LLRF chain or spurious drive content at the 11 kHz offset. A delayed, mirrored exchange argues against simple leakage, but only a trace could show it.

**Standard practice.** A time-domain record of both mode powers at stated drive levels (P-6).

**Strongest reading.** Both campaigns found that pumping the π-mode also excited the 0-mode and prevented a π-mode Q0 measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4–5
- **Would settle it:** the recorded π and 0 amplitudes against time, with drive power and stored energy.
- **Summary:** The coupling is credibly reported but its described dynamics are shown by no data.

### D-02: Observations point to field emission or multipacting

**Claim (verbatim).** "These observations and previous experience with 9-cell cavity testing pointed towards the presence of very low-energy field emission and/or multipacting that could transfer power from the π-mode to the 0-mode." (p. 5)

**Internal evidence.** No radiation was detected; the authors say neither hypothesis can be confirmed or excluded. The conclusion then says observations "suggest" multipacting and simulations support it.

**Literature.** The 9-cell precedents relate the parasitic mode to field-emission current [C-003, C-004], though one also saw it grow from the π-mode without measured radiation [C-004]. A TE011 field has ideally no surface electric field, which suppresses field emission; ports break this and allowed multipacting in one TE011 test cavity at 40–55 mT peak field [C-006].

**Alternatives.** A three-mode parametric instability is not considered. Pumping the upper mode (π, Fig. 5) with a splitting close to a wall vibration mode scatters pump photons into the lower mode plus phonons; above threshold both grow [C-005], as seen in coupled microresonators [C-011]. It needs no electrons, predicts trouble for π drive and not 0 drive, and gives delayed energy exchange. Order of magnitude (hypothesis; derivation in Methods topic 4): U_th ≈ 2MΩ²V^(2/3)/(C²·Q0mode·Qm), with M ≈ 4.4 kg, V ≈ 8.9 L, Ω = 2π·10.9 kHz, Q ≈ 6.2e9, Qm = 3e3, gives 10 mJ at C = 0.1 and 0.4 mJ at C = 0.5, on exact mechanical resonance; 10 Hz of detuning raises it about 26-fold. The earlier survey finds C of order 1 and dense mechanical modes above 4 kHz [C-008].

**Standard practice.** Test the alternatives (P-4, P-11, P-12).

**Strongest reading.** Electron activity is one candidate among several.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 5; C-004; C-005; C-006; C-008
- **Would settle it:** pickup of a wall vibration at the mode splitting while the 0-mode grows, and a threshold that moves with the splitting.
- **Summary:** Electron effects are not evidenced and an ordinary opto-mechanical explanation is not considered.

### D-03: Cited works show multipacting excites unwanted modes

**Claim (verbatim).** "It is known that multipacting in a multicell cavity system can cause the excitation of unwanted modes [13, 14]" (p. 6)

**Internal evidence.** Citation only.

**Literature.** Reference [14] relates parasitic-mode excitation in TESLA cavities to field emission, while noting that 7/9π often grew from the π-mode without measured radiation and that some features disagree with that theory; it does not mention multipacting [C-004]. Reference [13] (abstract and title) models monopole-passband excitation by currents from field emitters [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Cite a source for the multipacting case, or say field emission.

**Strongest reading.** Electron currents, shown for field emission, can excite other passband modes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** a source reporting multipacting-driven excitation of a neighbouring mode.
- **Summary:** Neither cited work reports multipacting; the conclusions do not rest on them.

### D-04: Absence of barriers points to one-point multipacting

**Claim (verbatim).** "no such barriers could be identified, and the stored energy required to trigger multipacting (assuming it to be the cause of the observed behaviour) was extremely low. These considerations point towards the presence of one-point multipacting." (p. 7)

**Internal evidence.** The argument starts by assuming multipacting. No barrier and an onset at very low energy are also what a non-electron mechanism gives. No X-ray, pickup-electron or Q-drop signature is reported.

**Literature.** Multipacting is resonant and occurs in bands where the field satisfies the resonance condition [C-010].

**Alternatives.** As in D-02.

**Standard practice.** An electron signature or processing behaviour (P-12).

**Strongest reading.** If it is multipacting, it lacks the narrow barriers typical of two-point bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: p. 7
- **Would settle it:** an electron or X-ray signal correlated with the onset, or conditioning of the effect.
- **Summary:** Absence of a signature is read as support for a particular type.

### D-05: Simulated multipacting onset

**Claim (verbatim).** "Multipacting was always detected for stored energy values of 0.8 J or higher, while it was never observed for stored energies of 0.6 J or lower." (p. 7)

**Internal evidence.** Fig. 10b (0.2 J, decay) and 10c (0.74 J, growth) over 50 ns, about 105 RF periods. Code, secondary-yield curve, seed number, mesh and the driven mode are not stated (P-2). Ideal geometry is stated.

**Literature.** Multipacting in a ported TE011 cavity has been simulated and observed [C-006].

**Alternatives.** Numerical artefact; dependence on SEY model.

**Standard practice.** State inputs and show convergence.

**Strongest reading.** The stated result for the simulation as run.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: §IV, Fig. 10
- **Summary:** Taken as a report of the simulation; its inputs are not given.

### D-06: One-point character confirmed at each location

**Claim (verbatim).** "confirms that at each location showed in Fig. 10a is indeed a one-point multipacting" (p. 7)

**Internal evidence.** It rests on "trajectories extracted from time domain simulations", which are not shown. Fig. 10a shows impact points only.

**Literature.** None.

**Alternatives.** Two-point or higher-order paths.

**Standard practice.** Show representative trajectories and impact phases (P-12).

**Strongest reading.** Cannot be set from the material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §IV, Fig. 10a
- **Would settle it:** trajectory plots with impact order and phase.
- **Summary:** The trajectories relied on are not shown.

### D-07: Simulations support the low-energy multipacting reading

**Claim (verbatim).** "Initial multipacting simulations support this interpretation and indicate that one-point multipacting could occur in this cavity geometry over a broad energy range." (§V, p. 8)

**Internal evidence.** "This interpretation" is low-energy multipacting. The simulations found none at 0.6 J or lower (D-05), while the coupling appeared at energies the paper calls "very low-energy" and "extremely low", including at low input power. The paper says the 0.6 J threshold "is not confirmed experimentally" and offers surface defects as the reason, which was not simulated. Which mode was driven is not stated. The conclusion drops this gap.

**Literature.** A TE011 cavity can multipact when ports perturb the field [C-006], so the geometry result is plausible.

**Alternatives.** As in D-02.

**Standard practice.** Simulate at the energies and mode of the observation (P-12).

**Strongest reading.** Simulations of the ideal cavity find multipacting from about 0.6–0.8 J upward; they do not reproduce it where the coupling is seen.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §IV, p. 7; §V, p. 8; Fig. 10b
- **Would settle it:** simulations with π-mode drive and realistic surface yield showing growth at the measured onset energy.
- **Summary:** The simulations show no multipacting at low energy, where it is invoked.

### D-08: Fermilab losses rise at the simulated threshold

**Claim (verbatim).** "The curve measured at Fermilab, shown in Fig. 6, starts to show an increase in the RF losses just around 0.6 J, coinciding with the numerical threshold at which multipacting should start." (p. 8)

**Internal evidence.** Q0 peaks near 0.5 J (1.053e10) and is 1.041e10 at 0.62 J, a 1 % change against 10 % bars, then falls smoothly to 0.975e10 at 1.29 J. DESY does not show it.

**Literature.** The earlier spherical cavity shows a similar smooth fall of Q with energy [C-001].

**Alternatives.** Ordinary medium-field Q slope or heating.

**Standard practice.** Point-to-point precision and an electron or X-ray signal (P-8, P-12).

**Strongest reading.** Q0 declines gently above about 0.5 J at Fermilab.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-001
- **Would settle it:** repeated scans with relative uncertainty near 1 % plus an electron signal.
- **Summary:** A smooth, small decline is not a multipacting onset signature.

### D-09: Earlier cavity possibly limited by multipacting

**Claim (verbatim).** "it is possible that the previous cavity was also limited by multipacting, resulting in a similar breakdown field" (pp. 8–9)

**Internal evidence.** Rests on shared geometry and on reference [1]'s report of an antenna breakdown, which this review could not open [C-012]. No simulation links multipacting to quench.

**Literature.** The 2005 report's Q curve ends near 1.6 J [C-001] and does not discuss a breakdown cause.

**Alternatives.** Thermal quench at a defect; coupler breakdown unrelated to multipacting.

**Standard practice.** Quench localisation.

**Strongest reading.** Cannot be fixed without reference [1].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §V; C-012
- **Would settle it:** reference [1] plus quench localisation on the present cavity.
- **Summary:** The source for the earlier breakdown was not reachable.

### D-10: Quench compared with the earlier cavity

**Claim (verbatim).** "the similar quench field in the cavity tested here, at 1.2 J, and in the previous prototype cavity test, at 1.6 J, with the test results reported in [1]" (p. 8)

**Internal evidence.** Page 4 and Fig. 6 give about 1.3 J, not 1.2 J. Field scales as √U: √(1.6/1.3) = 1.11, so the fields differ by about 11 %.

**Literature.** 1.6 J matches the end of Fig. 11 of the 2005 report [C-001].

**Alternatives.** Not interpretive.

**Standard practice.** One value throughout (P-7).

**Strongest reading.** Quench at about 1.3 J, within about 11 % in field of the earlier cavity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 6; C-001
- **Would settle it:** correcting 1.2 J and quoting both fields.
- **Summary:** The energy quoted here disagrees with the figure and text.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: D-10 added; D-02 and D-04 headline set to no; D-07 set to yes
