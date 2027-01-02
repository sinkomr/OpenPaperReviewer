# Group D: Nernst effect

### D-01: Low-field peak

**Claim (verbatim).** "In contrast to the conventional linear Nernst response of single-band metals, Sxy exhibits a pronounced low-field peak." (p. 3, Fig. 3a,b)

**Internal evidence.** Fig. 3a,b shows peaks from 6 to 202.6 K. At 302.6 K, |Sxy| rises monotonically to 6.9 µV/K at 9 T.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Adequate as an observation.

**Strongest reading.** A low-field peak is seen at 6-202.6 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Nothing further: state the temperature range.
- **Summary:** No peak at 302.6 K.

### D-02: Signal of about 5 µV/K at 202 K

**Check.** Fig. 3b: |Sxy| = 5.3 µV/K at 1 T and 202.6 K (vector read). The setup, ΔT and calibration are not described (P-3, P-13), so the absolute value rests on an undocumented measurement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted value agrees with the statement.

### D-03: Position of the 202.6 K peak

**Claim (verbatim).** "At 202.6 K, the peak reaches ∼ 5 µV/K near 1 T" (p. 3)

**Internal evidence.** Fig. 3b: at 202.6 K |Sxy| is 5.3 µV/K at 1 T and is still rising; the maximum is 5.9 µV/K at 2.0 T. The value plotted as |Smax| in Fig. 3d (3.9 µV/K) is the value at 0.5 T, the edge of the window, not a maximum.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Text and figure should agree (P-9).

**Strongest reading.** About 5 µV/K at 1 T; the peak is about 6 µV/K near 2 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Correct the sentence.
- **Summary:** The peak is at 2 T, not near 1 T.

### D-04: Comparable with anomalous Nernst values

**Check.** Sakai et al. report about 6 µV/K at room temperature for Co2MnGa [C-007]. Ding et al. plot anomalous Nernst values for Co3Sn2S2 of a few µV/K [C-006]. The comparison is of size only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Same order of magnitude as the cited values.

### D-05: Nernst effect attributed entirely to the electron pocket

**Claim (verbatim).** "the Nernst effect is governed entirely by the ultrahigh-mobility electron pocket" (Abstract; p. 4)

**Internal evidence.** The electron term Se µe B/(1+(µe B)²), with the paper's own Se (Fig. 3d) and µe (Fig. 2f), gives about 0.36 µV/K at 9 T for each of 102.6, 152.8, 202.6 and 302.6 K. Measured: 0.74, 2.3, 4.2 and 6.9 µV/K. At 202.6 K and 1 T, the field quoted in the abstract, the term is 2.5 of 5.3 µV/K. At 302.6 K about 95% of the 9 T signal is unaccounted for and there is no peak. The maxima at 152.8 and 202.6 K are at 1.0 and 2.0 T, against 1/µe = 0.37 and 0.5 T. The hole term (µh ≈ 0.003-0.006 T^-1) is linear to 9 T, but the excess over the electron term rises and then flattens or falls, so the hole term does not describe it.

**Strongest reply from the paper.** The summary (p. 5) says the field dependence "is governed by the mobility of the small pocket", and with µe fixed from the Hall fit one amplitude reproduces the low-field curves (Fig. S3). This holds for the low-field peak up to about 100 K. It does not cover the high-field signal or, above 150 K, the peak.

**Literature.** A two-carrier Boltzmann description is standard [C-004]; it does not by itself allocate the signal.

**Alternatives.** A third carrier population of intermediate mobility, a field-dependent scattering or magnetic contribution from Eu, or wrong Hall parameters (C-02). None is examined.

**Standard practice.** A fit of the full field range with all terms (P-6). The paper's fits stop at 0.5 T.

**Strongest reading.** Up to about 100 K the low-field slope and peak follow the electron-like Hall mobility. At higher T, and at high field, a large part of the signal is not described by that pocket.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 3d, Fig. 2f, Fig. S3, Eq. (3)
- **Would settle it:** A full-range fit of Sxy(B) at every temperature using one set of carriers that also fits σxx and σxy.
- **Summary:** Holds for the low-field peak below about 100 K; "entirely" fails against the paper's own high-temperature and high-field data.

### D-06: Peak at µeB ∼ 1

**Claim (verbatim).** "the electron term in Eq. (3) dominates the low-field response, giving rise to the steep initial increase and the subsequent peak when µeB ∼ 1" (p. 4)

