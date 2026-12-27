# Group C: Domains and exciton transport

### C-01: Large domains and wall motion

**Claim (verbatim).** "we observe large and uniform (tens of µm2) polarization domains and field-tunable domain wall motion" (Results, p. 9; Fig. 3a)

**Internal evidence.** With the 1 µm scale bar the mapped flake is about 33 µm²; the -P domain covers tens of µm² after the -0.17 V/nm training field and the wall moves between the four maps. **Literature.** PL-energy mapping of domains is used in [C-002] and, for 3R-MoS2, in work the paper cites. **Alternatives.** Strain or doping gradients would not move reversibly with training field. **Standard practice.** One cycle of one device (P-16). **Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-002
- **Summary:** Maps show domains above 10 µm² and a wall that moves with training field.

### C-02: Flip across most of the flake

**Check.** The statement cites Supplementary Note 12. In Fig. 3a, even after +0.17 V/nm (2.5 times the coercive field) only about half of the flake has the +P colour (pixel classification, roughly ±15 % of the flake), and the text's "sample-wide" (p. 9) is not what these four maps show.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** The full-flake maps of Supplementary Note 12 with switched-area fractions.
- **Summary:** Main-text maps show only about half switching.

### C-03: Reversibility over repeated cycles

**Claim (verbatim).** "We confirm reversible domain wall motion at room temperature across repeated cycles of PL maps, suggesting that pinning potentials exceed the thermal energy" (Results, p. 9)

**Internal evidence.** Fig. 3a is one loop of four maps; no further cycles are shown or pointed to (P-16). The Methods give 5 K for optical work unless stated, and the caption says room temperature, yet the map energies at -0.04 V/nm (about 1.525 and 1.540 eV) are within several meV of the 5 K values of Fig. 2g (about 1.52 and 1.54 eV); phonon-assisted emission would be expected to move more than that with temperature, so the temperature of these maps is worth confirming. **Alternatives.** Not applicable. **Standard practice.** Show the repeats and their spread. **Strongest reading.** One reversible loop.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a caption; Methods p. 15
- **Would settle it:** Maps from several cycles with temperature recorded.
- **Summary:** One cycle is shown; no repeated cycles are presented.

### C-04: Step in diffusion area at coercive field

**Claim (verbatim).** "Exactly at the coercive fields, the diffusion area sharply decreases with a stepwise modulation" (Results, p. 10; Fig. 3d,e)

**Internal evidence.** Fig. 3d,e show abrupt drops at -0.058 and 0.055 V/nm, the same fields as the spectral jumps of Fig. 3b,c, with step height several times the point-to-point scatter. **Literature.** The 1/e-area measure follows [C-003]. **Alternatives.** A change of focus or drift would not fall exactly at the coercive field; what the step means is judged in C-05. **Standard practice.** See C-05. **Strongest reading.** The above-1/e area changes abruptly at switching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b-e; C-003
- **Summary:** Both sweeps show a sharp step at the spectral jump.

### C-05: On/off switching of transport

**Claim (verbatim).** "The sliding-ferroelectric control enables a pronounced on/off switching of the diffusive transport of hybrid dipolar excitons" (Abstract)

**Internal evidence.** Read from Fig. 3d,e: backward 3.39 to 2.97 µm², forward 2.94 to 2.54 µm² (±0.03), steps of 12-14 % (about 7 % in radius), within the paper's own "8-15%" (p. 10). The backward "off" area matches the forward "on" area. By mirror symmetry (+P at negative field, -P at positive) the two "on" states would be expected to match; they differ by 0.45 µm², as much as the step. **Literature.** [C-003] compares such areas with the excitation-laser area and with power. **Alternatives.** The integrated PL rises by 40-55 % at the same field (Fig. 3f,g). A uniform brightening cancels in a threshold set relative to the maximum, but extra emission concentrated at the excitation spot, or a fixed background, would move the area with no change in transport. Nothing in the main text excludes this; Supplementary Note 13 was not supplied. **Standard practice.** Only a nominal ~1 µm laser focus is given (Methods), with no measured spot profile, excitation power, diffusion length or time-resolved imaging (P-21, P-22, P-23). **Strongest reading.** At one spot, the above-1/e emission area steps by 12-14 % when the polarisation flips, reproducibly in sign in the two sweep directions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d-g; C-003
- **Would settle it:** Radial profiles against the laser profile and against power, and repeat sweeps showing equal areas for mirror states.
- **Summary:** A 12-14 % step in imaged area, no off state, mirror states disagree.

### C-06: Lifetime explanation

**Claim (verbatim).** "We explain this by considering the interlayer exciton lifetime with field-tunable electron-hole wavefunction overlap" (Results, p. 10)

**Internal evidence.** The higher PL in the anti-aligned state (Fig. 3f,g) is consistent with faster radiative decay but also with a change in oscillator strength, collection or non-radiative rate. The lifetimes are in Supplementary Note 14. **Literature.** Field control of hybrid-exciton lifetime and area is reported in [C-003]. **Alternatives.** A change of emission-profile shape or background (C-05); different disorder landscape in the two domain types. **Standard practice.** Show lifetime against field in both states and compare the implied change in diffusion length with the measured area. **Strongest reading.** A plausible explanation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f,g; C-003
- **Would settle it:** The lifetimes of Supplementary Note 14 in both polarisation states.
- **Summary:** Lifetime data are absent; PL step agrees in sign.

### C-07: Lifetime linear in field

**Check.** No model, data or reference is given for a linear dependence, and the paper's own crossover (B-02) shows that the layer character of the exciton changes non-monotonically with field (P-10).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** Measured lifetime against field over a range beyond the coercive field.
- **Summary:** No derivation, data or source for a linear law.

### C-08: PL jumps at coercive fields

**Check.** Fig. 3f,g show steps of about 55 % and 40 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3f,g
- **Summary:** About 4.9 to 7.6 and 4.9 to 6.9 a.u.

### C-09: Dipole aligns then anti-aligns

**Check.** In both Fig. 3b and 3c the peak red-shifts as |E_z| grows before the jump and blue-shifts after it, as an aligned then anti-aligned dipole would.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Summary:** Red shift then blue shift along each sweep.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
