# Phase 3: Group E, Symmetry analysis and simulation

### E-01: C2z relation between lead voltages

**Claim (verbatim).** "we derive the constraints V1 = V4 , V2 = V5 , V3 = V6 from the C2z symmetry … which give rise to Vxx,L = -Vxx,R = -Vyx" (p. 11; Methods)

**Internal evidence.** Methods Eqs. 1-4 and the SI: with C2z of conductances and current vector (I→−I), the second-harmonic potentials are invariant under C2z, so V1=V4, V2=V5, V3=V6 and V_L = −V_R = −V_yx. Checked by hand: V_L = V6−V5 = V3−V2 = −V_R.

**Literature.** The multi-terminal second-order formalism follows Christen and Büttiker [C-004].

**Alternatives.** Not applicable to a derivation.

**Standard practice.** Assumption of exact C2z of sample, contacts and field configuration is stated.

**Strongest reading.** The relation holds for an exactly C2z-symmetric device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods Eqs. 1-4; C-004
- **Summary:** The derivation is correct under its stated symmetry.

### E-02: Data follow the approximate symmetry

**Claim (verbatim).** "similar amplitude of Vxx,R and Vyx, both originating from the approximate C2z symmetry of our Hall bar devices" (p. 11)

**Internal evidence.** R and V_yx are close at −5 and +10 V (Fig. 2g, i; −5 V: A = −87, V_yx = −108, R = −104 μV in the gate data) but differ by about 1.5 at −15 V (V_yx 70.8 against R 45.5 μV maxima). |R/L| is 1.5 at −5 V and mostly 1.5-2.7, reaching about 6, over the n-doped axion range up to +100 V (ED Fig. 7c).

**Literature.** Not applicable.

**Alternatives.** Contact asymmetry explains the departures, which the paper calls "approximate".

**Standard practice.** Quantify the residual (P-11).

**Strongest reading.** R and V_yx have similar shape and order of magnitude; exact C2z relations hold only roughly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2f-j, ED Fig. 7c
- **Would settle it:** State the deviation, e.g. S/A against Vg.
- **Summary:** Agreement is approximate, with factors of 1.5 or more in places.

### E-03: Relation distinguishes boundary from bulk

**Claim (verbatim).** "We further derive a universal relation between different lead voltages from electrode geometry symmetry, which allows us to distinguish nonlinear boundary transport from bulk contributions." (Abstract)

**Internal evidence.** The relation is derived from C2z alone and, as the text says, does not depend on the model or transport regime (p. 11).

**Literature.** Christen-Büttiker theory [C-004] gives the formalism; no cited work gives a diagnostic of this kind.

**Alternatives.** Joule heating is even in I and C2z-symmetric in a C2z device, so ∇T(−r) = −∇T(r); with out-of-plane magnetization the Nernst field E ∝ m ẑ×∇T satisfies E(−r) = −E(r), hence V(r) = V(−r) and the same relation V_L = −V_R = −V_yx. Any bulk-origin second-order source that respects C2z does likewise. The relation separates C2z-allowed from C2z-forbidden signals, not boundary from bulk.

**Standard practice.** A diagnostic must give different predictions for the alternatives (P-6, P-18).

**Strongest reading.** The relation is a consistency check on device symmetry.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 11, Methods
- **Would settle it:** A geometry in which boundary and bulk sources predict different lead-voltage patterns.
- **Summary:** Bulk thermal sources obey the same relation, so it cannot distinguish them.

### E-04: Simulation agreement

**Claim (verbatim).** "Our simulations show sign changes of Vxx,R and Vyx upon the reversal of magnetization in both parallel and antiparallel magnetization alignments." (p. 12; Fig. 4)

**Internal evidence.** Fig. 4e-h shows simulated sign changes with magnetization and V_R = V_yx.

**Literature.** KWANT-based second-order Landauer-Büttiker following [C-004].

**Alternatives.** C2z is built into the model, so agreement with symmetry is not independent evidence. Mb is ±0.6 in Methods (p. 16) and in the published SI numerics text, but ±0.2 E0 in the SI Fig. S21 caption [C-010]; the lattice is 1.5 × 0.3 μm and ballistic, the device about 1 mm.

**Standard practice.** Parameters and size stated consistently (P-19).

**Strongest reading.** The simulated model shows the reported sign reversals.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Statement about the simulation, as shown in Fig. 4.

### E-05: Hinge current substantial

**Claim (verbatim).** "We further confirm that the hinge current due to the in-band boundary states flowing at the top and bottom surfaces in the axion insulator regime plays a substantial role" (p. 12)

**Internal evidence.** The main text refers to the SI; published SI [C-010] Fig. S21 shows wavefunction distributions of in-band boundary states. No decomposition of the second-order voltage into boundary and non-boundary parts is shown.

**Literature.** Published SI also reports intrinsic and extrinsic terms that largely cancel.

**Alternatives.** The second-order signal of the model may come from bulk-of-surface states.

**Standard practice.** Spatially resolved or edge-removed calculation (periodic boundary in y) (P-19).

**Strongest reading.** Boundary-localized states exist in the model's axion bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12; C-010
- **Would settle it:** Recompute with boundary states removed or weighted.
- **Summary:** Existence of boundary states is shown, not their share of the signal.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