**Internal evidence.** Peak field against 1/µe: 6 K about 0.1 against 0.09 T; 102.6 K about 0.4-0.5 against 0.33 T; 152.8 K 1.0 against 0.37 T; 202.6 K 2.0 against 0.5 T; 302.6 K above 9 T against 1 T.

**Literature.** Standard for a single carrier [C-004].

**Alternatives.** A second, lower-mobility contribution that grows with temperature would shift the peak.

**Standard practice.** Compare peak position with 1/µ at every T (P-6).

**Strongest reading.** The relation holds to within about 1.5 times up to 102.6 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 2f
- **Would settle it:** A multi-component fit at 150-300 K.
- **Summary:** Fails above 150 K.

### D-07: One-parameter low-field fit

**Claim (verbatim).** "the fit reproduces the data well and yields Se = −0.7 µV/K, supporting the assignment of the low-field Nernst response to the tiny ultrahigh-mobility electron pocket" (p. 4, Fig. 3c; Note 3)

**Internal evidence.** Fig. 3c and S3 show fits with µe fixed and Se free, over ±0.5 T (the caption says below 1 T). Good at 11.1 K near the peak and at 102.6 K; visible systematic misses at the window edges at 21.8-31.6 K and at 152.8-202.6 K (4.0 against 3.1 µV/K at 0.5 T, 202.6 K). The legend of Fig. 3c has "Fitting" and "Data" exchanged. Se = -0.7 µV/K at 11.1 K is consistent with a peak of Se/2.

**Literature.** None needed.

**Alternatives.** A fit with one free amplitude and fixed width tests the width only, and only below 100 K.

**Standard practice.** Residuals, uncertainty on Se and wider fit range (P-2, P-6).

**Strongest reading.** Below about 100 K the low-field data are reasonably described with the Hall mobility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3c, S3
- **Would settle it:** Residuals and a fit with µ free.
- **Summary:** Reasonable below 100 K, visibly poor above 150 K.

### D-08: |Smax| tracking −Se

**Claim (verbatim).** "|Smax xy| and −Se follow the same temperature dependence, supporting the assignment of the low-field Nernst peak to the effective thermopower of the electron pocket" (p. 4, Fig. 3d)

**Internal evidence.** Se is the amplitude fitted to the same low-field data from which |Smax| is read. For a single Lorentzian |Smax| = |Se|/2 by construction, so similar temperature dependence follows from the fitting and does not test which carrier is responsible. At 153-303 K the plotted "maximum" is the value at 0.5 T, not the maximum.

**Literature.** None needed.

**Alternatives.** Any source of the low-field signal, fitted the same way, would give the same correlation.

**Standard practice.** An independent prediction of Se (P-4). The assignment of the low-field peak below about 100 K does not rest on this correlation: it also has the fixed-mobility fits of Fig. S3 (Note 3).

**Strongest reading.** The fit amplitude is consistent with the data it was fitted to.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Fig. S3
- **Would settle it:** Compare fitted Se with an independent estimate of the pocket thermopower.
- **Summary:** The agreement is built into the fit.

### D-09: Semiclassical rather than Berry-curvature origin

**Claim (verbatim).** "the large Nernst effect is a semiclassical multiband phenomenon rather than a topological Berry-curvature contribution" (Abstract; p. 5)

**Internal evidence.** Up to about 100 K the signal is odd in field, peaks near 1/µ of the Hall electrons and is linear at low field, as an ordinary Nernst signal does. The argument offered through the scaling fails (E-05), and the high-field signal at high T is not explained (D-05). No test for an anomalous term (subtraction against M(B)) is shown.

**Literature.** Ordinary Nernst response of mobile carriers is well established [C-004]. The anomalous Nernst examples cited are magnetically ordered [C-006, C-007].

**Alternatives.** An anomalous contribution from field-polarised Eu moments would scale with M(B), which saturates at several tesla [C-001]; it is not examined, though it cannot explain a sharp low-field peak.

**Standard practice.** Measure or bound a magnetisation-scaled term (P-4, P-7).

**Strongest reading.** The sharp low-field peak below about 100 K is most simply an ordinary Nernst effect of high-mobility carriers; their identity and the rest of the signal are open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b, Fig. 2f; C-001
- **Would settle it:** A decomposition of Sxy(B,T) against M(B,T) and against a multi-carrier model.
- **Summary:** The ordinary origin of the low-field peak is plausible; the stated mechanism is not established.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07
- Registry changes made in this phase: none
