# Phase 3: Group D, Calculations and mechanism

### D-01: Inconsistent with bulk ISHE

**Claim (verbatim).** "This non-monotonic behavior is inconsistent with a bulk inverse spin Hall mechanism" (Abstract; p. 12)

**Internal evidence.** The argument is that bulk ISHE saturates and does not turn over. The same paragraph, and the abstract, attribute the turnover to THz reabsorption, which applies to an ISHE emitter as much as to any other. Eq. (1) omits absorption and stack conductance, so it cannot turn over by construction.

**Literature.** In the standard description the emitted field is the converted current times the stack impedance [C-005], so a conducting conversion layer that has saturated makes the output fall with thickness. The cited THz analysis includes an absorption factor for this reason [C-004].

**Authors’ reply.** The Pt series saturates and does not fall up to 7 nm (Fig. 3b), so a bulk emitter need not turn over in this geometry. But that also counts against the reabsorption the authors give for the PtTe2 fall, and Pt and PtTe2 differ in optical and transport properties, none measured. The fall rests on one 20 ML sample (and a small step at 12 ML). The reply leaves the cause open rather than excluding bulk ISHE.

**Alternatives.** Bulk ISHE in PtTe2 with a short spin length, divided by a growing conductance, gives rise, maximum and decline. The estimate in C-07 gives a 10→20 ML ratio of 0.62–0.83 against 0.55 measured, so loading could supply much of the drop if its assumed conductivities apply.

**Standard practice.** P-4, P-10: no normalisation for absorption or impedance.

**Strongest reading.** The data show a turnover, which by itself does not identify the conversion mechanism.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract; p. 12; Eq. (1); C-004; C-005
- **Would settle it:** Normalise the series by measured absorptance and stack impedance, then test an ISHE-only fit.
- **Summary:** A turnover alone does not exclude bulk ISHE, since the loss the paper itself invokes would act on it too.

### D-02: Surface states and Rashba channels both contribute

**Claim (verbatim).** "spin-momentum-locked topological surface states and a thickness-dependent interfacial Rashba splitting both contribute and strengthen as the type-II Dirac band structure develops" (Abstract; p. 14; Conclusion)

**Internal evidence.** No measurement separates channels: one observable (amplitude against thickness) at one geometry. Support offered is the excess over the Pt curve (C-13), the turnover (D-01) and slab calculations of spin accumulation (Fig. 4) that give a total per layer, not a split into surface-state and Rashba parts.

**Literature.** Yan et al. report surface states in bulk PtTe2 connecting a gapped cone between Γ and M [C-002]. That makes the channels possible, not shown to act here. Abdukayumov et al. separate two regimes in PtSe2 only after normalising by absorption [C-006].

**Alternatives.** Bulk ISHE in PtTe2 with spin-absorption rise and impedance fall; interface intermixing with Co; ferromagnet self-emission at low thickness.

**Standard practice.** P-4, P-6: a reassignment of mechanism needs a measurement that differs between channels, such as an inserted spacer, reversed stacking order or normalised conversion efficiency.

**Strongest reading.** The data are compatible with interface and surface-state contributions, without requiring them.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Figs. 3, 4; C-006
- **Would settle it:** Spacer-insertion or stacking-order experiments with absorption-normalised amplitudes.
- **Summary:** No measurement or channel-resolved calculation shows either contribution; ordinary ISHE with loading is not excluded.

### D-03: Calculations reproduce the trend

**Claim (verbatim).** "First-principles calculations of the interfacial spin accumulation reproduce the experimental trend quantitatively" (Abstract; Conclusion)

**Internal evidence.** Calculated accumulation at 3, 6, 9 ML: 0.067, 0.101, 0.119; normalised to 9 ML 0.56, 0.85, 1.0. Measured, normalised to 10 ML: about 0.6 (interpolated at 3 ML), 0.88 (6 ML), 1.0. This agrees over 3–10 ML after a free scale and offset in Fig. 4e. The 1–2 ML turn-on is not calculated. At 12 ML theory is 1.02 and experiment 0.87; at 15–20 ML theory stays flat while experiment falls to 0.54.

**Literature.** Method details are in the missing Supplementary Information.

**Alternatives.** Any saturating function with a scale of a few layers would fit as well, since both axes are arbitrary.

**Standard practice.** P-12: the comparison is between different quantities (equilibrium-slab accumulation per electric field, and emitted THz field) with no conversion model.

