# Group E: Phonon bottleneck

### E-01: MoS2 has an acoustic–optical phonon gap of ~1.0 THz

**Claim (verbatim).** "In polar layered MoS2, the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a) [5,6]." (Results, p. 9)

**Internal evidence.** The paper shows no dispersion; Fig. 4a is the ΔR/R kinetics (P-18).

**Literature.** Kaasbjerg et al. [5] (C-001, full text) state that "The gap in the phonon dispersion completely separates the acoustic and optical branches" of single-layer MoS2. Reading their Fig. 3: top of the acoustic branches ≈ 29 ± 1 meV, bottom of the optical branches ≈ 35 ± 1 meV, so the gap is ≈ 6 ± 1.4 meV × 0.2418 THz/meV ≈ 1.45 ± 0.35 THz. [6] (C-002) gives a monolayer MoS2 dispersion too. Both are monolayer calculations; the samples here are 5–30 nm flakes.

**Alternatives.** Not applicable.

**Standard practice.** Cite the value with its source and use a dispersion for the thickness studied.

**Strongest reading.** Monolayer MoS2 has a complete acoustic–optical gap of about 1–1.5 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 9; Fig. 4a; C-001; C-002
- **Would settle it:** The gap value taken from a dispersion for multilayer/bulk MoS2, with its source.
- **Summary:** A gap exists in monolayer calculations ([5] gives about 1.45 THz); Fig. 4a shows no dispersion.

### E-02: The gap severely impedes Klemens decay

**Claim (verbatim).** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes [23]." (Results, p. 9)

**Internal evidence.** No calculation or measurement is offered.

**Literature.** In the Klemens channel an optical phonon of energy ħω decays into two acoustic phonons of ≈ ħω/2 each. In the dispersion of [5] (C-001), the polar TO/LO modes sit at ≈ 48 meV ("The next two branches with a phonon energy of ∼ 48 meV at the Γ-point are the transverse (TO) and longitudinal (LO) polar optical modes"), A1g at 50 meV and the highest optical branch at ≈ 58 meV, while the acoustic branches extend to ≈ 29 meV. The decay products of the 48–50 meV modes, ≈ 24–25 meV each, lie inside the acoustic band (the LA and TA branches pass through 22–29 meV near K and M). Energy conservation therefore allows the channel for the modes named. A gap between ≈ 29 and ≈ 35 meV would block two-acoustic decay only for optical phonons above 2 × 29 = 58 meV, i.e. not for these modes. Klemens (C-008, abstract) describes the rate as depending "on the ratio of the acoustical and optical mode frequencies at the zone boundary", not as forbidden by a gap.

**Alternatives.** Decay into optical + acoustic pairs, also allowed, adds channels rather than removing them.

**Standard practice.** A phonon-lifetime calculation or measurement (Raman linewidth, time-resolved Raman) for MoS2 (P-8, P-15).

**Strongest reading.** MoS2 has a phonon gap; its effect on optical-phonon lifetimes is not established, and the gap does not close the two-acoustic channel for the polar and A1g modes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-01
- **Basis:** paper: Results p. 9; C-001; C-008
- **Would settle it:** Computed or measured anharmonic lifetimes of the zone-centre optical modes of MoS2 (and MoSe2).
- **Summary:** In [5]'s dispersion, 48–50 meV optical phonons can decay into two ~24 meV acoustic phonons; the gap does not block it.

### E-03: Emitted optical phonons cannot dissipate, giving a hot-phonon bottleneck

**Claim (verbatim).** "non-equilibrium optical phonons emitted during rapid initial electron-phonon thermalization [25] cannot efficiently dissipate into the acoustic lattice bath, triggering a pronounced hot-phonon bottleneck [24,27]." (Results, p. 9)

**Internal evidence.** No measurement of phonon populations or of the carrier-cooling rate is shown; Fig. 4b is a schematic. The excitation is strong (1.0 mW at 80 MHz = 12.5 pJ per pulse; peak fluence 0.2–3 mJ cm⁻² for a 1/e² radius of 2–0.5 µm), which favours hot-phonon effects, but no fluence dependence is reported (P-24).

