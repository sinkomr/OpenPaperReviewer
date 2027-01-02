# Group C: Continuously rotating field

### C-01: co-rotation at low frequency

**Claim (verbatim).** "At low frequencies, the structure always adopts the equilibrium configuration with α ≈ 0 and θ ≈ π/3" (p. 2)

**Internal evidence.** Fig. 2b (50 mHz) shows the aligned diamond turning once per period; Fig. 2c has f2x2 = f_field from 10 to 70 mHz; Fig. 2d is at its floor there.

**Literature.** Expected for a drive well below the maximum torque.

**Alternatives.** None that reproduces locking of rotation to the drive.

**Standard practice.** The phase lag alpha is not plotted against frequency; optional.

**Strongest reading.** As written, up to 70 mHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2c
- **Summary:** rotation is locked to the field up to 70 mHz.

### C-02: f2x2 equals f_field below fc

**Claim (verbatim).** "At frequencies below fc , f2×2 ≈ ffield ." (p. 2)

**Internal evidence.** fc is given as 1.3e2 mHz. Read from Fig. 2c (about +/-10 %): f2x2 is about 52, 44 and 21 mHz at f_field = 80, 90 and 100 mHz, all below fc. At 100 mHz this is one fifth of the drive, consistent with the partial rotation in Fig. 2b.

**Literature.** Not a cited claim.

**Alternatives.** Reading error cannot account for a factor of five on a log axis.

**Standard practice.** Figure and text should agree (P-4).

**Strongest reading.** f2x2 = f_field up to about 70 mHz. The paper itself (p. 2, Fig. 2b) gives 100 mHz as an example of lost synchrony, and the abstract claims co-rotation only "at low frequencies", so correcting the range leaves that conclusion standing; the quantitative error in fc is carried by C-03.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, p. 2
- **Would settle it:** correcting fc, or the data table behind Fig. 2c.
- **Summary:** three points below the quoted fc are far below the drive frequency.

### C-03: critical frequency of 1.3e2 mHz

**Claim (verbatim).** "Increasing the rotation frequency near a critical value fc = 1.3 × 102 mHz where the maximum magnetic torque τm balances the viscous torque τv" (p. 2)

**Internal evidence.** Eq. S17 with H = 0.74 kA/m gives 128 mHz, so the arithmetic is right. The data give other values. Co-rotation is lost between 70 and 80 mHz (Fig. 2c), or omega_c = 0.44-0.50 rad/s. The largest mean rotation rate in Fig. 3c is about 0.31-0.33 rad/s, or about 50 mHz. The H behind the 128 mHz is not the one the Fig. 3c curve corresponds to (E-02).

**Literature.** Not a cited claim.

**Alternatives.** Friction lowers the breakdown frequency below the frictionless value; that would make 128 mHz a model upper bound, not the observed critical value. Fig. 3c was taken in stepped fields, possibly with the same amplitude.

**Standard practice.** fc read from the Fig. 2c data with an uncertainty, beside the model value (P-4, P-5).

**Strongest reading.** The observed breakdown is at about 70-80 mHz; the dipole model with the quoted H predicts 128 mHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 3c, Eqs. S11, S17
- **Would settle it:** a fit of Fig. 2c (locked and unlocked branches) for omega_c.
- **Summary:** the data lose synchrony near 70-80 mHz, not 128 mHz.

### C-04: no rotation at 200 mHz

**Claim (verbatim).** "At still higher frequencies (ffield = 200 mHz), the structure stops rotating and only undergoes small fluctuations around its initial orientation" (p. 2)

**Internal evidence.** The Fig. 2b snapshots over one 5 s period show little motion. Fig. 2c gives f2x2 of about 11 mHz at 200 mHz, about 1.3 turns in the 2 min record, or about 20 degrees per field period.

**Literature.** Not a cited claim.

**Alternatives.** An average rate could come from diffusive wandering rather than driven rotation; no sign or time trace of alpha is shown.

**Standard practice.** alpha(t) at this frequency (P-4).

**Strongest reading.** Over one period the ring barely turns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c
- **Would settle it:** alpha(t) for the 200 mHz record.
- **Summary:** slow net rotation remains in Fig. 2c.

### C-05: complete stall at about 1 Hz

**Claim (verbatim).** "until only thermal fluctuations of the shape are left and rotations completely stall at about 1 Hz." (p. 2)

**Internal evidence.** Fig. 2c has a point at f_field = 3 Hz with f2x2 of about 9.5 mHz, as large as the values at 110-200 mHz. No points lie between 0.8 and 3 Hz.

**Literature.** Not a cited claim.

**Alternatives.** The 3 Hz point may be an outlier or diffusion; the paper does not mention it. Points of 1-1.5 mHz at 0.5-0.8 Hz do show rates near zero.

**Standard practice.** Discussion or exclusion rule for outliers (P-4, P-7).

**Strongest reading.** Net rotation is very slow between 0.5 and 0.8 Hz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** repeats at 1-3 Hz.
- **Summary:** the only point above 1 Hz still rotates.

### C-06: similar peak for pairs and single beads

