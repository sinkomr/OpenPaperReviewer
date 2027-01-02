# 03 Scrutiny, group F: Interpretation and significance

### F-01: Dichroic features reflect pseudospin modification

**Claim (verbatim).** "These new dichroic features therefore reflect the pump-induced modification of the pseudospin texture." (p. 9; abstract)

**Internal evidence.** The attribution rests on the helicity reversal in one data set, the s-pump control and theory with a leading term proportional to σ_z. The predicted in-plane gap is 5-13 meV (E-03), giving a bare σ_z peak about 0.002 Å⁻¹ wide; the paper's ab initio calculation, with bath broadening (p. 19), gives a double dichroism about 0.07-0.08 Å⁻¹ wide (Fig. 3e), comparable to the measured 0.09. The width therefore does not conflict with theory, but it does not measure the texture. The same calculation reverses across E_D, which the measured maps do not show (D-03, C-06). Fig. S6e gives a simulated |DD|/I_max of about 0.04; no measured value in those units is given.

**Literature.** The link between σ_z and intrinsic dichroism is published theory [C-001]; the same work notes extrinsic dichroism from final states.

**Alternatives.** Momentum or energy drift between runs against a large static dichroism; pump-induced electrons and space charge; laser-assisted photoemission interference, which depends on pump polarization [C-005]; processing (D-03). The s-pump control removes only some.

**Standard practice.** Negative delay, repeats, fluence series, the K′ valley (where the Haldane texture reverses relative to a sublattice term), error bars (P-3, P-4, P-7).

**Strongest reading.** A helicity-dependent change of the dichroism near the Dirac energy is observed that a pseudospin modification could produce.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 3b; C-001
- **Would settle it:** Delay-dependent, repeated measurements of the helicity-odd signal at K and K′ with a predicted amplitude including resolution.
- **Summary:** No measurement separates pseudospin from drift, final-state or pump-photoelectron effects.

### F-02: Response linked to the Berry curvature

**Claim (verbatim).** "These results link the measured dichroic response to the light-induced pseudospin texture and its associated Berry curvature" (Abstract)

**Internal evidence.** Fig. 4 is a tight-binding calculation. No measured quantity is converted to curvature, and the dichroism is not proportional to it: the paper shows σ_z and Ω have different momentum dependence. The authors can reply that "link" means this theoretical connection; it still depends on attributing the measured response to pseudospin (F-01).

**Literature.** For two bands both follow from one Dirac vector [C-001].

**Alternatives.** As F-01.

**Standard practice.** Extract a mass or texture from data with uncertainty before inferring curvature (P-7).

**Strongest reading.** In Floquet theory, a measured σ_z of this origin would imply a Berry curvature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Fig. 4; p. 14
- **Would settle it:** A measured momentum profile from which the induced mass is fitted and compared with the in-plane field.
- **Summary:** Berry curvature enters only through a model; the data do not constrain it.

### F-03: Evidence for a Floquet topological insulating state

**Claim (verbatim).** "providing spectroscopic evidence for the Floquet-engineered topological insulating state in graphene." (Abstract; Conclusions)

**Internal evidence.** The paper shows no light-induced gap. The sample is electron-doped: the model uses µ = 0.5 eV and the Dirac point sits about 0.4 eV or more below E_F, so the sample is not an insulator during the measurement. The pattern offered as the signature fails at D-03. The Floquet gap at the in-plane field is of order 5-13 meV (E-03), and no measurement shows it exceeds the equilibrium sublattice gap (D-06, E-05).

**Literature.** About 0.26 eV substrate gap is reported for this system [C-003]. Independent authors state that epitaxial graphene's equilibrium gap hinders identifying a light-induced topological gap [C-007, C-004].

**Alternatives.** As F-01, plus a topologically trivial driven state.

**Standard practice.** Gap opening only under circular drive, at overlap, on gapless graphene, with dichroism as a second line of evidence (P-7, P-16).

