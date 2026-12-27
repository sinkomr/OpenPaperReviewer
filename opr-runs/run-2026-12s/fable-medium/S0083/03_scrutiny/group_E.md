# Group E: Phonon bottleneck

### E-01: Acoustic-optical phonon gap of about 1.0 THz in MoS2

**Claim (verbatim).** "the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a) [5,6]" (Results, p. 9)

**Internal evidence.** The text points to "Fig. 4a" for the dispersion. Fig. 4a shows transient reflectance kinetics; no phonon dispersion appears anywhere in the paper (P-17).

**Literature.** C-004 (the paper's ref. [5], full text of the arXiv version) confirms that a gap exists in single-layer MoS2: "The gap in the phonon dispersion completely separates the acoustic and optical branches". It gives no value for the gap in its text. C-005 (not in the paper's list, full text) gives 49 cm⁻¹ for bulk MoS2, which is 49 × 0.02998 THz = 1.47 THz. So the gap exists; "~1.0 THz" is of the right order and about a third lower than the one value found. [6] was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Cite a source that states the number, and show or cite the dispersion.

**Strongest reading.** MoS2 has a gap between its acoustic and optical phonon branches of order 1 to 1.5 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 9, Fig. 4a; C-004; C-005
- **Would settle it:** a source for the value, and the correct figure reference.
- **Summary:** A gap exists (ref. [5]); 1.0 THz is not in ref. [5]'s text, another calculation gives 1.47 THz, and Fig. 4a is not a dispersion.

### E-02: The gap impedes the Klemens decay channel

**Claim (verbatim).** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes [23]." (Results, p. 9)

**Internal evidence.** Asserted; Fig. 4b is a schematic. No phonon lifetime is given.

**Literature and first-principles check.** Decay of one optical phonon into two acoustic phonons conserves energy only if the optical frequency is at most twice the highest acoustic frequency. A gap blocks the channel only when the optical frequency exceeds twice the acoustic maximum. Numbers: C-004 puts the Raman-active optical modes of single-layer MoS2 at 48 and 50 meV, about 390 to 405 cm⁻¹ (1 meV = 8.066 cm⁻¹). C-005 (Table II) puts the lowest upper-branch mode at 289 cm⁻¹ and the gap below it at 49 cm⁻¹, so the lower branches end near 240 cm⁻¹ (derived, not read directly). Twice that is 480 cm⁻¹, above the Raman-active modes and just above the highest mode listed (469 to 476 cm⁻¹). On these numbers the two-acoustic-phonon channel is allowed by energy conservation in MoS2, and a gap of 1 to 1.5 THz does not close it. C-009 ([23], abstract) treats "an optical phonon decaying into two acoustical phonons" in general, not MoS2.

**Alternatives.** Other decay channels exist and are not discussed.

**Standard practice.** A calculation or measurement of the phonon lifetime, or a citation to one for this material.

**Strongest reading.** MoS2 has a phonon gap. That it impedes optical-phonon decay is not shown, and the frequencies available suggest the cited channel is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 9, Fig. 4b; C-004; C-005
- **Would settle it:** calculated or measured optical-phonon lifetimes for MoS2 and MoSe2, with the decay channels identified.
- **Summary:** No phonon lifetime is shown, and with optical modes near 400 cm⁻¹ and acoustic branches reaching about 240 cm⁻¹ the two-acoustic-phonon decay is energetically allowed.

### E-03: Pump-probe on three thicknesses

**Check.** Fig. 4a shows transient reflectance for flakes labelled 5, 13 and 30 nm, and the Methods describe the experiment. The claim as worded stands. Not stated: whether one flake or several were measured per thickness, whether these are the flakes of the photocurrent devices, and the fluence (P-19, P-29). The same sentence says the kinetics were compared "directly with the on-chip photocurrent decay profiles (Fig. 4c)"; no photocurrent transient for the 5 nm or 30 nm devices is shown, only fitted lifetimes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a shows reflectance kinetics for three thicknesses, as described in the Methods.

### E-04: The phonon scattering lifetime varies with thickness

**Claim (verbatim).** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies" (Results, p. 9)

**Internal evidence.** Two things are plotted. Fig. 4c gives τph-ph = 32, 45 and 65 ps (± 1 ps reading) for 5, 13 and 30 nm, rising with thickness. Fig. 4a gives the kinetics from which they are said to come, and there the normalised signal decays faster as thickness rises. Read from the 300 dpi crop (± 0.02): at 50 ps the signal is 0.54 (5 nm), 0.36 (13 nm), 0.12 (30 nm). The time to reach 1/e is about 99, 49 and 17 ps (± 5 ps). The ordering in Fig. 4a is the reverse of that in Fig. 4c. The Methods mention a bi-exponential fit and do not say which time constant is τph-ph. Rough two-exponential fits to ten digitised points per curve give about 27 and 200 ps for 5 nm and 16 and 76 ps for 30 nm, so Fig. 4c's values resemble the faster constant for the thin flake and the slower for the thick one; the trend would then come from a change of component (P-8, P-10).

