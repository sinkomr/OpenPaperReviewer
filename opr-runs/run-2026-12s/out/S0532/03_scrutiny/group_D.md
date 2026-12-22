# Phase 3: Scrutiny, group D (Model, transport and ground state)

### D-01: Model reproduces the observations

**Claim (verbatim).** "For each of the stability diagrams in Fig. 3a,d,g the corresponding calculated results are shown in panels b,e, and h. In all cases the calculations are in excellent agreement with the experimental observations." (Results; Fig. 3b,e,h; Abstract)

**Internal evidence.** Branch positions in 3b,e,h follow 3a,d,g, using U, t, α and g taken from the same data plus two offsets. Conductance is in arbitrary units, on a log scale in 3b. Theory line cuts in 3f are far narrower than the data. Γ = 1.5e-3 t = 0.12 µeV, while measured widths are of order 200 µeV and the thermal width 3.5 k_BT at 20-40 mK is 6-12 µeV.

**Literature.** The Pauli master equation is a lowest-order method; processes with two-particle excitations in the leads need a second-order approach [C-003]. Near a negative-U degeneracy transport includes electron-pair tunneling [C-002, C-004].

**Stated by the paper.** S9 says Γ was not fitted and the conductance scale is arbitrary; the Abstract and Results still speak of reproduced spectra and excellent agreement.

**Alternatives.** Any model with the same level positions (a capacitance model with field splitting) would reproduce the branch positions.

**Standard practice.** A quantitative comparison shows line cuts on common axes with fitted Γ and temperature (P-12).

**Strongest reading.** A two-site model with the extracted energies reproduces the positions of the resonances and their field splitting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. S9, Table III, Table I; C-003; C-002
- **Would settle it:** A second-order (or strong-coupling) calculation with Γ fitted to the linewidths, compared quantitatively.
- **Summary:** Branch positions and field evolution agree; amplitudes and widths are not reproduced and the method lacks pair tunneling.

### D-02: Pair transport at zero field

**Claim (verbatim).** "except that transport is dominated by charge transfer in units of 2e electron pairs." (Discussion)

**Internal evidence.** Ground states change by 2e at B = 0, but the simulated current (first order in Γ) is carried by thermally activated single electrons. The activation cost at 40 mK is |U|/2 = 17.5 µeV far from the crossing (weight e^-5 ≈ 0.006) and about 9 µeV at δ = 0 (≈ 0.07).

**Literature.** At a negative-U dot degeneracy low-bias current flows by second-order pair tunneling and thermally excited sequential tunneling together [C-004].

**Alternatives.** With widths of order 200 µeV, larger than |U|, the odd states are within the line width, so single-electron processes are available.

**Standard practice.** Temperature dependence of peak height separates the two [C-004].

**Weight.** A single clause of the Discussion; neither the Abstract nor the Conclusion claims pair transport, and the pairing result rests on the field splitting (B-05), so every conclusion stands without it.

**Strongest reading.** Charge-ground-state boundaries at B = 0 separate states differing by two electrons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S9; C-002; C-004
- **Would settle it:** Temperature dependence of the zero-field peak height and width, compared with second-order theory.
- **Summary:** Nothing measured or calculated distinguishes 2e tunneling from thermally or lifetime-assisted single-electron transport.

### D-03: Paired configurations dominate at zero detuning

**Claim (verbatim).** "Nevertheless, the combined weight of the paired configurations, P02 + P20 , exceeds that of the (1, 1) state, P11 , consistent with the pair dominated ground state." (Discussion; Fig. 4b)

**Internal evidence.** Exact result: P11 = 0.446 at δ = 0 for U = -35, t = 80 µeV, so P02 + P20 = 0.554. The non-interacting value is 0.50. The calculation is for the dots isolated from leads, while measured widths exceed |U|.

**Strongest reading.** A slight excess of paired weight in the isolated-dot model with the adopted parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** In the isolated model the paired weight is 0.55 against 0.50 at U = 0, and the paper itself stresses the large (1,1) weight.

### D-04: Strong hybridization regime

**Claim (verbatim).** "the comparatively small value |U|/t ≈ 0.4 ± 0.1 realized here places the device in a regime of substantial hybridization" (Discussion; Fig. 4c)

**Internal evidence.** 35/80 = 0.44 ± 0.11. With the QD2 values of B-07 the ratio for that dot is about 1.7-1.9, still substantial mixing but not 0.4. A single U/t does not then describe the pair of dots.

**Strongest reading.** Substantial hybridization (t of order |U| or larger); the value 0.4 applies to QD1 only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. S5b
- **Would settle it:** |U2| measured separately.
- **Summary:** t comparable to or larger than |U| holds for QD1 with W = 0; QD2 points suggest |U2|/t near 2.

### D-05: Fig. 4a levels

**Claim (verbatim).** "Energy levels of the negative-U DQD as a function of detuning, δ , calculated using experimentally extracted parameters." (Fig. 4a caption)

**Internal evidence.** The 2t arrow and |U| arrow agree with 160 and 35 µeV. The Δ02-20 arrow runs from the bonding to the antibonding paired level (2 × 161 = 322 µeV); Δ02-20 as defined is 143 µeV.

**Strongest reading.** Level curves are correct; one label is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Sec. S6
- **Would settle it:** Redraw the arrow from the paired bonding level to the (0,0) level.
- **Summary:** The levels check out, but the arrow labelled Δ02-20 spans about 0.32 meV, not the 0.14 meV the text defines.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
