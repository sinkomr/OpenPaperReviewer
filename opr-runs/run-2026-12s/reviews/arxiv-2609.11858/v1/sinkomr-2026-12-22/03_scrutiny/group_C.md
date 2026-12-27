# Group C: Semiclassical model

Recalculation used in this group: Bethe-ansatz pair dispersion E_g(p) = 2 E_h(p) with U/t_h = 10 (formulas of the 1D Hubbard charge excitation, matching Fig. 3a: minimum 6.55 t_h = 1.96 eV, maximum 14.55 t_h); Eqs. S2-S12 integrated numerically; time unit hbar/t_h = 2.19 fs; field unit t_h/(e a) = 0.077 V/A; optimum two-color delay from arg of the integral of (v/2) exp(2 i Omega t).

### C-01: model field matches experiment

**Claim (verbatim).** "Figure 3 b-d shows the semiclassical doublon-holon trajectory driven by a peak field of 0.21 V/ Å, which is similar to the experimental conditions." (p. 3)

**Internal evidence.** Eq. S4 sets E0 = 6.3 in units of t_h/(e a). That is 6.3 x 0.30 V / 3.9 A = 0.48 V/A, 2.3 times 0.21 V/A. Run with E0 = 6.3 we reproduce Eq. S14 (x_max 1.19, 1.80, 2.26, 2.66 a) and Fig. 3d (delays 0, 0.22, 0.33, 0.44 fs; slope 0.204 fs/eV against 0.206). Run with 0.21 V/A (E0 = 2.73) the same model gives x_max 1.30, 2.29, 3.10, 3.90 a and slope 0.36 fs/eV. So the plotted results were computed at about 0.48 V/A. The stated intensity, 0.6 TW/cm2, is 0.21 V/A in vacuum; with reflection loss 2/(n+1) the internal field is lower still (about 0.13 V/A for an assumed n of 2.2), where the model gives 0.6 fs/eV.

**Literature.** The model, the gap-minimum initial momentum and the one-site creation and recombination condition follow [C-001]. The internal-field correction is standard in solid HHG [C-002].

**Alternatives.** A different definition of E0 (peak-to-peak gives a factor 2, not 2.3) is not stated anywhere.

**Standard practice.** Model inputs should equal the stated experimental conditions (P-12, P-14).

**Strongest reading.** The model reproduces its plotted values at 0.48 V/A.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. S4, Eq. S14, Fig. 3 caption
- **Would settle it:** the simulation code with its physical units.
- **Summary:** The stated parameters give 0.48 V/A, and only that field reproduces the figures.

### C-02: stated on-site repulsion

**Claim (verbatim).** "In this simulation, we choose electron hopping t_h = 0.3 eV, on-site Coulomb repulsion U = 2.1 eV, and lattice constant a = 3.9 Å." (Fig. 3 caption)

**Internal evidence.** SI II.A states U/t_h = 10, i.e. U = 3.0 eV. With U = 2.1 eV (U/t_h = 7) the gap is 3.77 t_h = 1.13 eV; with U/t_h = 10 it is 1.96 eV, close to the quoted 2.1 eV gap, and matches Fig. 3a. The caption value appears to be the gap.

**Literature.** [C-001] uses U = 10 t_h.

**Alternatives.** None.

**Standard practice.** One value per quantity (P-8).

**Strongest reading.** The calculation used U = 3.0 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI II.A against Fig. 3 caption
- **Would settle it:** a corrected caption.
- **Summary:** The supplement gives U = 3.0 eV; the caption's 2.1 eV would give a 1.1 eV gap.

### C-03: stated pulse duration

**Check.** Eqs. S2 and S4 give a field envelope with sigma = 30 x 2.19 = 65.8 fs: field FWHM 155 fs, intensity FWHM 110 fs, field half width at half maximum 77.5 fs. The quoted "pulse duration 77.5 fs" is the half width. The experimental pulse durations are not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. S2, S4
- **Would settle it:** the duration definition and the measured pulse widths.
- **Summary:** 77.5 fs is the field half width, not a full width.

### C-04: theory agrees with experiment

**Claim (verbatim).** "This good agreement suggests that sub-cycle doublon-holon dynamics can be largely described by semiclassical trajectories in the correlated doublon-holon bands." (p. 3)

**Internal evidence.** The agreement is 0.206 against 0.19 fs/eV (Fig. 3d). The theory value needs E0 = 6.3 (C-01); at 0.21 V/A it is 0.36, at 0.13 V/A 0.6 fs/eV. The experimental value is 0.19 to about 0.33 fs/eV depending on how Fig. 2 is read (B-05). The theory slope spans a factor of three over these fields, so agreement at one field is a weak test, and no uncertainty is given on either side.

**Literature.** [C-001] finds semiclassical results consistent with many-body calculations, while noting that they tend to underestimate emission frequencies.

**Alternatives.** At the vacuum field 0.21 V/A the model (0.36) is near the upper experimental estimates; at an internal field it is about twice them or more.

**Standard practice.** Compare at the internal field with stated ranges (P-12, P-14).

**Strongest reading.** Short trajectories give a positive slope of the same order as measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Eq. S4, Fig. 2, Fig. 3d
- **Would settle it:** data with uncertainties compared with the model across the internal-field range.
- **Summary:** Sign and order of magnitude agree; the close numerical agreement was obtained at a field other than the one stated.

### C-05: order grows with separation

**Check.** Reproduced: along the short branch the maximum separation increases monotonically with emitted order (at both 0.48 and 0.21 V/A), as in Fig. 3c and [C-001]'s trajectory picture. The absolute distances depend on the field (C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic growth is reproduced independently.

### C-06: Bloch oscillations at experimental field

**Claim (verbatim).** "Our simulation suggests that under experimental driving fields, doublon-holon pairs could form Bloch oscillations, leading to chaotic long trajectories with large recombination times (Supplementary Material)." (p. 4)

**Internal evidence.** Reaching the band top from p = pi/2 needs a momentum excursion of pi. E0/Omega is 5.4 at 0.48 V/A, 2.35 at 0.21 V/A and about 1.47 at 0.13 V/A, so the largest possible excursion (twice that) is 10.9, 4.7 and 2.9. Bloch-type motion is possible at the first two but not at the third.

**Literature.** Model as in [C-001].

**Alternatives.** Long trajectories may also be absent for macroscopic or dephasing reasons, which the paper mentions.

**Standard practice.** Use the internal field (P-12).

**Strongest reading.** Possible in the model at vacuum-field values, not necessarily inside the sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. S2-S7; C-002
- **Would settle it:** the internal field.
- **Summary:** Depends on a field larger than the likely internal one.

### C-07: weak-field trajectories at 0.0525 V/Å

**Claim (verbatim).** "Semiclassical trajectory analysis of doublon-holon dynamics under a low field driving (0.0525 V/Å)." (Fig. S6 caption)

**Internal evidence.** Fig. S6b reaches harmonic order 12.3. At 0.0525 V/A, E0/Omega = 0.59, so p can move at most 1.18 from pi/2 and cannot reach the band top; the order cannot exceed 8.6 and our run gives about 7.1. The figure was computed at a larger field.

**Literature.** Not applicable.

**Alternatives.** None within the stated equations.

**Standard practice.** Check figure labels against inputs (P-8).

**Strongest reading.** A lower field than Fig. S5 was used; its value is not the stated one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. S2-S7, Fig. S6
- **Would settle it:** the field actually used.
- **Summary:** A 0.0525 V/A field cannot produce order 12 in this model.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