Nothing shows that a ΔR/R decay probed at the A-exciton resonance measures phonon-phonon scattering and not the carrier or exciton population (P-28).

**Literature.** C-006 supports its assignment of pump-probe features in few-layer MoS2 with fluence and temperature dependence; this paper offers none.

**Alternatives.** Carrier recombination and surface or defect capture, which depend on thickness.

**Standard practice.** State all fitted constants; justify the assignment.

**Strongest reading.** The reflectance kinetics change monotonically with thickness. Which constant is plotted, and that it is a phonon-phonon lifetime, is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a against Fig. 4c; Methods p. 12 (bi-exponential fit, component not specified)
- **Would settle it:** both fitted time constants and amplitudes for each flake with uncertainties, and evidence for the assignment (fluence, temperature or probe-wavelength dependence, or time-resolved Raman).
- **Summary:** Kinetics vary with thickness, but Fig. 4a decays faster in thicker flakes while Fig. 4c's τph-ph grows; the component and its phonon assignment are unspecified.

### E-05: Electrical lifetime tracks the phonon lifetime point by point

**Claim (verbatim).** "the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses (Fig. 4d)" (Results, p. 9)

**Internal evidence.** The text cites Fig. 4d; the panel is 4c. It shows three pairs: τPTE = 29 (bar 24 to 34), 45 (42.5 to 47.5) and 70 (63.5 to 76) ps against τph-ph = 32, 45 and 65 ps. Each τph-ph lies within the error bar of its partner, so the plotted numbers agree. The limits on that agreement:

1. The τph-ph values cannot be traced to Fig. 4a by any single stated rule, and the raw kinetics order the other way (E-04). If one definition is applied to both experiments, for example the 1/e time, the optical decay shortens with thickness (99, 49, 17 ps) while the photocurrent lifetime lengthens (29, 45, 70 ps): an anticorrelation.
2. No photocurrent transients are shown for the 5 nm and 30 nm devices. Only the 13 nm value can be related to shown data, if the device of Fig. 2 is that flake (44.6 ps), which is not stated.
3. τph-ph has no error bars; the caption gives them for τPTE only (P-3, P-4).
4. There are three points, one per thickness, with no repeat devices (P-19). Any two quantities that change monotonically with thickness correlate over three points.
5. The two experiments use different pump photon energies (3.1 eV and 1.82 eV) and unstated fluences, and it is not stated that they were done on the same flakes (P-29).

**Literature.** None needed for the comparison itself.

**Alternatives.** Selection of the fit component that matches (see 1); coincidence over three monotonic points.

**Standard practice.** Raw traces for both experiments on the same flakes, one stated extraction rule, uncertainties on both axes, and more than three points.

**Strongest reading.** For three thicknesses the paper reports photocurrent decay times that equal, within their error bars, a time constant taken from bi-exponential fits to the reflectance kinetics. Which constant, and whether the same rule was used for each flake, is not stated, and the raw kinetics trend the opposite way.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. 4a (1/e times of about 99, 49 and 17 ps for 5, 13 and 30 nm); Methods p. 12
- **Would settle it:** the photocurrent transients and reflectance kinetics of the same flakes, fitted with one stated model, with all constants and uncertainties tabulated.
- **Summary:** Three plotted pairs agree within error bars, but τph-ph is not traceable to Fig. 4a, whose decays speed up with thickness while the photocurrent slows.

### E-06: The hot-phonon bottleneck is the rate-limiting step

**Claim (verbatim).** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction" (Results, p. 9)

**Internal evidence.** The claim is a causal reading of Fig. 4c. It needs four links, and none is shown. (i) That the correlation is sound: it rests on three points and an untraceable extraction (E-05). (ii) That the optical time constant is a phonon-phonon scattering time: asserted (E-04). (iii) That a phonon bottleneck exists in MoS2 on this time scale: the physical argument offered for it does not hold on the available phonon frequencies (E-02), and no hot-phonon population is measured. (iv) That equal time constants mean one process limits the other: two signals that both follow the photoexcited carrier population would share a time constant with no phonon involvement.

The thickness dependence adds a difficulty the paper does not address. The phonon gap that is said to cause the bottleneck is a property of the lattice and is the same in all three flakes, yet the lifetime changes by a factor of more than two. The paper gives no mechanism by which thickness changes the phonon decay rate.

