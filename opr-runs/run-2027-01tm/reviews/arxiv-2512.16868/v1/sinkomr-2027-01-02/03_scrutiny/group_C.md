# Scrutiny, group C: Longitudinal thermal transport and Lorenz ratio

### C-01: Low-field enhancement of kappa_xx

**Claim (verbatim).** "The data is dominated by a pronounced low-ﬁeld enhancement that is strongest near Tc ≈ 8–10 K." (Results, p. 4; Fig. 3b)

**Internal evidence.** At 8 K kappa_xx falls from about 40 W/(m K) at zero field to about 9 at 12 T, with error bars near ±8 at the centre. At 10 and 12 K kappa is lower at zero field than at 6 T, and at 17-20 K it is nearly flat or rises slightly.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-1, P-11; see the close-out in 05_methods.md.

**Strongest reading.** At 7.5-8 K heat conduction is largest at low field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** Temperature points at 8.5, 9 and 9.5 K.
- **Summary:** A large zero-field enhancement appears at 8 K; at 10 K kappa instead has a low-field minimum.

### C-02: Suppression at high field

**Claim (verbatim).** "κxx (H) is suppressed at high ﬁelds as shown in Fig. 3(b)." (Results, p. 4)

**Internal evidence.** The 8 K curve drops strongly and the 7.5 K curve modestly. At 10-20 K the values at 9-11 T are equal to or above the zero-field values.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-9; see the close-out in 05_methods.md.

**Strongest reading.** Suppression at 7.5-8 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Restrict the statement to 7.5-8 K.
- **Summary:** High fields reduce kappa only near 7.5-8 K.

### C-03: Wiedemann-Franz breakdown across the transition

**Claim (verbatim).** "We observe a dramatic breakdown of the WF law across the ferrimagnetic transition, where both longitudinal and transverse Lorenz ratios, Lxx,xy = κxx,xy /(T σxx,xy ), deviate strongly from the Sommerfeld value L0 ." (Abstract)

**Internal evidence.** Lxx/L0 is about 8.6 at 8 K and 0 T, against 2.6 at 7.5 K and 1.0 at 10 K. Lxy/L0 is about 25 at 8 K and 3 T, with an error bar of about ±8. I check consistency: WF gives κ_e = L0·T/ρ = 2.44e-8 W Ω/K² × 8 K / 4.2e-8 Ω m = 4.6 W/(m K), and Fig. 3b shows about 40, so the plotted ratio follows from the data. There is no 9 K thermal point although rho was measured there.

**Literature.** Lorenz ratios above one are expected whenever neutral carriers add heat to κ; they show that total κ exceeds the electronic estimate, not that the electrons violate WF [C-001 gives the conditions under which the law applies to electrons].

**Alternatives.** Phonon or magnon heat conduction (raises κ_xx only); a thermometry or calibration fault at the 8 K setpoint; none is excluded by a shown test.

**Standard practice.** A claim of this size needs repeated runs, dense points through the peak, and uncertainties covering geometry and calibration (P-1, P-11, P-14). The κ and σ crystals differ (F-01).

**Strongest reading.** Total longitudinal and transverse thermal responses at 8 K are far larger than the electronic WF estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 4e
- **Would settle it:** Dense temperature points through 7-10 K on a second thermal cycle and crystal, same contacts for κ and σ.
- **Summary:** A large excess of total heat conduction at 8 K is reported; it rests on one temperature and does not isolate the charge carriers.

### C-04: Peak at the critical point

**Claim (verbatim).** "This peak coincides with the ferrimagnetic critical point, and establishes that longitudinal thermal carriers are strongly aﬀected by the spin ﬂuctuations." (Results, p. 5)

**Internal evidence.** The peak is defined by the 8 K setpoint. Fig. 1e puts the zero-field transition near 10.3 K, where Lxx/L0 = 1.0; the resistivity kink is near 9 K. The paper's 8-10 K range spans a factor of 8 change in the ratio. Field suppression at 8 K does indicate a magnetic origin for the excess.

**Literature.** No outside source is needed for this check.

**Alternatives.** A magnon or phonon mean-free-path effect away from criticality; a measurement fault at one setpoint.

**Standard practice.** Checklist P-4, P-11; see the close-out in 05_methods.md.

**Strongest reading.** Heat conduction at 8 K is strongly field dependent, so it involves magnetism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c against Fig. 1e
- **Would settle it:** Points between 8 and 10.5 K and a measured Tc on the transport crystal.
- **Summary:** One high point sits at 8 K, about 2 K below the transition of Fig. 1e and 1 K below the resistivity kink, with no thermal data at 9 K.

### C-05: Low-temperature suppression of Lxx

