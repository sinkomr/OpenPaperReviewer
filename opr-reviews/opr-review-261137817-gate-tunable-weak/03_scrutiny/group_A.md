# Group A: Film, capping and Hall analysis

Re-read for this group: Sec. II (p. 4), Sec. III pp. 4-5, Fig. 2 (rendered page 11), Eqs. (1)-(2).

### A-01: Film growth and thickness

**Check.** The growth recipe is given in detail (cell temperatures, BEPs, HMDT pressure, plasma power), and Fig. 1(a,b) shows a film (002)pc reflection separate from the substrate peak and a rocking curve. The method for fixing the 15.4 nm thickness, and the substrate temperature, are not stated (P-23). Nothing in the paper depends on the thickness to better than a few nm, so the gap is noted only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Capped channel has lower resistivity

**Check.** Fig. 2(a) shows rho_xx for the capped channel at about 4.5-7 kOhm/sq and for the non-ALD channel at about 13-60 kOhm/sq over 1.7-300 K. The difference is large compared with any plausible error.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Hall density of the capped channel

**Check.** Fig. 2(b) red points read about 2.75 x 10^13 cm^-2 at 300 K and about 2.15 x 10^13 at 1.7 K, matching the text. Consistency check with Eq. (1): sigma = e n mu = 1.602e-19 x 2.16e17 m^-2 x 37.37e-4 m^2/Vs = 1.29e-4 S, i.e. about 7.7 kOhm/sq, which matches Fig. 2(a) at 1.7 K. The raw R_xy and the symmetrization (Supplementary Note 1) are not available (P-16), but the quantity is routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Low-temperature density drop attributed to freeze-out

**Claim (verbatim).** "suggesting the freeze-out of thermally populated carriers at low temperatures." (Sec. III, p. 5)

**Internal evidence.** The only evidence is the density drop in Fig. 2(b), which occurs below about 20 K, where rho_xx rises (Fig. 2a) and the WL correction becomes large (Fig. 3a). No Arrhenius analysis, activation energy, or ln T analysis is given. A degenerately doped film whose density is 2.2 x 10^13 cm^-2 at 1.7 K (n3D about 1.4 x 10^19 cm^-3) is not in a regime where thermal freeze-out is the expected first explanation.

**Literature.** The paper's own ref. [13] (Yue et al., opened in full) studied the same kind of La:SrSnO3 films. It found the same downturn in nominal density below 50 K, tested for freeze-out and rejected it: "Such downturn can be due to the carrier freeze-out effect. An Arrhenius behavior ... can therefore be expected, which is not the case in our data". The authors attributed the downturn instead to the electron-electron-interaction correction to R_H [C-001].

**Alternatives.** (i) The EEI correction to the Hall coefficient, Delta R_H/R_H = 2 Delta sigma/sigma, which produces an apparent density decrease with ln T dependence [C-001]. (ii) Symmetrization errors at low T, which the paper itself flags for the non-ALD channel. Nothing in the paper excludes (i).

**Standard practice.** An Arrhenius or ln T test of n(T), or a comparison of Delta R_H/R_H with Delta sigma/sigma (P-7, P-17).

**Strongest reading.** The nominal Hall density of the capped channel falls by about 22% between 300 and 1.7 K. Its origin is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Sec. III p. 5; C-001
- **Would settle it:** Plot n_H against 1/T and against ln T below 50 K and compare Delta R_H/R_H with Delta sigma/sigma.

### A-05: Hall mobility values and alpha = 0.063

**Check.** Fig. 2(c) red points run from about 47 at 300 K to about 37 cm^2/Vs at 1.7 K. From the two end points alone, alpha = ln(37.37/47.80)/ln(1.7/300) = 0.048, close to the fitted 0.063. sigma = e n mu at 300 K gives 1.602e-19 x 2.76e17 x 47.8e-4 = 2.11e-4 S (4.7 kOhm/sq), matching Fig. 2(a). The low-T Hall mobility includes quantum corrections to rho_xx and R_H (see A-04), so alpha is an effective number.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Small alpha means temperature-insensitive scattering, likely surface roughness

**Claim (verbatim).** "Such a small α indicates that carrier transport is dominated by temperature-insensitive scattering mechanisms, in this case likely surface roughness scattering18." (Sec. III, p. 5)

**Internal evidence.** A nearly temperature-independent mobility (A-05) does show that temperature-insensitive scattering dominates between 1.7 and 300 K. Nothing in the paper identifies which mechanism this is: no thickness, density or roughness dependence is shown.

**Literature.** Ref. [18] (abstract read [C-012]) concerns universal inversion-layer mobility in Si MOSFETs and field-dependent surface-roughness scattering. It is a different system, and the abstract does not address the temperature exponent. Ref. [9] (opened [C-007]) models SSO mobility as phonon-limited at high T, with ionized-impurity and Kondo scattering at low T.

