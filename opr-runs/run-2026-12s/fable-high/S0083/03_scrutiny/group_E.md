# Group E: Phonon bottleneck and pump-probe

Digitized values of Fig. 4a are in `00_extraction.md`. The reference deep-dives used here are ref_05, ref_06, ref_23, ref_26 and ref_28 in `04_references/`.

### E-01: Hot carriers usually cool within hundreds of femtoseconds

**Check.** This is the accepted picture, and the paper's own reference for MoS2 agrees: cooling of the hot carrier distribution "occurs on the ∼ 0.6 ps time scale via carrier-phonon scattering" [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the cited pump-probe study of few-layer MoS2, which reports cooling in about 0.6 ps.

### E-02: The Mo/S mass disparity opens a phonon gap of about 1.0 THz

**Claim (verbatim).** "the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a) [5,6]" (Results, p. 9)

**Internal evidence.** The sentence points to Fig. 4a, which shows transient reflectance, not a dispersion; no panel of the paper shows phonons (P-17). The value is given without derivation.

**Literature.** A gap exists. [C-004] (the paper's [5]): "The gap in the phonon dispersion completely separates the acoustic and optical branches". Its size is not stated in the text of [5] or [6]. A calculation the paper does not cite gives acoustic branches "separated by a gap of around 50 cm-1" from the lowest optical modes [C-006], which is 1.5 THz. So "~1.0 THz" is of the right order. That the gap is due to the mass disparity is plausible and is not examined in either reference.

**Alternatives.** Not applicable.

**Standard practice.** A figure or a citation that contains the number.

**Strongest reading.** Monolayer MoS2 has a gap of about 1 to 1.5 THz between its acoustic and optical phonon branches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 4a; C-004; C-006
- **Would settle it:** the dispersion, calculated or cited with its source, shown as a panel.
- **Summary:** A gap of this order exists in the cited calculation, but the panel cited for it shows something else and the value is not in the cited texts.

### E-03: The gap severely impedes the Klemens decay channel

**Claim (verbatim).** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes [23]." (Results, p. 9)

**Internal evidence.** Asserted. No phonon lifetime is calculated or measured in the paper.

**Literature.** The Klemens channel is "an optical phonon decaying into two acoustical phonons" [C-017]. Energy conservation closes it only if the optical phonon energy exceeds twice the highest acoustic energy. The paper's own reference [6] tabulates the monolayer MoS2 phonon energies [C-005, Table II]: the zone-centre optical modes are at 48.6, 48.9 and 50.9 meV, and the LA branch reaches 29.1 meV at K and 29.2 meV at M. Half the optical energy is 24.3 to 25.5 meV, which lies inside the LA branch, and 2 × 29.2 meV = 58.4 meV exceeds every optical energy. The channel is therefore open. Whether it closes depends on the ratio of optical to acoustic energies, not on the 4 meV (1 THz) gap between the branches. A first-principles calculation gives finite anharmonic lifetimes for the monolayer optical modes: "5.50 ps (E′ ), 38.36 ps (A′1 )" [C-006]. The decay is thus not blocked, though tens of picoseconds are possible for one mode.

**Alternatives.** A reduced phase space could lengthen the lifetime without closing the channel; that needs a calculation.

**Standard practice.** The energy condition checked against the dispersion, and a lifetime calculated or measured (P-32).

**Strongest reading.** Optical phonons in MoS2 decay anharmonically on a scale of picoseconds to tens of picoseconds according to published calculation; the gap named in the paper is not what sets that scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-005; C-006; C-017
- **Would settle it:** a calculation of the anharmonic lifetime of each optical mode for the thicknesses used, or time-resolved Raman measurement of the optical-phonon population.
- **Summary:** By the phonon energies in the paper's own reference [6], two LA phonons can carry the energy of a zone-centre optical phonon, so a 1 THz gap does not close the Klemens channel.

### E-04: Bottlenecked phonons sustain hot carriers over picoseconds

**Claim (verbatim).** "These bottlenecked optical phonons undergo continual re-absorption by non-equilibrium carriers, acting as an internal microscopic energy reservoir that sustains hot-carrier super-diffusion over picosecond timescales" (Results, p. 9)

**Internal evidence.** Fig. 4b is a schematic. The paper measures neither the optical-phonon population nor the carrier temperature. The only evidence offered for the role of phonons is the agreement of two time constants in Fig. 4c (E-07).

**Literature.** The hot-phonon effect is established in polar semiconductors: "A finite phonon lifetime of 7 ps is shown to reduce the energy relaxation rate" [C-018], in a model of bulk and quasi-two-dimensional polar semiconductors. For MoS2 the cited study reports "the involvement of hot phonons in the carrier cooling process" while cooling still takes about 0.6 ps [C-010]. A carrier temperature that follows a hot optical-phonon population for that population's lifetime is a coherent picture, and calculated lifetimes of 5 to 38 ps [C-006] make tens of picoseconds conceivable. It has not been shown for these flakes, and [14], cited for this sentence, does not exist as cited.

**Alternatives.** The current may last as long as carriers survive near the contact, or as long as the lattice or the electrode stays warm; none requires hot phonons.

**Standard practice.** A measurement of the phonon population or of the carrier temperature in time (P-11, P-12).

**Strongest reading.** A physically coherent hypothesis, supported in general terms by the hot-phonon literature and untested here. That what it sustains is "super-diffusion" depends on D-02.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, E-03
- **Basis:** paper: p. 9; Fig. 4b; C-010; C-018; C-006
- **Would settle it:** time-resolved anti-Stokes Raman of the optical modes, or a carrier-temperature measurement, on the same flakes.
- **Summary:** The phonon reservoir is drawn in a schematic and not measured; the hot-phonon literature makes it conceivable but does not show it here.

### E-05: Thickness-dependent transient reflectance was measured

**Check.** Fig. 4a shows three normalized ΔR/R traces with fit lines, and the Methods (p. 12) give the laser, wavelengths, detection and the fit function ("bi-exponential"). Pump fluence and spot size are not given; the caption says "MoS2/Au devices", the Methods say the beams were focused "onto the device channel".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three transient-reflectance traces and the measurement conditions are shown; fluence and spot size are missing.

### E-06: The phonon-phonon lifetime varies systematically with thickness
**Claim (verbatim).** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies" (Results, p. 9)

**Internal evidence.** Fig. 4c gives 32, 45, 65 ps at 5, 13, 30 nm, without error bars. The phonon assignment is asserted: no fluence, temperature or probe-energy dependence ties a ΔR/R decay at the A-exciton resonance to phonon decay, and the paper does not say which fitted exponential is τph-ph (P-30, P-31).

The values do not follow from Fig. 4a under one rule (`05_methods.md`, Topic 6). As labelled, the 5 nm curve is slowest and the 30 nm curve fastest (1/e at about 100, 50 and 16 ps, digitized), the opposite order to Fig. 4c. Bi-exponential fits are not unique over 150 ps; Fig. 4c matches the curves only if τph-ph is the faster component for 5 nm (32 ps with about 220 ps) and the slower one for 30 nm (65 ps with about 12 ps).

**Literature.** The paper's reference [26] assigns such decays to excitons and carriers: "Fast trapping of excitons by surface trap states was observed in monolayer and few-layer structures" [C-009]. Lifetimes that lengthen with thickness have been assigned to surface recombination: "Carrier lifetimes increase from few tens of picoseconds in monolayer samples to more than a nanosecond in 10-layer samples" [C-008].

**Alternatives.** Recombination and surface trapping depend on thickness; neither is addressed. An intrinsic anharmonic lifetime should not double between 5 and 30 nm. The two fitted components could cross with thickness, but the paper gives no criterion that identifies either as phonon decay.

**Standard practice.** Time constants assigned on independent evidence; full fit results (P-30, P-31).

**Strongest reading.** The ΔR/R decays of three flakes differ; their time constants are not determined by the data shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 4c; p. 9; p. 12; C-009; C-008
- **Would settle it:** both time constants and amplitudes with uncertainties for each flake, with fluence and temperature dependence.
- **Summary:** Nothing ties the fitted time to phonon decay, and Fig. 4c's values match Fig. 4a only by taking the fast component for the thin flake and the slow one for the thick flake.

### E-07: The extraction lifetime tracks the phonon lifetime point by point

**Claim (verbatim).** "the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses" (Results, p. 9; Abstract: "quantitatively synchronized")

**Internal evidence.** Fig. 4c is the whole of the evidence: three thicknesses, with τPTE = 29 (24 to 34), 45 (42 to 47.5) and 70 (63.5 to 76) ps and τph-ph = 32, 45 and 65 ps. The two sets agree within the τPTE error bars at each point. The text cites "Fig. 4d"; the figure ends at panel c.

What is missing or in conflict:

1. The photocurrent transients of the three devices are not shown, although the text says the kinetics were "compared ... directly with the on-chip photocurrent decay profiles" (P-9). τPTE cannot be checked.
2. τph-ph has no error bars, and its values do not follow from Fig. 4a under one rule (E-06). Under a consistent rule the optical time constants run opposite to τPTE with thickness, as the panels are labelled.
3. Three points that both rise with thickness will always correlate; "point-by-point" agreement to within 3, 0 and 5 ps rests on the precision of numbers whose derivation is not shown (P-3, P-20). One device per thickness, as far as stated (P-19).
4. The two experiments differ in pump wavelength (400 nm against 680 nm), in fluence (unstated in both) and in location (channel against contact edge).
5. The device of Figs. 1 to 3 (48.5 or 44.6 ps) is not placed on the plot; its thickness is not given.

**Literature.** None bears on the agreement itself.

**Alternatives.** If both signals follow the same population of photoexcited carriers near the surface, their time constants agree for a reason that has nothing to do with phonons (see E-08).

**Standard practice.** The raw traces for both quantities at every point, fits with uncertainties on both axes, more than three points, and repeat devices (P-3, P-4, P-9, P-19, P-22). A tier-3 quantitative link needs these.

**Strongest reading.** The paper reports that, at three thicknesses, a photocurrent decay time and a time constant chosen from a bi-exponential ΔR/R fit agree within about 5 ps. The data needed to verify either set of numbers are not shown, and the optical set cannot be derived consistently from the panel beside it. No narrower form of the claim can be confirmed from the paper.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 4a; Fig. 4c; p. 9 (call-outs to Fig. 4c and 4d); Fig. 4 caption
- **Would settle it:** the photocurrent and ΔR/R traces for each device with fits and uncertainties, a stated rule for which optical component is compared, and more thicknesses with repeats.
- **Summary:** Three points, no photocurrent traces, no optical error bars, and optical lifetimes that follow from Fig. 4a only under a rule that changes between flakes.

### E-08: Phonon-bottleneck dissipation is the rate-limiting step

**Claim (verbatim).** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction (τextraction ≈ τph-ph)." (Results, p. 9; also Title, Abstract, Discussion)

**Internal evidence.** The inference is from agreement of two time constants (E-07) to a cause. The agreement is not established, and the optical time constant is not shown to be a phonon lifetime (E-06). Even granting both, agreement does not identify the rate-limiting step. No variable that acts on phonon decay is varied: anharmonic decay speeds up with temperature, yet no temperature dependence is reported; no fluence dependence; no measurement of the phonon population.

**Literature.** The Discussion cites [23], [24] and [27] here. [C-017] derives the lifetime of an optical phonon and "its temperature dependence", which is the test that would bear on this claim. [C-018] treats hot phonons in high-field transport in polar semiconductors. Neither concerns TMDC photocurrents.

**Alternatives.** (1) Common cause: the photocurrent and the ΔR/R signal both follow the photoexcited carrier or exciton population near the surface, whose decay by recombination and trapping depends on thickness [C-008, C-009]. (2) Both follow the cooling of the lattice in the excited volume. Either gives equal time constants with no bottleneck.

**Standard practice.** A causal claim of tier 3 needs an intervention on the proposed cause, and a second line of evidence (P-7, P-11, P-12).

**Strongest reading.** If the agreement in Fig. 4c is confirmed, the photocurrent and one optical decay component share a time constant in these three flakes; what process sets it is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-06, E-07
- **Basis:** paper: p. 9; Fig. 4b (schematic); Fig. 4c; no temperature or fluence dependence anywhere in the paper; C-017
- **Would settle it:** the temperature dependence of both time constants compared with the anharmonic-decay prediction, and time-resolved Raman of the optical-phonon population.
- **Summary:** The causal step rests on an unverified agreement of three pairs of numbers; no phonon quantity is measured or varied, and a shared carrier-lifetime origin is not excluded.

### E-09: MoSe2 has a narrower gap, faster phonon decay and faster cooling

**Claim (verbatim).** "In MoSe2, the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap [5,6]. This accelerates anharmonic phonon decay and weakens the hot-phonon bottleneck, leading to significantly faster hot-carrier cooling [28]." (Results, p. 9)

**Internal evidence.** Asserted. The mass statement is arithmetic: with standard atomic weights, Mo/S = 95.95/32.06 = 3.0 and Mo/Se = 95.95/78.97 = 1.2. No phonon data for MoSe2 appear in the paper.

**Literature.** [5] and [6] do not contain MoSe2: a search of both full texts [C-004, C-005] finds no mention of it; they treat MoS2, and silicene and MoS2. [28] does not exist as cited; the page given lies inside another article [C-022] (`04_references/ref_28.md`). The chain from gap to decay rate fails for the reason given in E-03.

**Alternatives.** Not applicable.

**Standard practice.** References that contain the material in question (P-32).

**Strongest reading.** The mass ratio is smaller in MoSe2. The statements about its phonon gap, phonon decay and carrier cooling have no source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: p. 9; C-004; C-005; C-022
- **Would settle it:** a calculated or measured MoSe2 phonon dispersion and optical-phonon lifetime, and an existing reference for carrier cooling in MoSe2.
- **Summary:** References [5] and [6] do not mention MoSe2 and reference [28] does not exist as cited, so the MoSe2 phonon and cooling statements have no source.

### E-10: MoSe2 measurements corroborate the phonon-governed framework

**Claim (verbatim).** "Comparative measurements on MoSe2 corroborate this phonon-governed transport framework." (Results, p. 9)

**Internal evidence.** One MoSe2/Ag photocurrent trace (Fig. 1b), with 14.2 ps against 48.5 ps for one MoS2/Au trace. The comparison changes three things besides the chalcogen. Thickness: neither flake's thickness is stated, and thickness alone moves the MoS2 lifetime from 29 to 70 ps (Fig. 4c), a factor of 2.4 against the factor of 3.4 to be explained. Contact metal: Ag against Ni/Au. Sample number: one device each. No pump-probe measurement on MoSe2 is shown, so the quantity that the framework says governs the photocurrent was not measured for this material. The 14.2 ps value is itself qualified (B-03).

**Literature.** As E-09: no source for the MoSe2 phonon properties.

**Alternatives.** A thinner MoSe2 flake, a different contact, or a shorter carrier lifetime in that flake.

**Standard practice.** A cross-material test holds thickness and contact fixed, measures the proposed governing quantity in both materials, and uses several devices (P-6, P-12, P-15, P-19). The claim needs all three.

**Strongest reading.** One MoSe2/Ag device decays faster than one MoS2/Au device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-08, E-09
- **Basis:** paper: Fig. 1b; Fig. 4c; p. 9; p. 11
- **Would settle it:** MoS2 and MoSe2 devices of matched thickness with the same contact metal, each with photocurrent and pump-probe traces.
- **Summary:** One MoSe2 device of unstated thickness with a different contact metal and no pump-probe data cannot test the framework; thickness alone changes the MoS2 lifetime 2.4-fold.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07, E-08, E-10 (F-05)
- Registry changes made in this phase: none
