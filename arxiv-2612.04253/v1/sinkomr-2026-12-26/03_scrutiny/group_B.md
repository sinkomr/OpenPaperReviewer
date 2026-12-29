# Group B: Simulated stray fields, parameters and mechanism of texture

### B-01: Out-of-plane field ratio

**Claim (verbatim).** "Micromagnetic simulations show that, at 36 mT, the S state imprints a stray-field landscape onto the YIG film whose out-of-plane component is about nine times stronger than that of the vortex state" (Abstract; Fig. 1(d),(f))

**Internal evidence.** Mapping the embedded Fig. 1(d),(f) images onto their colour bar gives peaks of 89 mT and 10.3 mT, a ratio of 8.6, consistent with the quoted 89/10. The paper does not say at what depth, or averaged over what thickness, the field in the YIG is taken; near-surface and thickness-averaged values differ strongly this close to a 180 nm disk.

**Literature.** The Ref. 26 preprint states its field maps are thickness-averaged [C-001]; this paper does not say.

**Alternatives.** A different averaging depth changes the peak values; the ratio is less sensitive but not fixed.

**Standard practice.** State the evaluation plane or average (P-4, P-13).

**Strongest reading.** In the simulated unit cell the S-state peak out-of-plane field is about nine times the vortex-state peak.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d),(f)
- **Summary:** Peak values 89 mT and 10 mT give 8.9; the depth at which the field is evaluated is not stated.

### B-02: Strong versus weak modulation

**Claim (verbatim).** "switching the magnonic crystal between a strongly and a weakly modulated regime." (Abstract)

**Internal evidence.** From the colour maps of Fig. 1(e) the vortex-state in-plane field runs from about 0.3 to 53 mT around the 36 mT bias; the S state from about 0.3 to 80 mT. In Fig. 2(f) the vortex state suppresses 2.72 GHz to about 0.2 (arb.) against 2.9 for the bare film.

**Literature.** No outside source is needed.

**Alternatives.** 'Weakly modulated' can be read as relative to the S state, and the paper's band calculation supports that reading: in the vortex state the fundamental mode starts 0.04 GHz above the bare film (2.57 against 2.53 GHz) and follows it closely, against 0.18 GHz in the S state (Fig. 4; Sec. p. 5-6). The in-plane field is still sizeable in the vortex state, which is judged under B-03.

**Standard practice.** A stated measure of modulation strength compared between states (P-13).

**Strongest reading.** As written, read as a comparison: the S state modulates the film more strongly than the vortex state.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)-(f); paper: Fig. 4; paper: Sec. p. 5-6
- **Summary:** As a comparison it holds: the vortex-state field and band upshift are smaller, though its in-plane modulation is not negligible (see B-03).

### B-03: Order-of-magnitude field depth

**Claim (verbatim).** "Texture switching therefore changes the depth of the periodic field acting on the YIG film by nearly an order of magnitude, without any change in geometry or applied field." (Sec. p. 4; also Introduction and summary)

**Internal evidence.** Embedded images of Fig. 1(c),(e) mapped onto the 0-80 mT colour bar (accuracy about ±2 mT): S state 0.3-80 mT, vortex 0.3-53 mT, far field 37-40 mT. Peak-to-peak 80 vs 52 mT (ratio 1.5); peak enhancement above the far field about 40 vs 15 mT (2.6); maximum suppression the same in both; rms deviation from the median 11.5 vs 5.9 mT (1.9). The out-of-plane ratio is 8.6 (B-01). The in-plane component is along and comparable to the bias, so it sets the local resonance condition to first order.

**Literature.** No outside source is needed.

**Alternatives.** A vector difference (direction as well as magnitude) raises both states' deviations; the S state's rotated field beneath the disk adds to its figure, but the vortex map also reaches near-zero and a reversed arrow at the core, so a factor near ten does not follow.

**Standard practice.** Compare the same measure of both components (P-13).

**Strongest reading.** The out-of-plane stray field differs about ninefold; the in-plane field modulation differs by less than about threefold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(c),(e); paper: Fig. 1(d),(f)
- **Would settle it:** Line cuts or Fourier amplitudes of all field components for both states at a stated depth.
- **Summary:** The factor of nine holds for the out-of-plane component only; the in-plane field modulation differs by about 1.5 to 2.6 times.

### B-04: S-state field landscape

**Check.** Fig. 1(c) shows the maximum near 80 mT at the poles and near-zero rings at the flanks; the pattern is what a transversely magnetized disk produces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Summary:** Fig. 1(c) shows each feature.

### B-05: Vortex in-plane field stays aligned

**Claim (verbatim).** "the in-plane field beneath the disk remains aligned with the bias, and the out-of-plane field is limited to about ±10 mT." (Sec. p. 4; Fig. 1(e),(f))

**Internal evidence.** At 900 dpi, Fig. 1(e) shows one arrow beneath the displaced core pointing opposite to the bias, at a point where |B| is near zero. The ±10 mT limit agrees with the colour-bar mapping.