**Alternatives.** In a degenerate electron gas, ionized-impurity scattering is itself nearly temperature independent (the T^1.5 law the paper quotes for the non-ALD channel applies to non-degenerate carriers). Neutral-defect and dislocation scattering are also nearly temperature independent. The paper excludes none of these.

**Standard practice.** Assigning a mechanism normally needs a dependence on the parameter that controls it (thickness, density, interface treatment) (P-7).

**Strongest reading.** Temperature-insensitive scattering dominates the Hall mobility of the capped channel. Which mechanism this is has not been established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Sec. III p. 5; C-007; C-012
- **Would settle it:** Mobility vs density (gate) or vs film thickness at fixed T, compared with roughness-limited and screened-impurity models.

### A-07: Non-ALD channel has lower density and mobility

**Check.** Fig. 2(b,c) black points at 300 K read about 1.7 x 10^13 cm^-2 and about 28 cm^2/Vs. sigma = 1.602e-19 x 1.70e17 x 28.66e-4 = 7.8e-5 S (12.8 kOhm/sq), matching Fig. 2(a) at 300 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Capping enhances carrier density and mobility

**Claim (verbatim).** "Al2O3 dielectric capping layer enhances carrier density and mobility" (Abstract; Sec. III)

**Internal evidence.** The same sample was measured before and after ALD. At 300 K n2D rises from 1.70 to 2.76 x 10^13 cm^-2 (+62%) and mu_H from 28.66 to 47.80 cm^2/Vs (+67%) (Fig. 2b,c; A-07, A-03, A-05). The numbers are mutually consistent (A-03, A-07). There is one sample and one comparison, and no uncertainty on the room-temperature values beyond the Hall-slope error bars.

**Literature.** An increase in conductance after Al2O3 passivation at 200 C in SrSnO3 is reported in the abstract of ref. [19] [C-008] (it reports Ohmic contacts and a sheet resistance after passivation, without a before/after density comparison in the abstract).

**Alternatives.** The observation could be specific to this sample, or could come from the device processing between the two measurements (photolithography, the 200 C ALD step). The claim as worded attributes the change to the capping layer, and "capping" in practice includes the ALD process, so this wording is acceptable. The mechanism is A-09.

**Standard practice.** Replication on more than one sample (P-12, P-30); a control that went through the 200 C cycle without Al2O3 (P-24) would separate process from layer. For the observation itself these are optional.

**Strongest reading.** For this sample, Al2O3 ALD capping raised the Hall density and mobility by about 60-70% at room temperature.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a-c)

### A-09: Mechanism: modulation doping and improved screening

**Claim (verbatim).** "consistent with dielectric-induced modulation doping and improved screening of charged impurities." (Abstract; Sec. III p. 5)

**Internal evidence.** The paper offers only the before/after numbers. Neither proposed mechanism is tested: no fixed-charge density in the Al2O3 is estimated, nothing is compared with the 1.06 x 10^13 cm^-2 density increase, and no mobility-vs-density relation separates screening from a change in the defect population.

**Literature.** Ref. [19] is the only support for "previous reports of dielectric-induced modulation doping". Only its abstract could be read [C-008]. The abstract reports contact resistance and sheet resistance after Al2O3 passivation at 200 C but does not mention modulation doping, so the attribution could not be checked. Refs. [6] and [9] (opened [C-002], [C-007]) report that thin La/Nd-doped SSO films are strongly compensated by surface depletion: "the surface was responsible for this compensation" [C-007]. This makes surface passivation by the Al2O3 an obvious alternative.

**Alternatives.** (i) Passivation of surface acceptor states, reducing surface depletion in a 15 nm film. (ii) Chemical reduction or oxygen-vacancy formation from the ALD precursor or the 200 C step. (iii) Positive fixed charge in Al2O3 (the authors' proposal). (i)-(iii) all predict more carriers. Higher density with less compensation also raises mobility, so the mobility rise does not discriminate either. "Consistent with" is true, but nothing makes the stated mechanism preferable to the others.

**Standard practice.** A control annealed at 200 C without deposition, capacitance-voltage or flat-band data on the gate stack, or a thickness series (P-6, P-7, P-24).

**Strongest reading.** The increase is consistent with modulation doping and screening, and equally with surface passivation or process-induced doping. The mechanism is not identified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 5, Fig. 2; C-002; C-007; C-008
- **Would settle it:** A sister sample taken through the 200 C ALD thermal and precursor cycle without (or with a removable) Al2O3 layer, plus C-V data giving the fixed-charge density in the Al2O3.

### A-10: Non-ALD low-T data set aside

**Check.** The paper states the reason (channel resistance approaching the 10 MOhm lock-in input impedance, rising out-of-phase signal, symmetrization mixing) and restricts WL analysis to the capped channel. This is appropriate practice (P-33, P-34). One caveat: the non-ALD alpha = 0.504 fit in Fig. 2(c) uses the same low-T points that are called unreliable.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05 (densities and mobilities used for kF l estimates in later groups), A-08
- Registry changes made in this phase: none
