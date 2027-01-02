# Group D: monolayer normal state

### D-01: First quantum oscillations in the doped metallic state

**Claim (verbatim).** "Exfoliated monolayers show quantum oscillations for the first time in the electrostatically doped metallic states" (Abstract)

**Internal evidence.** Fig. 2 shows clear gate-periodic SdH oscillations and fans on both sides (hole side in Fig. 2a). p.3 words the priority more narrowly: "unlike in any previous samples, oscillations periodic in 𝑛𝑒 can be seen in the metallic regions." The Abstract and Introduction carry no such qualifier. One device.

**Literature.** Wang et al. (Nature 2021), not cited, report for an optimized device (#3) that they "can clearly resolve QOs not only in the insulating regime but also in the metallic regime", with electron-like and hole-like frequencies tuned by gate (Extended Data Fig. 3) [C-003]. Their devices #1 and #2 showed none or very weak ones, and their analysis is FFT of R(B) at fixed gates with a less developed picture.

**Alternatives.** The authors may mean oscillations periodic in density (p.3), resolved as Landau fans with determinable degeneracy. Wang et al. analyse FFTs in 1/B at fixed gates, so that narrower statement survives; the Abstract wording does not.

**Standard practice.** A priority claim needs the earlier work discussed (P-9).

**Strongest reading.** The priority wording is contradicted by an opened source; what stands is much clearer oscillations than before, mapped as fans against density and showing degeneracies and field splitting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** A direct discussion of Wang et al.'s device #3.
- **Summary:** Quantum oscillations in doped metallic monolayer WTe2 were reported in 2021.

### D-02: Onset near 3 T

**Check.** Fig. 2b and S3.1 show oscillations from about 3 T (SI: 3.4 T), giving 1/B about 3000 cm2/Vs, as in the bulk estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. S3.1
- **Summary:** The onset is visible in the data.

### D-03: Mean free path about 1 um

**Claim (verbatim).** "we estimate this to be comparable with the transport mobility (allowing for uncertainty in sample geometry), indicating a mean free path on the order of 1 μm (see SI3)." (p.3)

**Internal evidence.** SI3: mu = 1/(60 Ohm x 1e17 m-2 x 1.60e-19 C) = 1.04 m2/Vs. For degeneracy 4, kF = sqrt(pi n) = 5.6e8 m-1, and l = hbar kF mu/e = (1.05e-34 x 5.6e8 x 1.04)/1.60e-19 = 3.8e-7 m, about 0.4 um. SI3 writes l = 2 hbar (pi^3 n)^(1/2) mu/e and gets about 2 um; that expression is 2 pi times the Drude one.

**Literature.** Textbook Drude relation.

**Alternatives.** The unknown geometry factor (taken as 1) could change rho; the authors give no range.

**Standard practice.** Correct formula and an error from geometry (P-4).

**Strongest reading.** A mean free path of about 0.4 um at 1e13 cm-2, times the geometry factor. The main text's "on the order of 1 μm" with its geometry caveat covers this as an order of magnitude; the SI value of 2 um and its formula do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI3
- **Would settle it:** Sheet resistance in a defined geometry.
- **Summary:** Order of 1 um holds loosely; the paper's mobility and density give 0.4 um, and the SI formula and 2 um value are 2 pi too large.

### D-04: Fermi liquids

**Claim (verbatim).** "confirming that both hole- and electron-doped metallic states are Fermi liquids" (p.2)

**Internal evidence.** SdH periodic in density with the expected degeneracy shows sharp Fermi surfaces. No temperature dependence of amplitude (LK) or of resistivity is given for the monolayer.

**Literature.** Quantum oscillations also occur in the insulating state of this material [C-003], so oscillations alone are not a Fermi-liquid test here.

**Alternatives.** Not excluded beyond the metallic resistance.

**Standard practice.** LK temperature analysis (P-8).

**Strongest reading.** Both doped states have well-defined Fermi surfaces, consistent with Fermi-liquid behaviour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-003
- **Would settle it:** Temperature dependence of the SdH amplitude on both sides.
- **Summary:** Consistent with, but not a test of, Fermi-liquid behaviour.

### D-05: Degeneracies 2 (holes) and 4 (electrons)

**Claim (verbatim).** "thus confirming the expected double spin degeneracy of the valence band edge at 𝛤 and the four-fold degeneracy of the conduction band (CB) edge due to the valleys at 𝛬 and 𝛬′" (p.3)

**Internal evidence.** Combs in Fig. 2a: hole-side spacing about 0.41e12 cm-2, electron-side about 0.83e12, against 2eB/h = 0.435e12 and 4eB/h = 0.87e12 at 9 T. The factor of two is independent of calibration. The absolute values depend on the capacitance, which SI2 fits from the oscillations; 6.4 fF/um2 with the stated 4 nm hBN implies a dielectric constant of about 2.9, which rules out half or double degeneracies.

**Literature.** Agrees with the expected band structure [C-010].

**Alternatives.** Circular calibration: answered by the geometric check above (P-19).

**Standard practice.** State the independent capacitance estimate (P-17).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, SI2
- **Summary:** Period ratio and hBN geometry give the stated degeneracies.

### D-06: Density calibration from the fan

**Claim (verbatim).** "The straightness of the fan shows that 𝑛𝑒 is linear in both gate voltages, and thereby provides the calibration for the 𝑛𝑒 axis that we have used throughout." (p.3)

**Internal evidence.** Fig. 2b is at D = 0, so the two gates move in a fixed ratio; one fan constrains one combination. Converting slope to density assumes the degeneracy. SI2 says both capacitances were fitted "with gate voltage", gives them as "C_tg" twice, and does not show that fit.

**Literature.** Others compute density from hBN thickness [C-003].

**Alternatives.** The calibration is probably right (D-05 check) but the stated route is incomplete.

**Standard practice.** Fans along two gate directions, or geometric capacitance (P-17).

**Strongest reading.** Density is linear in gate voltage along the path shown; scale fixed once degeneracy 4 is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, SI2
- **Would settle it:** The two-gate fit and hBN thicknesses.
- **Summary:** The fan shown cannot by itself calibrate both gates or the degeneracy.

### D-07: Spin lifting at high field

**Check.** Worded as "indications"; faint intermediate minima near 9 T in Fig. 2b are consistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Hedged statement matching the faint feature.

### D-08: Field-induced splitting interpretation

**Claim (verbatim).** "This can be explained by a Rashba-like effect of the electric field, which breaks the centrosymmetry of the monolayer and linearly splits the valleys for each spin (or, alternatively, the spins for each valley)" (p.3)

**Internal evidence.** Amplitude varies with D only on the electron side; two fan families at D = -1.25 V/nm.

**Literature.** Xu et al. calculate a field-induced splitting of the conduction-band edge near Q, Q' with weak effect elsewhere [C-010]. By time reversal the two valleys stay degenerate at B = 0, so "spins within each valley" is the accurate form, which the paper allows.

**Alternatives.** Zeeman splitting combined with field-dependent splitting; the paper invokes both (SI4). Disorder changing with D is not tested but would not shift phase linearly.

**Standard practice.** B-dependence of the node position (P-8).

**Strongest reading.** As worded ("can be explained").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,c; C-010
- **Summary:** A symmetry-allowed splitting explains the beating, and the wording claims no more.

### D-09: Splitting value 1.4 meV

**Claim (verbatim).** "we can estimate the valley splitting to be 𝛥𝐸𝑣 = 𝛥𝑛𝑒 /𝑁𝑒 ≈ 1.4 meV." (p.3)

**Internal evidence.** 5e11/3.7e11 = 1.35 meV at D = -1.25 V/nm, i.e. about 1.1 meV per V/nm. SI4 instead states 1.4 meV per V/nm (1.75 meV at -1.25). The dotted lines of Fig. S4.1 (read: slopes about +0.17 and -0.11e12 cm-2 per V/nm) separate at about 0.28e12 per V/nm, which gives 0.75 meV per V/nm (the two slopes differ in size, although the caption calls them equal and opposite); they cross near D = +0.5 V/nm, not 0. The amplitude node at about -0.7 V/nm, if it is a half-period offset of two fans (period 4eB/h = 8.7e11 at 9 T), requires about 6e11 per V/nm, about 1.7 meV per V/nm. In SI2, D = C_bg V_bg - C_tg V_tg lacks the usual factor 1/2 [C-003, C-010], and the Fig. 2a axis slope confirms it was plotted that way, so all D values are twice the conventional ones.

**Literature.** N_e = 3.7e11 cm-2 meV-1 is the compressibility fit of ref. 18 [C-012].

**Alternatives.** Zeeman splitting and an offset at D = 0 can move the node positions; the paper does not model them quantitatively.

**Standard practice.** A fit of node field versus B and D with uncertainty (P-16, P-20).

**Strongest reading.** A splitting of order 1 meV at an applied field of order 1 V/nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, SI2, SI4, Fig. S4.1; C-010
- **Would settle it:** FFT or fit of oscillations versus D at several B, with a stated D definition and error bar.
- **Summary:** Order of magnitude is shown; the value differs between main text, SI, drawn fit lines and node positions, and D is doubled.

### D-10: Comparison with 72 meV

**Claim (verbatim).** "This is much smaller than the 72 meV at 1 V/nm calculated in Ref. 32." (SI4)

**Internal evidence.** None beyond D-09.

**Literature.** The arXiv version of ref. 32 states no 72 meV in its text. Its calculations are labelled by a field E inside the layer, related to D by D = eps_WTe2 E [C-010], whereas the experiment quotes D/eps0. The comparison therefore mixes the two unless screening is included. The published version was not opened.

**Alternatives.** The number may be in the published version or read from a figure.

**Standard practice.** Compare at the same internal field (P-20).

**Strongest reading.** The measured splitting per applied field is small compared with band-structure values.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010
- **Would settle it:** The location of the 72 meV value and the screening applied.
- **Summary:** The number was not found in the preprint of the cited work, and applied D is compared with an internal field.

### D-11: No D dependence on hole side

**Check.** Fig. 2a shows no evident amplitude node on the hole side; Xu et al. find the field effect weak away from Q, Q' [C-010], which supports "weak" rather than strictly "absent". The hole-side data are noisier and cover other D.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-010
- **Summary:** Consistent with the figure and the cited theory.

## Group D summary
- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
