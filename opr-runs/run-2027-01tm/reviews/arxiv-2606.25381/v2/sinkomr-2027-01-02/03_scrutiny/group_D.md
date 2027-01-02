# Group D

### D-01: identity of the 1 THz mode

**Claim (verbatim).** "The observed resonance near 1 THz corresponds to the surface-localized shear-vertical (SV) phonon mode." (Fig. 3 caption; Sec. III)

**Internal evidence.** No calculation, surface-sensitive test or angle or polarization dependence. The same feature is called near 0.7 THz at 220 K (Fig. 6) and 1 THz elsewhere.

**Literature.** Ref. [23], the basis given, reports the SV surface resonance of Pb0.7Sn0.3Se at about 9.0 meV (2.18 THz) in the trivial phase and 7.8 meV (1.89 THz) at the zone centre in the topological phase, dipping to 5.8 meV (1.40 THz) only at q = 0.12 1/angstrom [C-001]. Light couples near q = 0, so that resonance is not at 1 THz (4.1 meV). The composition (x = 0.30) and temperatures (200, 300 K) differ from this paper's. Ref. [27] tentatively ("perhaps") assigns a branch below 1.2 THz in an x = 0.21 film to SV modes, but it softens strongly on cooling, opposite to Fig. 4d [C-002].

**Alternatives.** A bulk polar mode (TO or disorder-activated), plasmon-phonon coupling with the bulk electrons, damage from hand polishing, or a processing artefact (Topic 1). The x = 0.15 control argues against a composition-independent artefact but not against the others. The feature also exists above Tp.

**Standard practice.** Identification normally needs independent phonon data at matching energy and a test of surface origin (P-14, P-3). For scale, a few-nanometre layer inside a micrometre penetration depth contributes of order 10^-3 of the response; the paper gives no estimate.

**Strongest reading.** A resonance-like feature near 0.9 THz is seen in the x = 0.23 crystal and not in the x = 0.15 one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: Fig. 6
- **Would settle it:** Thickness or surface-treatment dependence, and zone-centre surface-phonon data for x = 0.23.
- **Summary:** The main cited study puts the SV mode at 1.9-2.2 THz (x = 0.30); nothing else establishes a surface mode at 1 THz.

### D-02: Lorentzian to Fano evolution

**Claim (verbatim).** "at higher temperature, the surface resonance is rather Lorentzian, which upon cooling develops an “up-down”-like Fano-asymmetry component" (Sec. III)

**Internal evidence.** The sentence follows the account of the 220 K spectrum, which is single-peaked (Figs. 3c, 6), and the up-down feature of Fig. 4a grows strongly on cooling. That much holds. But the paper defines 1/q^2 = 0 as Lorentzian, and its own Fig. 4b gives 0.8-1.3 at 120-180 K, that is |q| near 1, a purely dispersive shape in Eq. (1) with no Lorentzian part; the 150 and 180 K traces are already up-down. The 220 K spectrum is modelled differently (two Lorentzians). In Eq. (1) 1/q^2 equals the ratio of trough to peak, so asymmetry is largest at 1/q^2 = 1 and larger values move towards a symmetric dip.

**Literature.** Eq. (1) and this convention follow [C-005].

**Alternatives.** A change of the subtracted background or model between 220 and 180 K (not described).

**Standard practice.** One model across all temperatures (P-12, P-8).

**Strongest reading.** The 220 K spectrum is single-peaked, and an up-down feature grows strongly on cooling. A change from Lorentzian to Fano shape tied to the topological phase is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b, Eq. (1)
- **Would settle it:** Fit 220 K with the same model as the lower temperatures and report q.
- **Summary:** The feature grows on cooling, but by the paper's own q it is already strongly asymmetric above Tp.

### D-03: quality and form of the Fano fits

**Claim (verbatim).** "the black-dashed lines represent the Fano-model fitting using Equation 1" (Fig. 4 caption)

**Internal evidence.** Fig. 4a dashed lines miss the points visibly at 40 and 80 K (peak at 0.77 THz undershot by about a quarter). Refitting the extracted vector data with Eq. (1) reproduces the paper's parameters at 40 K (1/q^2 = 2.66 against 2.75; f0 0.976 against 0.977; 2*pi*g 1.82 against 1.75) and closely at 80 and 110 K (2.29, 1.94 against 2.39, 2.08), but not at 125 K (1.46 against 1.02), with rms residual 1.8-3.3 plot units. Adding one constant reduces it to 0.6-1.1 (40-110 K). At 150 and 180 K no-baseline Eq. (1) cannot reproduce the data.

