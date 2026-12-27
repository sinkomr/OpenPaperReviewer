# Phase 3: Group C, Supported-region modelling

### C-01: model reproduces supported region

**Claim (verbatim).** "The model closely reproduces the experimentally observed fast and slow waves as well as their relative amplitudes and many other subtle features." (p. 5, Fig. 4a)

**Internal evidence.** Ext. Fig. 2b (left) shows close agreement from about 10 to 200 ps; later the trace deviates by a few percent. Inputs were adjusted: absorption depth 50 nm instead of the ellipsometric 23.5 nm, chosen for 'good agreement with the measured relative mode intensities'; defocus and fluence also adjusted (fluence within 5 %).

**Literature.** Stiffness values equal those of the source [C-002], a 0 K DFT calculation of the undistorted 1T phase, not the CDW phases.

**Alternatives.** Other absorption depths, thicknesses or constants might fit as well; none are shown.

**Standard practice.** Agreement in relative amplitude is not an independent test when the parameter controlling it was chosen to match (P-12).

**Strongest reading.** Speeds, frequencies and the early waveform are reproduced; relative amplitudes are fitted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. S4; Ext. Data Fig. 2b; C-002
- **Would settle it:** Show the simulation at the ellipsometric depth.
- **Summary:** Relative amplitudes were matched by choosing the absorption depth.

### C-02: mode symmetry in simulation

**Check.** Consistent with the deformed mesh in Fig. 4c; a property of the simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Matches the plotted deformation.

### C-03: S-like and A-like assignment

**Claim (verbatim).** "allows us to assign the fast and slow waves to fundamental Rayleigh-Lamb modes with primarily symmetric (S) and antisymmetric (A) character, respectively, partially modified by the presence of the substrate" (p. 5, Fig. 4e)

**Internal evidence.** Overlaid lines follow the two main branches. My independent finite-element guided-mode calculation reproduces a slow lowest branch and, at q = 4 µm⁻¹, a mode at 18 GHz.

**Literature.** Constants from [C-002].

**Alternatives.** At a bonded layer on a faster substrate the branches are Rayleigh/Sezawa-like; the paper's 'partially modified' covers this.

**Standard practice.** Adequate.

**Strongest reading.** The assignment holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-002
- **Summary:** Calculated and measured branches agree.

### C-04: dispersion from substrate contact

**Check.** My calculation for 70 nm TaS2: lowest mode at q = 5 µm⁻¹ is 8.9 GHz bonded to Si and 5.3 GHz free, so bonding raises the branch and makes it dispersive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Summary:** Reproduced by an independent mode calculation.

### C-05: thermoelastic generation

**Claim (verbatim).** "The abrupt temperature increase generates substantial thermoelastic stress throughout the specimen. At surfaces, boundaries and defects, the local stress imbalance leads to the generation of strain waves." (p. 4; Abstract ('thermoelastic generation'))

**Internal evidence.** A model with thermal expansion only reproduces the supported-region waveform (C-01). The imaging fluences are 9.2-16.2 mJ/cm² incident; Ext. Fig. 1f shows the laser-induced NC to IC transition in this material at 8.82 mJ/cm². With the simulation's own numbers (8.91 mJ/cm², R = 0.23, ξ = 50 nm, ρ, Cp) the surface temperature rise is (1−R)F/(ξρCp) ≈ 640 K, ignoring latent heat: enough to cross the 350 K and 543 K transition temperatures quoted in [C-001]. Phase transitions are absent from the model and the text.

**Literature.** [C-001] reports a photo-induced NC to I transition above 2.8 mJ/cm² absorbed at 240 K (1550 nm pump, not the 1030 nm used here, so the threshold is indicative); here about 7-12 mJ/cm² is absorbed.

**Alternatives.** Lattice stress from suppression or change of CDW order launches strain waves at the same speeds and frequencies, since those are set by elasticity and geometry. Waveform agreement therefore does not identify the source; amplitude cannot, because depth, fluence and defocus were adjusted.

**Standard practice.** A fluence series through the thresholds, or a second material, would be expected (P-3, P-11).

**Strongest reading.** The waves are launched by ultrafast optical excitation and propagate elastically. Thermal expansion is one plausible driving stress; a CDW contribution is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 1f; Suppl. Tables 1-2; p. S4; C-001
- **Would settle it:** Amplitude and onset against fluence across the NC-IC threshold, with micro-LEED.
- **Summary:** Excitation is above CDW transition fluences; only thermal expansion was modelled.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
