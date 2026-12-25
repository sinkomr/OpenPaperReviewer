# Group D: Gate field and VCMA coefficient

### D-01: Assumption η of order one

**Claim (verbatim).** "where we estimate η ≈ O(1)." (Sec. 2.3, Eq. 4, p.8; S4.2)

**Internal evidence.** Calculation: µ0 Hp Ms tFe = 0.128 T x 1.7e6 A/m x 0.8e-9 m = 0.17 mJ/m². Eq. 4 defines the barrier against KFe/SrTiO3 (0.6-0.8 mJ/m²), giving η = 0.22-0.29 if ε = 0 in Eq. 8 (0.13 against Kint = 1.3). The paper's simulation (Fig. 4c, peaks 160 to 200 mT for ±10 % Kint) gives η = 0.040 T x 1.66e6 x 0.8e-9 / 0.26 mJ/m² = 0.2. Its geometric argument (S4.2), ζ ≈ 1 with 25-50 % thickness spread, gives about 0.25-0.5. Eq. 10 then sets η = 1. ε is not determined, and Eq. 9 as written is not dimensionless.

**Literature.** [74], [85], [86] concern pinning; no value of η is taken from them.

**Alternatives.** A nonzero offset ε, or a nonlinear barrier, would break the link between Hp/K and dHp/dK.

**Standard practice.** Calibrate Hp against a known change of Kint, for example by thickness (P-13).

**Strongest reading.** η below one, plausibly 0.2-0.5, if the pinning model holds; using exactly 1 understates ξ by about 2 to 5 times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Eq. 8-10, Fig. 4c
- **Would settle it:** Measure Hp and Kint on the thickness series and obtain dHp/dKint.
- **Summary:** The paper's own ratios and simulation point to η of about 0.2 to 0.5, not the value 1 used in Eq. 10; the offset in Eq. 8 is undetermined.

### D-02: Experimental VCMA coefficient

**Claim (verbatim).** "we obtain a value of ξ in the order of -100 fJ/Vm" (Sec. 2.3, p.8; S4.2; Sec. 3)

**Internal evidence.** Arithmetic is right: 0.012 T x 1.7e6 x 0.8e-9 / 1.5e8 V/m = 1.09e-13 J/Vm. Two inputs are not. (1) η (D-01): taking Hp proportional to the interface anisotropy instead, ξ = (12/128) x (0.6 to 1.3 mJ/m²) / 1.5e8 V/m = -4 to -8e-13 J/Vm. (2) δE = Vg/100 nm assumes all the voltage drops across SrTiO3, but EDX shows 8.5 ± 1 nm of SiO2 in series (p.22). With εSiO2 = 3.9 (standard value) and capacitive division, SrTiO3 receives (100/ε)/(100/ε + 2.18): 31 %, 13 %, 4 % and 2 % for ε = 100, 300, 1000, 2700, so ξ per SrTiO3 field would be 3 to 60 times larger. A higher interlayer ε or a leaky SiO2 would change these figures. The permittivity of this film is not measured; 2700 is reported for a related film [C-001].

**Literature.** Field in a VCMA coefficient is the field in the gate dielectric [C-005].

**Alternatives.** Part of ΔHp may not be anisotropy change by interfacial charge (D-07).

**Standard practice.** Capacitance measurement of the stack and an anisotropy measurement under gate (P-12, P-13).

**Strongest reading.** Both corrections raise |ξ|, so the authors could call -100 a floor. That holds only if all of ΔHp is VCMA and dHp/dK obeys the pinning model with η ≤ 1, neither shown. The paper states an order of magnitude, not a bound, and its caveat (p.8) is not carried into Sec. 3, which calls it a quantitative estimate. Across ±7.5 V the peak field moves about 12 mT.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Fig. 8b, Fig. 3c; C-001
- **Would settle it:** C-V of the Fe/SrTiO3/SiO2/Si capacitor at 6 K plus gate-dependent FMR or hard-axis saturation field.
- **Summary:** Neither η nor the SrTiO3 field is established and the 8.5 nm SiO2 layer is ignored; the value could be several times or orders of magnitude larger.

