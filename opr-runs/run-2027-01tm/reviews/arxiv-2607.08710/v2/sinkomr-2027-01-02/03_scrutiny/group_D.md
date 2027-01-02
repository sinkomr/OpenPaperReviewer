# Scrutiny, group D: Bulk resistance, transition and ground state

### D-01: Two-terminal geometry as a bulk-resistance proxy

**Claim (verbatim).** "the two-terminal resistance measured in this geometry provides a proxy for Rbulk when the sample is in an insulating state" (Main, p. 5; Fig. 4a)

**Internal evidence.** Logic is sound for a chiral edge with good contacts. Values are 10-100 h/e² (0.26-2.6 MΩ), well above contact resistance scales. Excitation for this measurement is not given; the general bound of 0.5 nA would allow up to 0.4 mV across 30 h/e², far above k_BT ≈ 1 µeV at 12 mK.

**Literature.** The grounded-contact method to remove edge current is used in Ref. 50 [C-016]; Refs. 51, 52 give general four-terminal theory [C-017, C-018].

**Alternatives.** Contact resistance, heating or nonlinearity at high bias.

**Standard practice.** I-V linearity at base temperature (P-15).

**Strongest reading.** A qualitative proxy for bulk conduction in the insulating regime.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-016
- **Summary:** Grounding downstream contacts diverts chiral edge current, leaving current through the bulk.

### D-02: Large bulk resistance near 1 and 2/3

**Claim (verbatim).** "the regions near both ν = 1 and 2/3 show very large Rbulk, which correlates with the nearly vanishing Rxx in Fig. 1g. A local Rbulk minimum centered at ν = 2/3 is also observed." (Main, p. 5; Fig. 4b)

**Internal evidence.** Fig. 4d (10 mK): about 55-65 h/e² at 0.66 and 0.68, about 30 at 2/3. Rxx at 2/3 is about 0.125 h/e² (Figs. 1i, 3b) against zero at ν = 1. The correlation holds at ν = 1 and on the flanks of 2/3, not at 2/3 itself; there the two quantities anticorrelate locally, which fits.

**Literature.** None.

**Alternatives.** None relevant.

**Standard practice.** Line cuts of Rxx and R_bulk on one axis.

**Strongest reading.** Large R_bulk around 2/3 with a dip at 2/3 that mirrors the Rxx peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1i, 3b, 4d
- **Would settle it:** Overlay Rxx and Rbulk against ν.
- **Summary:** The resistance is large near 2/3, but Rxx there is a local maximum, not vanishing.

### D-03: Peak evolves into a dip

**Claim (verbatim).** "As temperature decreases, a sharp resistance peak centered at ν = 2/3 evolves into a dip at T ≲ 200 mK" (Main, p. 5-6; Fig. 4c,d)

**Internal evidence.** Fig. 4d: single peak at 289 mK, dip between two maxima at 100 mK. Fig. 4c: a single narrow ridge persists to about 0.1-0.2 K and splits only near 0.1 K. No line cut between 100 and 289 mK is shown.

**Literature.** None.

**Alternatives.** Colour-scale saturation can hide a weak dip.

**Standard practice.** Line cuts at 150 and 200 mK.

**Strongest reading.** The peak has become a dip by 100 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Show the 150 and 200 mK line cuts.
- **Summary:** The dip is visible from about 100 mK down; at 150-200 mK the colour map still shows a ridge.

### D-04: Resistance minimum near 150 mK

**Check.** Fig. 4e: about 17 h/e² at 0.3-0.5 K, minimum about 14.5 near 0.14 K, about 30 below 40 mK. Two points at 0.1 K differ by about 1 h/e², a guide to reproducibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Summary:** Fig. 4e shows a shallow minimum of about 14.5 h/e2 near 0.14 K.

### D-05: Thermodynamic phase transition at 150 mK

