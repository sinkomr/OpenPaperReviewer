# Group D: Hall transport

### D-01: AHE saturates above 10 kOe

**Check.** Fig. 3e: knee near 8-10 kOe at all T, matching M(H).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Fig. 3e shows it at all temperatures.

### D-02: Anomalous Hall resistivity values

**Claim (verbatim).** "is found to be 0.72 μΩ-cm at 5 K and decreases to 0.58 μΩ-cm at 300 K" (Sec. 2.4, Fig. 3f)

**Internal evidence.** Read at 300 dpi: 0.703 +/- 0.002 (5 K), 0.596 +/- 0.002 (300 K). Sigma values in Fig. 4b reproduce from the plotted numbers.

**Literature.** None.

**Alternatives.** Text values from an earlier analysis pass.

**Standard practice.** Tabulate the values.

**Strongest reading.** About 0.70 falling to 0.60 uOhm cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Would settle it:** A table of rho_AHE(T).
- **Summary:** Fig. 3f plots about 0.703 and 0.596, not 0.72 and 0.58.

### D-03: Monotonic decrease

**Check.** Fig. 3f: 0.688 (50 K) to 0.712 (75 K), and 0.675 (125-150 K region) to 0.688. The overall trend is a decrease.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3f
- **Summary:** The plotted points rise between 50 and 75 K and between 150 and 175 K.

### D-04: Holes are majority carriers

**Claim (verbatim).** "a positive slope of 𝑅0 indicates that holes are the majority charge carriers in the present system" (Sec. 2.4, Fig. 3f inset)

**Internal evidence.** R0 = 6e-5 uOhm cm/Oe (inset, mid value) would raise rho_xy by 2.4 uOhm cm between 10 and 50 kOe; Fig. 3e shows about 0.05-0.07, i.e. about 1.5e-6 uOhm cm/Oe, 40 times less. The inset scatters from 2.5 to 12 (x1e-5). M also rises several per cent over this range (Fig. 2b), which alone adds about 0.04 uOhm cm. The text speaks of a positive slope of R0 where the sign of R0 is meant.

**Literature.** Not needed.

**Alternatives.** High-field susceptibility feeding the anomalous term accounts for most of the slope; multiband compensation makes the sign ambiguous.

**Standard practice.** Subtract R_AHE x 4 pi M(H) point by point before fitting R0.

**Strongest reading.** The high-field slope of rho_xy is small and positive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Fig. 3f inset
- **Would settle it:** Fit rho_xy = R0 B + R_s 4 pi M(H) with M(H) from the same sample and give the inset units.
- **Summary:** The plotted R0 is far larger than the high-field slopes allow, and a single-band reading is not justified.

### D-05: R_AHE values and temperature dependence

**Claim (verbatim).** "which increases with an increase in temperature (Figure 4a)." (Sec. 2.4, Fig. 4a)

**Internal evidence.** With Msp = 69.8 emu/g and an assumed density 6-8 g/cm^3 (not given), 4 pi M = 5.3-7.0 kG, so R = 0.703/(4 pi M) = (1.0-1.3)e-4 uOhm cm/Oe. Fig. 4a gives 14.6e-4, which equals rho/M with M about 480 emu/cm^3, i.e. without the 4 pi.

**Literature.** None.

**Alternatives.** M in another unit or omission of 4 pi.

**Standard practice.** State density and units.

**Strongest reading.** rho_AHE/Msp rises about 12 % from 5 to 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 2b inset
- **Would settle it:** State the density and the computation.
- **Summary:** The rise with temperature follows from the data, but the magnitude is about 4 pi times what the stated relation gives.

### D-06: AHC from measured resistivity