**Literature.** No outside source is needed.

**Alternatives.** The reversed arrow is a local core field, not a domain of reversed YIG field.

**Standard practice.** None beyond wording.

**Strongest reading.** Beneath the disk the in-plane field is aligned with the bias except very near the core position.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(e)
- **Would settle it:** Reword to except near the core.
- **Summary:** One arrow at the core points against the bias where the field nearly cancels; elsewhere the claim holds.

### B-06: Dynamic coupling is reconfigured

**Claim (verbatim).** "Because the vortex additionally supports gyrotropic and azimuthal modes that are absent in the S state, the dynamic dipolar coupling, which substantially enhances the hybridization gaps [26], is reconfigured as well." (Sec. p. 4)

**Internal evidence.** No disk eigenmode frequencies, mode profiles or simulation with dynamic coupling switched off is given.

**Literature.** The Ref. 26 preprint discusses dynamic coupling for vortex disks of another thickness and period [C-001]; it does not cover the S state here.

**Alternatives.** The change in gaps may come from the static field alone (fundamental-mode shift and larger Fourier components). The S state has its own disk modes, so absence of gyration does not show reduced or different coupling at 2.5-3 GHz. Vortex gyration of such a disk is expected well below this band.

**Standard practice.** Separate static and dynamic contributions (P-15).

**Strongest reading.** Disk dynamics may differ between states; their effect on these gaps is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. p. 4, no disk-mode or decoupled simulation shown
- **Would settle it:** Band calculation with the disk magnetization frozen, for both states.
- **Summary:** No disk mode spectrum or calculation separating static from dynamic coupling is shown for either state.

### B-07: Topology is the degree of freedom

**Claim (verbatim).** "The relevant degree of freedom is the topology of the disk texture, which changes the static stray field and the dynamic dipolar coupling simultaneously." (Sec. p. 6)

**Internal evidence.** The S and vortex states differ both in topology and in net moment (M/Ms about 0.8 vs 0). No comparison holds one fixed.

**Literature.** No outside source is needed.

**Alternatives.** Net magnetization is the ordinary explanation for the stray-field difference: a uniformly magnetized state of the same topology as the S state at lower moment would also change the field.

**Standard practice.** Vary one factor at a time in simulation (P-15).

**Strongest reading.** Switching between these two textures changes the static field; whether topology as such matters is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. p. 6
- **Would settle it:** Simulate intermediate states with equal net moment and different topology.
- **Summary:** Nothing separates topology from net moment, which alone would explain the change in static field.

### B-08: Fitted YIG exchange constant

**Claim (verbatim).** "Aex = 4.2 pJ/m, obtained by fitting simulations to experimental data" (Sec. p. 3)

**Internal evidence.** Which data were fitted is not stated. Estimate (bare-film backward-volume mode with ky = 2Gy = 19.9 rad/µm, kx = 0, Ms = 151.1 kA/m, gamma/2pi = 28 GHz/T): exchange field 2A k^2/Ms = 22.1 mT at A = 4.2 pJ/m and f = 2.75 GHz; at A = 3.7 pJ/m, 19.5 mT and f ≈ 2.66 GHz. The gap positions therefore depend on A at the scale of the S-vortex separation.

**Literature.** The Ref. 26 preprint used 3.7 pJ/m for a different (pulsed-laser-deposited) film [C-001].

**Alternatives.** If A was fitted to the 36 mT spectra, the agreement in Fig. 2(f) is partly by construction.

**Standard practice.** State the fitted data set and uncertainty (P-4).

**Strongest reading.** A value of 4.2 pJ/m was used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. p. 3
- **Would settle it:** Show the fit and say whether the 36 mT spectra entered it.
- **Summary:** The data fitted and the fit are not shown, and the exchange term moves the gap frequencies by about 100 MHz.

### B-09: CoFeB parameters from literature

**Claim (verbatim).** "For CoFeB, we used Ms = 1150 kA/m, Aex = 16 pJ/m, and α = 0.005 [47, 48]." (Sec. p. 3)

**Internal evidence.** CoFeB composition is not stated in the paper.

**Literature.** Ref. 48 (preprint) gives Aex = 16 ± 2 pJ/m for amorphous Co40Fe40B20 and uses µ0Ms = 1.7 T (1.35 MA/m) [C-003], not 1.15 MA/m. Ref. 47 was not opened, so it may be the source of Ms and α.

**Alternatives.** A 17% difference in Ms would scale the disk stray field by a similar amount.

**Standard practice.** Measure or justify Ms for the deposited film (P-4).

**Strongest reading.** The exchange constant is supported; Ms is a literature-based assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** VSM or FMR measurement of Ms of the deposited CoFeB.
- **Summary:** Ref. 48 supports Aex = 16 pJ/m but reports a different Ms; Ref. 47 was not opened.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
