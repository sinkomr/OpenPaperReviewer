# Phase 3: Group C, spin-space anisotropy and nematic phase

### C-01: anisotropy develops on cooling

**Claim (verbatim).** "low-energy spin excitations in YbMnBi2 spontaneously change from isotropic to anisotropic in spin space within the tetragonal plane" (Abstract)

**Internal evidence.** M_a is along Q at (1,0,0) and is not seen there; it comes only from (1,0,2), where M_a enters with weight cos²θ = 0.41 after M_c from (1,0,0) is subtracted, so errors and the scale ratio r are amplified. Reading Fig. 3b,f at 2 meV and 300 K and repeating the algebra with an assumed form-factor ratio f²(Q3)/f²(Q1) of 0.80–0.84 gives M_a−M_b of roughly 460–540, 270–340 and 190–260 for r = 0.70, 0.78 and 0.82 (paper units), and zero near r = 0.94–0.98. The global fit is r = 0.75 ± 0.02 (Extended Data Fig. 9h); pointwise r at 1–3 meV at 300 K is 0.95–1.1 with large errors (Fig. 9d). Fig. 3o gives 320 ± 130 at 300 K and 145 ± 60 at 400 K, about 2.4σ each; whether these errors include r is not stated.

**Literature.** Ref. 55 separates the three components from two wave vectors in the same way [C-014]; its error treatment was not checked in detail. Li et al. see the same kind of M_a > M_b in paramagnetic tetragonal BaFe2As2 [C-001].

**Alternatives.** An error in r, which should be a temperature-independent geometric factor but is fitted at 0.70–0.82 in YbMnBi2 and 0.48–0.75 in CaMnBi2 (Extended Data Figs. 9, 10).

**Standard practice.** Propagate δr into M_a and M_a−M_b, or measure a third wave vector (P-9).

**Strongest reading.** Near T_N, at about 2 meV, M_a exceeds M_b at Q = (1,0,L) for the fitted range of r, at a significance of about 2–3σ per point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3f, 3o, Extended Data Fig. 9; C-001
- **Would settle it:** A third wave vector such as (1,0,4), or a fit with r fixed by an independent measurement and its error propagated.
- **Summary:** Anisotropy near T_N is seen but relies on the scale ratio r and is modest in significance.

### C-02: dynamic spin nematic phase

**Claim (verbatim).** "forming a dynamic spin nematic phase around 400 K" (Abstract)

**Internal evidence.** No order parameter, transition or anomaly marks 400 K: Fig. 3o has three points between 350 and 450 K and a smooth trend. The paper states that the anisotropy is locked to Q and does not break tetragonal symmetry (p. 15). With spin-orbit coupling, C4 maps Q = (1,0,L) to (0,1,L) together with the spins, so M_a ≠ M_b at a given Q is allowed in an ordinary tetragonal paramagnet. It breaks no symmetry that the Hamiltonian has. The Introduction defines a spin nematic by broken spin-rotation symmetry and lists spin-orbit coupling as a source (p. 3), but with spin-orbit coupling in the Hamiltonian that symmetry is already absent.

**Literature.** Li et al. report M_a > M_b ≈ M_c developing on cooling in tetragonal BaFe2As2 and attribute it to spin-orbit coupling [C-001]. The ring-exchange nematics of refs. 10 and 11 are spontaneous symmetry breaking in spin-rotation-invariant models [C-010, C-011].

**Alternatives.** Anisotropic (bond-dependent or dipolar) exchange and single-ion anisotropy, whose effect on the low-energy correlations grows as correlations grow toward T_N. Nothing in the paper excludes it; Fig. 3n,o peaking at T_N favours it.

**Standard practice.** A nematic claim needs a quantity that symmetry forbids in the parent phase, or a thermodynamic or susceptibility signature (P-8).

**Strongest reading.** Wave-vector-dependent spin-space anisotropy of the paramagnetic fluctuations, growing on cooling toward T_N.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 15, Fig. 3n, 3o; C-001
- **Would settle it:** A symmetry-forbidden observable at Q = 0 (for example B1g nematic susceptibility or torque) with an onset temperature.
- **Summary:** Symmetry already allows the observed anisotropy; no nematic order is shown.

### C-03: origin in Yb spin-orbit coupling

**Claim (verbatim).** "due to heavy Yb-induced spin-orbit coupling" (Abstract)

