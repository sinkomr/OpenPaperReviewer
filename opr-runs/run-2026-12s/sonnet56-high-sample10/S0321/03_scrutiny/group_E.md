# Group E: longitudinal scans

The path (2−q, 0, 4−2q) is exactly parallel to Q = (2, 0, 4), with |q| = 2.04 Å⁻¹ per r.l.u. for a = 5.26, c = 7.59 Å (lattice constants from general knowledge).

### E-01: LA phonon at 3.7 meV

**Claim (verbatim).** "At q = 0.1, an LA phonon is detected near 3.7 meV and partially overlaps with the first CF excitation." (p. 7)

**Internal evidence.** A peak is present at about 4.0 meV (300 K) and 3.0 meV (650, 750 K) (Fig. 3). Calculation: at q = 0.1, |q| = 0.204 Å⁻¹, so 3.7 meV gives E/(ħ|q|) ≈ 2.8 km/s and 3.0 meV gives 2.2 km/s. The transverse mode of the same crystal gives about 3.5 km/s (C-01). A longitudinal wave slower than a transverse one in the same plane is not expected for a stiff oxide. The paper's DFT puts the longitudinal mode at 6.95 meV here (Fig. 4a), a factor 1.9 higher.

**Literature.** No elastic constants or phonon data for ErFeO3 were opened.

**Alternatives.** Transverse phonon intensity admitted by the finite momentum resolution of an open collimation (vertical and horizontal), or another low-energy signal. The paper shows no resolution simulation that excludes this (P-20, P-23).

**Standard practice.** Check the mode energy against sound velocities or a resolution-convoluted phonon calculation.

**Authors' strongest reply.** The peak "partially overlaps" with the CF level, and coupling to it could push a longitudinal mode below its bare energy. Overlap does not explain a value below the transverse mode, and the paper neither argues nor models such a softening.

**Strongest reading.** A low-energy peak that weakens with q is present; its identification as the LA phonon is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4a
- **Would settle it:** elastic constants of ErFeO3, or a resolution-convoluted simulation using them.
- **Summary:** The implied velocity is below the transverse one and half the DFT value.

### E-02: two CF peaks at 300 K

**Check.** Fig. 4a gives 5.25–5.35 and 12.5–12.9 meV at q = 0.1–0.5, and Fig. 3a shows them (CF1 as a shoulder under the q = 0.1 peak).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4a
- **Summary:** Both peaks are fitted at all q.

### E-03: no anomalies at 300 K

**Claim (verbatim).** "both CF excitation energies remain nearly unchanged, and no obvious anomalies are observed in either their intensities or linewidths." (p. 7)

**Internal evidence.** Energies are flat (Fig. 4a). CF2 area rises 1.2→2.0×10³ and width 2.75→3.8 meV, within large error bars (Fig. 4b,c). CF1 areas and widths are not plotted (P-16).

**Literature.** None needed.

**Alternatives.** Not applicable to a null result.

**Standard practice.** Show the fitted parameters for both levels.

**Strongest reading.** Both energies and the CF2 area and width show no significant change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** plot CF1 areas and widths.
- **Summary:** CF1 intensity and width are not shown.

### E-04: q = 0.1 at high T

**Check.** No peak near 12.5 meV is fitted at q = 0.1 at 650/750 K and the low peak is much stronger (Fig. 3b,c), but it is at about 3.0 meV, not 3.7 meV. That 0.7 meV shift from 300 K is not mentioned.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** give the fitted energy at each temperature.
- **Summary:** The high-temperature peak is near 3.0 meV.

### E-05: 10 meV peak as the LA phonon

**Claim (verbatim).** "The higher-energy peak appears near 10 meV … Comparison with the calculated longitudinal phonon dispersion indicates that this feature is consistent with the LA phonon mode." (p. 8)

**Internal evidence.** Fitted 9.75 and 10.15 meV at q = 0.2; DFT 10.5 meV. But DFT gives 6.95 meV at q = 0.1 where the paper assigns the LA phonon at 3.0–3.7 meV. An acoustic branch that is sine-like from the zone centre has E(0.2) ≤ 2E(0.1) ≈ 7.4 meV, so the two assignments cannot both be the same branch. The text also says the LA phonon "can be clearly identified only in the q = 0.1 scan" (p. 7).

**Literature.** None.

**Alternatives.** The CF2 level at reduced energy, an excited-state transition (13.43→25.64 = 12.2; 5.79→13.43 = 7.6 meV [C-015]), or another phonon branch.

**Standard practice.** One consistent branch assignment with intensities (P-23).

**Authors' strongest reply.** 9.75–10.15 meV agrees with the DFT 10.5 meV. It does, but the same calculation misses, by about a factor of two, the q = 0.1 energy that the paper assigns to the same branch.

**Strongest reading.** A peak near 10 meV at q = 0.2 coincides with a calculated mode.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4a; C-015
- **Would settle it:** phonon intensity calculation with the resolution, at a low-CF-intensity zone.
- **Summary:** Incompatible with the q = 0.1 LA assignment on one acoustic branch.

Minor: the longitudinal coupling argument (pp. 8–9) rests on the upper-level values at q = 0.3–0.5 and the calculated LA branch, not on this q = 0.2 assignment; withdrawing it leaves that argument as written, and its own weaknesses are judged in E-08.

### E-06: CF1 shifts to 7 meV

**Claim (verbatim).** "At both 650 K and 750 K, the first CF excitation shifts upward from approximately 5.3 meV to about 7 meV." (p. 8, q = 0.3)

