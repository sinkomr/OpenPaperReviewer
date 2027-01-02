# Phase 3: Group C, Heat capacity

### C-01: Broad C/T maximum near 4.5 K, no ordering anomaly

**Claim (verbatim).** "a broad maximum in C/T is detected near T ≈ 4.5 K, consistent with previous reports on single crystals of PrMgAl11 O19 [13, 15]" (Sec. III, p. 4)

**Internal evidence.** Fig. 3: broad maximum, read near 5 ± 0.5 K (C/T = 0.335); no λ anomaly down to 0.2 K.

**Literature.** Ma reports a hump at 4.5 K, Cao about 4 K, Kumar 5 K [C-001, C-002, C-003].

**Alternatives.** A transition below 0.2 K is not addressed.

**Standard practice.** Raw C and addenda subtraction are not described; optional here.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001, C-002, C-003
- **Summary:** Fig. 3 shows a broad maximum between about 4.5 and 5.5 K and no sharp anomaly down to 0.2 K.

### C-02: No double-feature anomaly

**Claim (verbatim).** "while the zero-field magnetic heat capacity follows an approximately quadratic temperature dependence below 2 K, without a resolved double-feature anomaly." (Abstract, p. 1)

**Internal evidence.** Fig. 3: one maximum, minimum near 15 K, no second low-temperature feature. The quadratic part is judged in C-05.

**Literature.** Kumar et al. report a maximum at 5 K and a shoulder at 13 K in their crystals [C-003]; Ma and Cao show single humps [C-001, C-002].

**Alternatives.** Sample dependence (powder against floating-zone crystals) is possible.

**Standard practice.** The LaMgAl11O19 baseline comes from another study; its effect near 13 K is small (about 0.04 J/mol K^2 of 0.2).

**Strongest reading.** As written: not resolved in this sample.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-003
- **Summary:** Fig. 3 shows one broad maximum and no shoulder near 13 K.

### C-03: Fields measured down to 0.2 K

**Check.** In Fig. 3 the 0 and 10 kOe data reach 0.2 K; the 30 kOe data begin near 1 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Say '30 kOe down to 1 K' or add the data.
- **Summary:** The 30 kOe curve in Fig. 3 starts near 1 K.

### C-04: Broad peak nearly unchanged to 30 kOe

