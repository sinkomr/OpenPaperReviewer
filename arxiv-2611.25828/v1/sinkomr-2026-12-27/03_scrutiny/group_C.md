# Phase 3: Group C

### C-01: helices directly imaged by ptychography

**Claim (verbatim).** "but the structural helices implied have also been directly imaged using electron ptychography." (Abstract; p.5)

**Internal evidence.** Slices 0.4 nm apart from 5.6 nm above to 5.6 nm below show vortical Nb displacements, strongest at the interface (Figs. S7.2, S7.3). Slices within about ±2 nm visibly contain both lattices at once (moiré rings), so the column positions fitted there come from superposed images.

**Literature.** Slice thickness is not depth resolution. Multislice ptychography reached about 3.9 nm depth resolution experimentally on a 21 nm PrScO3 sample at 300 kV, with about 1 nm for single dopants in simulation [C-003]. A study of a twisted SrTiO3 bilayer reports 2.2 nm and tested its displacement maps against reconstructions from simulated rigid bilayers [C-004].

**Alternatives.** An abrupt twist boundary blurred along the beam gives, at each depth, a weighted mixture of the two column positions, with weights changing smoothly with depth. A centroid-like fit then moves continuously, with vortical patterns of the moiré period and the same sense above and below. Nothing in the paper excludes this for the profile; the small vortical signal persisting to 4–5 nm is less easily explained and may well be real.

**Standard practice.** State the depth resolution, show a simulated control, give the twist angle and number of regions (P-10, P-6). None is given. Video SV.1 was not supplied.

**Strongest reading.** Ptychography detects depth-dependent vortical displacements consistent with torsional relaxation; its depth extent and amplitude are not yet established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S7.1–S7.4; Methods p.9; C-003; C-004
- **Would settle it:** Run the same reconstruction and Atomap pipeline on multislice-simulated data for an abrupt, unrelaxed bicrystal and for the relaxed model, at the experimental dose and aberrations.
- **Summary:** Vortical slice-to-slice shifts are seen, but depth mixing has not been separated from real continuous twist.

### C-02: pitch minimum at interface

**Claim (verbatim).** "It is interesting that the helical pitch reaches a distinct minimum (torsional distortion is maximum) at the interface itself (figure S7.4)." (p.5; Fig. S7.4)

**Internal evidence.** Fig. S7.4 peaks at about 7.5 pm at the interface with a half width of about 1.2 nm and a floor of 1.0–1.3 pm; no error bars and one profile.

**Alternatives.** A depth point-spread function acting on a step in lattice orientation gives the same peaked derivative. The FWHM of about 2.5 nm is comparable with experimental ptychographic depth resolutions of 2.2 to 3.9 nm [C-003], [C-004].

**Strongest reading.** The apparent torsion is concentrated within a few nanometres of the interface; how sharply is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. S7.4; C-003; C-004
- **Would settle it:** The simulated control of C-01, then deconvolve the depth response.
- **Summary:** The peak is measured apparent displacement; its width is comparable with plausible depth resolution.

### C-03: same chirality above and below

**Claim (verbatim).** "Moreover, the chirality of the helices is the same below the interface and above the interface" (Fig. S7.3 caption, p.28)

**Internal evidence.** The coloured maps in Figs. S7.2 and S7.3 have the same sign pattern above and below. The methods say the slice sequence was traversed in opposite directions for the two layers, which fixes what "same" means: displacement relative to the far bulk, approached from either side. A reader should note that along a single direction of z the two senses would be read differently.

**Alternatives.** A blurred abrupt boundary gives the same result, so this does not discriminate it (C-01).

**Strongest reading.** Lattice orientation changes monotonically through the interface.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S7.2, S7.3
- **Summary:** The toroidal-moment maps keep the same sense on both sides.

### C-04: profile resembles tanh derivative

**Check.** My fit to values read from Fig. S7.4: sech² plus a floor gives 0.12 pm rms (FWHM 2.5 nm), better than an exponential (0.21–0.26 pm) or a Gaussian (0.19–0.21 pm). The resemblance holds as a description; it is not evidence for a Landau–Ginzburg mechanism, and depth blur could shape it (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7.4
- **Summary:** A sech² curve fits the profile well.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