**Strongest reading.** The calculated interface accumulation rises and saturates like the measured amplitude between 3 and 10 ML.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, 4e; Fig. 3a
- **Would settle it:** A calculation for 1–2 ML and a model that turns accumulation into emitted field including losses.
- **Summary:** Shape agreement over 3–10 ML only, with free scaling; neither the turn-on nor the decline is reproduced.

### D-04: Agreement over the full range

**Check.** Fig. 4e plots experiment only at 1, 2, 5, 8, 10 ML; the measured 12 and 20 ML values in Fig. 3a (0.88, 0.55) are left out. Theory starts at 3 ML and rises to 15 ML, where experiment falls. Neither end of the studied range agrees. The text’s "saturating gradually beyond 10 ML" is likewise not what Fig. 3a shows.

The authors could reply that the thick films are lowered by reabsorption, which a spin-accumulation calculation omits. That loss is not quantified, and 1–2 ML is not calculated, so “full range” still does not hold.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a versus Fig. 4e
- **Would settle it:** Plot all measured points and state the range of agreement.
- **Summary:** The plot omits the two thickest films, whose values oppose the calculated trend.

### D-05: Surface states sharpen with thickness

**Check.** Fig. 4a shows more subbands and stronger colour at 6 and 9 ML, with arrows near −0.5 eV. No layer projection identifies these as surface states, and no hybridisation gap is quantified. States 0.5 eV below E_F also do not enter a relaxation-time response at the Fermi level.

The accumulation in Fig. 4c is largest on the outer layers, which shows a surface-weighted response but does not identify topological states or a closing hybridisation gap at E_F.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Layer-projected bands and Fermi-surface spin textures per thickness.
- **Summary:** The band plots do not identify surface states or show their decoupling at the Fermi level.

### D-06: Bulk type-II cone in Fig. 4b

**Check.** Fig. 4b is along M–Γ–K. The type-II Dirac points of PtTe2 lie along Γ–A at k_z ≈ 0.35 c* [C-002], so the tilt that defines the phase cannot be seen in this cut. The caption’s white dashed E_F line is not visible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-002
- **Would settle it:** A cut along Γ–A through the Dirac point.
- **Summary:** The plotted in-plane cut cannot show the type-II tilt.

### D-07: Growth to 10 ML, saturation near 12

**Check.** The calculated values are at 3, 6, 9, 12, 15 ML: 0.067, 0.101, 0.119, 0.121, 0.124. There is no 10 ML point, and saturation is reached by 9 ML to within 4%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c inset
- **Would settle it:** Quote the calculated thicknesses.
- **Summary:** Monotonic growth and saturation are shown; saturation sets in by 9 ML and 10 ML was not calculated.

### D-08: Rashba splitting at the Co interface

**Claim (verbatim).** "the strengthening of interfacial Rashba splitting — is quantified through the calculated spin accumulation" (p. 16–17, Fig. 4c)

**Internal evidence.** The text ties this splitting to broken inversion symmetry "at the ferromagnet/PtTe2 interface". The caption describes PtTe2 slabs, and the layer profiles in Fig. 4c are antisymmetric: first and last layers are −0.073/0.071 (3 ML), −0.118/0.119 (9 ML), −0.121/0.121 (12 ML), −0.117/0.121 (15 ML), with 6 ML close (−0.099/0.112). Equal and opposite accumulation on the two faces is what an inversion-symmetric free slab gives. A slab with Co on one face would not be expected to show it. No splitting is extracted at any thickness.

**Literature.** The DFT section is in the missing Supplementary Information.

**Alternatives.** The accumulation at each face can come from the free slab’s own surface and local Rashba effects.

**Standard practice.** P-12.

**Authors’ reply.** The caption and p. 17 present PtTe2 slab profiles that peak “at the interface layer (top and bottom)”, which can stand as a proxy for interface response. It is a free-surface response, not a calculated Co/PtTe2 splitting; the DFT details that might show otherwise are unavailable.

**Strongest reading.** Free PtTe2 slabs carry opposite spin accumulations on their two faces that grow up to about 9 ML.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; p. 16–17
- **Would settle it:** Slab calculations including Co, with the splitting quantified against thickness.
- **Summary:** The calculated profiles are symmetric between the two faces, so they do not contain the Co interface the text invokes.

### D-09: Origin of the spin texture

**Check.** Fig. 4d shows a winding pattern at one thickness, with no band or layer decomposition and no comparison with another thickness or a system without interface. It cannot be assigned to helical surface states plus Rashba bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-08
- **Basis:** paper: Fig. 4d
- **Would settle it:** Band- and layer-resolved textures.
- **Summary:** One unresolved texture map does not assign its features to two mechanisms.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
