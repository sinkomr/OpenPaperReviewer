# Group C: Spin-wave transmission spectroscopy

### C-01: Gaps that follow the field

**Check.** Dark branches that rise with field appear in Fig. 2(b),(c) and are absent, apart from the antenna dip, in Fig. 2(a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b),(c)
- **Summary:** Visible in both maps.

### C-02: Maps diverge at intermediate fields

**Check.** Fig. 2(d) and (f) show near-coincidence at 11 mT and large differences at 36 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)-(f)
- **Summary:** The line cuts show agreement at 11 mT and clear differences at 36 mT.

### C-03: Spectra coincide at 11 mT

**Check.** Fig. 2(d) shows both dips in both branches. This also serves as a null test: where the history leaves the same texture, the spectra agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)
- **Summary:** Both branches show the two gaps; small amplitude differences remain at the onset.

### C-04: Texture reconfigures the gaps

**Claim (verbatim).** "this texture switching reconfigures the transmission gaps" (Abstract)

**Internal evidence.** Digitising the vector curves of Fig. 2(f): the vortex-state minimum is at 2.72 GHz and the S-state low window at 2.81-2.86 GHz. The noise floor below 2.50 GHz is about 0.06 (arb.), far below the differences.

**Literature.** History-dependent transmission in the same materials system was already seen by the authors' earlier preprint as a change near the S-to-vortex transition [C-001].

**Alternatives.** A field offset between sweeps (remanence of the magnet) would shift, not reshape, the spectrum, and the 11 mT coincidence (C-03) argues against it. The hysteretic state of the disks is the natural variable.

**Standard practice.** The 11 mT null and two independent techniques are good practice (P-7, P-11); repeat cycles are not shown.

**Strongest reading.** History-selected disk states give different gap frequencies at 36 mT.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(f); paper: Fig. 3
- **Summary:** At one field the two histories give clearly different gap frequencies, in VNA data and in imaging.

### C-05: Mixed population at 21 mT

**Claim (verbatim).** "produce a mixed population on the downward branch, whose spectrum interpolates between those of the two pure textures." (Sec. p. 5; Fig. 2(e))

**Internal evidence.** Fig. 2(e) shows two similar spectra. The second endpoint (pure S state at 21 mT) is neither measured nor simulated, so interpolation cannot be tested.

**Literature.** No outside source is needed for the logic.

**Alternatives.** A uniform change of the S-state moment with field, or a shifted vortex core, would also give small differences.

**Standard practice.** Simulate the pure S state at 21 mT or image the population (P-9).

**Strongest reading.** At 21 mT the two histories give slightly different spectra; a mixed population is a plausible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e)
- **Would settle it:** Simulated spectra of both pure states at 21 mT plus a mixed-array simulation.
- **Summary:** No pure S-state spectrum exists at 21 mT to interpolate towards, and no population is measured.

### C-06: Complementary spectra

**Claim (verbatim).** "At 36 mT, the two states produce complementary transmission spectra, in which the passbands of one state coincide with the stop bands of the other" (Abstract)

**Internal evidence.** Fig. 4 marks vortex bands pass 2.57-2.68, stop 2.68-2.77, pass 2.77-3.00 GHz, and S bands pass 2.67-2.79, stop 2.79-2.87, pass 2.87-3.05 GHz. The passbands overlap over 2.67-2.68, 2.77-2.79 and 2.87-3.00 GHz. At 2.62 GHz both states transmit (Fig. 3 caption). Digitised Fig. 2(f) at 2.95 GHz: S 0.78, vortex 0.96 (arb.).

**Literature.** No outside source is needed.

**Alternatives.** The sentence goes on to name 2.73 and 2.84 GHz, and in Fig. 4 each marked stop band lies wholly inside a marked passband of the other state (vortex stop 2.68-2.77 in S pass 2.67-2.79; S stop 2.79-2.87 in vortex pass 2.77-3.00). Sec. p. 5 also says that both states transmit at 2.62 GHz. The overlap of passbands elsewhere is therefore disclosed.

