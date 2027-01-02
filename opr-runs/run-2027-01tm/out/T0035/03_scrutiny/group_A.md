# Group A: device, model and static transmission

### A-01: device description

**Check.** Fig. 1 and Supplementary I describe one three-port disk with three wire-loop inductors; the same architecture is described in Ref. 5 [C-001]. No second device is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The description agrees with Fig. 1, Supplementary I and the cited device paper.

### A-02: source of the dispersion relation

**Claim (verbatim).** "The EMP resonance frequency depends on the chiral edge-mode dispersion and can be written as19" (Sec. II, Eq. 1)

**Internal evidence.** Eq. (1) has the usual logarithmic edge-magnetoplasmon form with a drift term. It is not used quantitatively anywhere in the paper.

**Literature.** Ref. 19 (Hatano and Nelson) is about localization in a non-Hermitian lattice model and contains no plasmon dispersion [C-004]. Ref. 5 writes the same expression [C-001]; the paper's Ref. 3 studies edge-magnetoplasmon dispersion [C-008].

**Alternatives.** Not applicable.

**Standard practice.** The equation should cite its source (P-13).

**Strongest reading.** The expression is a standard form; the citation attached to it is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Replace Ref. 19 with the intended edge-magnetoplasmon reference.
- **Summary:** The formula is standard but Ref. 19 does not contain it.

### A-03: nonreciprocal contrast

**Check.** Fig. 2(f) shows a narrow peak of |S31| − |S32| of about 54 ± 2 dB near 647 ± 4 MHz at −68 dBm, and a second feature of about 23 dB near 550 MHz. The text's 642.3 MHz is the notch position in the separate pump–probe data, a few MHz lower. The peak is a few MHz wide and rests on a deep minimum of |S32| (Fig. 2e), shown for one sweep.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2 shows a contrast above 50 dB near the stated frequency.

### A-04: interference with a parasitic path

**Check.** The paper asserts this and cites Ref. 5, which compares the device with and without inductors and describes interference between the plasmon path and a capacitive path [C-001]. The paper's own data do not test it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established for this architecture in the cited device paper.

### A-05: fitted coupling strength

**Claim (verbatim).** "The fit yields g f = 39.66 ± 1.18 MHz." (Sec. III, Fig. 3)

**Internal evidence.** Fig. 3 shows two loci on |S31| − |S32| that Eq. (2) follows well. The extraction method is not given (P-2). The loci coincide with the two nonreciprocity maxima, which sit at minima of |S32| (Fig. 2e: near 550 and 646 MHz). |S31| (Fig. 2d) is a single broad resonance with no feature splitting into two branches, and |S32| peaks between the two notches. So the fitted points are not shown to be eigenfrequencies of the coupled system: a transmission zero made by interference need not sit at a pole. Minimum splitting read from Fig. 3 is about 80 MHz, equal to 2 g f = 79.3 MHz. But the upper branch has points only from about −82 dBm upward: none lies below P0 = −82.8 dBm, so the turn of the avoided crossing and the minimum splitting are not observed on both sides; the dashed curve extrapolates there.

**Literature.** Ref. 5, same architecture, fits g/2π = 5.3 to 6.9 MHz with linewidths of a few MHz, at about 10 mK and near 544 MHz, with a different (four-mode) model [C-001]. The paper does not mention or explain the factor of about 6 to 7.5.

**Alternatives.** Notch positions that move with power because the phase of the plasmon path changes, as Ref. 5 proposes, without two hybridized modes: not excluded.

**Standard practice.** Fit complex S31 and S32 to one model, extracting poles and linewidths (P-6, P-20).

**Strongest reading.** Eq. (2) with g f ≈ 40 MHz describes how the positions of the two nonreciprocity features vary with power. That this number is the LC–plasmon coupling is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d)–(f), 3; C-001
- **Would settle it:** A simultaneous complex fit of S31 and S32 that returns the poles, with the branch-extraction rule stated.
- **Summary:** The number describes the motion of nonreciprocity features, not demonstrably a mode coupling.

### A-06: strong coupling

**Claim (verbatim).** "the system reaches the strong LC-EMP coupling regime, implying a strong coupling between the microwave photon and the edge magnetoplasmons." (Supp. II)

**Internal evidence.** Recomputed from the paper's inputs: linewidths 550/24 = 22.9 and 550/13 = 42.3 MHz; threshold (22.9 + 42.3)/4 = 16.3 MHz; C = 4 × 39.66² / (22.9 × 42.3) = 6.5 (stated "≈ 6"); at 604.8 MHz, where the fit crosses, C = 5.4. The arithmetic holds. The inputs are the weak point: Q_LC = 24 and Q_EMP = 13 are given without measurement, fit or source (P-3, P-4), and g f inherits the problem in A-05.

**Literature.** The criterion g > (κ_LC + κ_EMP)/4 and the cooperativity are standard [C-007]. Ref. 5 quotes Q = 21 for the inductor-coupled device, close to Q_LC, but a much smaller coupling [C-001].

**Alternatives.** Two nonreciprocity features from interference of one broad resonance with a parasitic path would give an apparent splitting without strong coupling. Nothing shown excludes this: no trace shows two resolved transmission resonances.

**Standard practice.** Strong coupling is normally shown by two resolved resonances in transmission or reflection, with independently measured linewidths of the uncoupled modes.

**Strongest reading.** The device shows two power-dependent nonreciprocal features whose separation exceeds the assumed linewidths; a hybrid-mode interpretation is consistent with this but not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; Supp. II; C-001
- **Would settle it:** Poles from a complex fit, and Q values measured on the uncoupled LC and plasmon resonators.
- **Summary:** Arithmetic holds, but the linewidths are unsourced and the splitting is read from a contrast map.

### A-07: coupling falls with temperature

**Claim (verbatim).** "We observed that the LC–EMP coupling strength decreases with increasing temperature." (Supp. III)

**Internal evidence.** Three fits: 39.66 ± 1.18 (~50 mK), 30.92 ± 1.11 (58 mK), 21.43 ± 0.10 MHz (260 mK). The first two differ by 22% for a nominal 8 mK step. The 58 mK splitting (Fig. S1b) scatters by several MHz, and no repeat sweep, cooldown history or temperature uncertainty is given (P-11, P-14).

**Literature.** No reference is cited for the trend.

**Alternatives.** Drift between sweeps, or a change in probe conditions: not excluded.

**Standard practice.** Repeated sweeps at a temperature before and after changing it.

**Strongest reading.** The fitted parameter was smaller at 260 mK than in either low-temperature sweep.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. III, Figs. 3, S1, S2
- **Would settle it:** Repeated sweeps at 50, 58 and 260 mK showing the reproducibility of g f.
- **Summary:** Three unrepeated fits; the 50 to 58 mK drop is large and unexplained.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
