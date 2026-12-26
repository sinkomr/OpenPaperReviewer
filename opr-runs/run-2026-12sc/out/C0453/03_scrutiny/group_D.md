# Phase 3: Group D, Microscopy, models and mechanism

### D-01: Misfit dislocation period

**Claim (verbatim).** "periodically spaced MDs located regularly at the interface with a period of Λ 𝑀𝐷 =3.6 ± 0.5 nm" (p. 8; Fig. 2b,d; SI 3)

**Internal evidence.** SI gives 3.67 ± 0.49 nm; the expected moiré period 2.025×1.920/(2.025−1.920) Å = 3.7 nm agrees. But the cited Fig. 2d has ten marked dislocations spaced 2.7 ± 0.3 nm against its scale bar, and its caption says 2.78 ± 0.27 nm (the SI's rare short-period grain).

**Literature.** —

**Alternatives.** Fig. 2d may show an exposed short-period grain.

**Standard practice.** Label the grain and exposure state (P-6).

**Strongest reading.** The typical period is about 3.7 nm; Fig. 2d shows a 2.7 nm region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d and caption; SI Figs. 9, 10
- **Would settle it:** Which lamella and grain Fig. 2b-f are.
- **Summary:** SI supports about 3.7 nm; the cited panel shows 2.7 nm.

### D-02: Periodic strain around the dislocations

**Check.** The phase-analysis map shows periodic strain contrast at the cores extending into both materials. FIB damage is not discussed (a note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Visible in the strain map.

### D-03: Strain enhances electron-phonon coupling

**Claim (verbatim).** "introducing a quasiperiodic structural modulation enhancing the electron-phonon interaction" (p. 2)

**Internal evidence.** Microscopy shows structure, not coupling. No phonon or electron-phonon measurement or calculation is given; p. 9 offers only the generic McMillan form.

**Literature.** —

**Alternatives.** —

**Standard practice.** Tunnelling spectroscopy or a first-principles calculation (P-5).

**Strongest reading.** The modulation exists; its effect on coupling is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 2, 9
- **Would settle it:** Measured α²F or a calculation for the interface.
- **Summary:** No measurement or calculation of coupling.

### D-04: Light controls the superlattice period

**Claim (verbatim).** "We show how light pulses can be used to control the superlattice periodicity" (Abstract; pp. 2, 8-9)

**Internal evidence.** All microscopy is at room temperature, where the paper reports the state relaxes. SI 3 finds 'no discernible difference between the MD periodicity in either direction before and after the LiPS experiments' (3.67 ± 0.49 against 3.71 ± 0.65 nm). The one difference is that grains with 2.87 nm were 'occasionally' seen in the exposed lamella and not the unexposed one; no count of grains is given. No image is of a switched state, and no before/after on one region. The simulation is a model, not a demonstration.

**Literature.** —

**Alternatives.** Grain-to-grain or lamella-to-lamella variation; the laser-driven grain growth and reorientation seen in SI Fig. 4; FIB preparation.

**Standard practice.** Cryogenic or at least never-warmed microscopy with grain statistics (P-11).

**Strongest reading.** One exposed lamella contains some short-period grains.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI 3 and SI Fig. 10
- **Would settle it:** Period histograms for written, erased and pristine regions that have not been warmed to room temperature.
- **Summary:** The SI reports no discernible change in period; no switched state was imaged.

### D-05: Origin of the effect

**Claim (verbatim).** "The origin of the LiPS effect is attributed to light pulse control of the Moiré-like superlattice of misfit dislocations (MDs)" (Abstract; pp. 8-10)

**Internal evidence.** The chain is: dislocations exist; a model lets heat pulses rearrange them; a model lets a modulated potential vary the gap. No measurement links any structural change to T_c (D-04), no T_c is calculated, and coupling enhancement is assumed (D-03).

**Literature.** Metastable Al-Si solid solutions reach 6.2 K by rapid quenching and 8.35 K by low-temperature implantation [C-001, C-002, C-003], revert to equilibrium on heating [C-003], and soften phonons [C-004].

**Alternatives.** Laser-formed supersaturated Al-Si at the interface, decomposed by weaker pulses or room temperature: it accounts for the need for Si, the ~8.5 K ceiling, many-pulse training, erasure and inhomogeneous transitions. It is a hypothesis, not shown either; the paper's exclusion of it does not hold (D-06 to D-09).

**Standard practice.** Show the structural change and exclude the known alternative (P-10).

**Strongest reading.** Misfit-dislocation rearrangement is a proposed hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI 3; C-001; C-003
- **Would settle it:** Atom-probe or cryogenic STEM-EELS on a written, never-warmed region: Si content of the Al near the interface, and dislocation spacing.
- **Summary:** No observation ties dislocations to T_c, and a known alternative is not excluded.

### D-06: Reversibility excludes alloying

**Claim (verbatim).** "the observed reversibility behaviour rules out processes which are not time-reversible, particularly bulk interdiffusion and alloy formation" (p. 8)

**Internal evidence.** Diffusion is irreversible, but a metastable phase can be formed and removed by different heat treatments: quench on strong pulses, decompose on weak annealing ones. Phase-change memory works this way (general knowledge).

**Literature.** Quenched Al-Si transforms irreversibly to equilibrium on heating [C-003]; a new melt-quench can remake it. Implanted films reach 8.35 K [C-001, C-002].

**Alternatives.** As above. Loss at 300 K (SI Fig. 14) fits decomposition as well as dislocation recovery.

**Standard practice.** Chemical analysis in the written state (P-10).

**Strongest reading.** Reversibility excludes a single one-way accumulation, not a write/anneal cycle of a metastable alloy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; C-003
- **Would settle it:** Si concentration in Al after write and after erase.
- **Summary:** Reversible switching is compatible with forming and decomposing a metastable alloy.

### D-07: Diffusion calculation

**Claim (verbatim).** "Calculations show that for a single laser pulse the Si diffusion into Al is limited to < 0.1 nm" (p. 8; SI 6)

**Internal evidence.** For one pulse and solid-state diffusion the profile ends near 0.1 nm. Training takes several thousand pulses (SI 5), and random-walk lengths add as √N. From the profile's 1/e depth, ≈0.045 nm, the reviewer estimates √N×0.045 nm = 1.4, 2.5 and 4.5 nm for 10³, 3×10³ and 10⁴ pulses. This assumes every pulse reaches the simulated temperature; at 600 K instead of 900 K the paper's D is 3×10⁻⁴ times smaller and the length 50 times shorter. Liquid-state transport above 850 K is not considered [C-006].

**Literature.** Diffusion parameters not checked against refs. 39, 40.

**Alternatives.** Back-precipitation and solubility limits reduce net mixing.

**Standard practice.** Cumulative dose at the experimental fluences (P-12).

**Strongest reading.** Mixing by one solid-state pulse is below 0.1 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI 5, SI 6, SI Fig. 16; C-006
- **Would settle it:** The same calculation summed over the training train at its fluence.
- **Summary:** True per pulse; thousands of pulses can reach nanometres at the simulated temperature.

### D-08: EDS and EELS exclude interdiffusion

**Claim (verbatim).** "The absence of alloying and interdiffusion is confirmed by EDS and EELS experiments" (p. 8; SI 3)

**Internal evidence.** The maps and profiles show no broadening at about 1 nm resolution, after the devices had been warmed to room temperature, where the state relaxes. Dilute or decomposed Si within 1 nm, or a phase that reverted on warming, would not be seen.

**Literature.** Metastable Al-Si reverts on heating [C-003].

**Alternatives.** —

**Standard practice.** Measure in the written state, with a stated detection limit (P-11).

**Strongest reading.** No interdiffusion broader than about 1 nm remains after warm-up.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI 3, SI Figs. 6, 7
- **Would settle it:** Analysis of a never-warmed written region with sub-nanometre sensitivity to Si in Al.
- **Summary:** Null holds at ~1 nm resolution in the relaxed state only.

### D-09: Normal resistance argues against alloying

**Claim (verbatim).** "alloy formation causes a rapid increase of normal state resistance with x33–38, but we observe the opposite" (p. 8)

**Internal evidence.** R_N is dominated by the 15 nm film, whose grains coarsen (B-04). A nanometre-scale alloy layer in parallel changes the total conductance little, and the gain from grain growth can hide it. SI 1 itself argues the interface is invisible in the normal state.

**Literature.** Quenched alloys differ from Al in resistivity slope [C-003]; this concerns homogeneous samples.

**Alternatives.** Grain growth masking a thin alloy layer.

**Standard practice.** —

**Strongest reading.** The film as a whole does not turn into a resistive alloy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2, p. 8, SI 1
- **Would settle it:** A parallel-conduction estimate for the layer thickness claimed to be excluded.
- **Summary:** A thin interfacial alloy would not raise R_N measurably.

### D-10: Other known mechanisms

**Check.** Grain growth and R_N do not reverse while T_c does (SI Figs. 4, 13, 14), which argues against grain size, thickness confinement and film scattering as the reversible knob. This does not cover interfacial Si (D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Figs. 13, 14
- **Summary:** Irreversible film changes cannot drive a reversible T_c.

### D-11: Recovery of dislocation density in the model

**Claim (verbatim).** "This irregular pattern persists until the annealing E pulse train arrives, causing a relaxation of the strain, and eventual recovery of the original MDs density" (p. 9; Fig. 2g)

**Internal evidence.** Fig. 2g starts with three discommensurations, has about eight after the strong pulse and four after the erase train. Parameters are not given.

**Literature.** —

**Alternatives.** Counting at the plot edge could differ by one.

**Standard practice.** State parameters and repeat over noise seeds (P-4).

**Strongest reading.** The erase train lowers the density towards, not to, the original.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g
- **Would settle it:** Discommensuration count against time over many runs.
- **Summary:** Fig. 2g ends with four lines where it began with three.

### D-12: Kinks impart metastability

**Claim (verbatim).** "highlight the appearance of topologically protected soliton-like kinks along the dislocation lines, important for imparting controllable metastability to the system" (Abstract; p. 9; SI 7)

**Internal evidence.** Kinks appear and anneal in the authors' 2D F-K simulation with unstated parameters, over picoseconds. No kink is observed experimentally, and no run shows that removing kinks removes the metastability.

**Literature.** Ref. 47 is a simulation of kink dynamics in the 2D F-K model; its abstract does not address metastability [C-013].

**Alternatives.** Any pinning by disorder gives metastable patterns.

**Standard practice.** Observation of kinks, or a simulation test of their role (P-3).

**Strongest reading.** Kinks appear in the model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2h; SI 7
- **Would settle it:** Plan-view imaging of kinks in written and erased states.
- **Summary:** Kinks are a model result; their role is not tested.

### D-13: Three mechanisms by which spacing sets T_c

**Claim (verbatim).** "changing the distance between MDs directly manipulates Tc through three distinct physical mechanisms" (p. 9)

**Internal evidence.** No T_c is computed against spacing, and no measurement varies spacing and T_c together.

**Literature.** —

**Alternatives.** —

**Standard practice.** A calculated T_c(Λ) with stated parameters.

**Strongest reading.** Spacing could affect T_c.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; SI 8
- **Would settle it:** T_c(Λ) from theory and from samples with measured Λ.
- **Summary:** Stated without calculation or data.

### D-14: Flat minibands from a long period

**Claim (verbatim).** "Because the MD periodicity Λ 𝑀𝐷 is much larger than either lattice constant, the Brillouin zone folding gives rise to flat minibands which effectively enhance" (p. 9)

**Internal evidence.** Along one axis the period is ~3.7 nm (about nine Al lattice constants); along the other SI 3 gives 0.59 ± 0.01 nm, about one Si lattice constant (0.543 nm). The premise fails in that direction. No band structure or density of states is shown.

**Literature.** —

**Alternatives.** One-dimensional folding along the long period could still reshape bands.

**Standard practice.** Show the minibands (P-6).

**Strongest reading.** Folding along the long-period axis only; flatness not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; SI 3, SI Fig. 9
- **Would settle it:** A computed band structure for the measured rectangular cell.
- **Summary:** One period is about a lattice constant and no flat band is shown.

### D-15: Gap map of the disordered superlattice

**Claim (verbatim).** "the large gap (pairing density) regions in 𝛥𝑠 (𝑥, 𝑦) correspond to valleys in 𝑉𝑀𝑜𝑖𝑟𝑒" (Fig. 2 caption; Fig. 2j,k; SI 8)

**Internal evidence.** In Fig. 2j,k the correspondence is loose: the gap also varies strongly from left to right along the same potential valley. SI 8 uses a potential of ±2 eV and unstated t, U and filling.

**Literature.** —

**Alternatives.** —

**Standard practice.** Parameters and a correlation coefficient.

**Strongest reading.** Gap and potential are partly correlated in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j,k
- **Would settle it:** The model parameters and the gap-potential correlation.
- **Summary:** Only partial correspondence is visible.

### D-16: Effective-medium reproduction of ρ(T)

**Claim (verbatim).** "We can reproduce 𝜌(𝑇) using an effective medium approximation model (EMA) of coupled superconducting puddles embedded within a conducting medium" (p. 4; Fig. 1i; SI 4)

**Internal evidence.** The dashed line follows the pink curve's shape but is offset by about 0.3 K over the upper half. SI 4 gives parameters only for its own illustrations, not for this line, and says the model adds no information beyond inhomogeneity.

**Literature.** —

**Alternatives.** Many smooth models fit an S curve.

**Standard practice.** Give the fit parameters.

**Strongest reading.** A free-parameter puddle model can give a similar S shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1i; SI 4
- **Would settle it:** Fit parameters and residuals.
- **Summary:** Qualitative agreement; fit parameters not given.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 7 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