**Standard practice.** State the windows in which the states are complementary (P-12).

**Strongest reading.** Each state has a stop window (near 2.73 GHz vortex, 2.81-2.86 GHz S) inside a transmitting range of the other; this is how the abstract sentence, with its two frequencies, is read.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f); paper: Fig. 3 caption; paper: Fig. 4
- **Summary:** Each stop window lies inside a passband of the other state at the frequencies named; the two spectra are not complements elsewhere.

### C-07: Contrast at 2.84 GHz

**Claim (verbatim).** "about 10 at 2.84 GHz" (Sec. p. 5)

**Internal evidence.** Vector paths of Fig. 2(f), ±6 MHz average: vortex 1.77, S 0.155, ratio 11 (raw); about 20 after subtracting the noise floor seen below 2.50 GHz. A ratio near 10 is supported; the denominator is close to the floor, so its upper value is poorly fixed.

**Literature.** No outside source is needed.

**Alternatives.** Background handling changes the number between about 10 and 20; it does not take it below 10.

**Standard practice.** Uncertainty and background treatment should be stated (P-3, P-5).

**Strongest reading.** The amplitude contrast at 2.84 GHz is at least about 10.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(f)
- **Summary:** The digitised curves give a vortex to S amplitude ratio of about 11 at 2.84 GHz.

### C-08: Contrast at 2.73 GHz

**Claim (verbatim).** "The S21 amplitude ratio between the transmitting and blocking states is about 8 at 2.73 GHz" (Sec. p. 5; Abstract)

**Internal evidence.** Vector paths of Fig. 2(f). At 2.73 GHz the S/vortex ratio is 4.6, 4.8 and 4.0 for averaging half-widths of 2, 6 and 12 MHz (3.5 to 5.3 for windows centred within 2 MHz of 2.73); after subtracting the noise floor below 2.50 GHz (0.07 and 0.05 arb.) it is 5.6, 5.9 and 4.8. Near 2.72 GHz, the vortex minimum, single samples reach 7.2-8.0 and a ±4 MHz average gives 6.2 raw and 8.1 floor-subtracted. The quoted 8 at 2.73 therefore depends on the choice of frequency and baseline, neither of which the paper states. 20 log10(4.6) ≈ 13 dB, against the quoted 18 dB.

**Literature.** No outside source is needed.

**Alternatives.** A background subtraction applied to the data before plotting, or a ratio taken from unsmoothed raw files, could give a different number; the paper describes neither. The earlier preprint states a reference spectrum was subtracted [C-001].

**Standard practice.** Give the frequency, averaging, baseline and uncertainty used for the ratio (P-3, P-5, P-8).

**Strongest reading.** The S state transmits about four to six times more than the vortex state at 2.73 GHz, up to about eight near 2.72 GHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(f)
- **Would settle it:** Publish the S21 traces and the exact ratio definition, with repeat sweeps.
- **Summary:** The curves give about 4 to 5 at 2.73 GHz; 8 is reached only near 2.72 GHz, at single samples or after a floor subtraction the paper does not mention.

### C-09: Half transmission at 2.6 GHz

**Check.** Fig. 2(f) at 2.60 GHz: S 1.14, vortex 2.17 (arb.), ratio 0.53.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(f)
- **Summary:** Digitised values give 0.53.

### C-10: Two-state filter with 110 MHz shift

**Claim (verbatim).** "A single device at fixed bias thus acts as a two-state filter whose passband shifts by about 110 MHz upon texture switching." (Sec. p. 5)

**Internal evidence.** 2.84 − 2.73 GHz = 110 MHz. Digitised minima give 2.72 and about 2.82-2.86 GHz; Fig. 4 stop bands are centred 2.72 and 2.83 GHz. The number is a stop-window shift more than a passband shift.

**Literature.** No outside source is needed.

**Alternatives.** None.

**Standard practice.** Uncertainty not given (P-3).

**Strongest reading.** The stop window moves by about 0.1 GHz between states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f); paper: Fig. 4
- **Summary:** Stop-window centres near 2.73 and 2.84 GHz and band edges in Fig. 4 differ by about 0.1 GHz.

