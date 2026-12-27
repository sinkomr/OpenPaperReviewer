# Group B

### B-01: Polarity of the gate effect

**Claim (verbatim).** "the nonlocal voltage is enhanced when the spin accumulation in the gate is parallel to the LAFO magnetization and suppressed when it is antiparallel to the LAFO magnetization." (p. 5, Fig. 2b)

**Internal evidence.** At 180 deg: +0.8 mA gives 4.39 uV and -0.8 mA 2.47 uV against 2.76 uV at zero (+59 %, -10 %); the order reverses at 0 deg.

**Literature.** Polarity-dependent modulation by a third electrode is established for YIG [C-007].

**Alternatives.** A current-odd response indicates spin Hall action. The large up/down asymmetry shows a second, current-even contribution (see B-05).

**Standard practice.** P-8 is not met: no odd/even separation is given.

**Strongest reading.** The sign of the gate effect follows the current polarity and reverses with field direction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Current-odd modulation is visible and reverses with magnetization.

### B-02: Nonmonotonic gate response

**Claim (verbatim).** "With increasing gate current, the nonlocal magnon signal initially increases, but saturates and subsequently decreases above a critical gate current density." (Abstract; Fig. 2c)

**Internal evidence.** Fig. 2c rises from 0 to about 66 % at 0.85 mA, stays at 66-68 % to 1.10 mA and falls to 31 % at 1.25 mA. The fall is carried by the last four points.

**Literature.** Saturation near damping compensation and a sharp fall at higher current are reported for extended YIG films [C-008].

**Alternatives.** The existence of the turnover does not depend on its cause.

**Standard practice.** One device, no error bars, no repeat or down-sweep shown (P-7); reversibility after 1.25 mA is not stated, so current damage is not excluded.

**Strongest reading.** For the device shown, the gate response is nonmonotonic with a plateau from about 0.85 to 1.10 mA and a fall above it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** The turnover is plainly present in the one device shown.

### B-03: Low-current gate efficiency

**Claim (verbatim).** "At low current densities, the drain voltage increases linearly with dc current, consistent with the expected linear response of spin-orbit-torque-driven magnon injection, with a gate efficiency of 71%/mA." (p. 5)

**Internal evidence.** A fit through the origin to the Fig. 2c points from 0 to 0.45 mA gives 49 %/mA (free intercept: 45 %/mA). Above 0.45 mA the local slope rises to about 120 %/mA. 71 %/mA is close to 51 %/0.7 mA, the chord across both regimes. Reading uncertainty about ±1 % per point, so ±3 %/mA on the slope.

**Literature.** For comparison, the cited YIG transistor reports 1.6 %/mA at 250 K [C-007].

**Alternatives.** The linear term also contains no separation of heating (P-8).

**Standard practice.** The fit range is not stated (P-4).

**Strongest reading.** The response is roughly linear up to about 0.45 mA with a slope near 50 %/mA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** the fit range and data behind 71 %/mA.
- **Summary:** Fig. 2c gives a low-current slope near 49 %/mA, not 71 %/mA.

### B-04: Maximum modulation and its current

**Claim (verbatim).** "The modulation reaches a maximum of 51% at a gate current of ≈ 0.7 mA, corresponding to a current density of ≈ 5.8 × 1011 A/m2 in the Pt gate." (p. 5)

**Internal evidence.** Fig. 2c shows 51 % at 0.70-0.75 mA only as an intermediate point: the signal goes on to 63 % (0.80) and to a plateau of 66-68 % from 0.85 to 1.10 mA (highest point 68 % at 1.05 mA; the plateau is flat within reading uncertainty). Fig. 2b independently gives +59 % at +0.8 mA. Calculation: 0.7 mA / (300 nm x 4 nm = 1.2e-15 m^2) = 5.8e11 A/m^2, as stated; the plateau spans about 7.1e11 to 9.2e11 A/m^2.

**Literature.** None needed.

**Alternatives.** A different device or sweep could give 51 % at 0.7 mA, but the paper presents Fig. 2c as the source and mentions no other.

**Standard practice.** P-6 fails.

**Strongest reading.** The plotted maximum is about 66-68 %, reached on a plateau from about 0.85 to 1.10 mA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: Fig. 2b
- **Would settle it:** which data set the 51 % and 0.7 mA values come from.
- **Summary:** Figs. 2b and 2c exceed 51 %; the plotted plateau is near 67 % at 0.85-1.10 mA.

### B-05: Turnover attributed to nonlinear damping

**Claim (verbatim).** "At a critical current, the nonlocal signal begins to decrease despite increasing anti-damping torque, suggesting that additional nonlinear damping and magnon-magnon scattering processes limit the magnon population." (p. 5-6)

**Internal evidence.** Only Fig. 2c. Calculation from values read off Fig. 2b: the current-even part, (V(+I)+V(-I))/2 - V(0), at 180 deg is about 0.10, 0.18, 0.40, 0.67 uV at 0.2, 0.4, 0.6, 0.8 mA. At the equivalent angles 0 and 360 deg it is 0.43 and 0.33 uV at 0.8 mA, about 0.2 uV at 0.6 mA and consistent with zero at 0.4 mA. The zero-current value itself differs by up to 0.3 uV between 0, 180 and 360 deg, so the size is uncertain: at 0.8 mA it is about 12-24 % of the zero-current signal, against an odd part of about 35 % (180 deg). It is positive at all three angles at 0.6 and 0.8 mA.

**Literature.** Established for extended YIG films [C-008]: saturation from magnon-magnon scattering near compensation, then a collapse when the current-carrying electrode is heated towards the Curie temperature. That regime needs far more heating than estimated here, and the geometry differs. Separating spin Hall and thermal terms is standard practice [C-004].

**Alternatives.** Speculation (not measured): Joule heating of the gate changes magnetization, magnon population and conductivity and could contribute to the turnover. Calculation on assumed values (Pt resistivity 30-60 uOhm cm, substrate conductivity 15-25 W/mK; Topic 2 of the methods file): about 20-65 K at 1 mA. The current-even part is compatible with heating but does not prove it: a response that is nonlinear in spin-orbit torque alone also has one. Illustration, assuming V proportional to 1/(1 - I/Ic): matching +59 % at +0.8 mA gives an even part of 16 % at 0.8 mA. Nothing in the paper separates these.

**Standard practice.** P-3 and P-8 not met.

**Strongest reading.** Something that grows with current outweighs the SOT gain above about 1.1 mA; whether it is nonlinear magnon loss, heating or both is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-008; C-004
- **Would settle it:** odd/even separation and a gate-temperature measurement (Pt resistance) up to 1.25 mA.
- **Summary:** Heating is neither measured nor discussed, so the attribution is not isolated.

### B-06: Meaning of γ = 180°

**Claim (verbatim).** "as a function of dc gate current for (γ = 180◦ ), where the spin accumulation is parallel to the magnetization." (Fig. 2c caption)

**Internal evidence.** Fig. 1b and 2b define γ as the angle between spin polarization and magnetization, so 180 deg is antiparallel by that definition. The text refers polarization to the source while the caption refers to the gate accumulation, which reverses with dc sign.

**Literature.** None needed.

**Alternatives.** The caption may mean the gate accumulation for positive dc; it does not say so.

**Standard practice.** P-6.

**Strongest reading.** At γ = 180 deg and positive gate current the gate accumulation is presumably parallel to M.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b caption; Fig. 2c caption
- **Would settle it:** a stated sign convention for the gate accumulation.
- **Summary:** Caption conflicts with the paper's own definition of γ.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
