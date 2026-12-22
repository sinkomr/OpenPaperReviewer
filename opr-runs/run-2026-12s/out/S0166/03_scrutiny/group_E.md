# Group E: Diode analysis and mechanism

### E-01: Fits within 5 %

**Claim (verbatim).** "The Lambert W implementation (black lines) fit each J-V curve with a mean absolute percent error of less than 5%" (Fig. S2 text)

**Internal evidence.** Fig. S2 shows one N2 and one H2 curve well described. The printed diode equation has no "-1" and writes kB T without q. As printed it gives J = J0 at V = 0 and no reverse saturation of magnitude J0, so either the equation is mistyped or J0 is not the saturation current; the code is not available.

**Literature.** No outside source is needed.

**Alternatives.** Not a claim of cause.

**Standard practice.** Parameter tables and residuals (P-23).

**Strongest reading.** The example curves are well fitted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, p. 11 equation
- **Would settle it:** Fit code, or J0, n, Rs, Rsh and error for every curve.
- **Summary:** One fitted pair is shown; no error statistics or parameters are given.

### E-02: TE and PF give same form

**Claim (verbatim).** "the change in barrier height reduces to the same mathematical form, regardless of which of these two frameworks is being considered" (Sec. 4.1)

**Internal evidence.** Calculation: thermionic J0 = A* T^2 exp(-φ/kT), so Δφ = -kT ln(J0,H/J0,N) when A* and area are equal. Poole-Frenkel J ∝ N E exp[-(φt - sqrt(qE/πε))/kT] gives the same ratio only at equal field E and prefactor. J0 here is a diode-fit parameter at zero bias, not a PF quantity, and n is fitted freely.

**Literature.** No outside source is needed.

**Alternatives.** Changes in n, in prefactor or in field would be booked as barrier change.

**Standard practice.** Temperature-dependent J-V in each gas (P-23).

**Strongest reading.** Under equal prefactors the ratio of saturation currents gives an effective energy change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1
- **Would settle it:** n for every fit, and Δφ from temperature-dependent data.
- **Summary:** True only if prefactor, field term and fitted ideality are unchanged by H2.

### E-03: Barrier change above 0.18 eV

**Claim (verbatim).** "In all cases, the change in effective barrier height in the diode is significant (> 0.18 eV post break-in)" (Sec. 4.1, Fig. 7b)

**Internal evidence.** Fig. 7b, Cr2O3:Mg: about 0.18 near 830 h, 0.12 at 900 h, 0.15-0.16 over 910-990 h.

**Literature.** No outside source is needed.

**Alternatives.** Not a claim of cause.

**Standard practice.** Nothing beyond the evidence already described is required.

**Strongest reading.** The extracted change is above 0.18 eV from break-in to about 800 h, and above 0.12 eV to 1000 h.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Would settle it:** Correct the bound.
- **Summary:** The Mg values fall to 0.12-0.19 eV after about 830 h.

### E-04: N2 barrier constant

**Claim (verbatim).** "since the N2 barrier height remains roughly constant at 1.6–1.7 eV throughout" (Fig. S2 text)

**Internal evidence.** Only differences are plotted. Calculation: with A* = 41 A cm^-2 K^-2 and T = 873 K, J0 of 2e-3 to 6e-3 A/cm2 gives φ = 0.0752 ln(A*T^2/J0) = 1.68-1.77 eV, so the order is plausible.

**Literature.** No outside source is needed.

**Alternatives.** Not a claim of cause.

**Standard practice.** Nothing beyond the evidence already described is required.

**Strongest reading.** A barrier near 1.7 eV is consistent with the N2 currents.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2 text, Fig. 7b
- **Would settle it:** Plot φ in N2 and H2 against time.
- **Summary:** The absolute barrier heights are not plotted or tabulated.

### E-05: H2 lowers effective barrier

**Claim (verbatim).** "Diode parameter extraction using thermionic emission and Lambert W-based fitting models confirmed that hydrogen exposure lowers the effective barrier height at the metal-semiconductor and heterojunction interfaces" (Sec. 5; Abstract sentence 6)

**Internal evidence.** H2 raises the low-bias current by factors of about 5-30, so a larger fitted J0 and a smaller effective barrier follow (Fig. 7b, 0.1-0.3 eV). The values rest on fits whose J0 and n are not reported (E-01). Whether the change is at the Pt surface, the Cr2O3/Ga2O3 junction or in transport through Cr2O3 is not tested.

**Literature.** No outside source is needed.

**Alternatives.** Trap-assisted or Poole-Frenkel transport changes, hydrogen as a donor in Ga2O3 or in Cr2O3, a change of conductivity or compensation in the Cr2O3 layer, or a parallel surface path around the contact would all raise J0. Nothing shown excludes them.

**Standard practice.** Temperature-dependent J-V or C-V in each gas (P-8, P-9, P-23).

**Strongest reading.** The effective (fitted) barrier of each device is lower in 1500 ppm H2 than in N2 by roughly 0.1-0.3 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 7b; Sec. 4.1
- **Would settle it:** C-V built-in voltage and temperature-dependent J-V in N2 and H2.
- **Summary:** An effective barrier from a zero-bias fit falls in H2; where it falls is not determined.

