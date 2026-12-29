# Group C: Orbital model and parameters

### C-01: Shared-parameter fit describes both curves

**Claim (verbatim).** "A simultaneous fit within a modified Fock-Darwin framework describes both dispersions" (Abstract)

**Internal evidence.** The drawn curves of Fig. 4 reproduce Eqs. (3) and (7) with the quoted parameters (to about 0.002 meV after a constant 0.009 meV axis offset). Against the plotted points the rms residual is 12.5 µeV (X) and 12.0 µeV (3X), on shifts of 4 and 1 meV. Eqs. (4)-(7) follow from diagonalizing Eq. (5).

**Literature.** The paper cites [7] for this kind of treatment; only its abstract was read (C-007).

**Alternatives.** Other forms could also describe two smooth curves; see C-05.

**Standard practice.** Residuals are not shown (P-4).

**Strongest reading.** As written: it is a description.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, Eqs. (3), (7)
- **Summary:** The quoted parameters follow both data sets to about 12 µeV rms; an unweighted refit reaches 7 µeV.

### C-02: Confinement energy and reduced mass

**Claim (verbatim).** "with a common confinement energy ℏω0 ≈ 19.7 meV, an effective reduced mass µ∗ ≈ 0.084m0" (Abstract)

**Internal evidence.** An unweighted least-squares fit of Eqs. (3) and (7) to the 78 points plotted in Fig. 4 gives Eg = 1578.04 meV, ħω0 = 20.39 ± 0.10 meV, µ* = 0.0827 m0, δ = 11.89 meV, ΔC = -2.53 meV, with rms 6.9 µeV. The quoted values are recovered, all five within about 0.4 %, when the 3X residuals are multiplied by 0.22 (about 1/20 in the sum of squares). No weighting is mentioned (P-4). Across residual weights of 0.01-100 for 3X, ħω0 runs from 17.3 to 20.4 meV. X alone gives 17.2 ± 0.4 meV and µ* = 0.0893 m0; 3X alone gives 19.2 ± 0.7 meV and 0.0869 m0. The parameter correlations in the joint fit are 0.97-1.00 in magnitude (P-14). If the orbital-moment factor of the 3X pair is set to 0.9 or 1.1 instead of 1, the joint ħω0 becomes 26.5 or 15.9 meV.

**Literature.** No outside value fixes these for this dot.

**Alternatives.** The difference from the unweighted result is not an axis-reading effect: a constant offset leaves the shape parameters unchanged, and different starting points converge to the same minimum. The paper calls the parameters effective (Sec. III.B, IV), which limits their physical meaning but not the need to say how well they are determined. Weighting by the scatter of single-line fits (4.3 and 7.1 µeV) would give a factor near 0.6, not 0.22.

**Standard practice.** State the weighting and give uncertainties that reflect model and correlation (P-2, P-5).

**Strongest reading.** Within this model, ħω0 is roughly 17-21 meV and µ* roughly 0.083-0.089 m0; 19.7 meV is one weighting's result. The ±0.12 meV is a conditional fit error only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 5
- **Would settle it:** Publication of the data and the weighting, with parameter ranges over weighting and single-line fits.
- **Summary:** The values need an unstated down-weighting of the 3X data, and the quoted uncertainties omit weighting and model dependence.

### C-03: Configuration coupling

**Claim (verbatim).** "an effective coupling of approximately 5.7 meV between the p-shell triexciton configurations" (Abstract)

**Internal evidence.** Under the same tests as C-02, |Vmix| = δ/2 is 5.95 meV unweighted and 5.5 ± 0.3 meV from 3X alone; fits that describe both lines give about 5.5-6.0 meV. It falls to 4.6 meV only when 3X is weighted so weakly that its curve is missed (rms 45 µeV). The quoted ±0.055 meV is much smaller than this spread. Freeing the orbital-moment factor of the pair widens it (3X alone: 4.8-7.4 meV for factors 0.9-1.2).

**Literature.** [21] (C-001) supports an e-h Coulomb splitting of the p-shell configurations into bright and dark states, without a value.

