# Group B: Raman, calculations and magnetism

### B-01: None of the three techniques, as presented, shows interfacial

**Claim (verbatim).** "Rietveld-refined X-ray diffraction, high-resolution transmission electron microscopy, and Raman spectroscopy indicate interfacial lattice distortion." (Abstract)

**Internal evidence.** XRD: the paper states no shift (≤0.02°) and no broadening of BaTiO3 reflections, a null result for average strain. Bragg's law gives Δd/d = −cot θ Δθ; at 2θ = 31.6°, 0.02° limits mean strain to about 0.06%, far below the 4% mismatch invoked. HRTEM: no strain mapping, d-spacing comparison or interface analysis. Raman: the heterostructure is much broader than either constituent, but Table 1 positions do not match Fig. 4 (B-03, B-04).

**Possible reply.** Distortion may be local and invisible to XRD (the paper cites [25] for this); that explains the null result but supplies no positive evidence.

**Literature.** Choi et al. show strain effects for coherent epitaxial films [C-009], not random polycrystalline contacts.

**Alternatives.** Small grains, disorder, laser heating, oxygen vacancies, or overlap of two phases' bands can all broaden Raman lines; none is excluded.

**Standard practice.** P-6, P-8, P-10.

**Strongest reading.** The heterostructure Raman spectrum differs strongly from the single-phase spectra; the origin is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Results, XRD (no shift or broadening); paper: Fig. 3c2; paper: Table 1 vs Fig. 4
- **Would settle it:** Local strain mapping at HFO/BTO boundaries (4D-STEM or geometric-phase analysis), with a physically mixed, unannealed or separately annealed control for Raman.
- **Summary:** None of the three techniques, as presented, shows interfacial distortion.

### B-02: Broadening is plain; the shift range is not what Table 1

**Claim (verbatim).** "Relative to the single-phase references, the heterostructure spectrum shows mode shifts of ~1-9 cm−1 and substantial broadening (Figure 4, Table 1)." (Results, Raman)

**Internal evidence.** Fig. 4 shows very broad features in the heterostructure. Table 1 differences are 1–5 cm−1; no entry differs by 9.

**Literature.** No outside source needed.

**Alternatives.** None beyond those in the internal check.

**Standard practice.** P-7, P-10.

**Strongest reading.** The heterostructure spectrum is strongly broadened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Table 1
- **Would settle it:** Publish raw spectra and fit parameters with errors.
- **Summary:** Broadening is plain; the shift range is not what Table 1 gives.

### B-03: The small shift is not resolved, and text, table and figure differ

**Claim (verbatim).** "The A1(TO3) Ti-O stretching mode shifts from ~521 cm−1 in BTO to ~524 cm−1 in the heterostructure, consistent with the shorter, stiffer Ti-O bond" (Results, Raman)

**Internal evidence.** Table 1 gives 514 → 518 cm−1: the same direction as the text, different positions. In Fig. 4 the fitted heterostructure component sits near 525 cm−1, consistent with the text, although the envelope maximum (about 514, which also contains a neighbouring band) lies below that of BTO (about 520). The component is of order 150 cm−1 wide, and no fit uncertainty is given, so a 3 cm−1 shift is not established.

**Literature.** No outside source needed.

**Alternatives.** Deconvolution choice.

**Standard practice.** P-7, P-10.

**Strongest reading.** A broad band exists near 500–550 cm−1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 4
- **Would settle it:** Constrained fits with uncertainties, shown with residuals.
- **Summary:** The 3 cm−1 shift lies in a very broad band with no fit uncertainty; table positions differ from the text.

### B-04: Table 1 does not describe the spectra in Fig.

**Claim (verbatim).** "All vibrational modes observed in the HFO-BTO heterostructure can be assigned to either orthorhombic HoFeO3 or tetragonal BaTiO3 based on group-theoretical analysis and comparison with the literature (Table 1)." (Results, Raman)

**Internal evidence.** Fig. 4 HFO maxima are near 108, 132, 152, 243, 328, 488, 635, 725; Table 1 lists 223, 284, 346, 407, 475, 516, 644, and the plotted HFO curve has a minimum near 286. Table 1 lists a BTO mode at 181 where the BTO trace is flat, and heterostructure modes at 184 and 646 where that trace has minima.

**Literature.** The cited orthoferrite study covers R = La, Sm, Eu, Gd, Tb, Dy, not Ho [C-006].

**Alternatives.** Table and figure may come from different data sets.

**Standard practice.** P-10.

**Strongest reading.** The main bands lie where the two phases have Raman activity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 4; C-006
- **Would settle it:** A table generated from the fits of the plotted spectra.
- **Summary:** Table 1 does not describe the spectra in Fig. 4.

### B-05: No computational method is

