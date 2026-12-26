# Group D: Transport and field calibration

No outside source was opened for this group; checks are on the paper's own figures, Table 1 and equations (recomputed by me). Figure readings carry the uncertainty stated.

### D-01: No granular anisotropy in the magnetotransport

**Claim (verbatim).** "there is no evidenceof granular anisotropy in the magneto transportR dc" (p. 21)

**Internal evidence.** Figs 14 and 15 show R(T) of Cu20wt%Nb at theta = 0, 45 and 90 deg with the onset at 8.2 K in each ("Não muda para θ = 45°: Tc = 8.2 K"). The onset at zero field is a poor test of anisotropy, because it is set by the Nb itself. The field-dependent broadening is the sensitive part, and the three angles use different field lists (to 10 kOe, 8 kOe and 3 kOe) with no overlay. Where fields coincide the curves are alike within my reading: at about 8 kOe R(2 K) is about 7.5e-5 ohm at both 0 and 45 deg; at 3 kOe about 5e-5 ohm for both 45 and 90 deg (all +/-0.5e-5). The text calls the values "normalized" (p. 21) while the axes read ohm. The field is the nominal field (the Hall calibration of p. 20 is not said to apply here).

**Literature.** None needed.

**Alternatives.** A strip with a field applied at different angles has a different demagnetisation factor, so isotropy of R(T,H) at equal nominal field is not expected for a polycrystal either.

**Standard practice.** Overlay of the angular curves at equal fields, with the demagnetisation correction (P-6, P-17).

**Strongest reading.** The resistive onset does not depend on angle, and R(T) at about 3 and 8 kOe is similar at the angles compared; a quantitative anisotropy test is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 14-15, p. 21
- **Would settle it:** R(T) at equal fields for several angles on one plot, or the angular dependence of the field at fixed R/Rn.
- **Summary:** the zero-field onset is angle independent; field-dependent curves are similar where comparable but not compared.

### D-02: "we found values close to rho = 1e-24 ohm cm"

**Claim (verbatim).** "Also, we found values close to … for the resistivity." (Conclusion, p. 34; Eqs. 19-20, p. 21)

**Internal evidence.** On p. 21 the value is introduced as what superconductors have "if the resistivity is not exactly zero ... see for example information on these values ... in the references [36] [40]": a literature figure, not a measurement. The measurement cannot resolve it: the resistance floor in Figs 14-15 is of order 1e-6 ohm, about 17 orders above 5e-24 ohm. Eq. 20 with the printed numbers is also wrong: 1e-24 ohm cm x 0.20 cm / (0.01 cm x 0.40 cm) = 5e-23 ohm, not 5e-24; and the geometry is inconsistent with Table 1 (length 0.40, width 0.20, thickness 0.01 cm would give L = 0.40 cm and A = 0.20 x 0.01 cm^2, i.e. 2e-22 ohm).

**Literature.** Not opened ([36], [40]).

**Alternatives.** Not applicable.

**Standard practice.** A measured resistivity is stated with its detection limit (P-3, P-14).

**Strongest reading.** Below Tc the measured resistance in Figs 14-15 is indistinguishable from zero at the 1e-6 ohm level; no resistivity of 1e-24 ohm cm was measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 21 ("see for example ... references [36] [40]"); Figs 14-15; Table 1
- **Would settle it:** the statement reworded as a literature value; the detection limit of the measurement.
- **Summary:** a literature value is reported as a finding, and the example calculation contains an arithmetic and geometry error.

### D-03: Maxwell mixing rule and the "Debye cubic" explanation

**Claim (verbatim).** "The explanation for this is that in normal metals such as Cu and other metals, the dependence of the resistance (resistivity) with temperature, for temperature values considered low, is cubic as suggested by Debbye's theory [43]" (pp. 21-23, Eqs. 21-26)

**Internal evidence.** The paper compares two quantities from different regimes: the superconducting-state resistivity (about 1e-24 ohm cm, literature) and a normal-state estimate at Tc, 8.48e-10 ohm cm from rho_Cu(1 - 3f) with rho_Nb = 0 (Eq. 25). It then explains the mismatch by a T^3 law for Cu. That does not bear on the difference: zero resistance below Tc is a superconducting property. Further: (i) Eq. 25 is a first-order expansion; the Maxwell relation with rho_Nb = 0 gives rho_Cu(1 - f)/(1 + 2f) = 0.57 rho_Cu, i.e. 1.2e-9 ohm cm; (ii) f is a weight fraction used as volume fraction; (iii) the phonon term of Cu goes as T^5 (recalled), not T^3. The comparison the data call for is absent: the normal-state R of about 1.56e-4 ohm in Figs 14-15 on a 0.40 x 0.20 x 0.01 cm strip gives rho = R A/L = 1.56e-4 x 0.002/0.40 = 7.8e-7 ohm cm at the largest possible tap spacing, about 900 times the 8.5e-10 ohm cm expected. This holds for four-terminal contacts; the contact scheme is not stated.

**Alternatives.** Two-terminal contacts or poor intergranular contacts.

**Standard practice.** Normal-state resistivity from R and geometry is a basic sample check (P-14, P-5).

