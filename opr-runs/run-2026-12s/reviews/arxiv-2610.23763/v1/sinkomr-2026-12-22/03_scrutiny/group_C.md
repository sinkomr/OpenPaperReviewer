# Group C

### C-01: Mode near 7 GHz

**Check.** Fig. 3b shows a band near 7 GHz at all currents (fitted amplitude 1.5 a.u. from 0.4 mA). Under the gate (Fig. 3a) it is very weak below about 0.52 mA on the colour scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible at all currents 1 um from the gate, weak under the gate at low current.

### C-02: SOT-driven auto-oscillation under the gate

**Claim (verbatim).** "emergence of an SOT-driven auto-oscillation mode localized beneath the gate" (Abstract; p. 9)

**Internal evidence.** Fig. 3a shows a weak lower-frequency tail under the gate and not at 1 um; the fitted amplitude is zero up to 0.625 mA and nonzero from 0.65 mA. The brightest feature under the gate (near 6.7 GHz, rising at about 0.53 mA, five times stronger than the tail) is assigned to the propagating band and not analysed. The fitted linewidth starts at 0.31 GHz and only broadens.

**Literature.** Auto-oscillation in LAFO/Pt has been detected electrically, for only one of the two polarities tested, with onset near 1.1e12 A/m^2 in a composition Li0.5Al0.5Fe2O4 [C-003]; here 0.65 mA is 5.4e11 A/m^2.

**Alternatives.** Thermally enhanced incoherent magnons in a heated, lower-magnetization region under the wire would also give a gate-localized, lower-frequency, current-dependent signal. No reverse-polarity BLS, inverse-intensity or linewidth-minimum analysis is shown.

**Standard practice.** P-9 not met.

**Strongest reading.** A current-induced, gate-localized low-frequency excitation appears above about 0.6 mA. That it is a coherent SOT-driven auto-oscillation is plausible but not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c; C-003
- **Would settle it:** BLS at reversed current polarity, with inverse intensity and linewidth against current.
- **Summary:** A gate-localized mode is seen; auto-oscillation and SOT origin are not tested.

### C-03: Frequency redshift

**Claim (verbatim).** "whose frequency continuously redshifts with increasing gate current" (Abstract; p. 9)

**Internal evidence.** Fig. 3a shows the tail moving from about 6 GHz to about 5 GHz between 0.65 and 0.95 mA (±0.3 GHz by eye). The text cites Fig. 3(c), which plots amplitude and width only; no fitted frequency is given, and the dashed box is drawn by hand.

**Literature.** None needed.

**Alternatives.** A shift is not by itself evidence of its cause (see C-04).

**Standard practice.** P-4: fit procedure not described.

**Strongest reading.** The low-frequency signal moves down with current.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Visible in the map, though never plotted as a fitted value.

### C-04: Redshift as nonlinear signature

**Check.** From recollection, not checked here (refs 9 and 37, C-010 and C-011, were not verified), a redshift with amplitude is expected for in-plane magnetized auto-oscillators, but heating-induced magnetization loss lowers the frequency too, and heating is not ruled out (B-05). Would settle it: frequency against temperature at zero torque. Basis: paper: Fig. 3a, Fig. 2b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Consistent with nonlinear shift but not separated from heating.

### C-05: Localization

**Check.** The tail is absent at 1 um (Fig. 3b). Its negligible share of the nonlocal signal is an inference from that, reasonable for a mode below the band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Not detected 1 um from the gate.

### C-06: AO intensity and linewidth

**Claim (verbatim).** "The AO intensity reaches a maximum near 0.8 mA and then decreases, while its linewidth broadens with increasing current [Fig. 3(c)]" (p. 9)

**Internal evidence.** Peak amplitude and width match Fig. 3c. The integrated Lorentzian area, (π/2)·A·Γ, is about 7.6 (0.8 mA), 9.7 (0.9 mA) and 9.2 (1.0 mA), so integrated intensity does not fall after 0.8 mA (assumes A is peak height and a Lorentzian line, neither stated).

**Literature.** None needed.

**Alternatives.** The fall in peak height is largely the line spreading out.

**Standard practice.** P-4: line shape not stated.

**Strongest reading.** Peak height peaks near 0.8 mA and width grows; integrated intensity stays roughly level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** integrated mode power against current.
- **Summary:** Peak height falls but peak height times width does not.

### C-07: Broadening as nonlinear damping

**Claim (verbatim).** "indicating enhanced dissipation associated with nonlinear damping" (p. 9)

**Internal evidence.** The evidence is the AO linewidth rising from 0.31 to 1.08 GHz. The propagating linewidth stays flat (0.51-0.58 GHz) over the same range.

**Literature.** Lee et al. identify nonlinear damping from linewidth together with total mode power and mode redistribution [C-006]; Divinskiy et al. show it limits auto-oscillation in extended regions [C-005]. Neither makes a linewidth increase alone diagnostic here.

**Alternatives.** Temperature gradients and inhomogeneous heating under the wire, several unresolved modes, and frequency jitter all broaden a line. None is excluded.

**Standard practice.** P-10 not met.

**Strongest reading.** The gate-localized signal broadens with current; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d; C-006
- **Would settle it:** temperature-controlled or pulsed-current BLS separating linewidth from heating.
- **Summary:** Linewidth growth alone does not identify nonlinear damping.

### C-08: Propagating magnons fall at high current