**Claim (verbatim).** "The results suggest the presence of a thermodynamic phase transition at ν = 2/3 with a critical temperature around T = 150mK." (Main, p. 6; Abstract; Fig. 4f)

**Internal evidence.** The evidence is a smooth shallow minimum in a two-terminal resistance and a smooth evolution of Rxx, Rxy. There is no hysteresis, discontinuity, scaling, or thermodynamic quantity. Different observables give different scales: Rxy(2/3) falls mainly below 50 mK (Fig. 1j), the charge-e line disappears at 100-150 mK (Fig. 3e), the minimum is at 150 mK; R_bulk is at D = -0.90 V/nm, the others at -0.93.

**Literature.** Theory proposes both an equilibrium bulk transition [C-004] and an edge-entropy-driven one [C-005]; phase coexistence is reported experimentally at field-driven transitions [C-024].

**Alternatives.** A crossover between two competing conduction channels, or percolation in a mixed state, also gives a minimum. The change of dispersion slope from 2/3 to 1 (ED Figs. 5, 6) shows two regimes at 400 and 12 mK, not how one turns into the other, since finite-temperature Hall response need not be quantized. Neither alternative is excluded.

**Standard practice.** A sharp or hysteretic feature, finite-size or thermodynamic evidence, and electron-temperature calibration (P-17, P-19, P-20).

**Strongest reading.** The dominant behaviour near 2/3 changes between a high-temperature FCI-like and a low-temperature C = 1-like regime over roughly 10-150 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1j, 4e; C-004; C-005
- **Would settle it:** Compressibility or entropy measurement, hysteresis, or a sharp anomaly on a dense temperature grid.
- **Summary:** A temperature-driven change of state is shown; a thermodynamic transition and its temperature are not.

### D-06: The high-temperature state is an FCI

**Claim (verbatim).** "The high-temperature state is an FCI, as supported by Rxx and Rxy measurements in Fig. 1 and by the dispersion of the insulating state under a magnetic field in Extended Data Fig. 5 and 6." (Main, p. 6)

**Internal evidence.** Rxx dip and Rxy peak at 2/3; ED Figs. 5a and 6a lines of slope 2/3 follow the features (Δν over 2 T: 0.044 expected, about 0.043 drawn). Rxy reaches only 1.30 of 1.5 h/e², which the paper calls partially developed.

**Literature.** Matches the FCI reported in this system [C-026].

**Alternatives.** Disorder-broadened FCI; does not change the assignment.

**Standard practice.** Fitted slopes with uncertainty (P-9).

**Strongest reading.** A partially developed 2/3 FCI at 0.2-0.4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1i,j; ED Figs. 5a, 6a; C-026
- **Summary:** Rxx dip, Rxy peak and slope 2/3 agree with a partially developed FCI.

### D-07: Středa slopes at 400 and 12 mK

**Claim (verbatim).** "We obtain C ≈ 2/3 at T = 400mK and C ≈ 1 at T = 12mK" (ED Fig. 5 caption; ED Fig. 6)

**Internal evidence.** dν/dB = C e/(h n_M) = 0.0331 C per tesla, so Δν over 2 T is 0.044 (C = 2/3) and 0.066 (C = 1); the drawn lines give about 0.043 and 0.065. ED Fig. 6b is the clearest. In ED Fig. 5b the dark region is broad and the low-field end is ambiguous.

**Literature.** Středa relation.

**Alternatives.** A line chosen by eye with a preset slope.

**Standard practice.** Fit extremum positions with uncertainty (P-9).

**Strongest reading.** The slopes are consistent with 2/3 and 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Figs. 5, 6
- **Summary:** Drawn lines of the two slopes track the features; no fit is reported.

### D-08: Commensurability and Coulomb-driven localization

**Claim (verbatim).** "it suggests that charge localization in the moiré lattice driven by the extended-range Coulomb interaction is the driving force for the phase transition" (Main, p. 6)

