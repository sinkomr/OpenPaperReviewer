# Phase 3: Group E, Electrical transport

### E-01: Contact resistance

**Check.** Two- and four-probe data coincide: about 4.8 µA at 5.85 mV, R ≈ 1.22 kΩ. This supports small contact resistance for that device, provided both used the same voltage span, which the main text does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The two I–V sets coincide to within the symbol size for the device shown.

### E-02: Room-temperature value of up to 295 S/cm

**Claim (verbatim).** "Cu2TBA single crystals exhibit exceptional charge transport capability along the stacking direction, reaching a room-temperature conductivity of up to 295 S/cm" (Results, p. 5; abstract; Fig. 4c)

**Internal evidence.** Figure 4c plots about 66 devices in seven batches, from 105 to 295 S/cm, median about 185 S/cm (read from the figure, ±3 S/cm). 295 is the maximum. No device dimensions, method of measuring them, or uncertainty appear in the main text; the cited Table S3 and Figs. S18–S20, not supplied, may hold them. Conductivity is σ = L/(R A). For the Fig. 4a device (R ≈ 1.22 kΩ), σ = 100–300 S/cm with L ≈ 4 µm (rough reading of the optical inset) needs A ≈ 0.11–0.33 µm², which is about the size at which optical images cannot resolve a cross-section.

**Literature.** Earlier single-crystal work had to estimate cross-sections from microscopy and reports contact and device-to-device variability [C-004].

**Alternatives.** Error in cross-section (a 20 % error in each transverse dimension is a 40 % error in σ); tail selection from a broad distribution; current also flowing through attached debris or neighbouring rods.

**Standard practice.** P-13: SEM or AFM dimensions for each device, with the value and its uncertainty, and the typical value quoted beside the maximum.

**Strongest reading.** Many crystals give room-temperature values of order 100–300 S/cm if the unreported geometry is right; the largest quoted is 295.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Per-device R, L and cross-section (AFM or cross-sectional SEM) with uncertainties.
- **Summary:** The value is the largest of about 66 devices; the dimensions that convert resistance to conductivity are not in the material available.

### E-03: Transport is along the stacking direction

**Claim (verbatim).** "High-quality Cu2TBA single crystals enable direct probing of intrinsic interlayer charge transport in the extended π-conjugated framework" (Results, p. 5; Fig. 4a)

**Internal evidence.** The out-of-plane reading requires the rod long axis to be c. Figure 4a shows a schematic with a c arrow. Figure 2a shows fringes in a rod with a 3.3 Å FFT spot, but the panel does not show the rod outline, so the fringe direction cannot be related to the long axis. The text states that the rods show stacking order along c (pp. 3–4) and along the stacking direction by SAED (Fig. S4); neither statement shows the long axis in the main text. The SI items (S4, S17) may.

**Literature.** Rod-shaped crystals of layered conductive MOFs commonly grow along the stacking axis [C-004], which makes the assignment likely.

**Alternatives.** Current partly in-plane if the long axis is not c, or through a misoriented or polycrystalline segment.

**Standard practice.** P-14: diffraction on the device or on rods from the same batch showing long axis ∥ c.

**Strongest reading.** Probably along c, by analogy and schematic; not demonstrated in what was available.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** A TEM image showing a whole rod with its fringes and indexed diffraction, or Fig. S17.
- **Summary:** That the rod long axis is the stacking axis is not shown in the main text.

### E-04: Crossover in temperature

**Check.** σ falls from about 115 S/cm at 266 K to about 110 S/cm at 300 K (4 %) in the one trace shown. Reversibility and reproducibility are addressed under E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Fig. 4b shows a maximum near 266 K and a fall of about 4 % to 300 K in one device.

### E-05: Intrinsic metallic behaviour

**Claim (verbatim).** "temperature-dependent conductivity measurements reveal intrinsic metallic-like transport behavior above 266 K" (Conclusion, p. 5; abstract)

**Internal evidence.** One device, one trace, starting at about 110 S/cm at 300 K (well below the 295 S/cm headline). Scan direction, atmosphere, rate and repeat cycles are not stated. The Conclusion says 'measurements', and the unsupplied Figs. S18–S20 may hold further traces.

**Literature.** Ref. 28 found semiconducting behaviour for the same framework as a pressed pellet, activated up to 300 K [C-001]; pellets include grain boundaries, so this does not by itself contradict a crystal result.

**Alternatives.** Loss or uptake of pore solvent or water on warming; doping changes in air; contact or strain changes from thermal expansion; self-heating. None is excluded by anything shown. A structural change is itself proposed by the paper (E-06).

**Standard practice.** P-15: several devices, warming and cooling, in vacuum or inert gas.

**Strongest reading.** In the device shown, conductivity has a broad maximum near 266 K with a weak negative slope above it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Cooling and warming σ(T) on several devices in vacuum, extended to at least 350 K.
- **Summary:** A 4 % fall over 34 K in one trace shows non-monotonic conduction, not that it is intrinsic or metallic.

