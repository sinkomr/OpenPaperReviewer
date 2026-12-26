# Phase 3: Group E, Attribution and stability

### E-01: Band gap is the origin

**Claim (verbatim).** "This identifies the topological band gap as the origin of the effect." (p.13, Discussion)

**Internal evidence.** By Eqs. (4)-(5), at equal gain noise Q ∝ 1/|η|. Predicted lattice/dimer ratio 0.5/0.24 ≈ 2.1 (1.4 from the S6.2 spread ratio 0.72); lattice/single node 1/0.24 ≈ 4. Measured: 3.2e5/1.82e4 ≈ 18 and 3.2e5/780 ≈ 410. The paper's own Fig. 4b gives median |Z| ratios 10^0.5 ≈ 3 and top-1% 10^0.7 ≈ 5 against the dimer. Using Qmax = 1.24e5 the dimer ratio is still 7.

The gapless lattice comparison is a simulation (S6.2). κc = 4.18 nF lies below even the outer EPs (4.48 nF) of the clean model; the paper attributes the offset to parasitics without a calculation that reproduces it (see C-02).

**Alternatives.** Each circuit was tuned separately (the lattice optimum is at 88 mV and the dimer's at 1.15 V, the coupling modules are populated differently, both fits are undersampled); different effective net loss at the best setting explains any ratio. Frequency jitter does not favour the lattice: its imaginary weight is larger (B-04).

**Standard practice.** A built gapless (c1 = c2) lattice on the same board, tuned by the same protocol, with repeated linewidths (P-4, P-7).

**Strongest reading.** A lattice circuit gave a sharper driven line than one dimer and one node. That the band gap caused it is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (4), (5), (13); Fig. 4b; S6.2; p.13
- **Would settle it:** Build the gapless lattice; tune all circuits by one protocol; compare linewidth distributions over repeated sweeps with injected gain noise.
- **Summary:** The model predicts about a twofold gain over the dimer; 18-fold is measured, and no gapless circuit was built.

### E-02: EPc seen in measured spectra

**Claim (verbatim).** "In all six panels, the central EP (EPc ) lies close to the spectral origin." (Methods p.17, Ext. Data Fig. 2)

**Internal evidence.** The points show high-IPR modes near the origin. The eigenvalues come from (I+T)(I−T)^-1, in arbitrary units, with a grounded setup the paper says differs from the impedance measurement (S3.2) and cannot be compared numerically. The transition is indicated by dotted guides and κ takes only six values.

**Alternatives.** Any pair of coupling-localised modes of an imbalanced dimer-like system would cluster there. The resolution (about 1e-3 of the plot scale) cannot say whether an eigenvalue is at zero to the 1e-4 level of 1/R that Q = 3.2e5 implies.

**Strongest reading.** Coupling-localised modes exist near zero admittance and move with κ, qualitatively as the model says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 2, Methods pp.16-17, S3.2
- **Would settle it:** Calibrated complex eigenvalues against κ with uncertainties, fitted to the circuit model.
- **Summary:** Localised modes cluster near the origin in arbitrary-unit pseudo-spectra; coalescence at EPc is drawn with guide lines, not demonstrated.

### E-03: Least noisy at the most sensitive coupling

**Check.** Ext. Data Fig. 1c shows the lowest fractional Allan deviation at κc among five couplings, one 5-minute record each. The voltage spectra in panel a sit near 198.2 kHz, not the 198.545 kHz of Fig. 5c. The cancellation between V16 and V17 is asserted; no correlation coefficient is given. This is amplitude noise at a fixed frequency, not linewidth (see E-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 1
- **Would settle it:** Repeat records with the drive frequency stated, and report the V16-V17 correlation.
- **Summary:** The ratio's Allan deviation is lowest at κc among five couplings; drive frequency is unstated and the correlation explanation untested.

### E-04: Linewidth stability

**Claim (verbatim).** "thereby enabling an unprecedented degree of linewidth stability" (Abstract)

**Internal evidence.** The stability data are Allan deviations of voltage amplitudes and their ratio at one frequency (Ext. Data Fig. 1), and smooth 21-point reconstructed spectra (Fig. S4). Neither gives the width or centre of the 0.6 Hz line over time. No repeated sweep of Fig. 5c is shown. No other system's linewidth stability is quoted, so "unprecedented" has no comparison.

S3.4 calls the reconstructed peaks stable, with no jitter; they are sampled at 21 frequencies 50 Hz apart, which cannot show a 0.6 Hz line. The Discussion says noise and jitter approach the linewidth, but the paper still states that the line is stable.

**Alternatives.** Low amplitude noise at a fixed frequency is compatible with a drifting line: at fixed drive near a flat top, or in a ratio where common fluctuations cancel. The model itself says frequency responds far more than width (B-04), so the line may move by many widths.

**Standard practice.** Linewidth and centre frequency from many successive sweeps or ring-downs, with their distributions, compared with the control circuits (P-12, P-15).

**Strongest reading.** In the model, the width is less sensitive to node-17 gain noise than in a dimer (B-04). In experiment, the amplitude ratio is quieter at κc than nearby.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Ext. Data Fig. 1; Fig. S4; Fig. 5
- **Would settle it:** At least 50 successive sweeps at the Fig. 5c setting, reporting width and centre distributions, with the same for the dimer.
- **Summary:** No linewidth or peak frequency is measured against time or repeats, and no earlier stability figure is compared.

### E-05: Orders of magnitude despite noise

**Claim (verbatim).** "Here, we instead uncover a universal mechanism that increases Q by orders of magnitude despite unavoidable noise and disorder." (Abstract)

**Internal evidence.** Gain alone takes the node from 88 to 780; a dimer reaches 1.8e4. The mechanism distinguishing the lattice predicts 2-5 times over the dimer (E-01), and no experiment isolates it. Universality is taken up in F-04.

The measured rise from 88 to 3.2e5 is real as a driven response, but it is a property of one tuned circuit: the paper's dimer, without a band gap, already gives about 200 times the passive value.

**Alternatives.** Fine tuning of gain compensation toward zero net loss raises driven-response Q in any circuit, as far as noise and tuning resolution allow; Friedt and Carry [C-008] describe gain-type Q increase of a resonator.

**Strongest reading.** A tuned active lattice circuit gave a much sharper line than a passive node built from like parts.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Eqs. (4), (5); Fig. 5c; C-008
- **Would settle it:** The controlled comparison of E-01.
- **Summary:** Orders of magnitude come from gain compensation and tuning; the mechanism's own predicted advantage is a factor of a few, and is not isolated experimentally.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
