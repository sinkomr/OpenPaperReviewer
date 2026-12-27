# Group E: STM/STS surface and electronic structure

### E-01: RMS roughness falls from 27.23 to 12.52 nm

**Claim (verbatim).** "A clear decrease in RMS roughness was observed from 27.23 nm when freshly exfoliated to 12.52 nm after exposure" (Sec. IV.v, p. 6)

**Internal evidence.** No STM image appears anywhere in the paper. RMS roughness depends strongly on scan size and levelling, neither stated. Four-digit values come with no spread.

**Alternatives.** Two different areas of an exfoliated surface, with different steps, differ by this much without any adlayer.

**Standard practice.** P-24.

**Strongest reading.** Two roughness numbers are reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.v; no topography figure
- **Would settle it:** STM or AFM images of both states at equal scan size, with roughness from several areas.
- **Summary:** No topography image, scan size, number of areas or uncertainty is given.

### E-02: Roughness change indicates an adlayer

**Claim (verbatim).** "The STM analysis shows a clear change in surface roughness which indicates the formation of an adlayer on the surface of the sample." (Abstract; Sec. IV.v)

**Internal evidence.** The only support is E-01. A drop in RMS roughness is not a signature of added material, and the areas imaged are not shown to be the same (the sample was removed to the load lock).

**Literature.** XPS independently shows surface oxidation (D-06), which makes a surface layer likely, but that is not what this sentence rests on.

**Severity.** The STM argument fails, but the adlayer conclusion survives in a narrower form on the XPS result (Sec. IV.iv; Fig. 8c), so the finding is Major, not Critical.

**Alternatives.** Different area, different tip condition, or unstable tunnelling on an oxidised surface.

**Standard practice.** P-24.

**Strongest reading.** An oxidised surface layer forms on air exposure, shown by XPS. The STM roughness values do not show it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.v, no topography figure; Fig. 8a,c
- **Would settle it:** Same-area imaging before and after exposure, with step heights or an adlayer thickness.
- **Summary:** XPS supports an oxidised surface layer; roughness values without images do not show one.

### E-03: Metallic I-V on the fresh surface

**Check.** Fig. 9a is linear through the origin over +/- 25 mV, consistent with finite density of states at the Fermi level as expected for TiTe2 [C-001]. "Flat band" adds nothing testable, and no dI/dV is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a, p. 15; C-001
- **Summary:** The fresh surface gives a linear I-V through zero, as expected for a (semi)metal.

### E-04: Metal-to-semiconductor transition on air exposure

**Claim (verbatim).** "find a metal-to-semiconductor transition at the surface" (Abstract; Sec. IV.v; Fig. 9)

**Internal evidence.** Fig. 9b shows near-zero current from about -8 to +8 mV. Sec. III states 298 K. Fermi-Dirac broadening of the tunnelling electrons is about 3.5 kT = 90 meV. For a symmetric hard gap Eg in an otherwise flat density of states, the zero-bias conductance relative to the normal value is 1 - tanh(Eg/4kT): with kT = 25.7 meV this is 0.92 for Eg = 8.22 meV and 0.85 for Eg = 16 meV, not near zero. The stated set-point (1 nA at 1.1 V) does not match 1 nA at about 22 mV, and Fig. 9a (80 pA) and 9b (1 nA) differ in current scale by more than ten, so the two curves are not shown to be comparable. Only one curve per state is shown.

**Literature.** Thermal broadening of tunnelling spectra is 3.5 kT [C-011].

**Alternatives.** A poorly conducting or charging layer in series with the junction, a tip picking up insulating material, mechanical or feedback artefacts, or amplifier range or offset effects. The steps in both curves at similar bias suggest instrumental structure.

**Standard practice.** P-25 and P-26: spectra with conditions, replicates and a gap-extraction procedure.

**Strongest reading.** The exposed surface gave a strongly nonlinear I-V unlike the fresh one, so the junction changed. That the surface became a semiconductor is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 9b; C-011
- **Would settle it:** dI/dV spectra at 298 K and low temperature on several spots of both states, with set-points stated, over a bias range of several hundred meV.
- **Summary:** One nonlinear I-V whose sharp 16 mV-wide flat region cannot be a density-of-states gap at 298 K.

### E-05: n-type before, p-type after

**Claim (verbatim).** "This suggests an n-type behavior in vacuum and p-type after exposure, due to p-doping effects as a result of surface contamination." (Sec. IV.v, p. 6)

**Internal evidence.** Fig. 9a is linear through zero, with no band edge or rectification to mark n-type. In Fig. 9b the onsets are at similar magnitude on both sides (about -9 and +8 mV), so the Fermi level sits near the middle of the suppressed region and not toward the valence band.

**Alternatives.** No carrier type is defined by these curves.

**Standard practice.** P-25.

