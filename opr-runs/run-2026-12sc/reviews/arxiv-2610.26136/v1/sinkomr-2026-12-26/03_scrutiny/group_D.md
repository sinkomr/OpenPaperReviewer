# Phase 3: Group D

### D-01: Direct measurement of κ(T)

**Claim (verbatim).** "We use the differential 3ω method to directly measure the temperature dependent thermal conductivity for ∼ 90 nm Mo0.78 Si0.22 thin films." (Abstract)

**Internal evidence.** 3ω data were taken and converted to κ from 54.5 to 293.5 K for one 91 nm film (abstract says 'films'). No uncertainty, power, wire length, dR/dT calibration or fit window is given. The one raw example shows a non-constant offset (C-04).

**Literature.** The differential geometry is standard [C-003, C-007].

**Alternatives.** The values may include interface terms (C-02) and frequency-dependent artefacts (C-04).

**Standard practice.** P-12, P-13, P-15, P-17 depart: no error bars, no calibration description, no thickness series, no sensitivity analysis. P-11: one film.

**Strongest reading.** A differential 3ω measurement was made and yields an apparent cross-plane conductivity of a film-plus-interface difference, with unquantified uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3; Sec. III; C-003
- **Would settle it:** An uncertainty budget, the fit windows, and a thickness series with a second chip.
- **Summary:** Apparent values were obtained; they are not shown to be the film’s intrinsic κ and carry no uncertainty.

### D-02: Peak in κ(T)

**Claim (verbatim).** "The thermal conductivity first increases with decreasing temperature, reaches a maximum around 95 K and then decreases with decreasing temperature." (Sec. IV, p. 3, Fig. 3)

**Internal evidence.** Fig. 3 (36 points, extracted from the vector drawing) rises smoothly from 4.13 W/mK at 293.5 K to 12.3 at 134 K, shows 12.7–18.9 between 80 and 115 K with jumps of 3–4 W/mK between neighbours 5 K apart, and falls to 5.2 at 54.5 K. There are no error bars. At 90 K the implied film resistance is 5.7×10⁻⁹ m²K/W, below the typical interface range [C-003].

**Literature.** Cahill and Pohl report that amorphous solids above about 50 K are well described by a minimum thermal conductivity [C-008]; Allen et al. describe κ(T) above the plateau as rising toward a constant at room temperature [C-009]. Those are insulating glasses and a-Si, not a-MoSi, but a crystal-like peak of 16 W/mK is far from that behaviour.

**Alternatives.** (i) Small-difference error: if the reference stack's own thermal resistance is of order 3×10⁻⁷ m²K/W (300 nm SiO2 at an assumed 1 W/mK), the film is about 2 % of it, and a 1 % wire-width mismatch is half the signal. (ii) Interface terms. (iii) The film is nanocrystalline, not amorphous (B-02). (iv) A real peak. The paper excludes none.

**Standard practice.** P-9, P-17, P-18 depart: the departure from amorphous-solid behaviour is not acknowledged as a measurement question, and sensitivity is not assessed.

**Strongest reading.** The extracted apparent values rise on cooling from 295 to about 135 K with little scatter and fall below about 75 K. The position and height of the maximum, and that it belongs to MoSi itself, are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-003, C-008, C-009
- **Would settle it:** A thickness series measured through 50–150 K, with error bars and a repeat cooldown.
- **Summary:** The smooth high-temperature rise is seen; the peak rests on a difference too small and scattered to assign to the film.

### D-03: 1/T at high temperature

**Claim (verbatim).** "The high temperature data show a 1/T dependence fitted by the orange line in Fig. 3." (Sec. IV, p. 3)

**Internal evidence.** The orange line is κ = 2060/T − 3.0 W/mK. It follows the points from 134 K up, but a law with a subtracted constant is not 1/T. A log–log fit of the 23 plotted points above 130 K gives κ ∝ T^−1.47 (−1.46 without the 219 K outlier; −1.35 above 220 K). The offset would make κ vanish near 690 K. A pure A/T law fitted to the same points misses them by up to 20 %. The caption does state the subtracted constant, and A/T + B fits well; that is not a 1/T dependence.

**Literature.** No source is needed for the arithmetic.

**Alternatives.** The excess slope could come from a temperature-dependent interface or calibration term.

**Standard practice.** P-3: the fit's range, parameters' uncertainties and residuals are not given.

**Strongest reading.** Between about 134 and 294 K the apparent κ falls roughly as T^−1.4 to T^−1.5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 and its caption
- **Would settle it:** A power-law fit with a free exponent and uncertainties.
- **Summary:** The plotted points fall as about T^−1.47, not 1/T; the fit needs a −3 W/mK offset.

### D-04: T³ at low temperature

**Claim (verbatim).** "The low temperature data follow a T 3 law as indicated by the green line." (Sec. IV, p. 3)

**Internal evidence.** The green line is 2.8×10⁻⁵ T³. Only five points lie below 76 K (54.5–74.7 K), a factor 1.37 in T. A free log–log fit gives exponent 2.8 for them, 2.3 for the four below 70 K, and 2.9 up to 80 K. Residuals against the green line reach +14 % and −11 %.

**Literature.** A Debye T³ lattice law with a fixed mean free path is expected only well below the Debye temperature; recalled, not verified here.