**Strongest reading.** The paper reports a helicity-dependent dichroism near the Dirac energy that motivates a Floquet interpretation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03, F-01
- **Basis:** paper: Methods p. 19; Figs. 3, 4; C-003
- **Would settle it:** A circular-drive, delay-resolved measurement on gapless graphene showing the gap and the dichroism together.
- **Summary:** No gap, no bound on the substrate gap, metallic doping, and a double dichroism that does not follow from the maps.

### F-04: Validates the Oka-Aoki prediction

**Claim (verbatim).** "finally validating a landmark theoretical prediction that has long driven efforts to realize light-induced topological phases of matter." (Conclusions, p. 15)

**Internal evidence.** The sentence follows only if F-03 holds.

**Literature.** The prediction is of a gap and Hall response [C-012]; McIver et al. had reported a light-induced Hall effect [C-009].

**Alternatives.** As F-03.

**Standard practice.** As F-03.

**Strongest reading.** The paper's measurement is a test aimed at the prediction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-03
- **Basis:** paper: Conclusions; C-012
- **Would settle it:** As for F-03.
- **Summary:** Depends on the topological-state claim, which is not established.

### F-05: Pseudospin texture resolved in excellent agreement with theory

**Claim (verbatim).** "We resolve the pseudospin texture generated by the light-induced Haldane mass in excellent agreement with ab initio theory and simulations." (Conclusions, p. 16)

**Internal evidence.** No σ_z(k) is derived from the measurement. The measured width (about 0.09 Å⁻¹) is comparable to the calculated one (Fig. 3e, about 0.07-0.08), which includes broadening and far exceeds the bare texture at the in-plane field (about 0.002, E-03), so the width does not resolve the texture. Only one cut at one valley is shown, and agreement with theory is at best partial (D-05).

**Literature.** None needed.

**Alternatives.** As F-01.

**Standard practice.** A stated inversion from dichroism to σ_z with resolution and matrix elements (P-12, P-14).

**Strongest reading.** The data show a helicity-dependent dichroism localised near the Dirac point.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** An extracted texture with uncertainties compared point by point with the model.
- **Summary:** No texture is extracted from data and the measured map does not match the calculation in shape.

### F-06: Wavefunction geometry is a direct, robust probe of topology

**Claim (verbatim).** "These findings establish momentum-resolved wavefunction geometry as a direct probe of Floquet topology, robust even in the presence of scattering and heating." (Conclusions, p. 16)

**Internal evidence.** No scattering or temperature variation is measured, and the attribution of the signal is open (F-01).

**Literature.** Schüler et al. predict robustness against dissipation [C-001]; Kim et al. report momentum-resolved double dichroism on Bi2Se3 surface states with delay and fluence dependence [C-002].

**Alternatives.** Dichroism can persist for trivial gaps (E-05), so by itself it does not diagnose topology.

**Standard practice.** Show the probe distinguishes topological from trivial cases in data (P-7).

**Strongest reading.** Theory predicts that helicity-odd dichroism retains pseudospin information under dissipation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Conclusions; C-001; C-002
- **Would settle it:** A measurement where the phase is tuned from trivial to topological and the probe responds.
- **Summary:** Robustness is a theoretical prediction; these findings do not establish it experimentally.

### F-07: Pump helicity switches mass, curvature and moment on the pulse timescale

**Claim (verbatim).** "pump helicity controls the signs of the induced mass, Berry curvature, and orbital magnetization, enabling reversal of these properties on the optical-pulse timescale." (Conclusions, p. 16)

**Internal evidence.** Only one delay is shown.

**Literature.** Helicity sets the sign of the Floquet mass [C-012, C-011].

**Alternatives.** None for the theory.

**Standard practice.** Delay trace (P-11).

**Strongest reading.** Theory: the induced quantities reverse with pump helicity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-012; paper: Fig. 2
- **Would settle it:** A delay trace of the helicity-odd signal.
- **Summary:** The sign rule is established theory; no timescale was measured here.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
