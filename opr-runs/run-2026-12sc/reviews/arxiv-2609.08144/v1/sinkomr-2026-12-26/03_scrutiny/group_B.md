# Group B: seam leakage

Derivation used by B-01 to B-03 (the review's own). Take any cross-section (here a circle with an off-centre rod, and slots along z), extruded uniformly in z between flat end plates. Maxwell's equations with perfectly conducting walls separate into TM_z (E_z, H_x, H_y) and TE_z (H_z, E_x, E_y) families. TM010 is in the first family with no z dependence: E = E_z(x,y) ẑ. On a wall with normal n (n ⊥ z), the current K = n × H has only a z component, so K_φ = 0, and E_φ = 0 everywhere. This holds however far the rod is off axis. A transverse (parallel-plate TEM) wave in a longitudinal gap needs E across the gap, which is absent. Azimuthal asymmetry redistributes K_z around the wall; it does not rotate it. Fields with E_φ or H_z require broken z-invariance: rod-to-endcap gaps, rod tilt, finite or skewed seams, or endcap joints.

### B-01: asymmetry drives leakage through seams

**Claim (verbatim).** "This symmetry breaking induces transverse electric-field components Eϕ across the longitudinal seams, transforming the below-cutoff gaps into unattenuated radiation channels that severely degrade the quality factor." (p. 1)

**Internal evidence.** Fig. 1 shows a simulation with a finite Q_leak at all angles except 0° and 180°. The text gives no dimension of the model, gap width or depth, rod length or end gaps. The inset of Fig. 1a draws azimuthal in-plane arrows labelled J_s; for a uniform TM010 mode the in-plane field at the wall is H, and the surface current is along z (see the derivation above).

**Literature.** A real tuning rod needs end gaps, which perturb and hybridize the TM010 mode [C-007, C-008], so z-invariance is broken in a working cavity. Those sources do not show seam leakage from this. [18] reports that vertical cuts caused no significant Q loss in a simulation with perfect conductors [C-002]; [19] later says that the measured Q of that non-delaminated cavity (3.3×10^5) was limited by fields leaking through the gaps into the substrate [C-001]. That is the axial-field case in a real material stack, without a tuning rod. It does not show rod-induced E_φ.

**Alternatives.** (a) The simulated leakage comes from rod-end gaps or another z-dependence: possible, not described. (b) It is a meshing or post-processing effect: not excluded. (c) The quantity drawn is H, not J: would not by itself change Q_leak.

**Standard practice.** Simulation geometry and a mesh check (P-21).

**Strongest reading.** An off-axis rod in a cavity with z-dependent features (end gaps, tilt) can produce a transverse field at longitudinal seams, and a rotating rod needs end gaps, so the COMSOL model may well contain them; its 0°/180° minima of leakage fit either way. The paper does not state the geometry, attributes the field to azimuthal asymmetry alone, and so does not show how large the effect is.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 1; C-002
- **Would settle it:** The full COMSOL geometry, and Q_leak with rod-end gaps set to zero (it should vanish) and to the built value.
- **Summary:** For the stated mode and a uniform geometry E_phi vanishes identically; the simulation giving leakage is not specified.

### B-02: minimum Q_leak of 5×10^5

**Claim (verbatim).** "Due to rod-induced field distortion, Qleak reaches its minimum of 5×105 near perpendicular alignment" (p. 2)

**Internal evidence.** Fig. 1b shows the curve; it follows 5×10^5/sin²θ closely (≈6.6×10^7 predicted at 5°, ≈6×10^7 read). The rod offset in Fig. 1a is ≈16 mm, the far end of the orbit. The review's mode calculation (calc_modes.txt) reproduces the 3.20–4.03 GHz tuning range for offsets 16 to 0 mm and places the 3.700–3.833 GHz search band at offsets of about 4.3–6.5 mm.

**Literature.** None cited.

**Alternatives.** See B-01.

**Standard practice.** Geometry, gap width and depth stated (P-21). None is.

**Strongest reading.** A simulation of unstated setup at large rod offset gave this value.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** The model geometry and Q_leak at a search-band rod position.
- **Summary:** Simulation setup is not given, and the drawn rod position lies outside the search band.

### B-03: leakage collapses Q to copper level

**Claim (verbatim).** "collapsing the operational quality factor down to conventional copper-cavity levels." (p. 2)

**Internal evidence.** Eq. (1) with N = 12–32 seams and Fig. 1b: taking the mean of sin²θ = 1/2, 1/Q_sum ≈ N/(2 × 5×10^5), so Q_sum ≈ 3×10^4–8×10^4. That is copper level, at the simulated (large) offset. If leakage scales as the offset squared (first-order perturbation; an assumption), then at 4.3–6.5 mm the minimum Q_leak rises by 6–14 times, to 3×10^6–7×10^6, and Q_sum ≈ 2×10^5–1.2×10^6, above copper (≈6–10×10^4, see C-01).

**Literature.** N = 12, 14, 32 and 34 appear in [19] [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Evaluate at the operating rod position (P-14).

**Strongest reading.** At the simulated offset, the simulated single-gap values would cap a multi-seam cavity near copper level.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Eq. (1), Fig. 1b; C-001
- **Would settle it:** Summed Q_leak computed at search-band rod positions.
- **Summary:** Shown only for a large rod offset outside the search band; scaling suggests much weaker leakage in band.

### B-04: gaps below cutoff for E_z

**Check.** TE10 cutoff c/2w = 7.5 THz for w = 20 µm, and decay exp(−πr/w) well below cutoff, are textbook results; [19] uses the same expression [C-001]. Recomputed: agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard parallel-plate waveguide result, correctly applied.

### B-05: backing eliminates TEM leakage

**Claim (verbatim).** "This continuous conductive backing short-circuits the transverse Eϕ fields, eliminating transverse electromagnetic (TEM) radiation leakage during off-axis tuning-rod rotation." (p. 1)

**Internal evidence.** A closed copper shell behind the tapes removes any radial path out of the cavity; that much follows from the geometry. Whether there was leakage to remove, and how much loss remains in the shorted gaps (In, silver, copper floor), is not measured or simulated: there is no comparison with an unbacked or split cavity and no simulation with the backing. Q0 ≈ 2×10^5 is 2.5–70 times below the conductive-backed cavities of [19] (5×10^5 to 1.4×10^7, at 2.3–5.4 GHz) [C-001], and the paper attributes its losses to surface losses, including damaged patches, without a loss budget.

**Literature.** [19] reports that removing the substrate and keeping the copper raised Q in fixed-frequency cavities, against fields entering the seams and reaching the substrate [C-001]; this is support for the backing, not for removal of a rod-induced TEM wave. [20] is cited for "ULC engineering". The ultralight cavity in that work is a thin OFHC copper cavity built to save weight and space [C-003]; it does not address leakage or HTS seams.

**Alternatives.** Q0 set by oxidized patches, seam alloy, pivot pin or antenna port; none is separated.

**Standard practice.** Control comparison (P-6).

**Strongest reading.** The soldered shell is closed, so seams cannot radiate to the outside; the cavity reached Q0 ≈ 2×10^5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: pp. 1–3; C-001; C-003
- **Would settle it:** Q0 versus rod angle for a split, unbacked and a backed cavity, or the corresponding simulation.
- **Summary:** A closed shell removes radial escape by construction, but neither the leakage nor its removal is measured.

### B-06: surface defects show robustness of the leakage suppression

**Claim (verbatim).** "despite these localized surface defects, the complete suppression of TEM leakage demonstrates the structural robustness of our seamless ULC architecture" (p. 3)

**Internal evidence.** The evidence offered is that TM010 is tracked (Fig. 2a) and Q0 ≈ 2×10^5 (Fig. 2b). Neither separates leakage from surface loss: any loss channel of 1/Q ≈ 5×10^-6 or smaller would be compatible.

**Literature.** None.

**Alternatives.** The measured Q0 would be the same whether leakage were absent or merely smaller than the surface loss.

**Standard practice.** P-6.

**Strongest reading.** Despite surface damage, the cavity worked with Q0 ≈ 2×10^5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, p. 3
- **Would settle it:** A measurement sensitive to leakage alone, as in B-05.
- **Summary:** A Q dominated by surface damage cannot show that leakage is completely suppressed.

### B-07: Q gain attributed to eliminating symmetry-breaking losses

**Claim (verbatim).** "By eliminating tuning-induced symmetry-breaking losses via the continuous conductive backing of substrate-stripped REBCO films, the cavity sustained an operational quality factor 3 to 4 times higher than that of copper" (p. 4)

**Internal evidence.** The causal link rests on B-01 and B-05. The factor over copper is judged in C-01.

**Literature.** The HTS film itself, with fixed longitudinal seams, gives Q above copper [C-001, C-002].

**Alternatives.** Q above copper follows from the low surface resistance of REBCO with any construction whose seam loss is small; the paper does not show that another construction would have failed.

**Standard practice.** P-6, P-11.

**Strongest reading.** A closed, soldered, HTS-lined tunable cavity reached Q0 above copper expectations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01, B-05
- **Basis:** paper: p. 4; C-001
- **Would settle it:** The comparison of B-05.
- **Summary:** No measurement links the Q to removal of a symmetry-breaking loss.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