### E-06: Stacking change explains crossover

**Claim (verbatim).** "may be associated with temperature-dependent changes in interlayer stacking, which could weaken electronic coupling between adjacent TBA ligands" (Results, p. 5)

**Internal evidence.** Hedged; no variable-temperature diffraction.

**Literature.** None cited.

**Alternatives.** Phonon scattering competing with thermally activated carriers or hopping between domains gives a σ(T) maximum without structural change.

**Standard practice.** Variable-temperature diffraction.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Variable-temperature diffraction between 150 and 300 K: the hypothesis fails if the stacking distance and slip change smoothly and negligibly through 266 K.
- **Summary:** No temperature-dependent structural data are shown.

### E-07: Activated regime

**Check.** From Fig. 4b, σ ≈ 51 S/cm at 150 K and 82.8 S/cm at 200 K: Ea = k ln(82.8/51)/(1/150 − 1/200) = 25 meV. Close to 26.3 meV. The range covered is only a factor of about 2 in σ, so the data do not single out an Arrhenius law over other hopping laws.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Two points read from Fig. 4b give about 25 meV.

### E-08: Reproducible and intrinsic

**Claim (verbatim).** "Consistently high conductivities across multiple batches of single-crystal devices support the reproducibility and intrinsic nature of interlayer transport (Figure 4c)." (Results, p. 5; Fig. 4c)

**Internal evidence.** Batch minima are about 105–122 S/cm and maxima about 237–295 S/cm. The spread within a batch is comparable to the overall spread.

**Literature.** Device variability in single-crystal MOF rods is reported [C-004].

**Alternatives.** Geometry error, defects and contacts can all give a broad device distribution that is reproducible across batches.

**Standard practice.** P-12: n per batch, median and spread, and any exclusion rule.

**Strongest reading.** The preparation reproducibly gives crystals of order 100–300 S/cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Correlation of σ with device length and cross-section, and a length-dependent measurement on one crystal.
- **Summary:** Values of order 100 S/cm recur in all batches; a factor 2.8 spread does not show the value is intrinsic.

### E-09: Highest reported for 2D c-MOFs

**Claim (verbatim).** "with an out-of-plane conductivity of 295 S/cm, the highest reported for 2D c-MOFs to date" (Abstract, p. 1; Fig. 4d)

**Internal evidence.** Figure 4d plots Ni3(HITP)2 (150 S/cm) as the next highest MOF value. The main text gives no source for any plotted point. The abstract introduces 2D c-MOFs as "a class of emerging van der Waals materials".

**Literature.** Pan et al. 2024 report single crystals of Cu3BHT, in a paper framed on 2D conjugated coordination polymers and c-MOFs, with four electrodes across a rod giving about 10^3 S/cm along [001] at 300 K, and describe its interlayer Cu–S bonds as non-van der Waals [C-002]. Ref. 22, cited by the paper, records Cu3(BHT) films at 1580 and 2500 S/cm (four-probe films) and treats it as the record among MOFs of low or minimal porosity [C-003]; see also [C-008].

**Alternatives.** The authors can reply that the abstract calls 2D c-MOFs "a class of emerging van der Waals materials", which excludes non-porous, covalently bonded Cu3BHT. That phrase describes the class; it is not stated as a restriction, and ref. 28, cited by the paper, says 2D c-MOFs reach up to 10^3 S/cm [C-001]. The record sentence still needs narrowing. Experts may weigh this differently.

**Standard practice.** P-9: state the class being ranked and include the higher reports outside it.

**Strongest reading.** 295 S/cm, if confirmed (E-02), would be the highest value this review found for stacking-direction transport in a van der Waals-stacked 2D c-MOF single crystal. This review did not survey that class exhaustively. As a statement about all 2D c-MOFs it does not hold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-003; paper: Fig. 4d
- **Would settle it:** Restrict the statement to van der Waals-stacked (porous) c-MOFs and give a sourced table that also lists Cu3BHT.
- **Summary:** Cu3BHT single crystals were reported near 10^3 S/cm out-of-plane in 2024; the record holds at most for van der Waals-stacked c-MOFs.

### E-10: Above most 2D materials

**Check.** Cited out-of-plane values are about 0.03 S/cm (MoS2 [C-005]) and about four orders below 200 S/cm (Ti3C2Tx [C-006]); Fig. 4d puts graphite at 5.24 S/cm. Even the lowest Cu2TBA device (105 S/cm) is above these, so a moderate geometry error would not change the order. The comparison assumes the current is along c, which could not be checked (E-03). 'Most' is not a survey, and metallic layered compounds may be higher.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-005; C-006
- **Summary:** Cross-plane values of layered solids in the cited sources are far below 100 S/cm, the low end of the measured range.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
