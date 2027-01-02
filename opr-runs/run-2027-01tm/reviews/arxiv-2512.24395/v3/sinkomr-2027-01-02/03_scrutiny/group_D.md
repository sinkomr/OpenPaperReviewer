# Phase 3: Group D, Nonlinear Hall measurements

### D-01: Second-harmonic Hall signal

**Claim (verbatim).** "The measured 𝑉𝑉⊥2ω displayed no frequency dependence up to 1800 Hz (Supplementary Fig. 5) and scaled quadratically with the applied current Iω in the current range below 5 mA at 2 K" (Sec. III B, p. 14; Fig. 4; S. Fig. 5)

**Internal evidence.** Fig. 4 shows a transverse 2f voltage up to 0.66 µV at 10 mA, quadratic below about 5 mA and sublinear against the quadratic above. S. Fig. 5 is flat from about 40 to 1800 Hz. Sample E (S. Fig. 6) shows a signal 5 times smaller. The paper's wording for this claim is matched by the figures.

**Literature.** Nonlinear Hall signals of this kind are reported in BaMnSb2 [C-005] and WTe2 [C-008].

**Alternatives.** Extrinsic sources of a 2f voltage are judged under D-07.

**Standard practice.** Frequency independence and replication are present (P-13). (P-11, P-14)

**Strongest reading.** As stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, S. Figs. 5, 6, 10
- **Summary:** A transverse second-harmonic voltage is seen in two devices, quadratic at low current.

### D-02: Sign reversal

**Check.** Fig. 4a shows the expected sign change. Swapping the Hall probes flips the sign of any transverse voltage, so the test does not separate intrinsic from contact or thermal sources.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The two configurations are mirror images within noise.

### D-03: Nonlinear Hall angle

**Check.** arctan(0.66/0.19) = 73.9 degrees at 10 mA. The angle depends on current, since V_par is near zero below 7 mA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** arctan(0.66/0.19) = 74 degrees at 10 mA.

### D-04: Longitudinal signal as geometric mixing

**Claim (verbatim).** "This deviation can be attributed to a small longitudinal second-harmonic signal caused by geometric mixing, as seen in Fig. 4(a)" (Sec. III B, p. 15)

**Internal evidence.** V_par(2f) scatters about zero, slightly positive, up to about 7 mA while V_perp is already 0.4 µV, then steps to negative values of 0.05-0.19 µV (Fig. 4a).

**Literature.** Ref. [45] was not opened; it is not needed for the test below.

**Alternatives.** Geometric mixing is a fixed fraction of V_perp at every current. A step suggests a change in contacts, instrument range or another source.

**Standard practice.** Show V_par on both lead configurations and repeat the sweep (P-14). (P-5, P-14)

**Strongest reading.** A longitudinal component appears only at high current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Repeat the sweep in both directions and configurations through 7 mA.
- **Summary:** V_par is near zero to 7 mA then jumps negative; mixing would scale with V_perp.

### D-05: Deviation not due to heating

**Claim (verbatim).** "This cannot be attributable to the heating effect in the sample, since the first harmonic signal measurements (inset to Fig. 4b) are linear; the resistance remains unchanged up to 10mA input current." (Sec. III B, p. 16)

**Internal evidence.** The inset shows V(f) linear to 10 mA. Fig. 4b shows the 2f signal at 5 mA falling from about 0.22 to 0.09 µV between 2 and 10 K.

**Literature.** No source needed.

**Alternatives.** Resistivity below 10 K is flat (S. Fig. 2a for crystals A and C; S. Fig. 9a for the device), so warming of several kelvin at 10 mA would not bend V(f), yet would lower V_perp(2f) as seen between 2 and 10 K. Heating is therefore a live explanation of the sublinearity. S. Fig. 9a shows V_perp(2f) nearly unchanged at low temperature, which conflicts with Fig. 4b and leaves the size of the effect uncertain.

**Standard practice.** A local thermometer or a current sweep at several bath temperatures and exchange-gas conditions (P-19). (P-5, P-19)

**Strongest reading.** Heating is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, S. Figs. 2a, 9a
- **Would settle it:** Sweeps at intermediate temperatures with a thermometer on the device.
- **Summary:** Resistance is almost temperature independent at low T, so a linear 1f voltage cannot detect heating.

### D-06: Quartic term as higher-order response

**Claim (verbatim).** "This fourth order term can be associated with high-order nonlinear response [50,51]." (Sec. III B, p. 16; Fig. 4b)

**Internal evidence.** A two-term fit reproduces the 2 K curve.