**Literature.** Nie et al. [25] (C-006, abstract) report hot-carrier cooling in few-layer MoS2 within ≈ 0.6 ps, with hot phonons involved, i.e. a bottleneck effect on a sub-ps scale. Ridley [24] (C-009, abstract) and Lugli et al. [27] (C-010, abstract) treat bulk and quantum-well III–V semiconductors (Ridley assumes a 7 ps phonon lifetime). None shows a bottleneck lasting tens of ps in MoS2.

**Alternatives.** Hot phonons may matter only on the sub-ps to few-ps scale, as in C-006; the tens-of-ps decays could be lattice cooling, recombination or trapping.

**Standard practice.** Fluence-dependent cooling, time-resolved Raman or electron diffraction (P-24, P-28).

**Strongest reading.** Hot-phonon effects occur in MoS2 on the sub-ps scale (C-006); a tens-of-ps bottleneck is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-02
- **Basis:** paper: Fig. 4b; Methods p. 11–12; C-006; C-009; C-010
- **Would settle it:** Fluence-dependent ΔR/R and photocurrent decay times, or a direct phonon-population measurement.
- **Summary:** No phonon-population evidence; cited work shows sub-ps hot-phonon effects in MoS2, not a tens-of-ps bottleneck.

### E-04: Bottlenecked phonons sustain super-diffusion as an energy reservoir

**Claim (verbatim).** "These bottlenecked optical phonons undergo continual re-absorption by non-equilibrium carriers, acting as an internal microscopic energy reservoir that sustains hot-carrier super-diffusion over picosecond timescales (Fig. 4b) [14, 27]." (Results, p. 9)

**Internal evidence.** A schematic (Fig. 4b). No calculation of the energy stored or of the carrier temperature it would sustain.

**Literature.** Lugli et al. (C-010, abstract) describe re-absorption of emitted phonons in GaAs/InP, returning to equilibrium after excitation; [14] not found (C-012).

**Alternatives.** As for E-03.

**Standard practice.** Carrier-temperature dynamics measured over tens of ps (P-28).

**Strongest reading.** A qualitative picture borrowed from III–V hot-phonon physics.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** D-01, E-03
- **Basis:** paper: Fig. 4b; C-010; C-012
- **Would settle it:** Measured carrier temperature vs time over 0–100 ps in these flakes.
- **Summary:** A schematic only; neither the reservoir nor sustained hot carriers are measured.

### E-05: A ΔR/R component is the optical-to-acoustic phonon scattering lifetime

**Claim (verbatim).** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies" (Results, p. 9)

**Internal evidence.** τph-ph is a bi-exponential fit time of ΔR/R probed at the A exciton (Methods p. 12); the paper does not say which of the two components it is, nor give the other, nor any uncertainty (P-3, P-28). Digitizing Fig. 4a (600 dpi, 1.5–150 ps) and fitting two exponentials:
- free fits give 23 and 179 ps (5 nm), 11 and 98 ps (13 nm), 12 and 67 ps (30 nm);
- fixing one time at the Fig. 4c value gives fits almost as good (rms 0.0088 vs 0.0078; 0.0113 vs 0.0101; 0.0092 vs 0.0092), with the other time at 218 ps (5 nm), 137 ps (13 nm) and 12 ps (30 nm).
So the plotted τph-ph is the faster component for 5 and 13 nm and the slower one for 30 nm. The overall decay runs the other way from the Fig. 4c trend: the time to fall to 1/e is ≈ 111, 79 and 22 ps for 5, 13 and 30 nm, whereas τph-ph rises 32 → 45 → 65 ps.

**Literature.** Shi et al. [26] (C-007, abstract), the source cited for the pump-probe comparison, attribute ΔR dynamics near the A exciton in MoS2 to intraband relaxation, electron–hole recombination and exciton trapping ("Fast trapping of excitons by surface trap states was observed"), not to phonon–phonon scattering. Nie et al. (C-006) put carrier cooling at ≈ 0.6 ps.