**Literature.** C-001 (the paper's ref. [7], full text) offers the ordinary account for this kind of device: the photoresponse time is the lifetime of the photoexcited carriers, set by defect-assisted recombination, and its two time scales "match well" those seen in optical pump-probe studies. Under that account, agreement between an electrical and an optical decay time is expected and says nothing about phonons. Refs. [24] and [27] concern hot phonons in conventional polar semiconductors; they were not opened and cannot establish the effect in these devices. C-006 (ref. [25], abstract) does report hot phonons in carrier cooling in few-layer MoS2, with cooling over in about 0.6 ps, not tens of picoseconds.

**Alternatives.** (a) Both decays follow the carrier population, limited by recombination or capture, which depends on thickness through surfaces and defects. (b) Lattice heating and cooling of the contact region, which scales with thickness through heat capacity. (c) Device RC changing with thickness (A-04). The paper tests none of them (P-7, P-11).

**Standard practice.** For a tier-3 causal claim: a direct measure of the optical-phonon population (time-resolved Raman), dependence on fluence and temperature, which a hot-phonon effect predicts strongly, and a second material measured the same way (P-12, P-28).

**Strongest reading.** A photocurrent decay time and an optical decay time are of the same order, tens of picoseconds, in the same material. That the phonon bottleneck sets either is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c (three points); Fig. 4a against Fig. 4c; Results p. 9 (assignment asserted, no phonon measurement); C-001
- **Would settle it:** a time-resolved measurement of the optical-phonon population in these flakes, with the fluence and temperature dependence of both lifetimes.
- **Summary:** A three-point agreement of time constants, with an untraceable optical value and an unsupported phonon assignment, does not show that a phonon bottleneck limits extraction.

### E-07: Narrower phonon gap in MoSe2

**Claim (verbatim).** "In MoSe2, the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap [5,6]." (Results, p. 9)

**Internal evidence.** None; the statement rests on the citations.

**Literature.** C-004 ([5], full text) is a study of single-layer MoS2 only; a search of its text finds no mention of MoSe2 or selenium. [6], by its title, concerns silicene and MoS2 (record only). Neither can support a statement about MoSe2. The statement is physically reasonable: Se (79 u) is closer in mass to Mo (96 u) than S (32 u) is.

**Alternatives.** Not applicable.

**Standard practice.** A source that reports the MoSe2 dispersion.

**Strongest reading.** Plausible on mass ratios; unsupported by the references given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 9, references [5] and [6]; C-004
- **Would settle it:** a citation to a calculated or measured MoSe2 phonon dispersion.
- **Summary:** The cited refs. [5] and [6] treat MoS2 (and silicene), not MoSe2; the statement is plausible but has no source.

### E-08: Faster hot-carrier cooling in MoSe2

**Claim (verbatim).** "This accelerates anharmonic phonon decay and weakens the hot-phonon bottleneck, leading to significantly faster hot-carrier cooling [28]." (Results, p. 9)

**Internal evidence.** None. The paper shows no pump-probe data on MoSe2.

**Literature.** Ref. [28] could not be found as cited: no article with that title is in Crossref, and OpenAlex lists none at ACS Photonics volume 5, first page 3105 (ref_28). The statement therefore has no checkable source.

**Alternatives.** Not applicable.

**Standard practice.** A findable source, or the measurement itself on MoSe2.

**Strongest reading.** None that can be checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 9, reference list entry [28]
- **Would settle it:** correct details for ref. [28], or pump-probe kinetics on the MoSe2 flake.
- **Summary:** The only support is ref. [28], which cannot be found as cited; no MoSe2 pump-probe data are shown.

### E-09: MoSe2 corroborates the phonon-governed picture

**Claim (verbatim).** "Comparative measurements on MoSe2 corroborate this phonon-governed transport framework." (Results, p. 9)

**Internal evidence.** The comparison is one MoSe2/Ag trace (14.2 ps) against one MoS2/Au trace (48.5 ps) in Fig. 1b. The two devices differ in three ways besides the chalcogen: the contact metal (Ag against Ni/Au), the flake thickness (unstated for both), and, at 680 nm, where the pump sits relative to each material's absorption edge. Thickness alone moves the MoS2 lifetime from 29 to 70 ps (Fig. 4c), a range of 2.4 that is comparable to the factor 3.4 between the materials. No pump-probe measurement on MoSe2 is shown, so the paper's own test, electrical against optical lifetime, was not applied to the second material (P-6, P-19).

**Literature.** The supporting chain is E-07 (sources do not cover MoSe2) and E-08 (source not found).

**Alternatives.** A different contact, thickness, defect density or carrier lifetime in the MoSe2 device.

**Standard practice.** Several devices per material with matched metal and thickness, and the same optical measurement on both.

**Strongest reading.** One MoSe2/Ag device decays about three times faster than one MoS2/Au device. The cause is not isolated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b; Fig. 4c; Methods p. 11 (different metals; thickness unstated)
- **Would settle it:** MoSe2 and MoS2 devices of matched thickness and metal, each with pump-probe and photocurrent lifetimes.
- **Summary:** One MoSe2/Ag device against one MoS2/Au device, differing in metal and unstated thickness and with no MoSe2 pump-probe data, cannot corroborate a phonon mechanism.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06, E-09 (F-04)
- Registry changes made in this phase: none
