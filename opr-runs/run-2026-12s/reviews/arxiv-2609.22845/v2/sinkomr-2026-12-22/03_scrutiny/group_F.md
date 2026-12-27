# Group F: Infrared PL and mechanism

### F-01: New 1708 nm line under Ni

**Claim (verbatim).** "a new emission line appears at 1708 nm that is not present under the Ti-contact nor in the reference sample" (Results, p. 7; Fig. 4C)

**Internal evidence.** Fig. 4C (cropped at 600 dpi): in the Ni trace the maximum at 1707.9 nm is about a quarter of the peak at 1706.4 nm and smaller than those at 1709.9 and 1710.5 nm, none of which is assigned. The reference trace has a peak at 1707.8 nm, and it and the Ti trace fluctuate by similar or larger amounts within 0.3 nm of 1708 nm. Each trace is separately normalised with no scale. The window sits on the second order of the 852 nm laser (1704 nm), where the text says detector efficiency is low. The bump is about 0.4 nm wide.

**Literature.** The doublet ZPL of [32] has about 1.5 meV (3.5 nm) linewidth [C-001], much broader than this bump, at its measurement conditions.

**Alternatives.** Noise, laser-order structure, cosmic rays or another defect. No repeat, power dependence, excitation-wavelength change or long-pass filter test is reported.

**Standard practice.** A new line is shown with repeats, a wider range and order-sorting (P-12).

**Strongest reading.** The Ni spectrum has a weak local maximum near 1708 nm among several others.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Would settle it:** Spectra with an order-sorting long-pass filter and a second excitation wavelength, several Ni spots, with Al and Pd and an implantation-free control.
- **Summary:** The 1708 nm feature is a small bump among larger unassigned peaks, in traces whose other structure is as large.

### F-02: 1708 nm equals the doublet transition

**Claim (verbatim).** "This is precisely the spectral location of the lowest energy doublet transition of VSi − (h) found in Ref. [32]." (Results, p. 7)

**Literature.** [C-001] reports D1h at 0.726 eV (1708 nm), so the statement of location is correct. The source sees it as absorption between doublet states and could not resolve the upper doublet in emission; whether it should appear in PL is judged under F-01 and F-03.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The source puts D1h at 0.726 eV, or 1708 nm; it observed it in absorption, not emission.

### F-03: Ni drives VSi into the doublet channel

**Claim (verbatim).** "Fig. 4(C) indicates that the Ni-SiC structure can drive the VSi into the doublet spin channel, effectively quenching the signatures of the quartet state" (Results, p. 7; title; Abstract)

**Internal evidence.** Only Fig. 4C is offered. No spin, lifetime or field-dependent measurement identifies a doublet population.

**Literature.** In [32] the doublet is reached by intersystem crossing from the optically excited quartet and decays back within hundreds of ns [C-001], so doublet-related signals need no magnet.

**Alternatives.** Loss of quartet emission by charge conversion or non-radiative transfer; neither needs a change of spin channel.

**Standard practice.** A spin-state assignment needs a spin-sensitive or time-resolved observable (P-12).

**Strongest reading.** Quartet V1' emission is weaker under Ni than under Ti.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4C; C-001
- **Would settle it:** Transient absorption or time-resolved doublet PL under Ni and Ti with matched excitation, and its dependence on magnetisation.
- **Summary:** Rests on an unestablished line; doublet states are also populated in ordinary optical cycling.

### F-04: Fields above 2.5 mT mix the states strongly

**Claim (verbatim).** "the 70 MHz ground state zero-field splitting of the VSi [14, 17] corresponds to a 2.5 mT magnetic field, which means that fields exceeding this threshold have a high chance of causing strong eigenstate mixing." (Discussion, p. 7)

**Internal evidence.** The conversion is right (70 MHz / 28 MHz per mT = 2.5 mT). A transverse field well above it does mix the ms sublevels of the quartet; a field along c does not. The paper offers this for mixing of quartet with doublet (previous sentence).

**Literature.** [C-002] tracks VSi quartet ODMR at room temperature up to 30 mT, with anticrossings at 1.25 and 2.5 mT.

**Alternatives.** Derivation: the Zeeman energy at 2.5 mT is about 0.29 µeV; the quartet-doublet separation is of order 0.1 eV or more (doublet levels of [C-001]). The mixing amplitude is at most about 3e-6, so spin multiplicity does not change.

**Strongest reading.** A transverse field above a few mT strongly mixes quartet sublevels and can reduce ODMR contrast; it does not move VSi into a doublet.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-002; paper: Discussion, p. 7
- **Would settle it:** A mechanism with a calculated rate, or PL against an applied field on a contact-free sample.
- **Summary:** 2.5 mT governs mixing within the quartet only, so it gives no support to the quartet-to-doublet mechanism it is offered for.

### F-05: Effect attributed to Ni magnetization

**Claim (verbatim).** "A likely explanation for the observed magnetic contamination effects is spin channel mixing induced by stray magnetic fields from the Ni" (Discussion, p. 7)

**Internal evidence.** No stray field is measured or modelled. Derivation: a uniformly magnetised continuous film has no external field, so fields come from domains, roughness and edges and decay over their lateral size; reaching 500 nm needs features of that order, not shown. ODMR linewidths of 18 MHz (about 0.65 mT) show the scale a field would need to matter.

**Literature.** Quartet ODMR persists well above 2.5 mT [C-002].

**Alternatives.** Charge state (Fig. S10A darkens Ni electrostatically), quenching by the metal, interface chemistry. Pd (non-magnetic) CL lies below Ni from about 0.4 to 2 µm (D-05) and a Ti sample loses its signal (B-07).

**Authors' best reply.** The text says "likely" and leaves the mechanism to future work. The title, abstract and closing paragraph nevertheless state it as shown.

**Standard practice.** Vary magnetisation at fixed chemistry (P-9).

**Strongest reading.** Ni is the only magnetic contact and its LE-µSR shows a field effect on muonium; a link to VSi luminescence is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3C; Fig. S7; C-002
- **Would settle it:** CL or PL under Ni against an applied saturating field, above the Ni Curie point, or with a thin non-magnetic spacer; falsified if unchanged.
- **Summary:** No field strength is measured, the mixing mechanism fails, and non-magnetic metals give similar losses.

### F-06: Divacancy PL4 quenched under Ni

**Claim (verbatim).** "the signal from the most prominent divacancy feature (PL4) is seemingly weaker under the Ni-contact than the other contacts" (Sec. S2.F, p. 21; Fig. S11)

**Internal evidence.** Fig. S11 is normalised per trace and has no intensity scale; excitation is stated as 400 nm, unlike the 852 nm of the methods.

**Strongest reading.** PL4 has a lower peak-to-noise ratio under Ni than under Pd.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S11
- **Would settle it:** Unnormalised spectra with identical acquisition settings.
- **Summary:** Separately normalised, noisy spectra cannot compare intensity between contacts.

### F-07: Explains an earlier missing enhancement

**Claim (verbatim).** "the detrimental impact of Ni on VSi emission shown herein likely explains the lack of visible emission enhancement under the Schottky diode studied in Ref. [33]." (Discussion, p. 7)

**Internal evidence.** A depletion-width argument only.

**Literature.** [33] was checked for its record only [C-006].

**Alternatives.** Doping, defect density or collection differences.

**Strongest reading.** A possible contributing factor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Discussion, p. 7
- **Would settle it:** Compare the same diode with a non-magnetic contact.
- **Summary:** No measurement on that device; the cited work was not read.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03, F-05
- Registry changes made in this phase: none
