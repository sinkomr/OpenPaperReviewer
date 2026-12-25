# Group D: Hysteresis at zero displacement field

### D-01: Rxy differs between sweeps

**Check.** Fig. 3a shows clear loops with sharp steps, up to a few kilo-ohms. The traces are offset by unstated amounts, so absolute Rxy cannot be read; sweep rate and repeats are not given (see D-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loops are plainly visible in the traces shown.

### D-02: Sign pattern in n-B plane

**Claim (verbatim).** "Mapping this difference, ∆Rxy , across the n–B plane reveals an intricate pattern of positive and negative regions (Fig. 3b), illustrating how both the carrier density and magnetic field can be used to tune the hysteretic Hall response." (p. 4; Fig. 3b,c)

**Internal evidence.** Fig. 3b shows the pattern. Its colour scale saturates at 0.3 kOhm, far below the few-kOhm differences in Fig. 3a, so magnitudes cannot be read from it. A faint background of one sign for n > 0 and the other for n < 0 covers regions far from any crossing, which looks like a small sweep lag (a reading of colour, not of numbers).

**Literature.** None needed.

**Alternatives.** Lag between recorded and true field produces Delta Rxy proportional to dRxy/dB; it could explain the weak background but not the large sharp loops.

**Standard practice.** A scale that does not saturate, and a lag test.

**Strongest reading.** As written for the large features.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The map shows structured positive and negative regions.

### D-03: Sub-band transitions are hysteretic

**Claim (verbatim).** "We show that these transitions exhibit hysteretic Hall responses in magnetic field" (abstract; p. 4; Fig. 3)

**Internal evidence.** Fig. 3b has features between about 5 and 6.5 T with slopes like the ridges of Fig. 2a. No overlay or coordinate comparison is given. The two data sets come from different devices, temperatures (300 mK and 10 mK) and displacement fields: in the single-gated device D/eps0 = -en/(2 eps0), about +8, -17, -31 and -65 mV/nm at the four transitions at 5.5 T (my calculation from the paper's formulae, ignoring residual doping), and about -12 to -25 mV/nm over the densities of Fig. 3a, while Fig. 3b is at D = 0. The paper argues that D moves these levels. The largest loops in Fig. 3a (steps at 7.35 T and above; nu about 0.7-1.1) lie above the fields where Fig. 2a has negative ridges at those fillings; the paper assigns that strongest feature to (b,-1) filling, not to a sub-band transition.

**Literature.** Longitudinal hysteresis at quantum Hall ferromagnet transitions is reported in trilayer graphene [C-003] and GaAs [C-002].

**Alternatives.** Quantum Hall ferromagnetic domains unrelated to sub-band exchange, and eddy-current hysteresis [C-010].

**Standard practice.** Matched D, temperature and, ideally, the same device (P-28).

**Strongest reading.** A dual-gated B5G device shows Hall hysteresis in the field-density window where crossings occur.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3a, 3b, p. 7; C-010
- **Would settle it:** Compressibility or transport feature positions and hysteresis measured on the same device at the same D, overlaid in one plot.
- **Summary:** Hysteresis appears in the same region of field and density, but the correspondence with the transitions is not demonstrated.

### D-04: First-order character confirmed

**Claim (verbatim).** "confirming their first-order character" (abstract; also p. 2 "establishing their first-order character")

**Internal evidence.** The sharp steps and loops in Fig. 3a are suggestive of switching between states. No sweep-rate dependence, waiting-time relaxation, temperature dependence, repeated cycles or minor loops are shown, and no region is shown as a control where a crossing with positive compressibility gives none. Negative compressibility is itself a sign of a tendency to first-order behaviour, which adds support where D-03 holds.

**Literature.** Quantum Hall systems show hysteresis from long-lived eddy currents, with relaxation over minutes to days [C-010]. Piazza et al. used temperature dependence in support of a first-order transition [C-002].

**Alternatives.** Eddy or persistent currents near incompressible states; slow charge equilibration in gated structures; sweep lag. Lag is unlikely to give the sharp steps; the others are not excluded.

**Standard practice.** Rate and temperature dependence (P-26, P-27).

**Strongest reading.** The data are consistent with first-order switching.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 7; C-010; C-002
- **Would settle it:** Loops at several sweep rates, plus relaxation at fixed field inside a loop.
- **Summary:** Hysteresis is consistent with a first-order transition, but non-equilibrium explanations are not tested.

### D-05: Strongest feature: (b,-1) filling

**Claim (verbatim).** "The strongest feature occurs at 1 < νLL < 2 and 6 T < B < 8.5 T and likely corresponds to filling a spin- and valley-polarized level in the (b, −1) manifold" (p. 4; Fig. 3b-d)

**Internal evidence.** The region exists in Fig. 3b,c. The assignment uses the schematic in Fig. 3d, which splits (b,-1) into separate levels, while Fig. 2c treats (b,-1) as valley-degenerate and obtains best agreement so.

**Literature.** [C-002] reports hysteresis at quantum Hall ferromagnet transitions where levels of two different sub-bands cross, so the echo is weaker than for a single-manifold filling.

**Alternatives.** Domain hysteresis from another level pair.

**Standard practice.** An independent level assignment.

**Strongest reading.** The feature lies where the schematic places (b,-1) filling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 3d; C-002
- **Would settle it:** Activation gaps or tilted-field data identifying the level.
- **Summary:** Hedged assignment resting on a schematic whose (b,-1) splitting differs from the thermodynamic model.

### D-06: Opposite orbital magnetisation

**Claim (verbatim).** "This is consistent with the opposite-sign hysteretic features observed at −2 < νLL < 0 and 0 < νLL < 2, where the (B, 1, K ′ ) and (B, 1, K) levels are filled, respectively." (p. 4; Fig. 3c,d)

**Internal evidence.** At low field Fig. 3c has a blue strip left of a red one, in a narrow density range around neutrality. No orbital magnetisation is computed, and no argument says which sign of Delta Rxy a given change in magnetisation produces.

**Literature.** None cited.

**Alternatives.** Domain-configuration effects can give either sign.

**Standard practice.** A calculation of orbital magnetisation for the levels.

**Strongest reading.** Two adjacent low-field regions have opposite signs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, p. 4
- **Would settle it:** Calculated orbital magnetisation of the (B,1) valley levels and a sign rule tested elsewhere in the map.
- **Summary:** Signs differ as described, but no magnetisation is calculated and the rule linking sign of Delta Rxy to magnetisation is not given.

### D-07: Delta Rxy tracks compressibility regions

**Claim (verbatim).** "Between B = 5.5 T and B = 6.5 T, the ∆Rxy tracks the regions of the observed negative compressibility, supporting the first-order character of the subband phase transitions." (p. 4)

**Internal evidence.** Figs. 2a and 3b use different axes (nu against n) and are not overlaid. The schematic Fig. 3c draws separate ellipses without the ridge positions. The D mismatch is given under D-03.

My own rough conversion of the Fig. 2a ridges to (n, B) puts them in the same window as the small diagonal patches of Fig. 3b,c, with offsets of up to a few tenths of a tesla and patches of both signs; no evident one-to-one match (a reading from figures, not a test).

**Literature.** None.

**Alternatives.** Visual similarity of diagonal slopes would arise for any crossing with the dispersing (B,1) level.

**Standard practice.** Overlay with stated tolerances.

**Strongest reading.** Some diagonal Delta Rxy features have slopes resembling the ridges.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 3b, 3c
- **Would settle it:** Plot ridge positions from Fig. 2a, converted to (n, B), on Fig. 3b, at matched D.
- **Summary:** No overlay or quantitative comparison is shown, and the two maps are at different D, temperature and device.

### D-08: Flavour-resolved transitions and sign

**Claim (verbatim).** "Transitions from (B, 1, K ′ ) to different flavors of (b, −1) produce multiple positive hysteresis signals, while transitions from (B, 1, K) lead to hysteresis of opposite sign." (p. 4; Fig. 3c,d)

**Internal evidence.** The ellipses of Fig. 3c are placed on the schematic crossings of Fig. 3d, which has no energy scale. No count or position of predicted crossings is compared with the data.

**Literature.** None.

**Alternatives.** Other assignments of the small patches are possible.

**Standard practice.** A quantitative level diagram predicting crossing fields.

**Strongest reading.** Several patches of both signs appear near the crossing window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d
- **Would settle it:** Predicted (n, B) positions of each crossing from a fitted spectrum against the patches.
- **Summary:** The assignment is drawn onto a schematic and not tested independently; the abstract's and discussion's conclusions do not rest on the flavour-by-flavour labels.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-04, D-06, D-07, D-08
- Registry changes made in this phase: none