**Claim (verbatim).** "the ratio falls well below unity, reaching Lxx /L0 ≈ 0.2 as T→0 at the rate of T 2 ." (Results, p. 4; Abstract; Fig. 3c,d)

**Internal evidence.** The plotted ratio falls from about 1.1 at 4 K to 0.47 at 2 K, 0.38 at 1.5 K and 0.15-0.25 at 0.5 K. The T² law is not fitted. Resistivity at 2 K (3.72) is within 2% of the residual value (about 3.68). Electrical resistivity is plotted only down to 1.5 K, so the σ used for the 0.5 and 1 K points is not shown.

**Literature.** The WF law is expected to hold where elastic disorder scattering dominates [C-001]. A large downward violation is possible when inelastic scattering is a large part of the resistivity, as in very clean WP2, which still obeys WF at 2 K [C-001]. Here the inelastic part is tiny. Estimate: with W = 1/κ_e, L/L0 = ρ/(ρ0 + r), where r is the thermal-channel resistivity. L/L0 = 0.47 at 2 K needs r - (ρ - ρ0) ≈ 4 µΩ cm, about 100 times the inelastic electrical part ρ - ρ0 ≈ 0.04 µΩ cm. Small-angle inelastic scattering can make r much larger than ρ - ρ0, but it dies out on cooling, so L/L0 should then recover toward one; the plotted ratio does the opposite.

**Alternatives.** Thermometer calibration error or self-heating at low T; thermal resistance in the thermometer links; geometry difference between the κ and σ crystals (a constant factor, so it cannot alone explain the T dependence). Phonons or magnons cannot lower L below the electronic value. Nothing shown excludes the instrumental explanations.

**Standard practice.** Standard practice is to check that the setup returns L/L0 = 1 in the elastic limit or on a reference, and to state the κ uncertainty including geometry (P-3, P-14, P-15).

**Strongest reading.** The setup reports total κ below the WF estimate under 3.5 K; whether this is a property of the crystal is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f and Fig. 3c,d; C-001
- **Would settle it:** Measure κ and ρ on one crystal with one set of contacts to below 0.5 K, with a WF reference sample in the same setup.
- **Summary:** A ratio of 0.2 where scattering is almost wholly elastic contradicts expectation and no calibration or reference test is shown.

### C-06: Freezing of heat carriers in both layers

**Claim (verbatim).** "the low Lorenz ratio indicates a substantial and surprising freezing of heat carriers both from the Cr and the Tb layers." (Results, p. 4)

**Internal evidence.** Bulk thermal conductivity cannot be split between Cr and Tb layers, and no non-magnetic or Tb-free comparison was made.

**Literature.** No outside source is needed for this check.

**Alternatives.** Measurement error (C-05); electronic inelastic scattering.

**Standard practice.** Checklist P-4, P-7; see the close-out in 05_methods.md.

**Strongest reading.** No measurement in the paper resolves which layer carries or stops carrying heat.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** A layeror element-resolved probe.
- **Summary:** No measurement in the paper resolves which layer carries or stops carrying heat.

### C-07: Neutral channels inferred from L below one

**Claim (verbatim).** "Within the WF framework, such low values indicate that the heat current is decoupled from measured charge conductivity. Therefore, modiﬁed heat-carrying channels must be present. Given that no indications of this transition are present in electronic transport, here the dominant carriers are largely charge-neutral." (Results, p. 4)

**Internal evidence.** κ_xx = κ_electron + κ_phonon + κ_magnon, and every term is non-negative. If L/L0 < 1 is correct, the electronic term itself must be below L0·T·σ; adding neutral carriers cannot produce that, and dominant neutral carriers would raise the ratio. The inference therefore runs the wrong way. Neutral scatterers could in principle degrade electronic heat flow, but that needs strong inelastic scattering (C-05).

**Literature.** WF applicability conditions [C-001].

**Alternatives.** Instrumental error (C-05); inelastic electron scattering.

**Standard practice.** Checklist P-4, P-7; see the close-out in 05_methods.md.

**Strongest reading.** If the data are right, electronic heat transport is reduced relative to charge transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; C-001
- **Would settle it:** Show that the electronic thermal conductivity itself is reduced, and by what.
- **Summary:** Additional neutral carriers can only add to kappa_xx, so a ratio below one is not evidence for them.

### C-08: Region II near unity

**Claim (verbatim).** "Between T ≈ 5-7 K (region II), Lxx /L0 is close to unity for all ﬁelds." (Results, p. 5; Fig. 3d)

**Internal evidence.** Read from Fig. 3d: 1.15 to 1.24 at 5-7 K for 0-9 T with error bars of about 0.04. Whether this is 15-25% extra heat or a geometry factor between two crystals cannot be told.

**Literature.** No outside source is needed for this check.