**Strongest reading.** The explanation does not account for the difference it points to; the measured normal-state resistance is hundreds of times the paper's own estimate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 21-26; Figs 14-15 (R about 1.56e-4 ohm); Table 1
- **Would settle it:** contact scheme, tap spacing and normal-state resistivity from R(T) at 10 K.
- **Summary:** the mismatch explained is between different regimes, and the measured resistance is about 900 times the paper's own estimate.

### D-04: Critical current densities of 406 and 152.5 A/cm^2

**Claim (verbatim).** "we used the data on the figures 17 and 18 tofind the value of the critical current density for the two samples" (p. 24; Jc approx 406 A/cm^2 at 2 K for Cu20wt%Nb, approx 152.5 A/cm^2 at 4 K for Cu10wt%Nb)

**Internal evidence.** Figs 17 and 18 are 4 K data for Cu20wt%Nb only; the 2 K data are in Fig 16; there is no I(V) for Cu10wt%Nb in the paper, so the 152.5 A/cm^2 has no data behind it. For Cu20wt%Nb the strip cross-section is 0.20 x 0.01 = 2e-3 cm^2 (Table 1), so 406 A/cm^2 implies Ic = 0.81 A. Fig 16 (2 K) shows the lowest-field curves leaving zero near 0.17 to 0.19 A, i.e. 85 to 95 A/cm^2; Fig 18 (4 K, 0 Oe) shows about 0.16 A (80 A/cm^2), matching the text's Ic(0) = 156 mA (pp. 30, 32). Fig 17 shows onsets near 35 to 40 mA at 4 K (about 20 A/cm^2) and no field dependence from 1.9 to 20 Oe, contradicting Fig 18 (4 K), where the onset falls from 0.16 to about 0.10 A over 0 to 16 Oe. Fig 17 (right) has a baseline offset near 0.5e-6 V, above the 1e-7 V criterion; no tap spacing is given.

**Literature.** None opened.

**Alternatives.** A smaller effective cross-section would raise J; the paper does not state it.

**Standard practice.** Ic by an electric-field criterion with tap spacing; Jc with the stated cross-section (P-25, P-3, P-16).

**Strongest reading.** At 2 and 4 K the Ic of the Cu20wt%Nb strip is 0.16 to 0.19 A (about 80 to 95 A/cm^2); Fig 17 disagrees with Fig 18 for the same conditions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 16-18; Table 1; p. 24; pp. 30, 32 (Ic(0) = 156 mA)
- **Would settle it:** the cross-section used, the voltage-tap spacing and the Cu10wt%Nb I(V) data.
- **Summary:** the quoted Jc is four to five times above what the figures and stated geometry give, and Cu10wt%Nb has no data.

### D-05: Hall-sensor calibration of the applied field

**Claim (verbatim).** "A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm3) was used to calibrate the magnetic field actually applied to the sample." (Abstract, p. 1; p. 20)

**Internal evidence.** The only data given are two residual-field readings (0.19 and 0.23 Oe), their mean (0.21 Oe) and the instruction to subtract it. Calibration data, the sensor type, its excitation current, its sensitivity, its resolution and its calibration reference are "elsewhere or at the supplementary material" (p. 20): not supplied. The sensor is "connected in series" with the sample (p. 24), so up to 0.16 to 0.2 A passes through a conductor of 0.2 mm x 0.01 mm cross-section (about 8e3 A/cm^2); how the Hall voltage is read while the sample current is swept, and whether the sensor's response and the field change with that current, is not stated. The field matters at the 1 to 20 Oe level for the oscillation claim, where a systematic error of a few Oe changes the apparent period. The arXiv listing gives the sensor size in micrometres, the PDF in millimetres.

**Literature.** Not opened. The residual field of a PPMS magnet after a high-field excursion is known to be of order several Oe to tens of Oe (recalled from instrument documentation, unverified); 0.21 Oe would then be exceptional and needs its calibration shown.

**Alternatives.** Not applicable.

**Standard practice.** Field calibration against a reference, with uncertainty, documented at the field level used (P-5, P-28).

**Strongest reading.** A Hall sensor on the puck was used and two residual-field readings are quoted; the accuracy of the applied field at 1 to 20 Oe cannot be judged.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 20 (calibration data not supplied); p. 24 (sensor in series with the sample)
- **Would settle it:** the calibration data, sensor specification and a field measurement during current sweeps.
- **Summary:** the evidence for the field calibration is in material that was not supplied.

### D-06: Transport "to 90 kOe"

**Claim (verbatim).** "Transport properties, including magnetoresistance, V(I) curves and the critical current Ic(H,T), were measured at fields up to 90 kOe." (Abstract, p. 1)

**Check.** The PPMS maximum field is 90 kOe (Conclusion, p. 33). The data shown reach 10 kOe (R(T), Fig 14) and, for V(I) and Ic, field labels of 5 to 200 Oe (Fig 16) and 0 to 86 Oe (Figs 17-18). The abstract describes the capability, not the data shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 14-18
- **Would settle it:** transport data above 10 kOe, or a rewording of the abstract to the range shown.
- **Summary:** transport data shown reach 10 kOe (R) and about 200 Oe (V(I)).

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05 (for E-01, E-02)
- Registry changes made in this phase: none