**Internal evidence.** The argument is that Ca shows no in-plane anisotropy while Yb does. The two compounds also differ in Yb 4f magnetism, T_N, lattice constant c (11.09 and 10.84 Å) and sample assembly (about 20 co-aligned crystals against one). Bi supplies large spin-orbit coupling to both. No calculation or intermediate composition is given.

**Literature.** Spin-space anisotropy requires spin-orbit or dipolar coupling, as Li et al. discuss for BaFe2As2 [C-001]. No source opened ties it to Yb.

**Alternatives.** Yb 4f moments coupled to Mn (exchange rather than spin-orbit), changed exchange anisotropy through the lattice, or a CaMnBi2 sensitivity too low to see the same relative effect.

**Standard practice.** A substitution series or a calculation of the anisotropy (P-3).

**Strongest reading.** The anisotropy is of spin-orbit (or dipolar) origin and is seen in the Yb compound and not resolved in the Ca compound (p. 14; Figs. 3, 5). The specific role of Yb is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5; paper: lattice parameters, Extended Data Tables; C-001
- **Would settle it:** Polarized inelastic data on (Ca,Yb)MnBi2 or a non-magnetic heavy A-site analogue, or a first-principles anisotropy calculation.
- **Summary:** A spin-orbit origin is sound; a two-compound contrast with several differences cannot isolate the role of Yb.

### C-04: isotropy above 4 meV

**Claim (verbatim).** "For excitation energies above 4 meV, we have 𝜎𝑥SF > 𝜎𝑦SF ≈ 𝜎𝑧SF , consistent with isotropic paramagnetic excitations" (Results A, p. 12)

**Internal evidence.** The raw statement holds: above 4 meV σ_y ≈ σ_z at both (1,0,0) and (1,0,2) (Fig. 3b,f). The derived M_a (Fig. 3j) is not steady. M_a−M_b is about −210 at 4 meV, +570 at 5, +350 at 6, −270 at 7 and +220 at 8 meV (readings ± 50), with quoted errors near 100. The sign changes, so no systematic excess is established, but the scatter is as large as the 2 meV anisotropy claimed as signal (about 330).

**Literature.** None needed.

**Alternatives.** M_a errors are underestimated, for example because the uncertainty of r is omitted.

**Standard practice.** Test all three components before calling a response isotropic (P-6).

**Strongest reading.** The cross sections are compatible with isotropy above 4 meV within a scatter of M_a much larger than its error bars.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3f, 3j
- **Would settle it:** Errors on M_a that include r, and repeated scans at 5–8 meV.
- **Summary:** Raw cross sections fit isotropy; the derived M_a scatters about it far beyond its error bars.

### C-05: anisotropy below 4 meV

**Claim (verbatim).** "clear anisotropic scattering below 𝐸 ≈ 4 meV with 𝑀𝑐 ≈ 𝑀𝑎 > 𝑀𝑏" (Results A, p. 13)

**Internal evidence.** Fig. 3j at 300 K: M_a, M_b, M_c ≈ 985, 244, 1327 at 1 meV, 669, 335, 745 at 2 meV, 647, 433, 593 at 3 meV and 349, 560, 505 at 4 meV. M_c > M_b at low energy is measured directly at (1,0,0); it is the expected critical longitudinal enhancement. M_a > M_b is clear at 1–2 meV and marginal at 3 meV.

**Literature.** Same pattern as in BaFe2As2 [C-001].

**Alternatives.** As for C-01.

**Standard practice.** Errors including r (P-9).

**Strongest reading.** M_a > M_b at 1–2 meV; M_c > M_b below about 3 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3j
- **Would settle it:** Error propagation including r.
- **Summary:** Holds at 1–2 meV; marginal at 3 meV and absent at 4 meV.

### C-06: isotropy at 400 K

**Claim (verbatim).** "suggesting isotropic paramagnetic scattering at all energies" (Results A, p. 13)

**Internal evidence.** Fig. 3k shows M_a = M_b = M_c within large errors. The temperature panel at 2 meV (Fig. 3n,o) gives M_a−M_b = 145 ± 60 at 400 K and the text takes 400 K as the onset of anisotropy.

**Literature.** None needed.

**Alternatives.** Noise in M_a of the size of the signal.

**Standard practice.** Agreement between panels (P-6).

**Strongest reading.** No anisotropy resolved at 400 K in the energy scans.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3k, 3n, 3o
- **Would settle it:** Longer counting at 400 K.
- **Summary:** Energy scans resolve no anisotropy at 400 K, while Fig. 3o plots a nonzero value there.

