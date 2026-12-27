# Group D: Elastic model of the dislocations

### D-01: elastic model reproduces the profiles

**Claim (verbatim).** "the STM profiles across the InTe terminated MnTe surfaces can be well reproduced as shown by the lowest panels of Figure 2b and c, with an excellent agreement between theory (red lines) and experiments" (Sec. 2.3, p. 8)

**Internal evidence.** The buried depth is much smaller than either period, so the shape of each dip hardly depends on which period is used; the effect on b and h is small. The fits place dislocations every 5.9 nm (b) and 5.0 nm (c), while the text says the measured spacing L is the input and quotes L = 12 ± 2 nm. Depth h and amplitude are free, the fit parameters and residuals are not given, and panel (c) misses several dip depths by 10-20 pm (read from the figure). A periodic sum at L = 5.9 nm, h = 0.68 nm, b = 1.9 Å, computed here, gives a 55 pm corrugation, close to the data.

**Literature.** Eq. 2 follows from summing Eq. 1 over a period (checked here). [25] was not opened.

**Alternatives.** A smooth corrugation from lattice coincidence (moiré-like buckling) or electronic contrast could give periodic dips; not tested.

**Standard practice.** Fit parameters, uncertainties and a comparison with an alternative. (P-8, P-15)

**Strongest reading.** A buried-edge-dislocation form can describe the dip shape with suitable depth and spacing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b-c, Sec. 2.3
- **Would settle it:** Report the fitted L, h and b with uncertainties for both samples, and test a buckled-overlayer alternative (DFT or molecular statics).
- **Summary:** The curves follow the dips, but with a dip period of about half the quoted line spacing and fitted depth.

### D-02: 90° partial dislocations

**Claim (verbatim).** "the model yields the edge component of the Burgers vector as bedge = 1.9 ± 0.2 Å, which suggests that the triangular dislocation network consists of 90◦ partial dislocations" (Sec. 2.3, p. 8)

**Internal evidence.** b = π × 60 pm = 1.88 Å follows from Eq. 1. For "a/√6" the paper does not define a: with a cubic a ≈ 5.86-6.15 Å it is 2.39-2.51 Å, 2.5-3 times the stated uncertainty above 1.9 Å; with the hexagonal a = 4.14 Å it is 1.69 Å. A periodic array with 5.9 nm period needs about 2.1 Å for the same corrugation. STM height also contains electronic contrast.

**Literature.** [28] was not opened.

**Alternatives.** Perfect dislocations with an inclined Burgers vector.

**Standard practice.** Define a and compare candidate values with uncertainties. (P-3, P-4)

**Strongest reading.** The measured corrugation is compatible with partial-type misfit dislocations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 8
- **Would settle it:** Atomically resolved Burgers-circuit analysis across a line.
- **Summary:** The amplitude fixes b_edge only within the isolated-dislocation model, and the Shockley value in this cubic setting is about 2.4 Å.

### D-03: InTe layer is one unit cell thick

**Claim (verbatim).** "the full fit of the deformation shape indicates that the dislocations are at about 6.8 Å below the surface. This suggests that the thickness of the InTe surfactant layer is roughly equal to one hexagonal unit cell" (Sec. 2.3, p. 8)

**Internal evidence.** The control deposits "one monolayer of InTe" and obtains the same network (Fig. 2c); XPS finds about one In layer for it (C-05) and "slightly above one" on InP (C-03). A Te-In-Te unit on MnTe is about 3.4 Å (c/2), not 6.8 Å. So a depth of 6.8 Å would put the cores below the InTe layer, not at the InTe/MnTe interface. The paper adds that h is an estimate because elasticity is approximate.

**Literature.** None needed.

**Alternatives.** The fitted width includes tip convolution, core spreading and elastic anisotropy; continuum theory is not reliable at depths of one or two atomic spacings, which is the likely reason.

**Standard practice.** Cross-check depth against composition. (P-12, P-13)

**Defence.** The paper says "roughly" and "This should be regarded as an estimate" because of the elastic approximations (Sec. 2.3, p. 8). The thickness is not used in the abstract or the Conclusions, which say "atomically thin surfactant layer" (p. 14), and composition gives about one layer independently (C-03, C-05). Every conclusion stands without the number: Minor.

**Strongest reading.** The fit cannot fix the InTe thickness; composition indicates about one monolayer.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Fig. 2c; Table 1
- **Would settle it:** Cross-sectional STEM of the surface layer.
- **Summary:** The same network forms under a single deposited InTe monolayer, about half this thickness.

### D-04: mismatch at least 2 percent

**Claim (verbatim).** "the lattice parameter of the InTe surfactant must be at least 2% larger than that of MnTe" (Sec. 2.3, p. 8)

**Internal evidence.** 1.5 × 0.19 nm / 12 nm = 0.0238. With 1.9 ± 0.2 Å and 12 ± 2 nm, linear propagation gives 2.4 ± 0.5 percent, so "at least 2%" is within one standard uncertainty. The 1.5 factor holds for three line families of perpendicular spacing L (checked here).

**Literature.** [26] was not opened.

**Alternatives.** A larger b (2.4 Å) gives 3.0 percent.

**Standard practice.** Quote the propagated uncertainty. (P-4)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 8
- **Summary:** 1.5 × 1.9 Å / 120 Å = 2.4 percent, a lower bound if some strain remains.

### D-05: rock-salt InTe lattice constant from refs [16,29]

**Claim (verbatim).** "under hydrostatic pressure a rock salt InTe phase exists with a lattice constant of 6.15 Å, corresponding to a ≈ 4.35 Å at the surface [16, 29], reasonably close to a of α-MnTe" (Sec. 2.3, p. 8)

**Internal evidence.** 6.15/√2 = 4.35 Å, 5.1 percent larger than 4.14 Å.

**Literature.** The full text of [16] has no mention of InTe or of 6.15 Å [C-002]. Kriener et al. (arXiv:2206.03705) find NaCl-type InTe with a = 6.14-6.18 Å and metallic bands [C-003]. The abstract of [29] reports metallic NaCl-type InTe with a0 = 6.154 Å [C-004].

**Alternatives.** A journal version of [16] could differ from the arXiv text read.

**Standard practice.** Cite the source of the value. (P-14)

**Strongest reading.** Rock-salt InTe has a ≈ 6.15 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; C-004
- **Would settle it:** Replace [16] with the intended reference.
- **Summary:** The value is correct but [16] does not report it.

### D-06: model (5) excludes van der Waals binding

**Claim (verbatim).** "the corresponding structure model (5) in Table 1 is not compatible with the XPS data, indicating that the binding to MnTe is much stronger than van-der-Waals forces" (Sec. 2.3, p. 8)

**Internal evidence.** Model (5) gives In/Mn 0.87/1.56, far from both samples, which does disfavour that stacking. XPS intensities do not measure interlayer binding.

**Literature.** None needed.

**Alternatives.** A tetralayer of another coverage, or a single layer weakly bound.

**Standard practice.** Core-level shifts or DFT binding energies would test bonding. (P-7)

**Strongest reading.** The four-layer InTe stacking (5) does not fit the composition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** DFT adsorption energy of the candidate layers on MnTe.
- **Summary:** A composition mismatch rules out a stacking, not a bond strength.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