**Alternatives.** Any curve turning over toward a maximum can look like a high power over so short a range.

**Standard practice.** P-3, P-7: an exponent claim normally needs about a decade of temperature.

**Strongest reading.** Between 55 and 80 K the apparent κ rises steeply, compatible with an exponent of roughly 2.3–2.9.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Data to 10 K or below, for example with a thermometer of higher dR/dT, and a free-exponent fit.
- **Summary:** Five points over a factor 1.37 in temperature cannot establish a T³ law.

### D-05: Kinetic-theory explanation of T³

**Claim (verbatim).** "The T 3 dependence at low temperature can be explained in terms of kinetic theory and occupation of the phononic bands." (Sec. IV, p. 3–4)

**Internal evidence.** No estimate of Debye temperature, mean free path or heat capacity is given. The text itself says it is not clear the theory applies to amorphous materials.

**Literature.** For glasses above about 50 K the minimum-conductivity description applies [C-008], not a boundary-limited T³ law. [20] was not opened.

**Alternatives.** A turnover produced by the measurement (D-02) or by interfaces.

**Standard practice.** P-6: no test of the explanation.

**Authors’ best reply.** The paper says it is not clear that this theory applies to amorphous materials (Sec. IV, p. 4), and its conclusion (Sec. V) draws phonon dominance from the gap to LT/ρ, not from this explanation. The reply holds for severity: the explanation is not established, but no conclusion rests on it.

**Strongest reading.** In a crystal at temperatures far below the Debye temperature, lattice κ can go as T³; that this applies to this film at 55–75 K is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-008
- **Would settle it:** A heat-capacity and sound-velocity based estimate of the mean free path, compared with the film thickness and atomic spacing.
- **Summary:** The crystal T³ argument is not shown to apply to an amorphous film at 55–75 K.

### D-06: Continuum models also give 1/T

**Check.** Cited to Debye 1914 [21], a German book chapter that was not reached. The data do not follow 1/T in any case (D-03), and glasses do not show a 1/T fall above the plateau [C-009].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV; C-009
- **Would settle it:** The passage in [21].
- **Summary:** The cited chapter was not opened.

### D-07: Temperature dependence agrees with phonon expectations

**Claim (verbatim).** "Both behaviors agree with the expectations for a thermal conductivity dominated by phonon-like excitations." (Fig. 3 caption, p. 4)

**Internal evidence.** The caption cites the T³ and 1/T fits. Neither holds as stated (D-03, D-04).

**Literature.** Amorphous solids above the plateau follow the minimum conductivity [C-008] and rise toward a constant at room temperature [C-009]. The behaviour drawn in Fig. 3, a T³ rise, peak and 1/T fall, is that expected of a crystal.

**Alternatives.** A nanocrystalline film could show crystal-like behaviour, but the paper calls it amorphous.

**Standard practice.** P-18: departs.

**Authors’ best reply.** The text says it is not clear that lattice theory applies here, and that continuum models give the same temperature dependence (Sec. IV, p. 4). The data do not follow the two laws as stated, and [21] was not reached. The sources above concern insulating glasses and a-Si, not an amorphous metal, so they do not show the claim is false; the agreement is not established.

**Strongest reading.** The shape resembles that of a crystalline insulator. Agreement with phonon-like heat transport in an amorphous film is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-008, C-009; paper: Fig. 3
- **Would settle it:** Structural characterization, and a comparison with a published a-metal or glass κ(T).
- **Summary:** The fits do not hold as stated, and amorphous-solid benchmarks do not show this shape.

### D-08: Wiedemann–Franz contribution is insignificant

**Claim (verbatim).** "The expected contribution from the Wiedemann-Franz law to κ based on the measured resistivity is insignificant" (Fig. 3 caption, p. 4)

**Internal evidence.** The dashed line is 0.90 W/mK at 293.5 K against a measured 4.13 (22 %), and 0.17 against 5.15 at 54.5 K (3 %). With the paper's ρ it is a minority share everywhere, but 22 % is not insignificant.

**Literature.** [19] supports Wiedemann–Franz for the electronic part at low temperature [C-006].

**Alternatives.** A lower true ρ would raise the share (B-05).

**Standard practice.** P-3 applied.

**Strongest reading.** With the paper's ρ, the electronic estimate is between 2 % and 22 % of the apparent κ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** State the ratio at each temperature.
- **Summary:** The electronic estimate reaches 22 % of the measured value at room temperature.

### D-09: Temperature dependence shows no electronic contribution

**Claim (verbatim).** "The temperature dependence of the thermal conductivity shows a lack of electronic contributions" (Sec. V, p. 4)

**Internal evidence.** A total κ(T) cannot be decomposed without an independent term; the paper's own estimate gives an electronic part of 0.9 W/mK at 295 K. The shape of the total does not exclude a term rising linearly in T beneath it.

**Literature.** None needed.

**Alternatives.** Electronic and lattice terms in parallel.

**Standard practice.** P-6, P-8: a field-suppressed or composition-controlled separation was not attempted.

**Strongest reading.** The total does not have the temperature dependence of LT/ρ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Eq. 4
- **Would settle it:** An independent separation, for example a Lorenz-number measurement in plane on the same film.
- **Summary:** The data show the total is unlike LT/ρ, not that electrons contribute nothing.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
