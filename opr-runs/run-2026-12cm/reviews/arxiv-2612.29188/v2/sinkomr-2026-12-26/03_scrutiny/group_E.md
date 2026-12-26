# Group E: Leading 1/S correction and the soft ring

### E-01: Large zero-point reduction

**Check.** This review's code gives Delta S/S = 0.84 (A) and 0.86 (A') against 0.85 and 0.87 in Table S11, and reproduces the honeycomb benchmark energy factor 1.21.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced independently (0.84 and 0.86 for A and A').

### E-02: Leading 1/S shift exceeds the harmonic energy

**Claim (verbatim).** "in all of them the leading 1/S correction to the soft-mode energy exceeds the harmonic energy" (Abstract (PDF), p. 1; Sec. V)

**Internal evidence.** Table S11 gives corrected/harmonic ratios of 4.0 to 7.8 at F. This review implemented the first-order quartic (Hartree-Fock) correction independently: ratios 5.55 (A, paper 6.28) and 6.76 (A', paper 7.81) at F, and 17 and 11 at q* (paper 19 and 13). The gapless mode stays gapless and the nearest-neighbour honeycomb gives 1.21. The 15% difference is unexplained; the statement "exceeds" is not in doubt. Models 1-4 were not rerun.

**Literature.** Benchmark in the paper agrees with second-order spin-wave theory.

**Alternatives.** A coding error: largely excluded by the independent check.

**Standard practice.** P-13.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract (PDF), p. 1; Sec. V
- **Summary:** Confirmed for A and A' by an independent implementation, to about 15%.

### E-03: Interlayer bonds stabilise in-plane order beyond the 2D point

**Check.** J1 - 6J2 + Jc1 - 2Jc2 = 0.074 meV (A) and 0.065 meV (A'), 11.2% and 8.9% of J1, as in Table I.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stiffness formula and the quoted 11% and 9% recompute.

### E-04: Nearly degenerate c-axis ring

**Check.** A grid search over radius and L with the Table I couplings gives 0.022 meV (A) and 0.052 meV (A') at r = 0.33 a*, with crossing heights 0.52/0.48 and 0.65/0.35, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 0.022 and 0.052 meV, radius 0.33 a*.

### E-05: 1/S breakdown read as proximity to a frustration instability

**Claim (verbatim).** "the breakdown of the 1/S expansion is unlikely to reflect a deficient parameterization and instead points to the proximity of a frustration-driven instability" (Sec. V, p. 10; Abstract, last sentence)

**Internal evidence.** All sets share one ansatz, one linear-theory fitting step and one set of acceptance cuts. The fit "tended to push the model fit toward this limit of stability" (Sec. VII), and every set lies within 2.5-8% in J2 of losing its classical ground state (Table S11). Their 1/S-corrected energies at F and q* are about 4 to 18 times the measured ones (Table S11), so none of them is a Hamiltonian that reproduces the measurement beyond harmonic order.

**Literature.** Néel order of the isolated spin-1/2 layer extends past 1/6 [C-002], [C-005], so strong fluctuations near this ratio are expected in kind.

**Alternatives.** A parameterisation or method artefact: the true couplings may lie elsewhere, where linear theory fails to fit but the full theory would. Not excluded.

**Standard practice.** P-13, P-12.

**Strongest reading.** Within this ansatz, every harmonic fit sits where linear theory is uncontrolled: a warning that the fitted exchanges are unreliable, and a plausible sign of strong fluctuations.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VII; Table S11; Fig. 5
- **Would settle it:** A method beyond leading order (self-consistent magnons, exact diagonalisation or DMRG on the fitted couplings) or an independent measure of the moment (NMR, muSR).
- **Summary:** Agreement among fits of one family does not test the family.

### E-06: Refined model reproduces measured minimum heights

**Check.** Table I gives L0 = 0.67/0.33 for A'; the paper says A' was refined to them and calls the (K,K,L) radius a consistency check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated as a refinement to these data.

### E-07: Tilted-plane minima agree with the refined model

**Claim (verbatim).** "1.02 ± 0.03 in the tilted plane. The first is a consistency check, since model A′ was refined to these minima, whereas the second is an independent test" (Sec. V, p. 11; Sec. S8.2)

**Internal evidence.** Fig. S11 gives r/r_LSWT = 1.01(3), 1.03(5), 1.05(5); the fourth crossing is not resolved. The data were taken at TN with minima 10-20% below the calculated energy, which the paper states.

**Literature.** None.

**Alternatives.** Models A and A' differ mainly in ring height, not radius, so this radius test does not separate them.

**Standard practice.** P-15.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V, p. 11; Sec. S8.2
- **Summary:** Three of four crossings give radii within a few percent of the calculation.

### E-08: Diffuse scattering follows the predicted valley

**Claim (verbatim).** "the diffuse scattering above TN follows the predicted valley" (Abstract (PDF), p. 1; Fig. 6(f))

**Internal evidence.** Fig. 6(f) shows lobes around the (1,-1,0)-type columns and none around (1,1,0). The measured radial peak is 0.352 a* against 0.289 a* calculated, ratio 1.22 +- 0.02(stat) +- 0.04(sys) (Sec. S8.3), about five combined standard deviations from 1.

**Literature.** None.

**Alternatives.** The paper suggests the self-consistent Gaussian approximation or the valley geometry; a different J2/J1 or ansatz would also move the radius. Not tested.

**Standard practice.** P-15: a quantitative intensity comparison with a method valid at 1.13 TN.

**Strongest reading.** The symmetry and arrangement of the diffuse lobes agree with the calculation; the radius does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Fig. 6(g); Sec. S8.3
- **Would settle it:** Classical Monte Carlo or a quantum high-temperature method for A' at 1.8 K, and fits of J to the diffuse map itself.
- **Summary:** Lobe pattern and selection rule match; the radius is 22% larger than calculated.

### E-09: Soft modes on the ring in three geometries

**Claim (verbatim).** "In three separate scattering geometries, the soft modes below TN are located on the calculated ring within a few percent" (Abstract (PDF), p. 1)

**Internal evidence.** Sec. V: the (H,K,0) plane "cuts no ring"; its test is elastic-window diffuse scattering at 1.8 K, above TN, off in radius by 22%. The (K,K,L) result is a consistency check because A' was refined to it (Sec. V). Only the tilted plane is an independent test of soft modes below TN, and there A' is compared with data taken at TN. The listing abstract says "three independent geometries".

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-15.

**Strongest reading.** Soft modes lie within a few percent of the A' minima in two planes, one of them independent of the refinement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V; Fig. 6(g)
- **Would settle it:** Reword, or measure soft modes at further azimuths below TN.
- **Summary:** Two geometries show soft modes on the ring, one of them used to refine the model; the third is paramagnetic diffuse scattering.

### E-10: Tilted-plane data are in the ordered state

**Claim (verbatim).** "but the spectra show that the sample was in the ordered state" (Sec. VII, p. 13; Fig. S8)

**Internal evidence.** The sensor read 1.59-1.60 K with TN = 1.59 K. Modes are softened and nearly reach the elastic line (Fig. S8), and 55% of R ln 2 is released above TN (Sec. S2.3), so strong short-range correlations exist on both sides.

**Literature.** None.

**Alternatives.** Slightly above TN with well-developed correlations.

**Standard practice.** A thermometer at the sample, or the order-parameter signature.

**Strongest reading.** The data were taken at about TN; whether just below or above is not decided.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VII, p. 13; Fig. S8
- **Would settle it:** Sample thermometry, or repeat at 0.3 K.
- **Summary:** Damped dispersive modes at TN can also come from short-range correlations.

## Group E summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