**Claim (verbatim).** "with a suppression of the propagating magnon population away from the gate" (Abstract; Fig. 3d)

**Internal evidence.** Amplitude falls from 6.4 at 0.75 mA to 3.65 at 1.0 mA with near-constant width, so the integrated area falls by about 40 %.

**Literature.** None needed.

**Alternatives.** Heating also would reduce it; the claim is the observation only.

**Standard practice.** One position, one device (P-7).

**Strongest reading.** The 1 um BLS signal peaks near 0.75 mA and then falls.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Fit values show a clear decrease above 0.75 mA.

### C-09: BLS turnover mirrors transport

**Claim (verbatim).** "Its amplitude increases with gate current but decreases above approximately 0.75 mA, mirroring the turnover of the drain voltage in Fig. 2(c)" (p. 9)

**Internal evidence.** The BLS maximum is at 0.75 mA, and from 0.75 to 1.0 mA the BLS amplitude falls by 43 % (6.4 to 3.65). Over the same interval the transport signal in Fig. 2c rises from 52 % to 66-68 % and stays there; it falls only above 1.10 mA. BLS data stop at 1.0 mA.

**Literature.** None needed.

**Alternatives.** BLS and transport may be on different structures with different heating (laser, no source), which could shift currents; the paper does not say so, and it would remove the basis for the comparison.

**Standard practice.** P-6 fails.

**Strongest reading.** Both quantities are nonmonotonic, but the BLS signal is falling where the transport signal is rising or flat.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: Fig. 3d
- **Would settle it:** BLS and transport on one device over 0-1.25 mA.
- **Summary:** BLS falls 43 % from 0.75 to 1.0 mA while transport rises or stays flat.

### C-10: Linewidth comparison

**Claim (verbatim).** "its linewidth remains narrower than that of the AO mode throughout." (p. 9)

**Internal evidence.** Fig. 3c,d: at 0.70, 0.725 and 0.75 mA the AO widths are 0.31, 0.40 and 0.48 GHz, below the propagating widths of about 0.55-0.57 GHz. The order reverses only above about 0.78 mA.

**Literature.** None needed.

**Alternatives.** No reading uncertainty (±0.03 GHz) removes a 0.25 GHz difference.

**Standard practice.** P-6.

**Strongest reading.** The propagating line is narrower only above about 0.8 mA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: Fig. 3d
- **Would settle it:** nothing further; the plotted values decide it.
- **Summary:** The AO line is the narrower one from 0.70 to 0.75 mA.

### C-11: Gate stops helping once the AO forms

**Claim (verbatim).** "once the AO mode forms, additional SOT no longer reduces the effective damping of the propagating magnons. Instead, energy supplied by the gate is diverted into the localized AO mode and dissipated through nonlinear damping" (p. 9)

**Internal evidence.** The AO amplitude first appears at 0.65 mA. The propagating BLS amplitude then keeps rising, 4.4 to 6.4 (+45 %) by 0.75 mA, and transport rises from 44 % to 66 % by 0.85 mA. The authors may mean the fully developed mode (maximum at 0.775-0.85 mA), after which the propagating BLS amplitude does fall; Figs. 3c,d are consistent with that sequence, but transport stays at its plateau to 1.10 mA. No energy balance or diversion of energy into the AO mode is measured.

**Literature.** Not needed.

**Alternatives.** Heating, or scattering unrelated to the AO mode, can produce the later decrease.

**Standard practice.** P-3, P-5 not met.

**Strongest reading.** The propagating BLS signal falls at currents where the low-frequency mode is strong; that the mode causes the fall is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d; paper: Fig. 2c
- **Would settle it:** a measurement that switches the AO mode without changing gate current (field angle or device width).
- **Summary:** Sequence in BLS is compatible, but diversion of energy into the AO mode is not shown.

### C-12: Turnover coincides with AO onset

**Claim (verbatim).** "this turnover coincides with the emergence of an SOT-driven auto-oscillation mode" (Abstract; Conclusion)

**Internal evidence.** AO emergence: 'exceeds approximately 0.6 mA' (text), first nonzero fit at 0.65 mA, maximum amplitude at 0.775-0.85 mA (Fig. 3c). Transport (Fig. 2c): still rising steeply at 0.65 mA (44 %), levels off at about 0.85 mA (66 %), falls only above 1.10 mA. So the decrease starts about 0.45 mA above emergence, at currents with no BLS data; the saturation starts about 0.2 mA above emergence, near the AO intensity maximum. Fig. 3 is captioned as a Pt/LAFO bilayer and its sketch shows a single bar; whether its current scale matches the three-terminal device is not stated. The text's '0.7 mA maximum' would give closer agreement, but Fig. 2c contradicts it (B-04).

**Literature.** None needed.

**Alternatives.** Different current scales on the BLS and transport structures (not stated either way) could widen or close the gap; the coincidence is then unmeasured.

**Standard practice.** P-6 fails.

**Strongest reading.** The AO mode appears before the transport signal saturates and is near full intensity when saturation sets in; coincidence with its emergence, or with the decrease, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; paper: Fig. 3c
- **Would settle it:** simultaneous BLS and nonlocal voltage on one device to 1.25 mA.
- **Summary:** AO appears at 0.65 mA; saturation starts near 0.85 mA, decrease above 1.10 mA.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-07, C-08, C-12
- Registry changes made in this phase: none