**Literature.** Refs. [50] and [51] were not opened; [51] is not in the reference list.

**Alternatives.** Heating (D-05) gives the same sublinear curve, and any smooth even deviation is fitted by a quartic term.

**Standard practice.** A size estimate of the predicted term would be needed. (P-5)

**Strongest reading.** The data deviate from a quadratic above 5 mA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4b
- **Would settle it:** Show that the deviation survives a heating control and matches a predicted size.
- **Summary:** Fitting a fourth-order term does not identify it while heating is open.

### D-07: Intrinsic Berry-curvature-dipole contribution

**Claim (verbatim).** "Additionally, we identified an intrinsic contribution to the NLHE, indicating that the Dirac bands exhibit a Berry curvature dipole." (Sec. IV, p. 18; Sec. III B, p. 15)

**Internal evidence.** Offered: quadratic and frequency-independent V_perp, 74 degree angle, linear two-probe DC I-V, two devices, and scaling. The two-probe voltages are tens to hundreds of mV (S. Fig. 7); a 0.2 µV second harmonic is about one part in 10^6, which linearity by eye cannot bound. The thermoelectric argument assumes that a thermal voltage must be longitudinal; unequal contacts also give a transverse one. The scaling does not isolate a constant term (D-09). The supplementary note says skew and side-jump scattering cannot be fully ruled out; the main text does not carry that caveat, and contact or thermal sources are treated as excluded.

**Literature.** Symmetry allows a dipole normal to the polar axis [C-006]. WTe2 work fits E_perp/E^2 = xi sigma^2 + eta and reads a small eta as dominance of scattering terms [C-008].

**Alternatives.** Contact rectification, thermoelectric voltages, skew scattering and side jump. No measurement with current along the other in-plane direction or along the polar axis is shown, which is the most direct symmetry control (P-4).

**Standard practice.** Angular or crystal-axis dependence, contact permutation and scaling are usual (P-19, P-20). (P-4, P-5, P-19, P-20)

**Authors' best reply.** The nonzero intercept of S. Fig. 9b is the intrinsic term. It comes from a straight line the data do not follow, and side jump and skew scattering also enter such coefficients [C-007].

**Strongest reading.** A second-order transverse response compatible with a Berry curvature dipole, with extrinsic and artefactual parts not separated.

Headline; the narrower statement about an allowed second-order signal stands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, S. Figs. 7, 9; C-008; C-006
- **Would settle it:** Current-direction dependence relative to the polar axis on a single-domain device, with scaling fit.
- **Summary:** A symmetry-allowed transverse 2f signal is shown; its intrinsic part is not isolated.

### D-08: Reproduction in sample E

**Check.** S. Fig. 6a,b show a noisy but quadratic and frequency-independent signal. Its temperature dependence (inset) falls to about zero between 70 and 200 K, unlike the device of Fig. 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S. Fig. 6
- **Summary:** Sample E shows a quadratic transverse 2f signal at 10 K, five times smaller.

### D-09: Scaling with conductivity

**Claim (verbatim).** "is approximately proportional to longitudinal conductivity σxx (see Supplementary" (Sec. III B, p. 15; S. Fig. 9)

**Internal evidence.** S. Fig. 9c fits sigma2 = -9.6 + 3.7e-4 sigma (S/V against S/m) over values 3 to 23 S/V: the line does not pass through the origin. Between the ends sigma rises 2.65 times and sigma2 about 7 times, close to sigma^2 (my estimate from read values). Equivalently E_perp/E^2 in S. Fig. 9b rises from 0.30 to 0.86 (10^-9 m/V). A dipole term with constant relaxation-time scaling would make E_perp/E^2 constant. The supplement reads the curvature of 9b as ruling out a dominant skew term and reads 9c as linear, allowing a minor skew part. A straight line with this intercept is not proportionality.

**Literature.** The scaling law E_perp/E^2 = xi sigma^2 + eta, and more general disorder forms, assign sigma-dependent terms to scattering [C-008] [C-007]. Here the fitted intercept 0.27 is about a third of the largest value.

**Alternatives.** A temperature-dependent dipole, mixed scattering sources, or changing contacts could all give the curvature; a non-linear plot does not show the intrinsic term dominates.

**Standard practice.** Vary disorder or thickness to separate terms (P-20). (P-20)

**Strongest reading.** The responsivity depends strongly on conductivity; it is not proportional behaviour.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S. Fig. 9b,c; C-008; C-007
- **Would settle it:** Fit the general scaling law with disorder varied independently of temperature.
- **Summary:** The fits have a large intercept, and E_perp/E^2 varies nearly threefold with conductivity.

