# Group C: Tight-binding Fermi volume

### C-01: Tetragonal surface unchanged with doping

**Check.** [33], read as arXiv:1705.11139, states that the low-T Fermi surface of x = 0.18 resembles that of FeSe at T > Ts, and also that it expands towards FeS and that masses fall with x [C-006]. The paper labels its use a simplification.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited statement is in the source.

### C-02: Model topology matches experiment

**Check.** Fig. 3(c, f, i) show one hole and one peanut-shaped electron sheet; [31] (arXiv:1705.02286) reports a single electron pocket in detwinned FeSe [C-011]. [32] was not read. The claim is about topology, not volume (see C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Topology agrees with the cited ARPES work.

### C-03: 60 % carrier loss

**Claim (verbatim).** "In FeSe the model suggests a ∼ 60% loss of carriers with decreasing temperature below Ts" (Abstract; Fig. 4, 5(a))

**Internal evidence.** Vector-read Fig. 5(a): n = 4.01 → 1.72 ×10²⁰ cm⁻³ for x = 0, a 57 % drop. Fig. 4 volumes (7.75 → 3.3) give the same ratio, and n = 2V_FS/(2π)³ divided by the XRD cell (155.6 Å³) reproduces the plotted values. That cell holds 4 Fe, not 2 (C-05): the stated ne = nh = 0.0138 per 2-Fe cell (77.8 Å³) gives 3.5×10²⁰ cm⁻³ summed, about twice the plotted 1.72×10²⁰. The 100 K value uses µ = 12 meV with no compensation constraint. No sensitivity of the 57 % to µ, nematic parameters or k_z sampling is given.

**Literature.** The paper’s reference [15] (arXiv:1502.02922) gets a hole density of 3.6×10²⁰ cm⁻³ from quantum oscillations at low T, about 2.0 times the 1.77×10²⁰ per carrier type that follows from the stated 0.0138 (about 4 times the value implied by Fig. 5), and two-carrier high-field fits of 3.5–4.7×10²⁰. It finds a factor ≈ 2 apparent drop in Hall-derived n below Ts, says the quantum-oscillation value is similar to the high-temperature densities, and proposes anisotropic scattering with no real volume change [C-002]. [28] states that µ must shift to conserve charge and that bands lie within a few k_BT of µ [C-004].

The source of the model [29] states that its simulated areas are about 70–80% of those measured by quantum oscillations [C-003]. Section 3.3 (p. 10) of the paper itself says the model would overestimate the loss if an incoherent pocket still conducts; it does not raise the absolute mismatch.

**Alternatives.** An apparent loss from momentum-dependent scattering or lost coherence (the paper names the latter); a model volume that is too small in the nematic state.

**Standard practice.** Compare absolute n with quantum oscillations or Hall data and give a sensitivity range (P-4, P-19, P-20). Where bands lie within k_BT of µ, a sharp Fermi-surface volume at 100–300 K is not a carrier count.

**Strongest reading.** The stated tight-binding parametrization gives a ~57 % smaller summed pocket volume at 10 K than at 100 K. That this many carriers are lost in FeSe is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, 5(a), §2.2; C-002; C-003; C-004
- **Would settle it:** Model densities checked against quantum-oscillation volumes and a charge-conserving µ(T), with a parameter sweep.
- **Summary:** Reproduced as model output, but even after the factor-2 correction its low-T density is about half the quantum-oscillation value in reference [15].

### C-04: Carrier drop shrinks with doping

**Check.** Vector-read drops are 57, 45 and 27 % for x = 0, 0.127, 0.152. They follow by construction from scaling the x = 0 distortion with δx(0)/δ0(0) (1, 0.80, 0.48); it is a model output, not an independent test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct statement of what the model was built to give.

### C-05: Wrong unit cell in the density conversion

**Claim (verbatim).** "The lattice parameters as measured by XRD are those of the 2-Fe unit cell." (§8.3, p. 17; Fig. 5)

**Internal evidence.** The measured a ≈ 5.32 Å is √2 times the 3.77 Å two-Fe tetragonal parameter, so a² c with these values is a four-Fe cell of 155.6 Å³. Section 2.2 gives ne = nh = 0.0138 per two-Fe cell at 10 K, so ne + nh = 0.0276 / 77.8 Å³ = 3.5×10²⁰ cm⁻³. Fig. 5(a) shows 1.72×10²⁰ at 10 K (ratio 2.06; reading of Fig. 4 and rounding account for the 0.06). Section 8.3 converts the one-Fe tight-binding cell with a(1Fe) = a(2Fe)/√2, taking a(2Fe) as the XRD value; that gives a(1Fe) ≈ 3.76 Å, which is the two-Fe parameter, not the one-Fe one (≈ 2.67 Å).

**Literature.** [5] (arXiv:0905.1065) gives a = 3.7727 Å for the P4/nmm two-Fe cell and a = 5.31, b = 5.33 Å for the orthorhombic Cmma cell, a √2 × √2 enlargement [C-016].

**Alternatives.** The 0.0138 could be mislabelled and really be per four-Fe cell; then the model would be smaller still against quantum oscillations (C-03). Either way the statement about the cell is wrong.

**Standard practice.** Check the cell convention by recomputing one pocket density (P-13).

**Why Minor (Phase 7).** Every conclusion the paper draws from Fig. 5 is relative: the ~60% loss (Abstract), the “marked temperature dependence” and “distinct drop” (§4, p. 12). The paper compares no absolute density or rate with data. Correcting the cell rescales Fig. 5 and leaves those conclusions as written. The absolute values should not be reused until corrected.

**Strongest reading.** Ratios of n between temperatures and compositions are unaffected. Absolute n in Fig. 5(a) and τ⁻¹ in Fig. 5(b) are both low by a factor of 2 if the stated occupancy is right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.2, §8.3, Fig. 5(a); C-016
- **Would settle it:** Recompute Fig. 5 with the two-Fe cell (a/√2) and state V_FS in absolute units.
- **Summary:** The XRD parameters describe a four-Fe cell, and Fig. 5 is a factor of 2 below the stated model occupancy.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
