# Group C: Dirac crossings and model

### C-01: Crossings observed

**Claim (verbatim).** "at k∥ ≈ ±0.1 Å−1 we observe clear Dirac-like features with linear crossings between the main band α0 and the next replica bands α±G" (p. 2, Figs. 1f, 2b)

**Internal evidence.** Crossing-like features between α0 and α±G are visible at |k| ≈ 0.06–0.09 Å⁻¹ in Fig. 3 and near 0.08 Å⁻¹ in Fig. 1f; the replica branch is much weaker than α0. The text's ≈±0.1 Å⁻¹ is a round figure.

**Literature.** —

**Alternatives.** Two broad bands overlapping with a small gap would look the same (C-02).

**Standard practice.** P-5: momentum distribution curves would show the two branches passing through.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1f, 3a–c
- **Summary:** Crossing features appear where folding predicts them.

### C-02: Gapless, massless Dirac states

**Claim (verbatim).** "we here provide direct spectroscopic evidence of moiré-dressed Dirac states with topological character. … electrons propagate anisotropically with a weak but massless Dirac dispersion along the confinement direction." (Abstract)

**Internal evidence.** No EDC, MDC, linewidth analysis, resolution figure or upper limit on a gap is given. From the bitmaps (cut at the crossing momentum), single-peak fits give a full width of about 0.15–0.16 eV in Fig. 1f and 0.11 eV in Fig. 3c, against about 0.10 eV for the √3 α band at the same momentum (Fig. 1c) and 0.05–0.06 eV at k = 0 in Figs. 1f and 3c. No splitting is visible. A gap of 0.16 eV, as resolved elsewhere, is disfavoured at the crossing; a splitting below roughly 0.05–0.1 eV could hide in these lines. The widths are rough: fits to intensities recovered from colour-mapped images.

**Literature.** ARPES practice separates overlapping features by lineshape fits [C-011]; the gap at second-generation Dirac cones in graphene/h-BN was sized by two-Lorentzian EDC fits [C-003].

**Alternatives.** A gap 2|V(G1)| below the linewidth (hcp and fcc are inequivalent, D-02); overlap with a final-state copy. Neither is excluded by a measurement.

**Standard practice.** P-11 departs; P-4 departs.

**Strongest reading.** Band crossings with no resolved gap, at the momenta where folding places them; the data are consistent with, but do not measure, a massless point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1f, 3c; C-003, C-011
- **Would settle it:** EDCs through the crossing at high resolution with a two-peak fit and an upper limit on the splitting.
- **Summary:** No gap is resolved, but no upper limit is established.

### C-03: Slow electrons from superlattice quenching

**Claim (verbatim).** "the electronic states can be described as slow, in terms of their superlattice-driven reduced kinetic energy, but massless, in that they form emergent Dirac crossings" (p. 3)

**Internal evidence.** Band position at k = 0 and |k| = 0.082 Å⁻¹ from the bitmaps: √3 α band −0.71 and −0.79 eV (drop 0.08 ± 0.02 eV); moiré α0 in Fig. 1f −0.36 and −0.46 eV (drop 0.10 ± 0.02 eV). Up to the crossing, the moiré branch disperses like the parent band, so its velocity there is not visibly reduced. For a parabola with drop D at k_D, v = 2D/(ħ k_D) ≈ 2 × 0.09 eV / (6.58e-16 eV s × 8.2e8 m⁻¹) ≈ 3e5 m/s, set by the parent curvature and the small k_D. A second-order estimate with |V(G2)| = 0.08 eV and a parabolic parent band changes the drop by only about 5%, because the states coupled by G2 lie far away in energy. The paper defines "slow" through "superlattice-driven reduced kinetic energy" (p. 3), which narrow minibands meet; it quotes no velocity. The same passage, however, presents the result as evidence for the slow-Dirac-fermion paradigm of [37–41].

**Literature.** In the cited slow-Dirac work, "slow" means a reduced Fermi velocity in honeycomb moiré lattices [C-007, C-008].

**Alternatives.** The small energy scale comes from the small mini-zone (folding) rather than from a velocity renormalisation.

**Standard practice.** A velocity comparison between moiré and √3 phases would be the direct test (P-7).