**Literature.** [C-005], the source of the method, subtracts a linear electronic background before fitting.

**Alternatives.** Not applicable.

**Standard practice.** Fit or subtract the electronic background and show residuals (P-12, P-5).

**Strongest reading.** Eq. (1) follows the qualitative shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-005
- **Would settle it:** Refit with a stated background and show residuals.
- **Summary:** Fits omit the background term and miss the data at low T.

### D-04: abrupt change of 1/q^2

**Claim (verbatim).** "The temperature-dependent 1/q 2 parameter depicts an abrupt change in the electron-phonon coupling strength near the phase transition point" (Fig. 4 caption; Sec. III)

**Internal evidence.** Fig. 4b jumps from 0.9 (120 K) to 2.1 (110 K). The plotted data do not jump: trough-to-peak ratio, from the offset zeros, about 1.2 (125 K), 1.4 (110 K), 1.6 (80 K), 1.7 (40 K). In refits with a constant baseline 1/q^2 is 0.93, 0.97, 0.89 and 0.95 at 125, 110, 80 and 40 K; with a linear baseline 1.18, 1.13, 0.96, 0.95, and it rises towards high T (3.4 at 180 K). No-baseline refits follow the paper at 40-110 K but give 1.46 at 125 K (paper 1.02); 120 K is not plotted.

**Literature.** [C-005] removes a linear background first.

**Alternatives.** Neglected background: it accounts for the whole low-temperature increase in these refits. Unstated processing differences between temperatures.

**Standard practice.** Show that the parameter survives reasonable background choices (P-5).

**Strongest reading.** The feature gets much stronger in amplitude on cooling, and if the plotted zero lines are physical its asymmetry grows gradually; an abrupt change of q is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b; C-005
- **Would settle it:** Refit of the raw spectra with a fitted background, including a 120 K trace.
- **Summary:** The jump is absent when a constant baseline is allowed in refits of the plotted data.

### D-05: mode absent in the x = 0.15 crystal

**Check.** Fig. 8b shows only broad smooth curvature, with no sharp up-down feature like Fig. 4a. The panel has no y-scale values and no imaginary part, and one crystal is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No comparable feature is visible in Fig. 8b.

### D-06: control as proof of the topological origin

**Claim (verbatim).** "our control measurements provide strong evidence that the observed renormalization originates from the interaction between the SV surface phonon and the emergent topological surface states" (App. E)

**Internal evidence.** The x = 0.23 crystal shows the feature both above and below Tp (Fig. 4a, 150 and 180 K), where it is in the trivial phase. The x = 0.15 crystal lacks it throughout. The feature does grow on cooling, but its presence or absence does not follow the topological phase. Carrier density and surface state of the two crystals are not compared.

**Literature.** [C-001] finds the SV resonance in the trivial phase too, so a surface phonon would not be expected to vanish with x = 0.15.

**Alternatives.** Composition changes carrier density, screening, disorder and phonon energies. None is excluded.

**Standard practice.** A control that differs only in the claimed cause (P-3).

**Strongest reading.** The feature depends on composition (or on the crystal).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 8b; C-001
- **Would settle it:** Controls matched in carrier density, several compositions, and a surface-sensitivity test.
- **Summary:** The feature persists in the trivial phase of x = 0.23, so the control does not isolate topology.

### D-07: linewidth and frequency values

**Claim (verbatim).** "we extract the temperature dependence of the linewidth and the frequency of the 1-THz mode" (Sec. III, Fig. 4c,d)

**Internal evidence.** f0 agrees with the feature position. gamma is labelled THz, but 1.5-2.0 in that unit cannot give features 0.3 THz apart: in Eq. (1) the extrema are at least one linewidth apart. The refits give g = 0.27-0.29 THz and 2*pi*g = 1.67-1.85, equal to the plotted gamma. So gamma is an angular rate, plotted beside an ordinary frequency, so a reader comparing width with frequency is off by 2*pi.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Consistent units and stated fit parameters (P-2, P-8).

**Strongest reading.** f0 is close to 0.8-1.0 THz; gamma/2pi is about 0.25-0.3 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 4a, 4c
- **Would settle it:** State the unit of gamma.
- **Summary:** The linewidth is an angular rate labelled THz.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04, D-07
- Registry changes made in this phase: splits or merges, or none: none