**Alternatives.** Geometric-factor mismatch; a phonon contribution.

**Standard practice.** Checklist P-1, P-14; see the close-out in 05_methods.md.

**Strongest reading.** A nearly temperature-independent ratio about 1.2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Quote the value with a geometry uncertainty.
- **Summary:** The plotted values are 1.15-1.24, above one by several of the drawn error bars.

### C-09: Region IV at unity

**Claim (verbatim).** "the normalized longitudinal Lorenz ratio recovers to Lxx /L0 ≈ 1 and varies only weakly with temperature over the measured ﬁeld range" (Results, p. 5; Fig. 3c)

**Internal evidence.** Read from Fig. 3c: 1.0-1.75 at 10-12 K, 1.4-1.9 at 17 K, about 1.7 at 20 K. Check from Fig. 3b at 20 K, 0 T: κ ≈ 17.5 W/(m K); L0·T/ρ = 2.44e-8 × 20 / 4.67e-8 = 10.5 W/(m K); ratio 1.67.

**Literature.** No outside source is needed for this check.

**Alternatives.** Phonon heat conduction, which the excess suggests.

**Standard practice.** Checklist P-9, P-10; see the close-out in 05_methods.md. The same passage (p. 5) says electrons and phonons carry the heat here, which a ratio above one fits, so that conclusion survives a corrected number.

**Strongest reading.** The ratio is of order one to two and exceeds one increasingly toward 20 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; Fig. 3b with Fig. 2f
- **Would settle it:** Restate the values and their field and temperature dependence.
- **Summary:** Fig. 3c gives 1.0-1.9 above 10 K, reaching about 1.7 at 20 K for every field.

### C-10: T cubed thermal conductivity

**Claim (verbatim).** "κxx (T ) at low ﬁelds is well described by an approximate T 3 dependence (Phase I)." (Results, p. 5-6; Fig. 3d)

**Internal evidence.** κ = (L/L0)·L0·T/ρ. Using the 0 T points of Fig. 3c,d and ρ of Fig. 2f: κ(0.5 K) ≈ 0.066, κ(1.5 K) ≈ 0.38, κ(2 K) ≈ 0.62, κ(3 K) ≈ 1.36, κ(4 K) ≈ 2.8 W/(m K). Log-log slope: 2.2 over 1.5-4 K, 1.8 over 0.5-4 K (reading uncertainty about ±0.2). T³ from 2 K would give 4.9 at 4 K.

**Literature.** Ballistic T³ magnon transport was reported below 0.6 K in a spin-gapped magnet whose gap is closed by field into an antiferromagnetic state [C-004]. In a ferro- or ferrimagnet with quadratic acoustic magnons, ballistic magnon conduction would follow T², not T³ (textbook spin-wave result, not checked against a source here).

**Alternatives.** Electronic conduction (linear in T) plus a T³ term can mimic an intermediate exponent, but that is not the statement made.

**Standard practice.** Checklist P-10, P-12; see the close-out in 05_methods.md. The Abstract and Discussion (p. 6) do not use κ ∝ T³; their low-temperature argument rests on the Lorenz ratio (C-05), so correcting this leaves them unchanged.

**Strongest reading.** κ rises roughly as T² between 1.5 and 4 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d with Fig. 2f
- **Would settle it:** Plot κ(T) on log axes with a free-exponent fit.
- **Summary:** The paper's own ratios and resistivity give kappa proportional to about T to the 1.8-2.2, not T cubed.

### C-11: Phonons negligible

**Claim (verbatim).** "The weak rise of κxx above 10 K indicates a relatively negligible phonon involvement." (Discussion, p. 6)

**Internal evidence.** Zero-field κ: about 5.6 W/(m K) at 10 K and 17.5 at 20 K (the rise is smaller at high field, where κ(10 K) is already about 8-9). Electronic WF estimate: 5.6 and 10.5. The zero-field excess grows from about 0 to 7 W/(m K), about 40% of the total at 20 K, and is not assigned by any measurement; it could be phonons or magnetic excitations. The Results section itself says electrons and phonons account for the heat transport there.

**Literature.** No outside source is needed for this check.

**Alternatives.** Phonons are the ordinary explanation of the excess.

**Standard practice.** Checklist P-4; see the close-out in 05_methods.md.

**Strongest reading.** The rise is modest at high field, and the excess above the electronic estimate is not shown to be phononic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b with Fig. 2f; Results p. 5
- **Would settle it:** A non-magnetic analogue or a field/temperature separation of the lattice term.
- **Summary:** Zero-field kappa triples from 10 to 20 K, leaving about 7 W/(m K) above the electronic estimate at 20 K; phonons are not excluded.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-09
- Registry changes made in this phase: none