### E-06: Proton dipole mechanism

**Claim (verbatim).** "Thermionic emission and Lambert W-based modeling confirmed hydrogen exposure reduces interfacial barrier height via a proton-induced dipole mechanism common to both diode types." (Abstract (mechanism part))

**Internal evidence.** Judged here: the dipole mechanism. The fit yields only J0 ratios, and Sec. 4.1 says the barrier is treated "as generic instead of associating it with any particular mechanism". The conclusion says "consistent with". Similar Δφ magnitudes across devices do not identify a mechanism.

**Literature.** No outside source is needed.

**Alternatives.** The alternatives in E-05 are not excluded. The same conclusion sentence also invokes barrier thinning and tunneling (E-07), a different picture from thermionic emission over a lowered barrier.

**Standard practice.** A measurement that distinguishes a surface dipole from bulk doping or conductivity change (P-8).

**Strongest reading.** The observations are consistent with a hydrogen-induced dipole at the Pt contact.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 4.1, 5
- **Would settle it:** In-situ C-V, or work-function (Kelvin probe) measurement under H2, with a thick-electrode or buried-interface control.
- **Summary:** J-V fitting cannot identify a proton dipole; the data are only consistent with one.

### E-07: Barrier thinning and tunneling

**Claim (verbatim).** "a proton-induced dipole mechanism that thins the barrier and facilitates enhanced electron tunneling" (Sec. 5)

**Internal evidence.** No tunneling or depletion-width analysis appears.

**Literature.** No outside source is needed.

**Alternatives.** Barrier lowering with unchanged width.

**Standard practice.** Temperature and field dependence of the current (P-8).

**Strongest reading.** Current rises in H2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5, Sec. 4.1
- **Would settle it:** Field and temperature dependence in H2 showing tunneling.
- **Summary:** No tunneling analysis is made; the analysis assumes emission over a barrier.

### E-08: Barrier stable over time

**Claim (verbatim).** "The barrier height also remained relatively unchanged over the long periods of time." (Sec. 4.1, Fig. 7b)

**Internal evidence.** Fig. 7b plots the H2-N2 change: N 0.18-0.22; Pt 0.22-0.30 after break-in; Mg 0.27 falling to 0.15.

**Literature.** No outside source is needed.

**Alternatives.** Not a claim of cause.

**Standard practice.** Nothing beyond the evidence already described is required.

**Strongest reading.** Changes stay within about 0.1-0.15 eV after break-in.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Would settle it:** Plot absolute barrier heights.
- **Summary:** The change in barrier is steady for N, but falls by about 40 % for Mg.

### E-09: Mg migration behind decline

**Claim (verbatim).** "Cr2O3:Mg degraded gradually, consistent with known Mg migration" (Abstract; Sec. 4.1)

**Internal evidence.** The gradual decline is shown; no SIMS or TEM of this Mg device is given. Calculation of the drop across Rs at -0.1 V in H2: using the N2 values of Rs (H2 values are not shown), about 0.12 A/cm2 × 0.2 ohm cm2 = 24 mV at 76 h and 0.032 × 0.5 = 16 mV at 1085 h. The series drop did not grow, so an ohmic Rs does not by itself account for the fall of the H2 current from about 120 to 32 mA/cm2 (Fig. 4a). The last Fig. 7c point (3.7 ohm cm2 at 1000 h) would imply more than the 0.1 V applied, so it is read as a fit outlier. A non-ohmic interfacial layer could still cut low-bias current without appearing in Rs; the paper does not test this.

**Literature.** Ref 44 links Mg/MgO accumulation to forward on-resistance and reports reverse leakage that stabilises after about 30 h [C-001]; it does not show a loss of low-bias or gas response.

**Alternatives.** Pt agglomeration (seen in the Pt device), loss of catalytic area, or Cr2O3 changes unrelated to Mg.

**Standard practice.** Post-mortem SIMS of this device and a comparison without Mg (P-7, P-9).

**Strongest reading.** The Mg device degraded gradually and its N2 series resistance rose, as earlier work would predict for MgO growth; the cause of the signal loss is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a-c, 7c; C-001
- **Would settle it:** SIMS and TEM of the aged Mg device, compared with the aged N device.
- **Summary:** The series-resistance rise fits prior work, but it is too small to explain the loss of signal at -0.1 V.

### E-10: MgO attenuates the dipole

**Claim (verbatim).** "This behavior is likely linked to the growth of an MgO layer at the Cr2O3/Ga2O3 interface (44), which would further attenuate the proton-induced dipole effect at the catalyst layer." (Sec. 4.1)

**Internal evidence.** No analysis of the aged Mg device. The sentence is hedged ("likely").

**Literature.** Ref 44 supports MgO accumulation in a similar diode [C-001], not any effect on a dipole.

**Alternatives.** Catalyst degradation would also reduce the response.

**Standard practice.** Post-mortem analysis (P-8).

**Strongest reading.** MgO growth is a plausible contributor to the series resistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; C-001
- **Would settle it:** SIMS/TEM of this device.
- **Summary:** No evidence on this device, and no account of how a buried layer attenuates a surface dipole.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