**Internal evidence.** The insulating enhancement is centred on 2/3 (0.63-0.71, Fig. 4c,d), which does indicate a link to commensurability, although its value at exactly 2/3 is a minimum. The C = 1 response at 12 mK covers incommensurate fillings from about 0.5 to 1 (Fig. 1j). No quantity isolates the interaction range or shows moiré translation symmetry breaking. The paper words the point as a suggestion, says scanning probes may verify the picture (p. 6), and does not repeat the driving force in the abstract.

**Literature.** Lu et al. note that the extended state is not necessarily tied to the moiré lattice [C-003]; theory offers several options [C-004, C-005].

**Alternatives.** The dip in a broad enhancement can reflect FCI competition (the paper's own reading, D-11) without a commensurate crystal; disorder localization.

**Standard practice.** Direct imaging or compressibility, or dependence of the transition on gate distance (P-20).

**Strongest reading.** The anomaly in R_bulk is tied to ν = 2/3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1j, 4d; C-003
- **Would settle it:** Scanning probe imaging of charge order, or a study across gate distances and twist angles.
- **Summary:** An anomaly near 2/3 does not identify the interaction range or localization as the driving force; the paper offers it as a suggestion.

### D-09: Generalized anomalous Hall crystal

**Claim (verbatim).** "A reasonable ground state candidate is thus a generalized anomalous Hall crystal" (Main, p. 6; Abstract; Fig. 4g)

**Internal evidence.** Charge e and C = 1 are compatible with a crystal, and equally with localized doped holes of the nu = 1 insulator. The body calls it a candidate and says future scanning probes may verify the picture, but the abstract, the introduction (p. 2) and the closing paragraph treat it as the low-temperature state.

**Literature.** Crystal states are theoretical proposals [C-004]; Wei et al. list a trivial Wigner crystal or Anderson-localized holes as an alternative with the same Hall response [C-005].

**Alternatives.** Wigner crystal or localized holes on top of ν = 1; phase mixture.

**Standard practice.** A probe of translation symmetry breaking or collective pinning response (P-20).

**Strongest reading.** The low-temperature state is C = 1-like; a crystal is one candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6 (future scanning probe experiments may verify); C-004
- **Would settle it:** Imaging or a depinning and noise signature, with the alternative of localized holes tested.
- **Summary:** The data support a low-temperature C = 1 state; no measurement tests for crystalline order.

### D-10: Gap closure at a continuous transition

**Claim (verbatim).** "the non-monotonic temperature dependence exhibiting a minimum in Rbulk near the critical temperature (Fig. 4e) suggests a gap closure at the (possibly continuous) topological phase transition." (Main, p. 6)

**Internal evidence.** The minimum is 15% below the high-temperature value; at it R_bulk is still about 370 kΩ. No activation energy is extracted.

**Literature.** No source cited.

**Alternatives.** Crossover between a conduction channel falling with cooling and one rising gives a minimum without gap closure.

**Standard practice.** Gap measurement on both sides (P-19).

**Strongest reading.** There is a resistance minimum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Activation or compressibility gaps against temperature and D.
- **Summary:** A shallow resistance minimum does not measure a gap.

### D-11: Residual competition and a smaller gap at 2/3

**Claim (verbatim).** "suggests the presence of residual phase competition between the FCI and the generalized anomalous Hall crystal, which leads to a smaller transport gap exactly at ν = 2/3 compared to its surroundings." (Main, p. 6)

**Internal evidence.** R_bulk at 2/3 is about half that of the flanks at 10 mK.

**Literature.** Phase coexistence is reported at field-driven transitions in related devices [C-024].

**Alternatives.** Different disorder or percolation, without a single gap.

**Standard practice.** Arrhenius analysis (P-19).

**Strongest reading.** A resistance dip at 2/3 survives to base temperature, compatible with residual competition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Activation gaps at 2/3 and on the flanks.
- **Summary:** Lower resistance at 2/3 is shown; a transport gap is not measured.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