### C-07: onset and peak of anisotropy

**Claim (verbatim).** "magnetic anisotropy spontaneously emerges below 𝑇𝑆 with 𝑀𝑎 − 𝑀𝑏 peaking at 𝑇𝑁" (Results A, p. 14)

**Internal evidence.** The maximum, about 320, is at 295–300 K, with about 165 at T_N and errors of 100–150. The onset is sampled at 350, 400 and 450 K only, so T_S is not determined to better than tens of kelvin.

**Literature.** None needed.

**Alternatives.** A smooth tail of critical fluctuations without an onset temperature.

**Standard practice.** Dense temperature points and a fit defining T_S (P-2).

**Strongest reading.** M_a−M_b grows on cooling from 450 K and is largest near T_N.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3o
- **Would settle it:** Points every 20 K between 350 and 450 K.
- **Summary:** Growth toward T_N is seen; an onset temperature is not determined.

### C-08: CaMnBi2 isotropic

**Claim (verbatim).** "Similar polarized neutron scattering measurements on CaMnBi2 reveal isotropic paramagnetic scattering without a spin nematic phase above 𝑻𝑵" (Abstract)

**Internal evidence.** M_a−M_b at 2 meV lies between about −80 and +135 with errors of 50–70 on an M_c peak of 275 (Fig. 5m,n). At 9 meV it is mostly positive, up to 190 ± 90 (Fig. 5p). The fitted r is 0.48 at 400 K against 0.64–0.75 below (Extended Data Fig. 10), and the decomposed M_a points at 400 K reach 400 (Fig. 5l).

**Literature.** Ref. 47 is a diffraction study of CaMnBi2 and does not address spin-excitation anisotropy [C-005].

**Alternatives.** Sensitivity: a relative anisotropy of 20–25% of M_c would not be resolved at a single point, although one as large as in YbMnBi2 (about 45% of M_c) would largely show.

**Standard practice.** A stated upper limit on M_a−M_b relative to M_c (P-2).

**Strongest reading.** No in-plane anisotropy resolved in CaMnBi2 above T_N, to roughly a quarter of the M_c peak.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5l, 5m, 5n, 5p
- **Would settle it:** An upper limit on (M_a−M_b)/M_c for both compounds from the same analysis with r errors.
- **Summary:** A null within large errors, not a demonstration of isotropy.

### C-09: C4 symmetry preserved

**Check.** With spin-orbit coupling, C4 rotates Q and the spin together, so anisotropy at Q = (1,0,L) is compatible with tetragonal symmetry. Only Q along H was measured; the argument is from symmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Results A, p. 15
- **Summary:** Correct by symmetry, and it is why the anisotropy alone does not show nematic order.

### C-10: BaFe2As2 baseline

**Claim (verbatim).** "transverse components 𝑀𝑎 , 𝑀𝑏 should remain noncritical with 𝑀𝑎 = 𝑀𝑏 at 𝑇𝑁 , similar to spin excitations in AFM ordered BaFe2As2" (Results A, p. 13)

**Internal evidence.** Used as the expectation that the transverse components stay equal at T_N. The sentence names AFM ordered BaFe2As2 and cites refs. 49–51 and 56.

**Literature.** Ref. 50, cited here, reports M_c > M_b > M_a in the ordered state and M_a > M_b ≈ M_c, developing on cooling, in paramagnetic tetragonal BaFe2As2 [C-001]. Neither has M_a = M_b. Refs. 49, 51 and 56 were not opened.

**Alternatives.** The sentence may intend a local-moment Heisenberg model without spin-orbit anisotropy; it then should not cite these data as showing it.

**Standard practice.** A cited baseline has to report it.

**Strongest reading.** An isotropic Heisenberg model gives M_a = M_b.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 13
- **Would settle it:** Compare the YbMnBi2 anisotropy quantitatively with that of BaFe2As2.
- **Summary:** A study cited for this sentence reports M_a ≠ M_b in BaFe2As2, both ordered and paramagnetic.

### C-11: spin gap below T_N

**Check.** Fig. 3a,e,i show scattering vanishing below about 5 meV with transverse polarization at 230 K, consistent with the gapped spin waves cited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Results A, p. 12
- **Summary:** Gap and transverse polarization are plain in the data.

## Group C summary

- Verdicts: 2 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-08
- Registry changes made in this phase: none