**Strongest reading.** No doping type can be read from the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9a,b
- **Would settle it:** Gap position relative to the Fermi level from dI/dV over a wide range, or Hall or thermopower data.
- **Summary:** Fig. 9 shows a metallic straight line and a nearly symmetric gap; neither indicates a carrier type.

### E-06: Bandgap of 8.22 meV

**Claim (verbatim).** "The semiconducting phase shows a small bandgap of around 8.22 meV." (Sec. IV.v, p. 6)

**Internal evidence.** No procedure or uncertainty is given. The flat region read from Fig. 9b is about 16 +/- 2 mV wide. At 298 K (kT = 25.7 meV) an 8.22 meV gap leaves 92% of the zero-bias conductance, 1 - tanh(8.22/102.7) = 0.92.

**Literature.** [C-011] for thermal broadening of 3.5 kT.

**Alternatives.** The suppression arises from something other than a sample density-of-states gap (see E-04).

**Standard practice.** P-26.

**Strongest reading.** No gap value is established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 9b; C-011
- **Would settle it:** The extraction procedure, and temperature-dependent spectroscopy.
- **Summary:** At 298 K such a gap would barely affect the I-V, and the plot's flat region is about twice as wide.

### E-07: Metallic behaviour returns on re-exfoliation

**Claim (verbatim).** "The air-exposed sample was exfoliated in vacuum again where the metallic behavior resurfaced" (Sec. IV.v, p. 6)

**Internal evidence.** Fig. 9 shows only "exfoliated" and "exposed". Sec. III says the process was repeated "several times" without numbers or data.

**Alternatives.** None can be assessed without the data.

**Standard practice.** P-8.

**Strongest reading.** The reversal is reported in words.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.v; Fig. 9 has two panels only
- **Would settle it:** The third-state spectra, over several cycles.
- **Summary:** No spectrum from the re-exfoliated surface is shown and repetitions are not counted.

### E-08: Reconstruction confined to the surface

**Claim (verbatim).** "Thus, we can safely say that the reconstruction happens only at the surface, preserving the crystallinity in the bulk sample underneath the surface." (Sec. IV.v, p. 6)

**Internal evidence.** No structural measurement compares the interior before and after exposure.

**Alternatives.** Damage depth unknown; exfoliation could remove a thick altered layer.

**Standard practice.** A depth statement needs a depth-sensitive probe.

**Strongest reading.** If E-07 is as described, fresh cleaves again give metallic curves.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: Sec. IV.v
- **Would settle it:** Depth-resolved measurement (cross-section TEM or angle-resolved XPS).
- **Summary:** Rests on spectra that are not shown; crystallinity below the surface is not probed.

### E-09: Adlayers decrease conductivity

**Claim (verbatim).** "decreasing the conductivity of the material that results in semiconducting density of states as seen in the STS profile" (Sec. IV.v, p. 6)

**Internal evidence.** Tunnel current depends on tip height. In fact Fig. 9b reaches 1 nA where Fig. 9a reaches about 80 pA, so the plots do not show lower conductance overall.

**Alternatives.** Different tip-sample distance.

**Standard practice.** P-25.

**Strongest reading.** Low-bias current is suppressed on the exposed surface.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9; Sec. III
- **Would settle it:** Transport measurement, or spectra at identical set-points.
- **Summary:** No conductivity is measured, and the curves cannot be compared without set-points.

### E-10: Disorder prevents atomic resolution

**Claim (verbatim).** "The disorder caused by rapid surface reconstruction also prevents the atomic resolution imaging in STM." (Sec. IV.v, p. 6)

**Internal evidence.** No STM image is shown, including of the fresh surface.

**Alternatives.** Room-temperature drift, vibration, tip condition, or the 27 nm roughness of the fresh surface.

**Standard practice.** P-24.

**Strongest reading.** Atomic resolution was not obtained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.v
- **Would settle it:** Images of fresh and exposed surfaces.
- **Summary:** No images are shown, and other causes of poor resolution are not excluded.

### E-11: Adlayers cause the SAED extra spots

**Claim (verbatim).** "These adlayer(s) also contribute to the super periodic structure seen previously in the SAED pattern, where we observe additional diffraction spots corresponding to the diffraction planes of Ti and Te oxides and hydroxides." (Sec. IV.v, p. 6)

**Internal evidence.** No d-spacings are reported for the extra spots. The SAED specimen was sonicated in ethanol and changed under the beam; the STM adlayer formed on a cleaved surface in air.

**Alternatives.** Split spots from misoriented fragments.

**Standard practice.** P-18.

**Strongest reading.** Nothing about the phases responsible for the extra intensity is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Sec. IV.ii
- **Would settle it:** Indexing of the extra reflections against TiO2, TeO2 and Te(OH)6.
- **Summary:** No spot is indexed to any oxide or hydroxide, and the two samples had different histories.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 8 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04, E-06
- Registry changes made in this phase: none