### D-10: Formula for the nonlinear conductivity

**Claim (verbatim).** "In supplementary Fig. 9c, we also plot the 3D nonlinear Hall conductivity" (Supplementary note on NLHE origin; S. Fig. 9c)

**Internal evidence.** The supplement prints sigma2 = (V_perp I^2 l^3)/(V_par w^2 d)^2. From J = sigma2 E_par^2 one gets sigma2 = I V_perp l^3/(V_par^3 w^2 d); the printed form has other units. Also sigma2/sigma should equal E_perp/E_par^2: 3/34000 = 9e-5 m/V from panel 9c against 3e-10 m/V in panel 9b. With V_perp = 0.18 µV and V_par = 0.73 mV (S. Fig. 9a), 3e-10 m/V needs l^2/w near 1 nm, impossible for a millimetre device.

**Literature.** None needed: dimensional analysis.

**Alternatives.** A unit or prefactor slip in one panel is the ordinary explanation.

**Standard practice.** State l, w, d and check units (P-10). (P-10)

**Strongest reading.** The shapes of 9b and 9c agree with each other; absolute values and the formula do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: supplementary note; S. Fig. 9b,c
- **Would settle it:** Give device dimensions and recompute both panels.
- **Summary:** The printed formula has wrong units, and panels 9b and 9c differ in scale by about 3e5.

### D-11: Value at 2 K

**Check.** S. Fig. 9a is taken at 5 mA and shows about 0.18 µV at its lowest point, with flat stretches; 0.6-0.66 µV is Fig. 4a at 10 mA. At 10 K it gives about 0.18 µV against about 0.09 µV in Fig. 4b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S. Fig. 9a, Fig. 4
- **Would settle it:** State current and sample for S. Fig. 9a.
- **Summary:** S. Fig. 9a is at 5 mA and reaches about 0.2 µV with plateaus; 0.6 µV is the 10 mA value.

### D-12: Signal at 300 K

**Check.** S. Fig. 10 shows a noisy rise to about 0.2 µV at 10 mA for 17, 77 and 177 Hz. The sample is not named; sample E shows near zero at intermediate temperature (S. Fig. 6b inset).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S. Fig. 10
- **Summary:** About 0.2 µV at 10 mA at three frequencies.

### D-13: Magnetic order plays no role

**Claim (verbatim).** "the nonlinear Hall response shows no anomaly across 𝑇𝑇𝑁𝑁 and the NLHE varies smoothly through 𝑇𝑇𝑁𝑁, confirming that the magnetic order does not play a role" (Sec. III B, p. 16)

**Internal evidence.** S. Fig. 9a ends near 290-300 K, TN is about 288 K, and the raw trace has noise of order 0.05 µV on a signal near 0.07 µV, shown with averaging.

**Literature.** Ref. [26] treats BaMnSb2 as time-reversal symmetric as an approximation [C-005].

**Alternatives.** A small anomaly would be hidden by noise and smoothing.

**Standard practice.** Measure well above TN with lower noise (P-14). (P-14)

**Strongest reading.** No anomaly is resolved; that does not confirm absence of a magnetic contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S. Fig. 9a
- **Would settle it:** Low-noise sweep well above TN.
- **Summary:** Data end near TN with noise near half the signal; nothing is tested across it.

### D-14: Suppression by domains

**Claim (verbatim).** "It is important to highlight that the NLHE of BaMnBi2 is significantly suppressed by the presence of 90° and 180° domains." (Sec. III B, p. 17)

**Internal evidence.** Fig. 1c and S. Fig. 8 show many twins in a crystal and in device D.

**Literature.** For a dipole fixed normal to the polar axis, current along the polar axis gives no signal [C-006], and antiparallel domains cancel.

**Alternatives.** The net signal depends on the imbalance of polar domains, which is not measured. 90-degree domains with current perpendicular to their polar axis still contribute; only those with current along it do not.

**Standard practice.** A single-domain device would give the unsuppressed value. (P-5)

**Strongest reading.** Cancellation is expected; how large it is remains unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: S. Fig. 8
- **Would settle it:** Compare with a single-domain microdevice.
- **Summary:** Symmetry implies partial cancellation; the size of the suppression is not measured.

### D-15: Domain size

**Check.** Against the 200 µm bar, stripes are about 10-40 µm wide and several hundred µm long. "Width" fits the figure; "length" does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Say widths.
- **Summary:** The stripe widths are tens of micrometres; lengths are hundreds.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
