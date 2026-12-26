# Phase 3: Group B

### B-01: a WAL peak at every temperature

**Claim (verbatim).** "the WAL peak is well developed near zero field at any given temperature" (III A, p. 5, Fig. 3a,b)

**Internal evidence.** The plotted Δσ is what remains after subtracting MR = (k²B² + a²)^0.5 − a from an MR of several hundred percent (supp. 1). In Fig. S1 the residual Rs moves from about 0.026 to 0.031 Ω/□ at 2 K, so Δσ = 1/0.031 − 1/0.026 ≈ −6 S ≈ −5×10⁵ G0, with G0 = e²/(2π²ħ) = 1.23×10⁻⁵ S. A quantum interference correction is of order G0 per channel. HLN needs mean free path l much smaller than Lso and Lφ; the paper gives l = 1–80 µm (p. 12) against Lso ≈ 20 nm and Lφ ≈ 50 nm. Using μ1 = 5×10⁴ cm²/Vs and the paper's m* and n1, l ≈ 54 µm and the transport field ħ/(4eDτ) is about 10⁻⁷ T, while the fits extend to teslas.

**Literature.** Lin et al. use prefactors 1/2 and −1 per channel [C-002]. Caviglia et al. note that the D'yakonov–Perel' description fails as τso approaches τ [C-004].

**Alternatives.** Residual of an imperfect phenomenological background on a large classical multiband MR, including the low-field two-band curvature at fields of order 1/μ1 ≈ 0.2 T and above. Nothing in the paper excludes this.

**Standard practice.** Diffusive condition and size of the correction are not checked (P-11, P-12). The result depends on the chosen background and no alternative background is shown (P-5).

**Strongest reading.** After subtracting the chosen background, a reproducible low-field feature with minima near ±1.7 T remains.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: supp. Fig. S1, p. 12; C-002, C-004
- **Would settle it:** Show the feature in the raw data with its size in units of G0 and its dependence on the subtraction; a sample with l < Lso would be needed to apply HLN.
- **Summary:** The feature is 10⁵ times a quantum correction and the theory's condition l ≪ Lso, Lφ is violated by three orders of magnitude.

### B-02: precedent for α of 10⁵–10⁶

**Claim (verbatim).** "Although the specific origin of this enhancement remains unclear, similar large α values have also been reported in some layered materials and Heusler compounds [42,46,47], suggesting that the present fitting may reflect a comparable underlying mechanism." (III A, p. 7)

**Internal evidence.** α is a free multiplier on the HLN bracket (p. 6). The supplement rejects a 3D fit because its α' ≈ 10⁶ is unphysical, while the 2D fit with α up to 2.5×10⁶ is kept.

**Literature.** Zhou et al. [42] report fitted α of order 10⁵ in TaNiTe5 flakes, say it may come from bulk conduction, and say their large MR cannot be WAL [C-007]. [46] and [47] were not opened.

**Alternatives.** α absorbs the amplitude of a signal that is not a quantum correction. Parallel bulk channels would give at most about t/Lφ channels, about 10 for t = 0.5 µm and about 10⁴ for a 0.5 mm substrate.

**Standard practice.** A prefactor this far from 1/2 needs a physical account before the other fitted lengths are used (P-7, P-11).

**Strongest reading.** Large fitted prefactors have been reported before; that does not make them quantum corrections.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: supp. 1, Fig. 3c,d; C-007
- **Would settle it:** A derivation or measurement giving 10⁵ independent coherent channels.
- **Summary:** Citing other large fitted values does not explain a prefactor 10⁵–10⁶ times the theoretical one.

### B-03: position of the minimum

**Check.** Fig. 3a,b dashed lines and Fig. 4e show a minimum near 1.6–1.9 T up to 15 K in the subtracted curves. The reading as a spin-orbit field is judged under B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 3a,b for the processed curves.

### B-04: fitted Lφ plateau

**Check.** Fig. 3c,d show Lφ of about 39–51 nm between 2 and 10 K. These are fit parameters of a model outside its range (B-01), without uncertainties; the saturation mechanism is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** A valid localization analysis, with fit uncertainties.
- **Summary:** The fit output is nearly constant; its meaning as a coherence length is not established.

### B-05: electron–electron dephasing

**Check.** The paper uses 1/τee ∝ T² ln T for kBTτ/ħ ≫ 1. In that regime the logarithm is ln(EF/kBT), not ln T [C-003, Eq. 21b]; ln T depends on the unit of T. T² ln T is a common shorthand, used in that source's own abstract, but the fitted curve takes it literally. The fit covers about four points above 10 K, and phonons are not considered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** C-003; paper: p. 7
- **Would settle it:** Fit with ln(EF/kBT) and compare with a free power law.
- **Summary:** The fitted law has the wrong logarithm and other mechanisms are not tested.

### B-06: α falls monotonically

**Check.** Fig. 3c (S001) shows α near 0.5×10⁵ at 20 K and about 8×10⁵ at 30 K; Fig. 3d (S111) shows about 6×10⁵ at 10 K and 9×10⁵ at 15 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Correct the sentence or explain the rises.
- **Summary:** Both panels show α rising at least once.

### B-07: spin splitting of about 26 meV

**Claim (verbatim).** "Weak-antilocalization analysis yields a giant zero-field spin splitting of ~26 meV at low temperatures" (abstract; p. 9; Fig. 4f)

