# Phase 3: Group B: Photocurrent measurements

### B-01: Helicity-odd current along c

**Claim (verbatim).** "the DC circular ratchet current flowing in the chiral axis direction c is determined by the helicity of the radiation and can be reversed by switching the helicity from right to left handed." (Abstract, p. 1)

**Internal evidence.** Figs. 2, 3 and 5 show a component in J that has the sin 2φ dependence and is large against the point scatter: at 1.07 THz and U_G = +28 V, J ≈ +390 nA/W at φ = 45° and ≈ -100 at 135°, half-difference ≈ 245, matching J_circ = 240 in Fig. 4. Contacts are on the short sides, so the current is measured along x, the c axis. The helicity-odd part reverses with helicity; the total current does not always (U_G = -22 V: -340 and +30 nA/W are the two circular values, not a mirror pair). This verdict concerns the helicity-odd current; its attribution to a ratchet mechanism is D-01.

**Literature.** Helicity-dependent photocurrents in 2D tellurene are established [C-001], [C-006].

**Alternatives.** A λ/4-plate artefact (beam walk, interference) with 180° period could mimic sin 2φ; the strong gate dependence including a sign change, and two wavelengths with their own plates or settings, make an optical artefact unlikely.

**Standard practice.** Replication on a second device would be expected (P-10); only one grating device is shown. That limits generality, not the observation on this device.

**Strongest reading.** On the measured grating device, the current along x contains a large helicity-odd part that reverses with helicity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2-5
- **Summary:** The sin 2φ component is clear in the raw angle scans at two frequencies.

### B-02: Room temperature

**Check.** All data were taken at room temperature (Sec. II), and the helicity-dependent current is clearly resolved (B-01). The word 'ratchet' is judged in D-01; here the verdict covers the room-temperature observation of the helicity-dependent current. No heating check is needed for the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 2
- **Summary:** The helicity-dependent current is observed at room temperature.

### B-03: Angle-dependence fit

**Check.** The three-term form with a free linear phase follows Figs. 2 and 5 closely; small systematic departures appear (Fig. 2, U_G = -22 V near 110-135°; Fig. S1 near 0-20°). Reduced χ² and uncertainties are not given. The footnote's P̃_L = sin 4φ should be sin 4φ/2, as written in [C-001] (cosmetic; the free phase absorbs it).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 5, S1; C-001
- **Summary:** The fit describes the angle dependence adequately.

### B-04: Circular term dominates

**Claim (verbatim).** "Figures 2 and 3 reveal the dominance of the circular photocurrent over the linear one." (Sec. III, p. 3)

**Internal evidence.** Fig. S4 (1.07 THz): at U_G = +28 V, J_circ ≈ 240 and |J_L| ≈ 50 nA/W, so the statement holds. At U_G = -22 V, J_circ ≈ 198, J_L ≈ 176 and |J0| ≈ 312: circular and linear are comparable (± 10 nA/W reading).

**Literature.** Not applicable.

**Alternatives.** None needed: it is a comparison of fitted amplitudes.

**Standard practice.** State the gate range (P-8).

**Strongest reading.** At 1.07 THz the circular term exceeds the linear one over most gate voltages, clearly so for positive U_G, but not at -22 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** State the gate range in which it holds.
- **Summary:** True for positive gate voltages at 1.07 THz; at -22 V the two are comparable.

### B-05: Grating-free control

**Claim (verbatim).** "Importantly, in the reference sample without grating, the circular photocurrent is absent" (Sec. III, p. 3; Fig. S1)

**Internal evidence.** The lower panel of Fig. S1 is visibly almost symmetric between 45° and 135° (about -0.15 and -0.12 ± 0.07 on a modulation of about 1.1), so a circular term is small there. But the fit shown had the circular term fixed to zero (SI: 'settled to zero'), so no fitted value or bound is reported. The data are one flake, one frequency (2.02 THz), one gate (U_G = +37 V, outside the range used for the grating device), in arbitrary units. No 1.07 THz control is shown, where the headline effect is largest.

**Literature.** The earlier work cited as [13] [C-001] reports helicity-dependent photocurrents in unpatterned 2D tellurene Hall bars at room temperature and normal incidence (2.54 THz), along both c and a, with a strong gate dependence. Its 'J_circ' (both directions combined) reaches about 70 pA per watt of total beam power. Estimate (calculation, factor 2-3): Gaussian beam FWHM 0.9 mm, effective area 9.2×10⁵ µm²; current per watt on a device scales as 1/length, so with a channel about 30 µm wide (read from its Fig. 1b) and the present 46 µm length, 70 pA/W becomes at most about 47 nA/W, against 95 nA/W here at 2.02 THz and 240 nA/W at 1.07 THz. Frequency, thickness and gate range differ.

**Alternatives.** The intrinsic current of a particular C1-symmetric flake can have any direction and size, so absence in one flake does not bound it in another.

**Standard practice.** Same frequencies, gates and units (nA/W) for control and device, with a fitted circular amplitude and its uncertainty (P-4, P-13).

**Strongest reading.** In one unpatterned flake at 2.02 THz and U_G = +37 V the helicity-dependent part is much smaller than the linear modulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1 and Sec. S1; C-001
- **Would settle it:** Fitted J_circ in nA/W with uncertainty on grating-free flakes, over the same gates at both frequencies.
- **Summary:** One flake, one gate, one frequency, arbitrary units and a fit with the term fixed to zero.

### B-06: Linear in intensity

**Check.** Fig. S2 shows |J| proportional to intensity at both frequencies at U_G = -22 V, with more scatter at 1.07 THz. Shown for one gate and for the total signal, which is enough for a second-order response.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** Linear power dependence is shown at both frequencies at one gate.

### B-07: Sign reversal with gate

**Check.** Fig. 4 crosses zero at U_G ≈ -5 ± 1 V (1.07 THz) and ≈ -9 ± 2 V (2.02 THz); the values at -22 V are far from zero compared with the scatter, and the angle scans of Figs. 2 and 3 show the reversal directly. The curves in Fig. 4 carry no error bars and are not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4
- **Summary:** The reversal is visible in the raw angle scans and the fitted amplitudes.

### B-08: Behaviour at 2.02 THz

**Check.** Figs. 4 and S5 show the same sign pattern for J_circ at 2.02 THz and a J_L that equals or exceeds J_circ at every gate plotted. Fig. S3's gate labels (-17 to 23 V) and stated range (-20 to 26 V) do not match the -22 to 28 V points of Fig. S5 (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, S5
- **Summary:** Fitted amplitudes show what is stated.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