**Alternatives.** The model assigns the bright line to the lower branch; its upper partner, predicted near 1.6217 eV at 0 T, is outside the plotted spectrum (Fig. 2 ends near 1.613 eV) and may be dark.

**Standard practice.** As P-5.

**Strongest reading.** As written: an effective value, approximately 5.7 meV, within the two-level model that Sec. III.B and IV state it belongs to. The quoted precision is not part of this claim and is not established (noted under the minor points).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. III.B, IV; C-001
- **Summary:** About 5.5-6 meV in fits describing both lines, within the stated model; the quoted ±0.055 meV is too small.

### C-04: Negative shift is not negative diamagnetism

**Check.** Expanding Eq. (7), the B² coefficient is proportional to 1/ħω0 - 1/δ, negative for δ = 11.3 meV < ħω0 = 19.7 meV. The statement is explicitly 'within the present model'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (7): the curvature at zero field is negative because δ is smaller than ħω0.

### C-05: Same lateral potential

**Claim (verbatim).** "The successful simultaneous description of the X and 3X dispersions using common values of ℏω0 and µ∗ indicates that both emission lines probe the same underlying lateral confinement potential" (Sec. III.B, p. 5)

**Internal evidence.** Separate fits give ħω0 = 17.2 ± 0.4 meV (X) and 19.2 ± 0.7 meV (3X). Forcing the X-alone ħω0 and µ* on 3X raises its rms from 7 to 45 µeV, while letting both move together brings it back, because offsets and coupling absorb the change. Sharing raises the pooled rms only from 5.8 to 6.9 µeV, a small but, for independent errors, significant worsening (F about 14 for 2 and 71 degrees of freedom; point-to-point errors may be correlated). The 3X curve alone does not fix its model: its rms keeps falling as the orbital-moment factor is raised from 0.9 to 1.2, with ħω0 going from 22 to 16 meV.

**Literature.** None needed.

**Alternatives.** Any confinement value within about 17-21 meV can be accommodated by moving Eg, ΔC and δ.

**Standard practice.** Show single-line fits beside the joint one (P-14).

**Strongest reading.** Both lines can be described with a shared effective ħω0 to within roughly 10-20 %. That they come from one dot, and so one potential, is expected independently of the fit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 5
- **Would settle it:** An independent measure of ħω0, for example d-shell lines or excitation spectroscopy of this dot.
- **Summary:** The data are compatible with a common confinement, but the shared fit does not test it sharply.

### C-06: p-shell signature

**Claim (verbatim).** "The nonmonotonic dispersion of the 3X emission provides a clear signature of the orbital degrees of freedom associated with the p shell" (Sec. IV, p. 7)

**Internal evidence.** The s-shell line shows no redshift; the p-shell line does.

**Literature.** [7] (C-007, abstract) reports orbital Zeeman effects and configuration mixing for p shells.

**Alternatives.** An anticrossing with a neighbouring line would act locally, not over 0-14 T.

**Standard practice.** As P-7.

**Strongest reading.** As written, without the fitted numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; C-007
- **Summary:** An initial redshift that turns over is what an orbitally split p-shell line with coupling should do.

### C-07: Confinement energy against literature

**Claim (verbatim).** "The obtained confinement energy is comparable to characteristic confinement energies reported for strongly confined III-V QDs" (Sec. III.B, p. 5)

[37] (C-006) uses a hole confinement energy of 25 meV for InAs dots, estimated from luminescence. That is the same order of magnitude; it is not the same quantity as an excitonic effective ħω0 in GaAlAs. [7] (C-007) was read only as an abstract.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** A comparison with GaAs/AlGaAs dots of similar size.
- **Summary:** The source read gives a single-particle hole value in InAs dots, a different material and quantity.

### C-08: Reduced mass against quantum wells

**Check.** [38] (C-005, abstract) reports a significant increase of exciton effective mass in narrow wells.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The source's abstract reports that enhancement, and the paper words it cautiously.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