**Claim (verbatim).** "At the heterointerface, the valence charge density around the Ti and O sites is redistributed relative to bulk BTO, with increased density in the Ti-O bond region (Figure 2b3, d3, f3)." (Results, electron density)

**Internal evidence.** No code, functional, basis, slab or interface model, relaxation or convergence is described, and no Supplementary Information was available. Colour bars lack units, no difference map is shown, and f2 and f3 look nearly identical by eye.

**Literature.** No outside source needed.

**Alternatives.** Differences in plotting plane, cell size or strain imposed by construction.

**Standard practice.** P-2.

**Strongest reading.** Fig. 2 shows maps the authors label as interface and bulk.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Full computational details, structure files and a charge-density difference map with units.
- **Summary:** No computational method is given.

### B-06: Neither displacement nor dipole moment is computed or

**Claim (verbatim).** "a stronger interfacial Ti-O overlap is expected to increase the Ti4+ displacement and the local dipole moment." (Results, electron density)

**Internal evidence.** The inference goes from a colour map to a polarization change without a displacement, Born charge or Berry-phase value.

**Literature.** Cohen's work is cited for the role of Ti–O hybridization; only its bibliographic record was reached [C-017].

**Alternatives.** None beyond those in the internal check.

**Standard practice.** P-8.

**Strongest reading.** Hybridization favours ferroelectricity in BaTiO3 in general.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 2
- **Would settle it:** Relaxed-structure Ti off-centring and Berry-phase polarization for the interface model.
- **Summary:** Neither displacement nor dipole moment is computed or measured.

### B-07: The ratio is right; the HFO fraction it is compared with is never

**Claim (verbatim).** "The high-field magnetization of the heterostructure is ~23% of that of pure HFO at both 300 K and 5 K, consistent with the HFO fraction of the material." (Results, magnetism)

**Internal evidence.** From Fig. 5 at 7 T: 2.95/13.1 = 0.225 at 300 K and 24.7/112.6 = 0.219 at 5 K. No HFO fraction is stated or refined.

**Literature.** No outside source needed.

**Alternatives.** None beyond those in the internal check.

**Standard practice.** P-10.

**Strongest reading.** The heterostructure has about 22% of the HFO high-field moment at both temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** Report phase fractions from Rietveld or elemental analysis.
- **Summary:** The ratio is right; the HFO fraction it is compared with is never given.

### B-08: The signal is as plotted, but the volume units appear wrong by about

**Claim (verbatim).** "The BTO fibers show a small, saturating signal (~0.1 emu cm−3 at 300 K), typical of defect-related (e.g. oxygen-vacancy) magnetism" (Results, magnetism)

**Internal evidence.** Curie law for free Ho3+ (J = 8, g = 5/4, µeff = 10.6 µB): χ = 0.125 µeff²/T = 0.047 emu/mol/Oe at 300 K; at 70 kOe, 3.3e3 emu/mol. With the orthorhombic cell volume 224.6 Å3 (Z = 4) [C-006], 33.8 cm3/mol, this is about 97 emu/cm3, or 12 emu/g. Fig. 5 shows 13 'emu/cc' for HFO, which matches emu/g and is about 7 times too small for emu/cm3. Origin of the BTO signal is not tested against impurities.

**Literature.** No outside source needed.

**Alternatives.** Ferromagnetic contamination.

**Standard practice.** P-17.

**Strongest reading.** BTO shows a small saturating moment, about 0.1 in the plotted unit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-006
- **Would settle it:** State the measured mass and how volume was obtained.
- **Summary:** The signal is as plotted, but the volume units appear wrong by about the density.

### B-09: A coercivity change does not isolate

**Claim (verbatim).** "indicating that interfacial strain modifies the FeO6 distortion and spin canting while preserving the overall antiferromagnetic order." (Results, magnetism)

**Internal evidence.** The inference rests on coercive fields of 0.17 vs 0.22 T at 5 K. No Fe–O–Fe angles, no Néel or spin-reorientation data (ZFC/FC described in methods, not shown).

**Literature.** No outside source needed.

**Weight.** Neither the abstract nor the conclusions uses the magnetic result, and the paper says magnetic order does not contribute to the output.

**Alternatives.** Grain size, fibre diameter (150 vs 670 nm), Fe2O3 content and exchange between Ho and Fe can all change Hc; none is excluded.

**Standard practice.** P-6.

**Strongest reading.** The 5 K loop of the heterostructure differs in coercivity from that of HFO.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** Refined Fe–O–Fe angles and M(T) for both, with a physically mixed control.
- **Summary:** A coercivity change does not isolate strain.

### B-10: XRD shows HoFeO3 retained in the co-annealed

**Check.** HoFeO3 reflections persist with no reaction phases (A-03) and the hysteresis remains; the XRD carries most of the weight.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; paper: Fig. 5
- **Summary:** XRD shows HoFeO3 retained in the co-annealed product.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
