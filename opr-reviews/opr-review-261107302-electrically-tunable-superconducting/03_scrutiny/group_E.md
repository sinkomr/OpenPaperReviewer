# Group E: Electronic structure and mean-field model

Re-read before this group: pp. 5–6; Fig. 4a–d.

### E-01: DFT pockets

**Check.** Fig. 4a shows a hole pocket at Γ and electron pockets along Γ–Y, as stated. DFT settings (functional, spin–orbit coupling, relaxation) are in the absent Methods (P-60–P-63). STM on doped epitaxial monolayers likewise reports electron pockets along the Y line [C-004]. The low-density gap of ~7 meV reported in [C-002] is not reproduced by a semimetallic DFT band structure, but no claim here rests on that.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: QCDW nests the pockets and maximizes their overlap

**Claim (verbatim).** "The electron and hole pockets are partially nested by the experimentally observed CDW ordering vector, QCDW = (0, 2π/5b) (Fig. 4b), which maximizes their overlap and the associated electron-hole scattering phase space." (p. 5)

**Internal evidence.** Fig. 4b shows the folded Fermi surface at QCDW with partial overlap of electron and hole contours. That QCDW "maximizes" the overlap requires a scan of the overlap or susceptibility versus q; none is shown. QCDW was taken from experiment, not predicted (P-64).

**Literature.** For electron-doped epitaxial monolayers, a susceptibility calculation reports that χ(q) at ne ≈ 0.05 e per unit cell peaks near the observed wavevector [C-003], which supports the idea in a related doping regime. Geometric nesting often fails to predict CDW wavevectors in real materials [C-011].

**Strongest reading.** QCDW partially nests the electron and hole pockets in this DFT band structure; that it is the maximizing vector is asserted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-003; C-011
- **Would settle it:** The calculated Lindhard (or bare) susceptibility, or overlap, versus q along ky for the pristine monolayer.

### E-03: the CDW is an electron–hole instability lowering the free energy

**Claim (verbatim).** "This indicates the CDW as an electron-hole instability that lowers the electronic free energy by gapping an extended manifold of nearly degenerate states connected by QCDW, while leaving much of the remaining electron Fermi surface intact (Fig. 4c)." (p. 5)

**Internal evidence.** Only Fermi-surface geometry is shown (Fig. 4b–c). No free-energy, susceptibility or electron–phonon calculation is given; the gap |Δe| is a parameter of the model, not an outcome.

**Literature.** Johannes and Mazin argue that Fermi-surface nesting has "no predictive power" in most real CDW materials and that lattice (electron–phonon) effects usually decide the wavevector [C-011].

**Alternatives.** An electron–phonon-driven (momentum-dependent coupling) CDW would give the same folded Fermi surface. The Raman zone-folded phonon (A-02) shows a lattice component but does not separate the two.

**Strongest reading.** A CDW at QCDW would gap nested segments and leave much of the electron Fermi surface intact; the mechanism (electronic instability) is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b–c; C-011
- **Would settle it:** A calculation comparing the electronic susceptibility and the electron–phonon-coupled phonon softening at QCDW.

### E-04: CDW gapping constrains intrapocket pairing

**Check.** Within the stated model (spin-singlet intrapocket pairing in the electron pockets, hole pocket non-superconducting), Fig. 4c shows which segments remain available; this follows from the construction. The model details are in Supplementary Note 3 (absent). The paper says the model is "Guided by previous studies of monolayer MoTe2 [34]"; [34] reports Amperean (finite-momentum) pairing within electron pockets in moderately electron-doped epitaxial monolayers [C-004], a related but different doping regime.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: stiffness anisotropy ηs up to ~70%

**Check.** Fig. 4d shows ηs ≈ 0 at |Δe| = 0, rising to a maximum of ≈70% near |Δe| ≈ 50 meV and slightly decreasing to ≈68% at 80 meV. As stated for the model; model parameters are in Note 3 (absent). An ηs of 0.7 corresponds to ρs,xx/ρs,yy ≈ 5.7.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: the model captures the strong anisotropy but predicts 2D coherence

**Claim (verbatim).** "The theoretical model captures the strong anisotropy but predicts phase-coherent 2D superconductivity in the undoped state, whereas the experiment reveals quasi-1D superconducting correlations without global phase coherence." (p. 5)

**Internal evidence.** The model gives a stiffness ratio of at most ≈5.7 (E-05). The experiment shows a four-terminal resistance ratio above 200 (B-07) and an insulating b axis, which a finite transverse stiffness of 1/5.7 of the longitudinal one does not produce. "Captures the strong anisotropy" is therefore qualitative only. The second half of the sentence (the model predicts 2D coherence; the experiment shows no global coherence) is accurate and is stated candidly; "quasi-1D" is blocked by C-05.

**Strongest reading.** The model reproduces the sign of the anisotropy (stiffer along a), at a magnitude far smaller than observed, and fails to reproduce the absence of coherence.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4d, Fig. 2e
- **Would settle it:** A quantitative comparison of the model's anisotropy with a measured stiffness or critical-current ratio.

### E-07: disorder as a plausible mechanism

**Claim (verbatim).** "Disorder provides a plausible mechanism. Te vacancies and fabrication-induced disorder (Supplementary Note 4) may randomize the transverse coupling between stripe-confined superconducting regions and suppress global phase coherence [45]." (p. 6)

**Internal evidence.** No measurement of disorder in the devices is in the PDF; Supplementary Note 4 is absent.

**Literature.** [45] shows theoretically that random inter-wire Josephson coupling "destroys phase coherence between wires" in quasi-1D superconductors [C-009]; this supports the mechanism in principle.

**Strongest reading.** Disorder-randomized transverse coupling is a theoretically possible explanation; it is not tested here.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; paper: Supplementary Note 4 cited, not supplied
- **Would settle it:** Te-vacancy density (e.g. STM defect counts) across devices correlated with the residual resistance and α saturation.

### E-08: phase-only anisotropic model gives a single transition

**Check.** [44] states that "The equilibrium model exhibits a single Berezinskii–Kosterlitz–Thouless (BKT) transition" [C-007], as cited. The inference that it therefore cannot explain an insulating b axis follows, since a phase-only model has no insulating channel.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05
- Registry changes made in this phase: none