**Check.** 0.703e-6/(29.3e-6)^2 = 819 S/cm. This follows from the reported data; the absolute scale stands or falls with the resistivity (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Fig. 3a, Fig. 3f, Fig. 4b
- **Summary:** Eq. 4 with the plotted inputs gives 819 S/cm; its absolute scale depends on C-02.

### D-07: AHC after EEI correction

**Claim (verbatim).** "and increases to 972 S cm-1 after correcting EEI contribution, highlighting the significant influence of quantum correction" (Sec. 2.4, Fig. 4b)

**Internal evidence.** 0.703/26.8^2 gives 979 S/cm (Fig. 4b about 985; text 972). The result follows the chosen zero of the correction (C-08): 0.703/29.8^2 = 791 S/cm with Eq. 1 as written, 0.703/26.3^2 = 1017 with the zero at 300 K, against 819 measured.

**Literature.** Theory finds no interaction correction to the anomalous Hall conductivity [C-002]; on that result the measured sigma_AH needs no correction, and changing rho_xx alone in Eq. 4 does not follow. The paper's cited experiments on Co2FeSi instead find no correction to the anomalous Hall resistivity, which supports leaving rho_xy unchanged while correcting rho_xx [C-003, C-004]. Theory has also predicted a weak Cooper-channel temperature dependence [C-015].

**Alternatives.** The authors can reply that they follow [16] and [35]. That answers leaving rho_xy unchanged, not the unstated zero of the correction or the disagreement with theory.

**Standard practice.** Use the measured tensor for conductivities (P-18).

**Strongest reading.** sigma_AH(5 K) = 820 S/cm from the measured data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Eq. 4, Fig. 3c; C-002; C-004
- **Would settle it:** Recompute from measured rho_xx and rho_xy.
- **Summary:** 972 S/cm depends on where the resistivity correction is set to zero and on a disputed treatment; the measured data give 820.

### D-08: Headline AHC 920 S/cm

**Claim (verbatim).** "The anomalous Hall conductivity and anomalous Hall angle are 920 S cm-1 and 2.6%, respectively, at 5 K" (Abstract)

**Internal evidence.** The text and Fig. 4b give 820 (raw) and 972 (corrected) S/cm; the abstract gives 920. The 2.6 % angle is the corrected value: 0.703/26.8 = 2.62 %, while the measured data give 0.703/29.3 = 2.40 %. The corrected value rests on C-08.

**Literature.** None needed.

**Alternatives.** A typographical slip for 972 or 820.

**Standard practice.** One value per quantity.

**Strongest reading.** About 820 S/cm and 2.4 % at 5 K from the measured data, subject to C-02.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. 2.4, Fig. 4b, 4c
- **Would settle it:** Replace by the measured values with uncertainties.
- **Summary:** 920 appears nowhere in the body; the measured data give 820 S/cm and 2.4 %.

### D-09: AHC above other HEAs

**Claim (verbatim).** "the AHC obtained in the present sample is significantly higher than that of other reported HEAs in the temperature range of 5 K to 300 K" (Sec. 2.4, Fig. 5)

**Internal evidence.** HEA points in Fig. 5 lie at about 70-190 S/cm.

**Literature.** CoCrFeNiGa: about 603 S/cm at 5 K and 144 at 300 K [C-006]. Ref. [6] is by its title a Heusler-alloy study [C-011]; ref. [10] is a spin Hall study of AlCrMoW [C-014].

**Alternatives.** A literature search was not exhaustive; higher values elsewhere are not excluded.

**Standard practice.** Cite AHC sources.

**Strongest reading.** Larger than the HEA values the review and the paper show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-006, C-014
- **Would settle it:** A table of compared values with sources.
- **Summary:** It exceeds the HEA points shown and CoCrFeNiGa, but the two cited sources are not AHC reports on HEAs.

### D-10: Giant Hall response

**Claim (verbatim).** "indicating a giant Hall response in HEAs" (Abstract)

**Internal evidence.** Fig. 5 shows Fe films near 1000 S/cm and MnGe and KV3Sb5 above 1e4.

**Literature.** Iron-like magnitudes are the ordinary intrinsic scale [C-001, C-009].

**Alternatives.** If the true resistivity were about 170 uOhm cm through an error in probe spacing or width, sigma_AH would be about 25 S/cm; through an error in thickness, which also scales rho_xy, about 140 S/cm (C-02).

**Standard practice.** Define the comparison.

**Strongest reading.** A sizeable AHC relative to the HEA values shown, if the resistivity is confirmed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c, Fig. 5
- **Would settle it:** Confirm rho_xx and rho_xy on a second bar.
- **Summary:** "Giant" rests on an inconsistent value and an unverified resistivity; 820 S/cm is comparable to elemental iron films.

### D-11: Anomalous Hall angle values

**Check.** Recomputed 1.87 % at 300 K (Fig. 4c about 1.88 %). The measured-data curve is not strictly monotonic below 100 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** 0.596/31.8 = 1.87 %; the trend is as shown.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-08
- Registry changes made in this phase: none
