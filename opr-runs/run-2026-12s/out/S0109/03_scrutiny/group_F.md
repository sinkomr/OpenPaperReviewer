# Group F: bleaching kinetics

Values read from Fig. 6 (native 1099 × 779 image; x ±0.3 %, y ±10 % on the log axis): blue (ΔTr,n %, τb,eff min) (3.7, 4.2), (7.7, 3.1), (8.7, 10.6), (9.3, 10.6), (12.7, 12.4), (15.8, 24), (20.3, 38), (26.1, 240), (26.7, 170); red (6, 4), (14, 11), (15, 8), (17, 70), (20, 366).

### F-01: 200 °C films bleach slower

**Check.** Table 4: τb,eff 70, 11 and 366 min (200 °C) against 4 and 8 min (RT), as stated. Fig. 5b agrees qualitatively: the RT films recover most of their loss in 30 min (S-SiO-RT 93 to 100 %, S-SL-RT 80 to 98 %) and S-SiO-200C only about a third (77.5 to 85.6 %). The value of 366 min is longer than the 30 min of recovery shown, and the definition is in [56] (not read, C-003): single-exponential estimates from the end points in Fig. 5b are about 33 min (S-YSZ111) and 21 min (S-YSZ100-1), against 70 and 11 min listed, so τb,eff is not a single exponential over the window. Temperature, substrate, contrast and composition vary together.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table 4 and Fig. 5b show slower recovery at 200 °C; the definition of τb,eff was not available.

### F-02: Exponential increase of τb,eff with contrast for S-SL-RT

**Check.** Nine points, ΔTr,n 3.7 % to 26.7 %, τb,eff from 3 to 240 min. A least-squares line of ln τ on ΔTr,n through my read values gives slope 0.176 per % (τ doubles every 3.9 points), R² = 0.94; a power law in ln-ln gives R² = 0.81. The residuals are within a factor 2 (largest 0.69 in ln, for the 7.7 % point). The dashed line is drawn without its parameters. The series is one film, with a history (order and recovery between runs) not stated; τb,eff for the longest illuminations rests on recovery windows that are short compared with τ (Fig. 5b shows 30 min).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A semi-log fit gives R² = 0.94 over 3 to 240 min for one film; the fit and the run history are not given.

### F-03: Cross-sample consistency with the trend

**Claim (verbatim).** "When τb,eff values of the samples from Table 4 are plotted against the corresponding ΔTr,n in Fig. 6 (red circles), the data are generally consistent with this dependence, although some variation is observed, particularly at higher contrast values." (p. 23)

**Internal evidence.** Against my fit of the blue points, the red points lie at (measured/predicted) 0.88 (6 %), 0.59 (14 %), 0.36 (15 %), 2.2 (17 %) and 6.8 (20 %). The two 200 °C films at high contrast are 2 to 7 times above the line, and S-SL-RT's own point at 15 % (τ = 8 min) is 2.8 times below the S-SL-RT series at 15.8 % (24 min). A factor of 2 to 7 in τ is a change that the series produces over about 4 to 10 points of contrast. So contrast does not by itself fix τ across samples; deposition temperature and film also matter, as the paper acknowledges ("film-specific properties influence the bleaching kinetics").

**Literature.** [56], [23] cited for deposition effects; unread.

**Alternatives.** Deposition temperature, composition, ageing state of the series (unstated).

**Standard practice.** Show the model fit and residuals (P-22).

**Strongest reading.** The five samples follow the trend in direction (higher contrast, longer τ) but deviate by factors 0.4 to 7 from the single-film line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Table 4
- **Would settle it:** the ageing state and history of the series, and the same series on a 200 °C film.
- **Summary:** The direction holds across samples; red points deviate from the single-film line by factors 0.36 to 6.8.

### F-04: τb,eff depends exponentially on contrast, not an intrinsic constant (headline)

**Claim (verbatim).** "The study shows that the bleaching time constant increases exponentially with increasing contrast reached during illumination, rather than representing an intrinsic material constant of YHO." (abstract)

**Internal evidence.** For one film (S-SL-RT), τb,eff rises by a factor of about 50 (3 to 240 min) as ΔTr,n goes from 4 % to 27 %, with R² = 0.94 on a semi-log fit (F-02). A quantity that changes by 50 with the illumination dose of one film is not a constant of that film, which is enough to show that the effective time constant "is not an intrinsic material constant". The exponential form is a good description for this film, not a tested model against alternatives beyond the power law. The generalisation to "YHO" rests on one film and on the cross-sample trend, which is consistent in direction but scattered by factors up to 7 (F-03). The definition and fit window of τb,eff are in [56] (unread); an effective time constant from a non-exponential recovery depends on depth of colouration by construction, which would support the paper's conclusion. Sample temperature and run history are not reported.

**Literature.** [56] and [23] not opened (C-003).

**Alternatives.** Sample heating during long illumination, incomplete recovery between runs, and ageing during the series; each would change τ. None is documented as controlled.

**Standard practice.** Repeat on more than one film, with defined fit windows and temperature control (P-19, P-29, P-31).

**Strongest reading.** For the S-SL-RT film the effective bleaching time constant increases roughly exponentially with the contrast reached, over about 1.5 decades, so it is not a fixed property of that film or by implication of YHO.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Fig. 5b
- **Summary:** One film shows a ~50-fold rise of τb,eff with contrast, enough to show τb,eff is not a constant; the exponential form and its generality rest on one series.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02 (F-03, F-04)
- Registry changes made in this phase: none