**Claim (verbatim).** "A similar peak, albeit at a higher field frequency, was observed for nonconnected pairs of magnetic colloids9 and single magnetic colloids26 ." (p. 2)

**Internal evidence.** Asserted by citation.

**Literature.** Only abstracts could be opened. Ref. 9's abstract describes hexagonal clusters whose rotation is proportional to the precession frequency, with no mention of pairs or a peak [C-003]. Ref. 26's abstract reports single beads rotating through a permanent moment below 10 Hz and through relaxation lag at kHz-MHz, with no mention of a peak [C-004].

**Alternatives.** The full texts may contain the curves.

**Standard practice.** Cited comparisons should name the matching result.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003; C-004
- **Would settle it:** the figure in refs. 9 and 26 that shows the peak.
- **Summary:** full texts not reached; abstracts do not mention the peak.

### C-07: accumulated shape change versus frequency

**Check.** Fig. 2d shows about 9-11 rad below 70 mHz, a steep rise, then 17-22 rad. The floor, about 0.017 rad per frame at 5 fps over 2 min, is consistent with noise and small fluctuations; no null without field is given (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the trend is visible in Fig. 2d.

### C-08: minima of the energy landscape

**Check.** Re-derived from Eq. S3. The points (alpha = 90, theta = 120) are degenerate with those listed and are the same physical aligned diamond with the other diagonal long; maxima likewise include (0, 120). The text lists only the theta = 60 set, which is a matter of completeness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** agrees with Eq. S3.

### C-09: switching as an alternative pathway

**Claim (verbatim).** "For α ∈ [π/4 , 3π/4], conformational switching becomes an alternative relaxation pathway because a change in θ can similarly lower the potential energy." (p. 2)

**Internal evidence.** By Eq. S3, V(alpha, 120) is below V(alpha, 60) for alpha between 45 and 135 degrees, with equality at the ends. Fig. S4b shows a small barrier near 60 degrees, below 2 kBT for alpha above about 54 degrees.

**Literature.** Not a cited claim.

**Alternatives.** Not applicable to a model statement.

**Standard practice.** Adequate.

**Strongest reading.** As written, for the open interval.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S3, Fig. S4
- **Summary:** follows from the model.

### C-10: bistable time-averaged potential

**Check.** Averaging Eq. S3 over alpha reproduces Eq. S4. It has boundary minima at 60 and 120 degrees and a maximum at 90 degrees; the barrier is about 11 kBT at 0.74 kA/m and 16 kBT at 0.88 kA/m (Fig. 2g shows about 10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** re-derived.

### C-11: two stable conformations emerge above a critical frequency

**Claim (verbatim).** "Above a critical frequency two stable diamond conformations emerge" (Abstract)

**Internal evidence.** The model gives two degenerate minima (C-10). Fig. 2b shows two unlocked frequencies: at 200 mHz one conformation is held for one period; at 100 mHz (between the observed breakdown and the quoted fc, with the ring still partly turning) the ring goes from the green-touching to the pink-touching rhombus. No theta histogram or theta(t) under continuous rotation is shown.

**Literature.** Time-averaging a fast field is standard.

**Alternatives.** A ring stuck in its starting shape, or wandering through all angles, would not be distinguished from bistability by the material shown.

**Standard practice.** P(theta) under fast rotation with both peaks (P-11).

**Strongest reading.** The dipole model predicts bistability, and one of the two states is shown to persist.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2g, Eq. S4
- **Would settle it:** histograms of theta at several frequencies above breakdown.
- **Summary:** bistability is shown by the model, not yet by measured state occupation.

### C-12: spontaneous switching

**Claim (verbatim).** "between which spontaneous switching can occur." (Abstract)

**Internal evidence.** The only quantity is the sum of |delta theta| (Fig. 2d), which rises from about 10 to 17-22 rad over 2 min. The excess, about 10 rad, equals about ten 60 degree transitions if it were all switching, but the measure cannot tell switching from larger fluctuations or partial excursions. Fig. 2b (100 mHz row) does show one change of conformation under continuous rotation: the green pair touches at t/T = 0 and 0.1, the ring is near square at 0.2, and the pink pair touches by 0.3 and at 0.9-1 (opening angle about 70 to 110 degrees from particle centre distances). The text does not point this out. It occurs near the breakdown frequency, where the phase lag can drive it (the pathway of C-09); no switch is shown at 200 mHz or above, where the time-averaged bistable picture applies. Video 2 was not supplied.

**Literature.** Not a cited claim.

**Alternatives.** Driven theta motion near the breakdown frequency (not thermal), tracking noise, and fluctuations. The model barrier of 11-16 kBT would make thermal crossings rare, so their frequency needs to be shown.

**Standard practice.** A time trace with identified transitions and dwell times (P-11, P-8).

**Strongest reading.** Near the breakdown frequency the ring can change conformation under continuous rotation, and the opening angle varies more at high frequency than in the locked regime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2d, 2g
- **Would settle it:** theta(t) at, say, 0.5-3 Hz showing 60-120 degree transitions, with rates.
- **Summary:** one change is visible at 100 mHz; switching in the fast-field bistable regime is not shown.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-10
- Registry changes made in this phase: none
