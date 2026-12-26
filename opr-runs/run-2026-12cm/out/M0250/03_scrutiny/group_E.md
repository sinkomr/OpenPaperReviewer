# Phase 3: Group E

### E-01: Blueshift and broadening

**Check.** Peak moves 1.237 → 1.262 eV (99 → 790 µJ/cm2) and FWHM grows 66 → 96 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a,b show both.

### E-02: Hot-carrier emission

**Claim (verbatim).** "…demonstrate hot-carrier emission at high excitation densities on SiO2/Si substrate…" (Abstract)

**Internal evidence.** Evidence is Fig. 4a,b only. No carrier temperature is extracted and no time resolution used. Calculation: with a 1.2 µm diameter spot (assumed meaning of "beam size"), A = 1.13e-8 cm2; 790 µJ/cm2 is 8.9 pJ per pulse, 0.70 mW average at 78 MHz, about 62 kW/cm2.

**Literature.** The CsSnI3 gap rises with temperature by 0.35 meV/K from 9 to 300 K [C-004]. The observed 25 meV shift therefore equals heating of about 70 K. Fang et al. argued for hot carriers in FASnI3 with time-resolved carrier temperatures [C-005]; that evidence has no counterpart here.

**Alternatives.** (i) Lattice heating: not excluded. An order-of-magnitude estimate (speculative): 0.1–0.3 mW absorbed across a 300 nm SiO2 layer of low-temperature conductivity 0.1–1 W/m/K over about 0.6 µm2 gives a rise from tens to hundreds of kelvin or more, ignoring lateral spreading, which lowers it. (ii) Band filling by a cold, dense carrier population, possibly accumulating over the 12.8 ns period. (iii) Photo-induced change of the wire.

**Possible reply.** Fig. 4b's near-linear intensity argues against strong thermal quenching, and Fang et al. also saw a blueshift under continuous-wave pumping [C-005]. Neither measures a carrier or lattice temperature here; their assignment rested on fitted high-energy tails and time-resolved PL.

**Standard practice.** Hot-carrier claims normally rest on a fitted carrier temperature and its decay (P-6, P-17).

**Strongest reading.** At 6.4 K nominal, the PL of one wire on SiO2/Si blueshifts and broadens with fluence.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; C-004; C-005
- **Would settle it:** Vary repetition rate at fixed fluence (e.g. 78 MHz down to 1–5 MHz); add time-resolved PL with carrier temperature from the high-energy tail.
- **Summary:** Blueshift and broadening alone do not separate hot carriers from laser heating or band filling.

### E-03: Linear intensity

**Check.** Slopes between successive points of Fig. 4b vary by about ±15% around the mean, falling slightly above 500 µJ/cm2. The y axis has no tick values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Roughly linear, slightly sublinear at the top end.

### E-04: Excitonic origin

**Claim (verbatim).** "…suggesting the origin of radiative excitonic recombination." (p. 10)

**Internal evidence.** A linear dependence also follows from recombination of photocarriers with a large background hole density, common in Sn perovskites (reviewer's recollection, not verified here), and from trap-assisted emission regimes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Temperature-dependent PL and absorption giving the exciton binding energy of these wires.
- **Summary:** Linear PL does not single out excitons.

### E-05: Sublinearity and Auger

**Check.** Not available. Auger saturation and heating would both give sublinearity.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Supply the data; lifetime against fluence.
- **Summary:** The data are in an unsupplied, unnamed supplementary figure.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
