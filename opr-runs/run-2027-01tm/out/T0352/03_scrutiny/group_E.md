# Group E: Thermopower

### E-01: Linear thermo-emf

**Check.** Fig. S4 shows ΔV linear in ΔT at six temperatures within the scatter. Large intercepts (up to about 470 µV at 80 K) are present but removed by taking the slope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Summary:** Linear response is shown at six temperatures.

### E-02: Seebeck data down to about 80 K

**Claim (verbatim).** "Here, we extend the Seebeck coefficient measurement down to ∼80 K, as shown in Fig. S5(a)" (Sec. II.C)

**Internal evidence.** Data near 80 K exist: Fig. 4(a) extends to about 68 K and Fig. S4(f) is a measurement at 80 K. The cited panel, Fig. S5(a) (sample II), starts near 92 K, with points jumping between about 170 and 380 µV/K below 96 K. The two data sets at 80 K disagree: Fig. 4(a) reads about +270 µV/K, while the slope of Fig. S4(f) is about -225 µV/K. At 120 to 280 K the S4 slopes agree in sign and roughly in size with Fig. 4(a).

**Literature.** The earlier measurement to 115 K [52] could not be reached.

**Alternatives.** S4 may be another crystal or run, or a temperature offset at low T may separate them; neither is said. Both data sets do show S falling steeply somewhere below 120 K.

**Standard practice.** State which sample and cycle each panel shows (P-11).

**Strongest reading.** The measurement was extended to about 80 K (Figs. 4(a), S4(f), not S5(a)), but S at 80 K is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. S4(f), Fig. S5(a)
- **Would settle it:** the raw ΔV-ΔT data and S(T) of one named crystal from 70 to 120 K, heating and cooling.
- **Summary:** Data reach 80 K, but S4(f) and 4(a) give opposite signs of S there, and S5(a) stops near 92 K.

### E-03: Seebeck gap of 84 meV

**Check.** For S = Δ/(eT) + const, the Fig. 4(a) readings give Δ ≈ 58-67 meV between 120 and 200 K with a constant near -0.3 mV/K; the paper states no fit range, constant or uncertainty. An order of 0.1 eV or less is supported, the number 84 meV cannot be reproduced from what is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C, Fig. 4(a)
- **Would settle it:** the fit with its range, constant and uncertainty.
- **Summary:** A gap of tens of meV follows from the plot, but the quoted value has no stated fit.

### E-04: Eq. 5 fits the whole range

**Claim (verbatim).** "The cumulative contributions of the diffusive and drag contributions yield a good fit throughout the temperature range." (Sec. II.C)

**Internal evidence.** The plotted green curve of Fig. 4(a) follows the data from about 75 K to 250 K. Evaluating Eq. 5 with the printed parameters, however, gives about +4200 µV/K at 80 K, +3600 at 100 K, +2350 at 150 K and +1700 at 200 K, against data of at most 360 µV/K. The result is extremely sensitive to d and h, printed to one figure (d, h between 0.0065 and 0.0075 move S(100 K) from about -5100 to +12300 µV/K), so rounding probably explains the mismatch. The sentence "The fit to Seebeck data deviates largely ..." precedes Eq. 5 and refers to the simpler Δ/T fit, not to this one.

**Literature.** [57, 58] were not opened; nothing here rests on them.

**Alternatives.** Rounding or a transcription error in the equation or parameters.

**Standard practice.** Parameters with enough digits and uncertainties to regenerate the curve (P-2, P-4).

**Strongest reading.** The plotted curve follows the data over most of the range; the printed equation and parameters do not reproduce it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Eq. 5 and parameters, Sec. II.C
- **Would settle it:** the unrounded parameters and the code that drew the curve.
- **Summary:** The plotted curve fits, but the printed parameters give thousands of µV/K and cannot reproduce it.

### E-05: Pronounced Seebeck anomaly near T*

**Claim (verbatim).** "A pronounced anomaly in the Seebeck coefficient near T ∗" (Abstract)

**Internal evidence.** In Fig. 4(a) S rises smoothly on cooling through 100 K to a maximum near 92-96 K and then falls steeply, changing sign near 75 K. That turnover is pronounced; the text calls it an "anomalous drop in S". At 100 K itself S(T) has no visible feature: the only one offered is a dip to -8.2 µV/K² in the derivative (inset of Fig. 4(b)), 2-3 µV/K² below its surroundings, which corresponds to a change in S of order 10 µV/K, less than the point-to-point scatter of about 25 µV/K near 90-96 K. The differentiation and any smoothing are not described. The low-temperature branch also conflicts in value with Fig. S4(f) (E-02).

**Literature.** Not applicable.

**Alternatives.** Two-carrier conduction or phonon drag, which the paper invokes, give a turnover without a transition; the derivative dip may be noise.

**Standard practice.** Repeated sweeps with uncertainties on S and a stated differentiation method (P-4, P-11).

**Authors' best reply.** The turnover from +360 to negative values is large and lies close to 100 K. This is accepted, and is why a narrower claim stands.

**Strongest reading.** S(T) turns over and drops steeply below about 95 K; no sharp feature at 100 K is established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. 4(b) inset, Fig. S4(f), Fig. S5
- **Would settle it:** S(T) with error bars from several heating and cooling sweeps at fine steps from 70 to 130 K, with the derivative method stated.
- **Summary:** S(T) turns over and drops below about 95 K, but a feature at 100 K appears only as a small derivative dip.

### E-06: Fermi surface reconstruction

**Claim (verbatim).** "further suggests a Fermi surface reconstruction" (Abstract)

**Internal evidence.** Rests on the thermopower behaviour of E-05. No Hall, ARPES or quantum-oscillation data are given. The crystal is already gapped by the CDW at 100 K, with activated resistance, so a Fermi surface to reconstruct is not shown.

**Literature.** None cited for it.

**Alternatives.** Competition of electron and hole conduction in a narrow-gap semiconductor, and phonon drag, which the paper itself invokes, both turn S(T) over without any reconstruction.

**Standard practice.** Hall effect or spectroscopy across T* (P-5).

**Strongest reading.** The transport coefficients change behaviour at low temperature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, Sec. II.C
- **Would settle it:** Hall coefficient and ARPES on either side of 100 K.
- **Summary:** No measurement probes a Fermi surface, and the thermopower turnover has ordinary explanations.

### E-07: Similar anomaly in sample II

**Claim (verbatim).** "A similar anomaly is also observed in the temperature variation of S(T ) measured in another single crystal (sample II)" (Sec. II.C)

**Internal evidence.** In Fig. S5 the heating data have no points between about 96 and 102 K and jump widely below 96 K; the cooling data stop near 102 K. Both show a maximum of S near 103-104 K, but not the steep drop seen in sample I, and no derivative is plotted, although the text refers to one in S5(b).

**Literature.** Not applicable.

**Alternatives.** The turnover near 104 K may be the ordinary maximum of S(T).

**Standard practice.** Data spanning the feature (P-7).

**Authors' best reply.** The maximum near 104 K appears in both cycles. This is accepted as the narrower statement.

**Strongest reading.** Sample II has a maximum of S near 104 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Would settle it:** sample II data continuous from 80 to 130 K.
- **Summary:** Sample II shows a maximum of S near 104 K, but its data gap or end hides what happens below.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