**Internal evidence.** A broad weak peak is fitted at 6.9–7.0 meV (Figs. 3b,c, 4a). Nothing identifies it as the displaced 0→1 transition.

**Literature.** An excited-state transition between the first and second excited doublets was observed near 7.5 meV in ErFeO3, growing on heating (measured to 150 K) [C-015]. With the paper's own values, 12.5 − 5.3 = 7.2 meV. At 650–750 K the first excited doublet holds 0.90–0.91 of the ground-doublet population (group D table), so this transition is expected to be present.

**Alternatives.** (a) the excited-state transition, alone or blended with 0→1; (b) a phonon; (c) a coupled mode. The paper considers only (c).

**Authors' strongest reply.** An excited-state line should not depend on q, yet no 7 meV peak is fitted at q = 0.2, 0.4 or 0.5. But one low peak is fitted per high-temperature scan, it is broad and weak, no two-component fit is shown and no areas of the lower level are plotted, so the q pattern does not yet exclude a blend of the 0→1 and excited-state lines. This is a judgement, hence Confidence Medium.

**Standard practice.** Compare with a calculated CF spectrum at temperature (P-19).

**Strongest reading.** A broad excitation near 7 meV exists at q = 0.3 at high T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-015; paper: Figs. 3b,c, 4a
- **Would settle it:** a low-|Q| scan at 650 K: the excited-state line is q-independent and follows the magnetic form factor.
- **Summary:** An ordinary excited-state CF transition at about 7 meV is not considered.

### E-07: 11.4 meV at 750 K

**Check.** Fig. 4a shows 750 K values of 11.1 meV (q = 0.4) and 10.9 meV (q = 0.5), read to ±0.15 meV; neither is 11.4. The legends of Figs. 4b and 4c swap the symbols for 650 and 750 K, but 4a's legend gives the values above; the 650 K points are 11.6 and 11.05. If 4a carried the same swap as 4c, the 750 K values would be 11.6 and 11.05 (mean 11.3), so Confidence is Medium.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** a table of fitted energies.
- **Summary:** The plotted 750 K values are 11.1 and 10.9 meV.

### E-08: CF2 coupled to the LA phonon

**Claim (verbatim).** "The persistence of the CF peak at high q, together with its phonon-like momentum dependence, provides strong evidence that the second CF excitation remains coupled to the LA phonon" (p. 8–9)

**Internal evidence.** At 650/750 K the fitted energy falls 12.0–12.3 → 10.9–11.05 meV from q = 0.3 to 0.5 (Fig. 4a); DFT LA falls 11.0 → 9.0 meV. The fall is about half as large and offset by 1–2 meV. The calculation was not validated against data (F-08). At 300 K the same level is flat (12.9→12.5). The fall itself is about 3 combined errors at 650 K, better resolved than the transverse upturn. Persistence of a CF peak at high q is expected without coupling: q does not enter the population, and |Q| decreases along this path (from about 3.9 to 3.1 Å⁻¹), which raises the magnetic form factor.

**Literature.** [C-012] for the usual demonstration; Er–Er exchange disperses CF excitations at low temperature [C-016], a different regime.

**Alternatives.** Other phonon branches at 8–14 meV for |q| ≳ 0.2 (Fig. 5b) contributing to one fitted peak; excited-state transitions whose weight changes the fitted centre; fit background. None excluded (P-7, P-20).

**Authors' strongest reply.** The level is flat at 300 K and falls by about 1.2 meV from q = 0.3 to 0.5 at 650 and 750 K, and an isolated level in a paramagnet should not disperse. This is the most persuasive single observation in the paper. It does not establish coupling to the LA phonon, because one peak is fitted where several calculated branches (Fig. 5b) and an excited-state transition near 12.2 meV [C-015] can contribute with q-dependent weights.

**Standard practice.** Separate the lattice and magnetic parts of the peak, or model the coupled response.

**Strongest reading.** The fitted 11–12 meV centre at high T decreases with q between 0.3 and 0.5 by about 1 meV.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 5b
- **Would settle it:** the same q path in a low-|Q| zone, where phonon intensity is small, showing whether the CF energy still disperses.
- **Summary:** Resemblance to an unvalidated DFT branch does not separate coupling from overlapping modes.

### E-09: CF1 coupled to the LA phonon

**Claim (verbatim).** "This evolution suggests that the excitation does not behave as an isolated CF transition. Instead, its energy and spectral weight vary systematically with q, consistent with interactions with the LA phonon branch." (p. 8)

**Internal evidence.** At high T, CF1 has fitted energies only at q = 0.2 (5.3–5.5) and q = 0.3 (6.9–7.0) (Fig. 4a); no CF1 area or width is plotted at any temperature, so "spectral weight" variation is judged by eye. The text's detection at q = 0.4, 650 K has no plotted point.

**Literature.** None.

**Alternatives.** The excited-state transition (E-06); the q = 0.1 signal and its resolution tail (E-01); weak-signal fitting.

**Standard practice.** Fitted areas with errors (P-16).

**Strongest reading.** The high-T spectrum between 5 and 8 meV differs between q = 0.2 and 0.3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b,c, 4
- **Would settle it:** plot CF1 areas and widths and compare with a CF calculation.
- **Summary:** Two energies and no intensities cannot show a systematic coupling.

### E-10: calculated LA intensity falls with q

**Check.** Fig. 5b shows the calculated acoustic intensity weakening strongly with |q|. The plotted path (2+q, 0, 4+2q) is the inversion partner of the measured one about (2, 0, 4). Other, weaker branches also cross the 8–14 meV range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** The calculated map shows the fall.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06, E-08
- Registry changes made in this phase: none