**Check.** Fig. 3: the three curves coincide above about 4 K. Below that they differ strongly (C-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The curves coincide above about 4 K.

### C-05: Cm follows T^2.057 below 2 K

**Claim (verbatim).** "A fit to Cm = AT α for the zero-field data yields α = 2.057(6)" (Sec. III, p. 5)

**Internal evidence.** Fig. 3 inset: straight line on log-log axes from 0.2 to 2 K. C/T read at 0.2, 1 and 2 K (0.015, 0.092, 0.20) gives local exponents of about 2.1 to 2.2, within reading error of 2.06. The ±0.006 does not include fit range or baseline choice.

**Literature.** Ma 1.98(2) (0.05 to 1.5 K) [C-001]; Cao 1.91(1) (0.2 to 2 K), and their Fig. 4b data fall faster than a power law [C-002].

**Alternatives.** A nuclear Schottky term would raise C at the lowest T; not discussed.

**Standard practice.** P-3: give the spread of α over fit ranges.

**Strongest reading.** An approximately quadratic law, α ≈ 2.1, over 0.2 to 2 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 inset; C-001, C-002
- **Summary:** The inset shows a power law from 0.2 to 2 K; the quoted error is statistical only.

### C-06: Exponent agrees with earlier values

**Check.** Ma 1.98(2) [C-001]; Bu 1.897 (preprint prints (4) for the error) [C-004]. The differences exceed the quoted statistical errors, so 'close' means both are near 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001, C-004
- **Summary:** Both values are in the cited works and are within 0.2 of this one.

### C-07: 1.2 meV split singlet matches the heat capacity

**Claim (verbatim).** "thus, ∆ = 1.2 meV gives Tmax ≈ 4.3 K, close to the observed broad maximum. This agreement supports the compatibility of the thermodynamic and INS energy scales with a split-singlet picture, without establishing a unique level scheme." (Sec. III, p. 5)

**Internal evidence.** The formula is right: x^2 e^x/(1+e^x)^2 · x has its maximum at tanh(x/2) = 3/x, x = 3.244, so Tmax = 13.93 K/3.244 = 4.29 K. But the height is C/T = 0.380 R / 4.29 K = 0.74 J/mol K^2, against about 0.32 measured after the La baseline. Averaging the two-level C over a Gaussian splitting distribution with the INS centre 1.2 meV and FWHM 2 meV (cut at zero) gives C/T maximum 0.50 near 3.6 K, Cm(0.2 K) = 0.049 against about 0.003 J/mol K, and an exponent of 1.26 over 0.2 to 2 K. A FWHM of 1.4 meV gives 0.58, 0.026 and 1.55; 1.1 meV (a width the polarized data allow, E-08) gives 0.63, 0.010 and 1.93. So the power-law mismatch depends on the disputed width, while the peak height stays 1.6 to 2.3 times too large. The entropy from 0.2 to 15 K that I integrate from Fig. 3 is 3.2 J/mol K, 56 % of R ln 2 = 5.76; an isolated two-level system with 1.2 meV gap would have released about 4.9 by 15 K.

**Literature.** Kumar et al. needed two gaps (1.26 and 5.16 meV), found the data broader than the model, and reached R ln 2 only near 80 K [C-003]; Ma reports R ln 2 by 30 K [C-001].

**Alternatives.** Exchange (θ ≈ −7 K) reshapes C(T); the INS width may be partly lifetime; the splitting distribution need not be Gaussian. Any of these could reconcile the two, but none is calculated. The paper adds that no unique level scheme is established and that the T^2 law needs additional low-energy weight of unresolved origin (Sec. III, p. 5). That covers the low-temperature law, not the excess peak height.

**Standard practice.** P-19: compare the whole Cm(T) and entropy, not just Tmax.

**Strongest reading.** The energy scales are of the same order. A split singlet with these INS parameters and no exchange does not reproduce the measured heat capacity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Sec. III; C-003
- **Would settle it:** Fit Cm(T) and S(T) with a stated splitting distribution and exchange (for example a random transverse-field Ising calculation).
- **Summary:** Peak position matches, but the two-level model overshoots the peak height 2.3 times; the paper itself says no level scheme is established.

### C-08: More low-energy weight is needed

**Check.** My two-level value at 1 K is 0.0014 J/mol K against about 0.09 from Fig. 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 5
- **Summary:** A single 1.2 meV gap gives 0.0014 J/mol K at 1 K against 0.09 measured.

### C-09: Two-site fit could not be resolved

**Check.** No model, fit or parameters are shown. The occupancies used for weighting are not stated, and the single-site structural model offers none.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 8
- **Would settle it:** Show the fit and its parameter correlations.
- **Summary:** The two-environment analysis is not shown.

### C-10: No prominent field-dependent splitting

**Claim (verbatim).** "our thermodynamic results do not establish a prominent field-dependent level splitting or a bulk induced-moment state." (Sec. IV, p. 8)

**Internal evidence.** Fig. 3: at 0.2 K, C/T falls from about 0.015 at 0 kOe to about 0.003 at 10 kOe; at 1 K, from 0.09 to about 0.05 at 30 kOe.

**Literature.** Ma reports a significant decrease of magnetic heat capacity with field [C-001]; Cao and Ma see the peak move at higher fields [C-002, C-001].

**Alternatives.** Zeeman splitting of near-degenerate Ising states in randomly oriented grains would suppress low-T weight without moving the peak much.

**Standard practice.** P-19: model the field dependence.

**Strongest reading.** No peak shift up to 30 kOe. The low-temperature weight is clearly field sensitive and is left unexplained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** Fit the field dependence of Cm below 2 K with a powder average.
- **Summary:** The peak does not move, but below 3 K the heat capacity depends strongly on field, which is not analysed.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