**Internal evidence.** Δso = ħ²(πn1/2)^0.5/(m* Lso) (Eq. 3). With n1 = 4.3×10¹⁵ cm⁻², m* = 1.2 m0 and Lso = 20 nm this gives 26.1 meV, reproducing Fig. 4f. The input kF = (2πn1)^0.5 = 1.64×10¹⁰ m⁻¹ is twice the zone boundary π/a = 0.80×10¹⁰ m⁻¹, and the implied EF = ħ²kF²/2m* = 8.6 eV is not a possible filling of SrTiO3 conduction bands. The relation also assumes spin precession slower than momentum scattering, yet Δsoτ/ħ ≈ 1300 and τso = Lso²/D ≈ 10⁻¹⁷ s against τ ≈ 3×10⁻¹¹ s. Lso itself comes from the fit judged in B-01.

**Literature.** Caviglia et al. give Δ = 2αkF for k-linear Rashba in the diffusive regime [C-004]; the paper's cubic relation is attributed to [4,29,30], of which [29] could not be read.

**Alternatives.** The same Lso with a three-dimensional density n1/t gives ħ²kF/(2m*Lso) of about 4 meV (t = 0.1 µm), 2 meV (0.5 µm) or 0.2 meV (0.5 mm). The value depends on an unmeasured thickness even if Lso were meaningful.

**Standard practice.** No uncertainty, gate dependence, quantum oscillations or spectroscopy (P-2, P-6).

**Strongest reading.** Eq. (3) with these inputs returns 26 meV; that is a number, not a measured splitting.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Eq. (3), Fig. 4c,f, p. 12; C-001, C-004
- **Would settle it:** Quantum oscillations (band densities, dimensionality, spin splitting) or spin-resolved spectroscopy, after locating the carriers.
- **Summary:** The formula is fed an impossible two-dimensional Fermi wave vector and a length from an invalid WAL fit.

### B-08: larger than reported values

**Claim (verbatim).** "significantly larger than the reported values in SrTiO₃-based heterostructures" (abstract; p. 9; Fig. 5)

**Internal evidence.** Fig. 5 places the two 26 meV points beside literature values mostly below 10 meV, with one near 12 meV.

**Literature.** The literature points come from works not opened here; they were obtained with various analyses. No outside source is relied on here.

**Alternatives.** The difference follows from inserting into the same square-root formula a density at least 10 times the largest one plotted in Fig. 5 (about 4×10¹⁴ cm⁻²), and 20 to 400 times the range the paper gives for most reports (p. 10).

**Standard practice.** Comparison requires like definitions of Δso and density (P-6).

**Strongest reading.** The computed number exceeds the plotted literature values.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Fig. 5, Eq. (3)
- **Would settle it:** Establish the splitting (B-07) first.
- **Summary:** A comparison of an unestablished value cannot show a larger splitting.

### B-09: cause of the enhancement

**Claim (verbatim).** "This enhancement is attributed to the combination of high electron concentration and a relatively large spin-orbit field" (abstract; p. 10)

**Internal evidence.** Δso is defined by Eq. (3) as proportional to n1^0.5/Lso, so attributing its size to n1 and Bso ∝ 1/Lso² restates the formula. Fig. 5's curves are Eq. (3) at fixed Lso, not an independent test.

**Literature.** No source was offered that a splitting continues to rise as n^0.5 to these densities.

**Alternatives.** The large value can come from treating a distributed, three-dimensional carrier population as one two-dimensional band.

**Standard practice.** A causal statement needs n varied, for instance by gating, with the splitting measured independently (P-9).

**Strongest reading.** The computed Δso is large because n1 is large in Eq. (3).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Eq. (3), Fig. 5
- **Would settle it:** Gate or anneal to vary n and measure the splitting without Eq. (3).
- **Summary:** The explanation is circular and rests on the unestablished value.

### B-10: orientation does not change the coupling

**Check.** Fig. 4f shows similar numbers, and the raw curves have similar minima. The numbers do not measure spin-orbit coupling (B-07); if both films' transport is dominated by the substrate, similarity would follow whatever the interfaces do.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 4f
- **Would settle it:** An interface-confined sample of each orientation with measured splitting.
- **Summary:** Similar fit outputs cannot compare interface spin-orbit coupling that was not isolated.

### B-11: temperature-independent Δso

**Check.** Fig. 4f shows 24–30 meV from 2 to 15 K for both samples. The agreement with k·p theory is for a physical splitting, which this is not shown to be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 4f
- **Would settle it:** As B-07.
- **Summary:** The computed values are roughly flat below 15 K.

### B-12: transport is two-dimensional

**Claim (verbatim).** "Because of the layered structure, the transport property of the studied samples should be two-dimensional electronically and the three-dimensional WAL theory cannot be used" (III A, p. 5; supp. 1)

**Internal evidence.** The argument given is the layered stacking of SrTiO3 planes. The paper's own estimate of the channel thickness is up to 590 nm (p. 13), far more than Lφ ≈ 50 nm, which is the three-dimensional condition for localization. The 3D fit (Fig. S2) is rejected for α' ≈ 10⁶, while the accepted 2D fit has α of the same order.

**Literature.** SrTiO3 is a cubic perovskite whose doped bulk conducts in three dimensions [C-001].

**Alternatives.** Three-dimensional conduction in reduced substrate, not excluded.

**Standard practice.** Dimensionality is normally set by thickness against Lφ, or by the angle dependence of quantum oscillations (P-14).

**Strongest reading.** The data show anisotropic magnetotransport; they do not show two-dimensionality.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13, supp. 1; C-001
- **Would settle it:** Measure the conducting depth.
- **Summary:** Layered planes do not make a channel hundreds of nanometres thick two-dimensional.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 8 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: B-01 restated as the WAL-peak statement instead of the statement that the equation reproduces the data