**Alternatives.** Exciton/carrier recombination, defect trapping, lattice heating and heat flow into the substrate, thin-film interference in 13–30 nm flakes; none is excluded.

**Standard practice.** A component assignment backed by fluence, temperature or probe-energy dependence, and the same component tracked across samples (P-28).

**Strongest reading.** ΔR/R at the A exciton decays over tens to hundreds of ps, faster in thicker flakes; one bi-exponential time constant per flake can be chosen to equal 32, 45 and 65 ps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a (digitized); Fig. 4c; Methods p. 12; C-006; C-007
- **Would settle it:** Both fitted components with uncertainties for each flake, and a fluence/temperature dependence that identifies the phonon-decay component.
- **Summary:** The assignment is asserted; Fig. 4a fits put the "τph-ph" in different components and the raw trend is opposite.

### E-06: τextraction tracks τph-ph point by point

**Claim (verbatim).** "the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses (Fig. 4d)" (Results, p. 9)

**Internal evidence.** Fig. 4c (there is no Fig. 4d) plots τPTE = 29 ± 5, 45 ± 2.5, 70 ± 6 ps and τph-ph = 32, 45, 65 ps (±1.5 ps reading) for 5, 13 and 30 nm. The numbers agree within the τPTE error bars at all three thicknesses; that is shown. But τph-ph has no uncertainty; the photocurrent traces for these three flakes are not shown; there is one flake per thickness (P-20); and the τph-ph values depend on taking different bi-exponential components for different flakes (E-05). With the free fits of Fig. 4a, no single component tracks τPTE: the faster components are 23, 11, 12 ps and the slower 179, 98, 67 ps. The pump wavelength and fluence differ between the two experiments (400 nm in pump-probe; 680 nm, 1 mW in photocurrent).

**Literature.** Not applicable.

**Alternatives.** Agreement could follow from choosing, per flake, the component closest to τPTE; or from a common thickness-dependent process.

**Standard practice.** Both quantities with uncertainties, the same fit component throughout, raw traces for each flake, more than one flake per thickness (P-3, P-13, P-20).

**Strongest reading.** For three flakes, the photocurrent decay time and one selected ΔR/R time constant agree within ≈ 10 %, both rising with thickness.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-05
- **Basis:** paper: Fig. 4c; Fig. 4a (digitized); Results p. 9
- **Would settle it:** Both ΔR/R components with uncertainties and the photocurrent traces for each flake, with at least two flakes per thickness.
- **Summary:** Fig. 4c values agree, but the τph-ph values need different fit components per flake and lack uncertainties.

### E-07: The hot-phonon dissipation rate is the rate-limiting step for extraction

**Claim (verbatim).** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction" (Results, p. 9)

**Internal evidence.** The inference rests on three points that co-vary with thickness (E-06). Correlation of two quantities with one control variable does not identify a rate-limiting step: anything that slows with thickness would do. The identification of the optical time as phonon decay is not established (E-05); the physical premise that the gap blocks Klemens decay is contradicted by the cited dispersion (E-02); and the bottleneck is not shown (E-03). An anharmonic optical-phonon lifetime is a bulk lattice property; for 5–30 nm flakes (≈ 8–46 layers at 0.65 nm per layer) it would not be expected to double with thickness, and the paper gives no reason why it should.

**Literature.** C-006 (sub-ps cooling); C-007 (ΔR assigned to recombination and trapping).

**Alternatives.** (a) Common cause: heat or carrier dissipation that depends on thickness (heat capacity per area grows with thickness, so a substrate-limited lattice-cooling time grows with it), seen by both the thermoelectric current and ΔR/R; (b) thickness-dependent recombination or trapping (C-007); (c) device RC varying between flakes. None is tested.

**Standard practice.** A test that separates phonon decay from the alternatives: fluence and lattice-temperature dependence, substrate change (e.g. suspended vs supported), phonon-sensitive probes (P-8, P-12, P-13).