**Strongest reading.** The minibands are narrow in energy because the superlattice zone is small; the Dirac velocity at the crossing is essentially the parent band's at that momentum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1f
- **Would settle it:** Fitted velocities at the crossing and of the parent band at the same momentum.
- **Summary:** Narrow minibands, but no visible velocity reduction at the crossing.

### C-04: Model agreement

**Claim (verbatim).** "Despite the simple character of the continuum model, we get a very good agreement comparing both constant energy contours in Figs. 2a,c and E-k band structure cuts in Figs. 2b,d." (p. 4)

**Internal evidence.** Fig. 2c,d reproduce the replica positions, the main gaps and the weak α±2G weight by eye. No overlay, fit parameters for the pristine dispersion or residuals are shown (in the supplement, not seen). The potential is chosen to fit the data.

**Literature.** —

**Alternatives.** Any model with a G2 term and no G1 term fits these features.

**Standard practice.** P-1: parameters needed to repeat the calculation are missing from the main text.

**Strongest reading.** The model reproduces the qualitative features with a fitted potential.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** An overlay of model on data with the parameter values.
- **Summary:** Agreement is qualitative; parameters are not given.

### C-05: |V(G2)| ≈ 80 meV

**Check.** For two degenerate plane waves coupled by V the splitting is 2|V|, so |V(G2)| = 160/2 = 80 meV. It inherits the unquoted uncertainty of ΔE.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Correct two-level estimate.

### C-06: Hollow–bridge potential difference

**Claim (verbatim).** "The second Fourier component yields the local potential difference between the hollow and bridge site coupling terms V (rhcp,fcc ) − V (rbridge ) = V (G2 )." (p. 5)

**Internal evidence.** The paper defines V(r) = Σ V(G_n) e^{iG_n r}. With only the ±G2 terms of equal real amplitude V2: V(x) = 2 V2 cos(4πx/a). At a hollow site x = 0: +2V2; at a bridge site x = a/4: −2V2. The difference is 4|V2| = 0.32 eV = 2ΔE, not |V2| = 0.08 eV.

**Literature.** —

**Alternatives.** A different definition of the Fourier coefficient could absorb a factor 2, but not 4 with the series as written.

**Standard practice.** P-9 departs.

**Strongest reading.** The potential's peak-to-trough modulation is 4|V(G2)| ≈ 0.32 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, series for V(r)
- **Would settle it:** Correct the site-potential difference.
- **Summary:** The stated series gives four times V(G2).

### C-07: Eq. 1

**Claim (verbatim).** "the interlayer coupling is V (rhcp ) = V (rfcc ), yielding V (rhcp ) − V (rfcc ) = 2 X V (Godd ) = 0." (p. 5, Eq. 1)

**Internal evidence.** Eq. 1 is right: V(0) − V(a/2) = 2ΣV(G_odd). Equal coupling at two points requires only that this sum vanish; it does not require each odd coefficient to vanish (p. 5 writes ⇔). The stronger statement needs the glide symmetry for all r (Eq. 2), which the paper also states.

**Literature.** —

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** V(r_hcp) = V(r_fcc) gives a vanishing sum of odd coefficients.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, 2
- **Summary:** Eq. 1 holds; the nearby equivalence sign is looser than Eq. 2.

### C-08: Odd terms must vanish

**Claim (verbatim).** "the odd Fourier coefficients have to be set to zero because finite values of V (Godd ) would immediately lead to a gap opening at the zone boundaries, contradicting the experimental observation" (p. 5)

**Internal evidence.** A finite V(G1) opens a gap at the mini-zone boundary; no gap is resolved there. The data limit 2|V(G1)| only to roughly the linewidth (C-02), of order 0.1 eV, which is not small compared with ΔE.

**Literature.** —

**Alternatives.** A finite V(G1) of a few tens of meV would reproduce the figures equally well.

**Standard practice.** P-11.

**Strongest reading.** The odd coefficients are small compared with what the data can resolve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2b
- **Would settle it:** The upper limit on |V(G1)| from a lineshape fit.
- **Summary:** The data bound V(G1); they do not make it zero.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
