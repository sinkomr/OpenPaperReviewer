# Group B: Superconducting gap and magnetic field

### B-01: V-shaped gap with in-gap states

**Check.** Fig. 2a shows the gap at all positions over about 30 nm and Fig. 2b a V-shaped bottom. The residual conductance at zero bias in the averaged spectrum is very small (about 0.01 on the plotted scale).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** A gap with a small V-shaped bottom is seen along the whole line cut.

### B-02: Gap size and ratio

**Claim (verbatim).** "a superconducting gap of approximately 0.85 meV, corresponding to a BCS ratio 2∆/(kBTc) ≈ 3.22" (Results, p. 4; Fig. 2b)

**Internal evidence.** Dashed lines in Fig. 2b mark peaks at about ±0.85 mV. With the stated Tc = 6.2 K, kBTc = 0.534 meV and 2∆/kBTc = 1.70/0.534 = 3.18. The printed 3.22 would need Tc ≈ 6.1 K.

**Literature.** Not applicable.

**Alternatives.** Peak position is a proxy for the gap and is not a fit; no uncertainty, temperature or broadening is given.

**Standard practice.** A gap fit (Dynes or anisotropic) with uncertainty is usual and absent (optional here).

**Strongest reading.** ∆ ≈ 0.85 meV from peak positions; ratio about 3.2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 1e
- **Would settle it:** State the fit procedure and recompute the ratio with its uncertainty.
- **Summary:** The gap value holds; the ratio recomputes to 3.18, not 3.22.

### B-03: Nodal order parameter

**Claim (verbatim).** "Near the Fermi level, the spectrum exhibits a pronounced V-shaped superconducting gap, characteristic of a nodal superconducting order parameter" (Results, p. 4; Abstract; Fig. 2b)

**Internal evidence.** Digitized from Fig. 2b (normal level taken near 1.05, the mean at ±2 mV): dI/dV at ±0.43 mV, half the quoted gap, is about 0.15-0.21 of normal, and at ±0.2 mV about 0.05-0.07. For the simplest line-nodal p-wave state, ∆0·cos θ on a spherical Fermi surface, the density of states below ∆0 is N/N0 = πE/(2∆0), which is 0.79 at E = ∆0/2. A two-dimensional d-wave gives about 0.5. The measured spectrum is several times more suppressed. A small V at the bottom under steep walls can also come from an anisotropic nodeless gap, two gaps, or a node on a band that the tip couples to weakly.

**Literature.** The calculation the paper relies on puts line nodes only on the kz = 0 plane of the three-dimensional γ sheet, with the quasi-one-dimensional sheets nearly isotropic at fixed kz [C-003]. Those sheets would give a full gap, so a weakly weighted node is possible but has to be modelled.

**Alternatives.** Anisotropic or multiband nodeless gap; broadening. Neither is excluded.

**Standard practice.** Fit of the tunnelling spectrum to nodal and nodeless models with stated temperature and broadening (P-15). None is given. The paper's own θ = 0° curve (Fig. 4f) is shown for another junction conductance and no parameters are listed.

**Strongest reading.** The low-bias spectrum is V-shaped, compatible with low-energy quasiparticle states on a small part of the Fermi surface. It does not by itself show nodes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-003
- **Would settle it:** A quantitative fit of the 50 mK tunnelling spectrum with nodal, anisotropic nodeless and two-gap models on the calculated Fermi surfaces.
- **Summary:** The bottom is V-shaped, but the conductance at half the gap is far below what a line node gives, and no gap model is fitted.

### B-04: Gap persists to 14 T

**Claim (verbatim).** "the gap remains robust up to magnetic fields as high as 14 T, which significantly exceeds the Pauli paramagnetic limit of HP = ∆/(√2μB) ≈ 10.4 T" (Results, p. 4; Fig. 2c)

**Internal evidence.** Fig. 2c shows a gap-like suppression at 14 T (zero-bias about 0.33 against 0.66-0.8 outside), with weak shoulders near ±0.9 mV. ∆/(√2 μB) = 0.85/(1.414 × 0.05788) = 10.4 T, as printed. The 12 T and 14 T curves nearly coincide.

**Literature.** Bulk measurements find Hc2 for fields perpendicular to the chains far above this, about 37 T at low temperature [C-001], so survival at 14 T in this geometry is expected.

**Alternatives.** A field-independent surface or instrumental suppression is made unlikely by the steady evolution from 0 to 9 T.

**Standard practice.** Positions of the field-dependent spectra relative to vortices are not stated (P-16).

**Strongest reading.** As written, for the field perpendicular to the cleaved ac plane, with 10.4 T being the simple weak-coupling estimate without spin-orbit coupling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-001
- **Summary:** A suppressed but clear gap is visible at 14 T, above the nominal estimate of 10.4 T.

### B-05: Pauli violation and triplet pairing

**Claim (verbatim).** "This pronounced violation of the Pauli limit establishes the unconventional nature of the superconducting state and strongly supports spin-triplet pairing" (Results, p. 4)

**Internal evidence.** One field direction only, perpendicular to the chains.

**Literature.** Reference [25], cited for large upper critical fields, reports that Hc2 along the chains is Pauli limited, that Hc2 perpendicular is not, and states that this behaviour is inconsistent with triplet superconductivity [C-001]. The paper does not mention that conclusion. Other work argues for a triplet state with d along c from Knight shift [C-002].

**Alternatives.** Spin-orbit coupling or spin-momentum locking, strong coupling (the cited specific-heat jump suggests it [C-014]), multiband effects and a larger bulk gap than the surface value can all lift the limit.

**Standard practice.** Both field orientations and discussion of these mechanisms (P-17).

**Strongest reading.** Superconductivity survives beyond the simple Pauli estimate for fields across the chains; this is one hint of unconventional spin structure and not a determination of spin state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-001
- **Would settle it:** Gap evolution for fields along the chains, compared with a model including spin-orbit coupling and both d-vector choices.
- **Summary:** Exceeding the estimate for this field direction is compatible with triplet pairing but does not establish it; cited work reads the anisotropy the other way.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04, B-05
- Registry changes made in this phase: none