**Strongest reading.** For three flakes the photocurrent decay time and an optical decay time rise together with thickness.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Depends on:** E-02, E-03, E-05, E-06
- **Basis:** paper: Fig. 4a; Fig. 4c; Results p. 9; C-001; C-007
- **Would settle it:** A manipulation that changes the phonon-decay rate at fixed thickness (lattice temperature, substrate, isotope) and shows τextraction following it.
- **Summary:** A three-point correlation with thickness; the phonon assignment and mechanism are unsupported and common causes untested.

### E-08: Heavier Se narrows the MoSe2 phonon gap

**Claim (verbatim).** "In MoSe2, the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap [5,6]." (Results, p. 9)

**Internal evidence.** None. The mass statement is correct by arithmetic from standard atomic weights: Mo/S = 95.95/32.06 = 2.99, Mo/Se = 95.95/78.97 = 1.22.

**Literature.** [5] and [6] (C-001, C-002, full text) treat MoS2 (and silicene) only; neither mentions MoSe2. They do not support the gap statement for MoSe2.

**Alternatives.** Not applicable.

**Standard practice.** Cite a MoSe2 dispersion.

**Strongest reading.** The cation/anion mass ratio is smaller in MoSe2; a narrower gap is plausible but not sourced.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results p. 9; C-001; C-002
- **Would settle it:** A MoSe2 phonon dispersion from the literature or calculation.
- **Summary:** The mass ratio falls (2.99 to 1.22), but the cited sources contain no MoSe2 phonon data.

### E-09: Narrower gap accelerates phonon decay and hot-carrier cooling in MoSe2

**Claim (verbatim).** "This accelerates anharmonic phonon decay and weakens the hot-phonon bottleneck, leading to significantly faster hot-carrier cooling [28]." (Results, p. 10)

**Internal evidence.** No pump-probe, phonon or cooling measurement on MoSe2 is shown.

**Literature.** [28] could not be found as cited (C-014).

**Alternatives.** Not applicable.

**Standard practice.** The same ΔR/R measurement on MoSe2 as on MoS2.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-08
- **Basis:** paper: Results p. 10; C-014
- **Would settle it:** ΔR/R on the MoSe2 device, analysed as in Fig. 4.
- **Summary:** No MoSe2 measurement, and the sole cited source could not be found.

### E-10: The MoSe2 lifetime is short because of accelerated cooling

**Claim (verbatim).** "With accelerated cooling, the hot-carrier extraction lifetime in the MoSe2/Ag device is compressed to 14.2 ps, correspondingly expanding the intrinsic 3-dB bandwidth to 7.5 GHz." (Results, p. 10)

**Internal evidence.** One MoSe2/Ag device against MoS2/Au devices; the metal (Ag vs Ni/Au), the flake thickness (not stated for MoSe2) and possibly the geometry differ (P-6, P-16, P-20). The 7.5 GHz figure is a half-amplitude point (B-02) and is set by the slower tail, not by 14.2 ps (B-03). Within MoS2 alone the photocurrent lifetime varies from 29 to 70 ps with thickness (Fig. 4c), so a 14 ps value in a different material of unknown thickness cannot be attributed to the phonon spectrum without controls.

**Literature.** C-014 (not found).

**Alternatives.** Different contact metal, thickness, defect density, device RC.

**Standard practice.** Same metal, matched thickness, several devices, and the MoSe2 pump-probe.

**Strongest reading.** One MoSe2/Ag device has a shorter decay than the MoS2/Au devices measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-08, E-09, B-01
- **Basis:** paper: Fig. 1b–c; Fig. 4c; Methods p. 11; C-014
- **Would settle it:** MoS2 and MoSe2 devices with the same metal and matched thickness, with ΔR/R on both.
- **Summary:** One device of a different material, metal and unknown thickness; the cooling explanation is not tested.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 7 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07, E-10
- Registry changes made in this phase: none
