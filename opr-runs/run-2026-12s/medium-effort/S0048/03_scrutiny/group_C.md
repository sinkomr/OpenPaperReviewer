# Group C: Electrical transport, photoconductivity and XAS

### C-01: Two anomalies in R(T)

**Claim (verbatim).** "it shows two anomalies: one at T*, below which it showed a sudden rise and the second one at TN, below which the resistance becomes temperature-independent" (Sec. 3C, p. 9)

**Internal evidence.** Fig. 4a (p. 10) shows a plateau of ~8.6 Mohm between ~135 and ~105 K followed by a steeper rise on cooling, and saturation at ~13.5 Mohm below ~35 K. Both features are visible in the single cooling curve. The T* line is drawn at ~135 +/- 5 K in this panel, against 120 K elsewhere; the data end at ~270 K although Methods give 300 K, and are noisy near 240 K.

**Literature.** [52] is cited for the semiconducting character; not opened.

**Alternatives.** The low-temperature saturation could be the measurement or contact limit (0.1 uA x 13.5 Mohm = 1.35 V); the plateau could be an artefact of a single thermal sweep. Neither is tested (cooling only, no warming sweep, one device).

**Standard practice.** Report warming and cooling runs, contact geometry and sample dimensions (P-5, P-20). These are optional for the observation itself.

**Strongest reading.** The observation as written: a change of slope in R(T) at ~105-135 K and flattening below ~35 K, in one cooling run.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plateau/steepening and the low-T flattening are visible in Fig. 4a.

### C-02: Photoconductivity anomalies at T* and TN

**Claim (verbatim).** "The photoconductivity shows anomalies across T* and TN" (Sec. 3C, p. 9)

**Internal evidence.** Fig. 4b (p. 10): 12 points joined by a smoothed curve; (I_OFF - I_ON) at -10 V rises from ~1.2e-5 A at 5 K to a maximum of ~4.6e-5 A at ~150 K, then declines to ~3.7e-5 A at 300 K. The T* marker in this panel is at ~150 K. The change between 150 and ~60 K is a gradual sigmoid; there is no point between 100 and 150 K. I recomputed the differences from Fig. S7c,d (p. 22): at 5 K, -1.4e-6 - (-1.3e-5) = 1.2e-5 A; at 150 K, about -2.2e-6 - (-4.8e-5) = 4.6e-5 A; at 300 K, -5.9e-6 - (-4.3e-5) = 3.7e-5 A, which agree with Fig. 4b. The I-V curves (Fig. S7a,b) are strongly non-linear and S-shaped, and the ON current is 7-20 times the OFF current (9 at 5 K, 21 at 150 K, 7 at 300 K). The measurement is two-probe at 2 mW illumination.

**Literature.** None specific.

**Alternatives.** Contact-limited (Schottky-like) transport and photovoltage effects in a two-probe geometry; laser heating at 2 mW changing the sample temperature relative to the sensor; a thermally activated trap population, which also gives a broad maximum.

**Standard practice.** A feature "at T*" would normally need denser sampling near T*, a stated criterion, and a four-probe or contact-independent check (P-5, P-6, P-23).

**Strongest reading.** The photocurrent at -10 V varies strongly with temperature, with a broad maximum near 150 K and a low plateau below ~40 K; no sharp feature at 120 K is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b p. 10; Fig. S7 p. 22
- **Would settle it:** photocurrent with finer temperature steps (5 K) across 90-170 K, in a contact-independent geometry, at several laser powers.
- **Summary:** A broad photocurrent crossover is shown; an anomaly specifically at T* is not.

### C-03: XAS line-shape change

**Claim (verbatim).** "Subtle but observable modification in the spectral line shape and broadening at low temperature (~T*) further reveals the modification in the local ligand field environment of the Cr atom." (Discussion, p. 15)

**Internal evidence.** Fig. S8 (p. 23) shows two spectra, room temperature and a cold-finger "low temperature" whose value (~100 K) is "expected" and not measured. The 2p1/2 maximum is ~5-8% higher at low temperature and there are small shoulder differences near 587-590 eV; no normalisation, noise level or uncertainty is given. Both temperatures differ from T* by a large margin (300 K above; ~100 K below), so no change at T* can be inferred.

**Literature.** [60] (C-005; record title differs from the paper's title; the abstract concerns XMCD and covalency) and [61] are cited for possible causes; not opened beyond the abstract.

**Alternatives.** Thermal (vibrational) broadening between 300 and 100 K, a sample-temperature difference, and normalisation differences account for small line-shape changes without any change of ligand field.

**Standard practice.** A change at a transition needs a temperature series spanning it, with uncertainty (P-3, P-5).

**Strongest reading.** Two spectra at different temperatures show small differences of unquantified significance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8 p. 23; Sec. 8.0 p. 22
- **Would settle it:** Cr L-edge XAS at 6-8 temperatures from 20 to 200 K with measured sample temperature.
- **Summary:** Two spectra, one at an unmeasured temperature, cannot show a change at T*.

### C-04: Octahedral distortion modifies hopping and transport

**Claim (verbatim).** "The octahedral distortion changes the Cr-S-Cr bond length and angle, which modify the electron hopping strength and hence the electron transport." (Discussion, p. 15)

**Internal evidence.** Asserted. No bond length, angle, activation energy or hopping parameter is measured or computed in the paper. R(T) is not analysed (no activation energy above and below T*).

**Literature.** None cited.

**Alternatives.** Changes in activation energy from carrier trapping, contact effects, or magnetic scattering would produce a similar feature.

**Standard practice.** Fit R(T) to an activated form on both sides of T* and relate Ea to a structural parameter (P-8).

**Strongest reading.** A hypothesis consistent with the Raman and transport observations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Discussion p. 15 (no measurement of bond lengths or angles)
- **Would settle it:** activation-energy analysis of R(T) on either side of T* with measured Cr-S bond parameters.
- **Summary:** The structure-transport link is stated, not tested.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