### D-03: Competitive with state of the art

**Claim (verbatim).** "competitive with state-of-the-art implementations of electronic VCM [29]" (Sec. 3, p.13)

**Internal evidence.** Rests wholly on D-02.

**Literature.** The review says practical purely electronic VCMA has been limited to about 100 fJ/Vm and reports up to about 320 fJ/Vm in Ir-doped Fe [C-005].

**Alternatives.** None.

**Standard practice.** Compare only an established value (P-6).

**Strongest reading.** If ξ were -100 fJ/Vm it would match typical values, not the best.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Sec. 3; C-005
- **Would settle it:** Settle D-02.
- **Summary:** The comparison rests on a ξ that is not established; the cited review puts practical electronic VCMA near 100 fJ/Vm with larger values demonstrated.

### D-04: Agreement with first principles

**Claim (verbatim).** "the observed effect shows overall consistency with first-principle modelling, both in polarity and in order of magnitude." (Sec. 2.3, p.8)

**Internal evidence.** Both total-MAE fits fall with field. The plotted slope is -20 fJ/Vm (D-05), against -100. The DFT neglects ionic relaxation, so its field is screened only electronically and is not the same variable as the static field in SrTiO3 (inference from Methods, p.14).

**Literature.** The abstract of [57] reports a VCMA coefficient 37 % above an MgO-based structure in SrTiO3/Fe/Cu and gives no number [C-003]; the capping metal differs.

**Alternatives.** Sign agreement is one bit and is also expected of other mechanisms odd in field.

**Standard practice.** Compare per unit interface charge. (P-9, P-10)

**Strongest reading.** DFT and experiment share the sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 10b, Sec. S4.2; C-003
- **Would settle it:** Corrected DFT slope and a measured ξ in the same variable.
- **Summary:** The sign agrees; the plotted DFT slope is about -20 fJ/Vm, five times below the estimate, which itself is unestablished.

### D-05: DFT VCMA coefficient value

**Claim (verbatim).** "ξzy = −195 fJ/Vm ξzx = −205 fJ/Vm" (S3, Fig. 10b labels, p.24)

**Internal evidence.** Read from a 500 dpi crop: z-y line 0.8668 to 0.8589 mJ/m² and z-x line 0.8665 to 0.8582 mJ/m² between E = -0.20 and +0.20 V/nm. Slopes: -0.0079/0.405 and -0.0083/0.405 mJ/m² per V/nm = -19.5 and -21 fJ/Vm (1 mJ/m² per V/nm = 1000 fJ/Vm). Point scatter about the lines is near 0.002 mJ/m², a quarter of the whole change.

**Literature.** Not needed.

**Alternatives.** A field-axis unit error (V/Å) would move the discrepancy to the axis; either way plot and labels disagree.

**Standard practice.** Recompute and report slope with uncertainty (P-9).

**Strongest reading.** A negative slope of order 20 fJ/Vm if the axes are right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 10b
- **Would settle it:** Release of the MAE and field values behind Fig. 10b.
- **Summary:** The fitted lines in the same panel have slopes of about -20 fJ/Vm, ten times smaller than the labels.

### D-06: Sign predicted by DFT

**Check.** Fig. 10b total MAE decreases with E for both in-plane references. The calculation is of the total, not of the interfacial part alone, and the field sign convention is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10b
- **Summary:** Both fitted MAE lines fall with field; the trend is small against the scatter but consistent in sign.

### D-07: Attribution to interfacial anisotropy

**Claim (verbatim).** "we found that back-gate voltage application substantially affected the magnetization reversal process, which we attributed to electric field-induced changes in the magnetic anisotropy at the Fe/SrTiO3 interface" (Sec. 3, p.13; Abstract)