### C-11: Simulations reproduce the bands

**Claim (verbatim).** "The simulated spectra reproduce the pass and stop bands of both states [Fig. 2(f)]" (Sec. p. 5)

**Internal evidence.** Digitised curves: simulated vortex minimum near 2.745 GHz vs measured 2.72; simulated S low region about 2.76-2.88 GHz, where the measured S state is still 0.68 at 2.76 GHz; simulated upper S peak 2.90 vs measured 2.94 GHz. Simulated amplitudes are on a separate arbitrary axis.

**Literature.** No outside source is needed.

**Alternatives.** Agreement may be helped by the fitted Aex (B-08). The simulation uses a 6 µm excitation region, not the 500 nm antennas, so its wavevector weighting differs.

**Standard practice.** State the normalisation and excitation profile (P-14).

**Strongest reading.** The simulations reproduce the presence and order of the stop windows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(f)
- **Would settle it:** Simulated bare-film spectrum and simulation with the measured antenna's wavevector spectrum.
- **Summary:** The stop windows are reproduced qualitatively, with offsets of tens of MHz and a wider S-state low window.

### C-12: Antenna dip in the bare film

**Check.** Ref. 52 (preprint) shows that coplanar antennas excite a main wavevector mode and higher-order modes [C-006], so a transmission minimum between them is expected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** Multi-lobe antenna excitation is established in the cited work.

### C-13: Eight periods suffice

**Check.** 5 µm / 0.63 µm ≈ 7.9 periods. In Fig. 4 the gaps sit at |kx| of about 1-2 rad/µm, well inside the zone boundary π/p = 4.99 rad/µm, so they are not first-order Bragg gaps. The contrast figure itself holds at 2.84 GHz but not at 2.73 (C-07, C-08), which does not change the consistency argument.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Summary:** The gaps lie far from the zone-boundary wavevector, so they are not first-order Bragg gaps.

### C-14: Order-of-magnitude contrast confirmed three ways

**Claim (verbatim).** "yields complementary transmission spectra with an amplitude contrast of about one order of magnitude, as confirmed by spin-wave spectroscopy, phase-resolved imaging, and simulations." (Summary, p. 6)

**Internal evidence.** Spectroscopy: about 11 at 2.84 GHz, about 4-5 at 2.73 (C-07, C-08). Simulation (digitised Fig. 2(f)): about 2.6 at 2.73 GHz, but the simulated vortex stop window is centred near 2.744 GHz, where the ratio is far above 10; at 2.84 GHz about 12, and more a few MHz either side. Imaging: rms |MOKE| behind the array (x = 29-39 µm) over rms before it (10-21 µm), from the embedded Fig. 3 images: at 2.73 GHz S 0.30, vortex 0.12, ratio about 2.5; at 2.84 GHz vortex 0.45, S 0.06, ratio about 7. The imaging estimate assumes a linear colour scale and includes noise in the suppressed panels. The paper quantifies no contrast from imaging.

**Literature.** No outside source is needed.

**Alternatives.** The summary sentence names no frequency, and at 2.84 GHz all three methods give a factor near 10 or more (imaging about 7). The complementary claim needs both windows, and at 2.73 GHz neither the VNA data nor the images reach that. Colour-scale saturation or per-panel normalisation could change the imaging numbers.

**Standard practice.** Quantify imaging amplitudes before and behind the array (P-12, P-16).

**Strongest reading.** All three methods show state-selective suppression; a factor near ten is supported at 2.84 GHz by all three, and at 2.73 GHz only by the simulation at its slightly shifted stop window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Fig. 2(f); paper: Fig. 3
- **Would settle it:** Amplitude profiles from the SNS-MOKE maps and the simulation at both frequencies.
- **Summary:** The factor near ten holds at 2.84 GHz; at 2.73 GHz the measured spectra give about 4 to 5 and the images about 2.5.

## Group C summary

- Verdicts: 10 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: the contrast sentence was split into C-07 (2.84 GHz) and C-08 (2.73 GHz)
