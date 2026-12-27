# Group C: Attribution of the LCMO signal

Re-read for this group: p. 2-3, Fig. 2b, Fig. 3c, SM III, Fig. S3 (rendered), and Dai et al. [C-003].

### C-01: No remanent M_z, so no out-of-plane tilt

**Claim (verbatim).** "since the out-of-plane direction is a hard axis[40], Mz shows no resolvable remanence at zero field (Fig. S3(c)), inconsistent with the H-odd hysteresis in Fig. 2b." (p. 3)

**Internal evidence.** Fig. S3(c) shows linear M(H) for H along the film normal at 80-240 K with no loop, so an out-of-plane remanent state reached with an out-of-plane field is excluded. This test does not measure M_z while the magnetization is switched by an in-plane field along y, which is the state that produces Fig. 2b. The detection limit of the SQUID for a small M_z is not stated (P-30).

**Literature.** Dai et al. confirm an in-plane easy axis along [1-10] and negligible out-of-plane magnetization for H normal to the film [C-003]. They also find the trilayer is monoclinic, point group C2h with the twofold axis along [001] (x) and one mirror normal to it [C-003]. Under C2 along x, (M_y, M_z) both change sign, so an anisotropy energy term proportional to M_y M_z is invariant: symmetry allows the easy axis to lie in the yz plane at a small angle to the film, so that a remanent M along y carries a proportional, switching M_z. The paper does not consider this.

**Alternatives.** (1) Field misalignment during the y sweep: excluded at H = 0, where the loop is evaluated, since no field remains. (2) Equilibrium canting of the remanent M out of the plane, allowed by the same low symmetry that allows IPANE: not tested.

**Standard practice.** Measure M_z during in-plane switching (vector magnetometry or a polar-Kerr loop with H along y), P-49.

**Strongest reading.** There is no out-of-plane remanence produced by an out-of-plane field, and field misalignment cannot act at H = 0; an out-of-plane canting of the in-plane remanent state is not excluded.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(c), Fig. 2b; C-003
- **Would settle it:** an M_z(H_y) loop with the field along y, with its detection limit.

### C-02: No H-odd switching in S_xx, so grad T_z channel negligible

**Claim (verbatim).** "the longitudinal thermopower coefficient shows no clear H-odd hysteretic switching (Fig. S3(d)), indicating that the parasitic conventional-ANE contribution from ∇Tz is negligible." (p. 3)

**Internal evidence.** With M along y, a residual grad T_z produces E_x (geometry correct, Fig. S3(b)), not E_y, so it reaches V_y only through contact misalignment. Fig. S3(d) shows S_xx(H) at 92-223 K with even V-shaped features and no visible odd step; with a 10 nV/K scale bar, an odd step of about 1 nV/K would be visible. A large conventional ANE from grad T_z along x, which then leaks into V_y at the percent level, is therefore bounded well below the 4.5-6 nV/K signal. This covers the main loop geometry (M along y). It does not cover angles where M has an x component (B-10).

**Literature.** Manganite films give large M-odd voltages from tiny cross-plane gradients [C-008], so this control is the right one to show.

**Alternatives.** Covered above.

**Standard practice.** P-26 complies for the main geometry.

**Strongest reading.** As written, for M along y.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(b),(d); C-008

### C-03: Coercive-field agreement confirms in-plane M origin

**Claim (verbatim).** "confirming the in-plane M origin of the IPANE signal." (p. 3)

**Internal evidence.** Fig. 3c shows the thermoelectric signal switches at the in-plane coercive field at every temperature (B-13). That confirms a magnetic origin tied to the reversal of the in-plane magnetization. It cannot distinguish a response to the in-plane component from a response to an out-of-plane component that switches with it (C-01).

**Literature.** As C-01 [C-003].

**Alternatives.** Canting that switches with M_y (C-01).

**Standard practice.** P-49.

**Strongest reading.** The signal follows the switching of the in-plane-magnetized state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 3c
- **Would settle it:** as C-01.

### C-04: Controls support an in-plane M origin

**Claim (verbatim).** "Together, these controls support an in-plane M origin for the IPANE, rather than a conventional-ANE induced by an out-of-plane tilt of M or by heat leakage." (p. 3)

**Internal evidence.** What is shown: (a) an M-odd S_xy that follows the in-plane loop and its coercivity (Figs. 2b, 3); (b) the first-harmonic angular dependence with a zero near M along x, as C2x predicts (Fig. 2d); (c) heat leakage into the main geometry bounded by S_xx (C-02); (d) no out-of-plane remanence with H along z (C-01). The symmetry agreement in (b) is meaningful evidence because a spurious signal would not usually vanish along the C2 axis. The gap is that the alternative named in the claim, "an out-of-plane tilt of M", is tested only in a form that does not apply at H = 0 in the y loop; an equilibrium canting of the remanent magnetization is allowed by the same C2h symmetry [C-003] and has the same angular signature (zero for M along x, maximum for M along y).

**Literature.** Yoneda et al. state that one-fold in-plane Nernst signals are experimentally hard to distinguish from conventional ANE from misalignment, out-of-plane gradients and other extrinsic sources, and use full field-angle maps to separate them [C-002].

**Alternatives.** (1) Heat leakage, main geometry: excluded (C-02). (2) Field misalignment: not acting at H = 0. (3) Canted remanent magnetization combined with the film's conventional ANE: not tested. The size needed cannot be judged because the conventional ANE of this trilayer is not reported (Q-6); with a conventional ANE of order 0.1 microvolt/K, a canting of about 3 deg would give about 5 nV/K. That figure is the reviewer's illustration, not a measurement. (4) Contributions of the CRO layers (P-38): they carry part of the current and have stronger spin-orbit coupling [C-003]; this affects what material the coefficient belongs to, not whether an all-in-plane response exists.

**Standard practice.** A careful demonstration would bound the M direction at remanence and report the conventional ANE of the same film (P-9, P-49, P-47).

**Strongest reading.** In the LCMO trilayer, an M-odd transverse thermopower appears for in-plane magnetization with the angular dependence the symmetry analysis predicts, and heat leakage into the main geometry is excluded. Whether it comes from the in-plane component itself or from a symmetry-allowed small canting of M is not yet settled.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. 2b, 2d, 3c, S3; C-003; C-002
- **Would settle it:** a measurement of M_z during in-plane switching (vector SQUID or polar Kerr with H along y) together with the conventional ANE coefficient of the same film, giving an upper bound on the canting contribution.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (E-01)
- Registry changes made in this phase: none