**Internal evidence.** The data show gate dependence of Hp and of Kerr signals, odd in polarity for Hp. No measurement separates interfacial charge from other causes. LMOKE is unchanged at -5 V and changes by 24 % at -7.5 V, unlike a linear anisotropy term.

**Literature.** Thin Ti-rich SrTiO3 on Si from the same growth route is reported ferroelectric, with d33 of about 55 pm/V and Pockels response at 5 K [C-001] [C-002]; those films were bonded onto SiO2.

**Alternatives.** Related thin SrTiO3 films are reported ferroelectric and piezoelectric at 5 K [C-001] [C-002] (those films were bonded onto SiO2). Here the film sits on Si and the Hall bar is 130 µm x 2.3 mm, so a uniform piezoelectric response is largely clamped in plane; field-driven reorientation of local polar regions could still strain the Fe. Charge trapping at the SiO2 is untested. Neither size is estimated.

**Standard practice.** Thickness or field-geometry control, hysteresis loop in Vg, and a strain measurement (P-3, P-4).

**Strongest reading.** A voltage-controlled change of magnetic reversal consistent with, but not specific to, interfacial VCMA.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, Fig. 3, Fig. 5; C-001; C-002
- **Would settle it:** Vg butterfly/hysteresis scans of Hp and a control with a dielectric spacer between SrTiO3 and Fe that keeps strain but removes charge from the Fe.
- **Summary:** A polarity-dependent gate effect is seen and is compatible with VCMA, but no measurement separates it from local strain or trapped charge.

### D-08: Purely electronic effect

**Claim (verbatim).** "This allows to assume a purely electronic effect." (Sec. 1, p.2)

**Internal evidence.** The argument given covers ionic motion only. Substrate clamping limits uniform piezoelectric strain, which the paper does not discuss.

**Literature.** Piezoelectric response of thin SrTiO3 at 5 K [C-002].

**Alternatives.** Local strain from polar regions, trapped charge (D-07).

**Standard practice.** Test, not assume (P-4).

**Strongest reading.** Ionic migration is unlikely at 6 K (D-10); 'purely electronic' beyond that is an untested assumption. The sentence is introductory and Sec. 3 does not repeat it; the attribution is judged at D-07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; C-001; C-002
- **Would settle it:** As for D-07.
- **Summary:** Freezing out ions excludes ionic motion, not every non-electronic route; substrate clamping limits uniform strain.

### D-09: Permittivity advantage in operation

**Claim (verbatim).** "the low-temperature permittivity enhancement of SrTiO3 provides a advantage in operation" (Sec. 1, p.2)

**Internal evidence.** Calculation: D/ε0 <= Vg εSiO2/tSiO2 = 7.5 V x 3.9/8.5 nm = 3.4 V/nm as εSTO goes to infinity. Capacitance equivalent thickness is at least 2.2 nm of vacuum. Raising εSTO from 100 to 2700 raises the induced charge only about 1.4-fold.

**Literature.** Not needed: series capacitance.

**Alternatives.** A conducting interlayer would remove the limit; EDX shows an oxide.

**Standard practice.** Measure capacitance (P-12).

**Strongest reading.** A higher SrTiO3 permittivity does add charge, but little in this stack. The sentence (Sec. 1, p.2) is motivation; no conclusion in Sec. 3 rests on it, and the effect on ξ is carried by D-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S1, Fig. 8b
- **Would settle it:** C-V at 6 K and a stack without the SiO2 interlayer.
- **Summary:** Some advantage remains, but the 8.5 nm SiO2 in series limits the gain from permittivity 100 to 2700 to about 1.4-fold.

### D-10: Ionic migration excluded

**Check.** Consistent with established kinetics and with the volatile response in Fig. 5c. "Excluded" is strong but reasonable at these temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 1, Fig. 5c
- **Summary:** Thermally activated ion motion is frozen out at 6 K and the response follows the gate reversibly.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
