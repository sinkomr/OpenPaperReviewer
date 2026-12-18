# Group E: Photoemission (XPS) after air exposure

### E-01: strong O 1s within one minute

**Check.** Fig. 3a: the 1 min trace has a strong O 1s peak at ≈530 eV (oxide) that the 0 min trace lacks; it grows and broadens to 532–534 eV (hydroxide/water) by 10 days. The 1 min exposure is stated but how it was done (venting, transfer back to UHV) is not described. Adsorbed O₂/H₂O is also possible at 1 min, but the 530 eV position is that of lattice oxide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A clear oxide O 1s peak is present after 1 min and absent at 0 min.

### E-02: XPS shows air exposure breaks Mn–Te bonds and oxidizes Mn within a minute

**Claim (verbatim).** "X-ray photoelectron spectroscopy shows that air exposure breaks Mn–Te bonds and oxidizes Mn within a minute." (Abstract)

**Internal evidence.** Fig. 3a–c, 0 vs 1 min: O 1s at 530 eV appears; in the Mn 2p3/2 envelope the ≈645.0 eV charge-transfer satellite is gone and the main peaks shift to higher binding energy; the Te 3d5/2 intensity falls to ≈50 % (±5 points) with a small high-binding-energy shoulder (Te peak ≈572.5 eV against 572.2 eV at 0 min, ±0.1 eV). The paper reads loss of the satellite as weakened or broken Mn–Te bonding. Te⁰ weight grows over hours to days (peak ≈573.1 eV at 10 days), so Te-side evidence of bond breaking is progressive.

**Literature.** The paper attributes the satellite to ligand-to-metal charge transfer, citing [39]–[43] (records match; not opened here, and the verdict rests on Fig. 3, not on them); the loss of such a satellite on oxidation is the expected consequence of Mn–O replacing Mn–Te bonding. [32] reports the same oxidation of the surface [C-005].

**Alternatives.** Adsorption-induced change of Mn 2p multiplets without full bond breaking; X-ray or sample-temperature effects (the as-grown spectrum was taken at ≈20 K, the air-exposed ones at an unstated temperature). Not excluded by the paper, but the combined O 1s, Mn 2p and Te 3d changes within the top ≈5 nm are well described by Mn oxidation.

**Standard practice.** Fitted components with constrained widths, stated temperature and charge reference (P-26, P-9).

**Strongest reading.** Within one minute of air exposure the surface (top ≈5 nm) shows oxide O 1s, loss of the Mn–Te charge-transfer satellite and changes of the Mn 2p line, i.e. Mn is oxidized and its Te bonding is altered; "breaks" is an inference from the satellite loss, supported by the later Te⁰ shift.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–c; C-005
- **Summary:** Oxidation of surface Mn within a minute is shown directly; bond breaking is a reasonable inference from the satellite loss.

### E-03: Te 3d5/2 shifts to ≈573.0 eV with falling intensity

**Check.** Fig. 3c, from the 300 dpi crop (±0.1 eV): maxima at ≈572.2 (0 min), ≈572.5 (1 min), ≈572.6 (1 hour), ≈573.1 (10 days; re-read in Phase 7 against the axis ticks), with relative height ≈50, 35, 20 % of the 0 min peak (±5 points). The text's "573.0" matches the 10-day reading within 0.1 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The shift of ≈+0.6 eV and the intensity drop are visible in Fig. 3c.

### E-04: the 573.0 eV component is elemental Te

**Claim (verbatim).** "We attribute the ≈ 573.0 eV component to elemental Te (Te⁰), confirmed by a separate Te 3d XPS measurement on an MBE-grown Te film on GaAs" (p. 7)

**Internal evidence.** Fig. S4: the Te/GaAs film peak at ≈573.0 eV (Gaussian fit); the film's growth, thickness and exposure are not given. The air-exposed MnTe spectra are not fitted: the 10-day peak is one broad line at ≈573.1 eV with a shoulder toward 572.3 eV. The separation Te²⁻/Te⁰ is ≈0.7–0.8 eV against a total width of ≈1.2 eV by eye.

**Literature.** [32] finds the Te-rich layer under the oxide to contain MnTe₂ islands [C-005]; [48] reports a TeOx doublet at 575.4 eV in native MnTe surfaces [C-004]; Fig. 3c stops at 576 eV and shows no resolved feature there. The Te 3d position of MnTe₂ (Te–Te bonds) is not given in the sources opened.

**Alternatives.** A MnTe₂-like or polytelluride Te–Te bonding environment, band bending or charge shifts of the whole spectrum, and a Te–Mn–O mixed phase can all produce shifts of a few tenths of an eV.

**Standard practice.** Component fits with a reference spectrum measured in the same instrument and referencing (P-26).

**Strongest reading.** Air exposure produces a Te 3d5/2 component near the binding energy of a separately measured Te film; that is consistent with elemental Te, not uniquely so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, S4; C-005, C-004
- **Would settle it:** a fitted Te 3d spectrum with a Te reference measured in the same run, including the 575–577 eV region.
- **Summary:** The component sits at the Te-film position, but the identification rests on a 0.7–0.8 eV shift without fit.

### E-05: Te drop is attenuation by an overlayer

**Check.** With a mean free path of ≈2 nm for ≈913 eV electrons (estimate), the observed fractions give a covering thickness d = −λ ln(I/I₀) ≈ 1.4 nm at 1 min (I/I₀ ≈ 0.5), ≈2.1 nm at 1 hour (0.35) and ≈3.2 nm at 10 days (0.2), normal emission, ignoring Te⁰ contributions. These are consistent with the 3–5 nm oxide seen by STEM after weeks (Fig. 4), within the factor-of-two uncertainty of the mean free path. Loss of Te by evaporation is disfavoured by Fig. 4c (Te stays in the film).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An attenuation estimate reproduces the Te drop with a 1.4–3 nm overlayer, consistent with STEM.

### E-06: Mn 2p3/2 area does not drop

**Claim (verbatim).** "no apparent drop in Mn 2p3/2 peak area" (p. 7)

**Internal evidence.** Fig. 3b shows vertically offset spectra with no y-axis values and no stated normalization; the text says peak-area changes are "beyond the scope of this study". The statement is visual. The argument built on it (Mn stays, Te falls, so Mn moves above Te) needs areas.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Areas after a stated background subtraction, with a stated normalization (P-9, P-27).

**Strongest reading.** Nothing quantitative is shown about Mn 2p3/2 area versus exposure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; p. 7
- **Would settle it:** background-subtracted Mn 2p3/2 and Te 3d5/2 areas (with a sensitivity-factor ratio) at each exposure.
- **Summary:** The Mn-area statement rests on a visual impression in an offset, unlabelled plot, and the paper declines to quantify areas.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04 (G-03, F-04)
- Registry changes made in this phase: none
