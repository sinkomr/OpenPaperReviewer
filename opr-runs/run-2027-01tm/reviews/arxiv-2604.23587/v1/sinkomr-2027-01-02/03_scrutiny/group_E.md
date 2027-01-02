# Group E: Hall decomposition, spin texture and Hartree-Fock

### E-01: RMCD near ν = -1 rises from zero and saturates

**Check.** Fig. 4C at ν = -1 is linear through zero and bends over by about 1 T; "fully polarized" is the paper's reading (see D-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The traces have the stated shape.

### E-02: Finite-field peak in Rxy

**Check.** Fig. 4B and S14E show non-monotonic Rxy(H). At -0.93 the peak is only about 10 % above the value at 40 mT; it is larger at -0.95 (3.9 against 2.5 kΩ).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The hump is in the raw sweeps.

### E-03: The peak rules out a simple ferromagnetic origin

**Claim (verbatim).** "the absence of a corresponding feature in the RMCD signal (Fig. 4C), which tracks the net magnetization, further rules out a simple ferromagnetic origin." (p.5)

**Internal evidence.** RMCD is monotonic while Rxy is not. Rxx is not: it changes by a factor of about five between 0.1 and 1 T (Fig. 4A).

**Literature.** The references cited for excluding domain effects [52–55] describe how humps arise without any chiral texture: inhomogeneous or two-component AHE [C-001, C-002, C-004] and domain disorder [C-003].

**Alternatives.** (i) A ρxx-dependent AHE with ordinary M (E-05); (ii) two AHE components of opposite sign, which need not show in total M; (iii) multiband ordinary Hall effect. Coercive-field arguments address only switching hysteresis.

**Standard practice.** Minor loops, temperature and ρxx scaling, as in [C-004] (P-11, P-12).

**Strongest reading.** The hump is not caused by hysteretic domain switching.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4A–C; C-001, C-002, C-004
- **Would settle it:** σxy against RMCD at one temperature, with a fit allowing ρxx dependence and two components.
- **Summary:** A non-monotonic Rxy with monotonic M has several ordinary causes that are not tested.

### E-04: Homogeneous magnetization from nanoSQUID

**Claim (verbatim).** "scanning nanoSQUID-on-tip measurements reveal a largely homogeneous mesoscopic magnetization across the device channels within the canted IVC-AFM regime" (p.5)

**Internal evidence.** Fig. S16C–E show strongly patterned maps: strong patches (M near 2 μB per unit cell) beside regions of the same channel region with a small fraction of that or near zero; the pattern changes in relative strength with filling (compare B, C, D). The maps were taken at 40 mT and 1.6 K, at five (ν, D) points off the D = 194 mV/nm line.

**Literature.** Not needed.

**Authors' best reply.** Dim regions may lie outside the probed, dual-gated channel. The paper does not mark them (p.5, Fig. S16).

**Alternatives.** Some of the pattern may be the channel outline; no outline is overlaid, and intensity differs several-fold between lobes that both carry signal, which geometry alone does not give.

**Standard practice.** Overlay of the channel and contact positions, and a histogram of M inside the measured region (P-9, P-12).

**Strongest reading.** Magnetization is present in several parts of the device with uneven strength.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S16B–F
- **Would settle it:** M maps with the Hall-bar outline and the voltage-probe region marked.
- **Summary:** The maps shown are visibly inhomogeneous, so they do not exclude an inhomogeneity origin of the Hall hump.

### E-05: Topological Hall component

**Claim (verbatim).** "With increasing magnetic field, the Hall response develops an additional finite-field component consistent with a topological Hall effect" (Abstract)

**Internal evidence.** Fig. 4H writes Rxy = RLH + RAH + RTH with RAH taken to follow RMCD (P-6: fit window and coefficients not stated). This holds only if ρAH/M is field independent, but Rxx falls from 14.6 to 3.1 kΩ between 0.1 and 1 T at ν = -0.93 (Fig. 4A). Digitized values: Rxy falls from 2.56 to 0.99 kΩ while RMCD rises from 6.9 to 14.4 %. Rxy/M therefore falls by a factor 5.4, but Rxy/(M·Rxx) by only 1.15 (1.75 after removing a linear term of 0.35 kΩ/T). Matching Rxy ∝ M·Rxx^α between the two fields gives α ≈ 1.1 (about 1.4 after removing a linear term of 0.35 kΩ/T). At ν = -0.95, Rxy/(M·Rxx) stays within about 16 % of its 100 mT value from 100 to 900 mT (figure hall_scaling.png). Below 100 mT, Rxx does not explain the excess: at -0.93 and 40 mT the ratio is 1.8 times its 100 mT value. The residual RTH also includes most of the zero-field jump: it is ≈ 2.4 of the 2.8 kΩ peak (Fig. 4H).

**Literature.** ρAH = a(M)ρxx + b(M)ρxx² is the ordinary form [C-010], so α between 1 and 2 is expected. Assuming AHE ∝ M is a known source of false topological Hall signals [C-001, C-002].

**Authors' best reply.** The residual peaks at low field, where Rxx is nearly flat (p.14, Fig. 4A,H). RMCD there is at 1.6 K or above, near TC ≈ 2 K, so its small remanence need not match Rxy below 0.1 K.

**Alternatives.** ρxx-scaled AHE (above; not excluded); two-component AHE; inhomogeneity (E-04); different temperatures for M (1.6 K or above) and Rxy (below 0.1 K) (P-13).

**Standard practice.** Model AHE with ρxx dependence, same-temperature M, minor loops, temperature series [C-004] (P-11–P-13).

**Strongest reading.** Rxy(H) is non-monotonic and not proportional to RMCD. Most of the decrease above the peak follows from the falling Rxx; the low-field excess is not explained or isolated.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4A–C, H; C-010
- **Would settle it:** A residual that survives subtraction of a(M)ρxx + b(M)ρxx² using magnetization and transport at the same temperature.
- **Summary:** The decomposition ignores a fivefold Rxx change that largely accounts for the fall above the hump; the low-field excess rests on magnetization at another temperature.

### E-06: RTH(ν) peaks with the AHE hot spot

**Claim (verbatim).** "The extracted R_TH versus filling (Fig. 4I) shows a pronounced maximum near ν ≈ −0.94, coincident with the AHE hotspot." (p.6)

**Internal evidence.** The plot peaks near -0.93 (the caption's value; the text says -0.94). Points start at -0.95, although Fig. 4B also shows a hump at -0.97; at -0.95 the raw hump is larger than at -0.93 but the plotted RTH is smaller. No uncertainty is given. The residual is mostly the spontaneous step (E-05), so it coincides with the hot spot by construction.

**Literature.** Not needed.

**Alternatives.** The same peak would appear for any spontaneous AHE not proportional to RMCD.

**Standard practice.** Report the fit, its uncertainty and all fillings (P-2, P-6).

**Strongest reading.** The chosen residual is largest near -0.93.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Fig. 4B,H,I
- **Would settle it:** The fit parameters and residual for all fillings from -1.0 to -0.8.
- **Summary:** The quantity is not an isolated topological Hall resistance.

### E-07: Noncoplanar texture, scalar chirality, emergent gauge field

**Claim (verbatim).** "these observations point to a noncoplanar IVC-AFM state with finite scalar spin chirality near the van Hove singularities, generating an emergent gauge field that directly impacts charge transport." (p.6)

**Internal evidence.** Fig. 4G is a schematic. No spin texture is measured or calculated: the Hartree-Fock results report Uv, Pv and σxy, not chirality. The inference runs through E-05.

**Literature.** Models give 120° order with a vector chirality set by the sign of D [C-005]; no opened source gives a net scalar chirality for this state.

**Alternatives.** Momentum-space Berry curvature of the reconstructed bands (ordinary intrinsic AHE), which the paper's own Hartree-Fock σxy is.

**Standard practice.** Calculation, reviewer's own: for S_i = (cosθ cos φi, cosθ sin φi, sinθ) with φ = 0, 2π/3, 4π/3, S1·(S2×S3) = (3√3/2) sinθ cos²θ on an up triangle taken anticlockwise. On the neighbouring down triangle the sublattices run in the opposite order, giving the negative. A uniformly canted 120° state thus has staggered chirality that sums to zero geometrically. A net emergent field would need inequivalent coupling to the two triangle types, which may exist here but is not shown (P-7, P-14).

**Strongest reading.** A noncoplanar texture is a conjecture.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-05, C-07, C-09
- **Basis:** paper: Figs. 4D–H, p.5–6
- **Would settle it:** A calculated net chirality or real-space flux for the Hartree-Fock state, plus a Hall residual that survives E-05's test.
- **Summary:** Neither the texture nor a net chirality is shown.

### E-08: Fully polarized state is a C = 0 insulator

**Claim (verbatim).** "at exactly ν = −1 and large displacement field, the fully valley-polarized limit is an interaction-reconstructed C = 0 insulator even though the corresponding single-particle band carries C = -1" (p.5)

**Internal evidence.** A model statement; no band structure or Chern number is plotted. Fig. 4E shows σxy ≈ -0.11 e²/h where Pv = 1 (at ν = -0.995). Experiment finds C = -1 at high field at D = 194 and also 324 mV/nm (S13), above the calculation's 300 mV/nm.

**Literature.** Wang et al. find a topologically trivial valley-polarized state at large D [C-006].

**Authors' reply.** p.6 says a competing C = -1 insulator "remains close in energy and is eventually stabilized by magnetic field". No energies or Chern numbers are shown.

**Alternatives.** The model's D scale, dielectric constant or neglect of orbital field may not match the device.

**Standard practice.** Compare at matched D and show the gap and Chern number (P-15).

**Strongest reading.** A model statement for its parameters; the measured high-field state is assigned to an unplotted competing solution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4E, S13B, p.5, p.6, p.20
- **Would settle it:** Hartree-Fock phase diagram in D and Zeeman field showing where C = -1 returns.
- **Summary:** The C = 0 result is not plotted; the observed C = -1 state is assigned to a competing solution without energies.

### E-09: Residual valley polarization explains remanent RMCD

**Claim (verbatim).** "A small residual valley polarization naturally accounts for the weak remanent RMCD signal." (p.5)

**Internal evidence.** In Fig. 4D,E the calculated Pv and σxy are zero at Bz = 0. No residual polarization appears in the calculation shown.

**Literature.** Not needed.

**Alternatives.** Domains or a separate weak ferromagnetic component.

**Standard practice.** Show the zero-field solution with finite Pv (P-15).

**Strongest reading.** A residual polarization could be postulated. The calculation is at ν = -0.995, where no hysteresis is measured, so it does not contradict remanence at other fillings; it does not show it either.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4D,E
- **Would settle it:** The value of Pv in the zero-field Hartree-Fock solution at the doping of the hysteresis.
- **Summary:** The plotted solution has no zero-field polarization.

### E-10: Hot spot is an intermediate-field canted state

**Claim (verbatim).** "This identifies the Hall hotspot with an intermediate-field canted state." (p.5)

**Internal evidence.** The hot spot is spontaneous and hysteretic at zero field (B-05); the calculation gives σxy = 0 at zero Zeeman field. The calculated maximum is at Zeeman energy ≈ 4–5 meV. With E = gμB·B and μB = 0.058 meV/T, even an assumed g of 4 to 16 puts this at roughly 5–20 T, against humps at 0.1–0.3 T. The calculation is also at D = 300 mV/nm and ν = -0.995, against 194 mV/nm and -0.93.

**Literature.** Not needed.

**Alternatives.** Spontaneous valley imbalance of a doped state, not produced by this calculation.

**Standard practice.** Matched field units, filling and D (P-15).

**Strongest reading.** The model shows that partial canting can give finite σxy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4B,D,E, p.20
- **Would settle it:** Hartree-Fock at the experimental ν and D giving a spontaneous σxy, with fields converted to tesla.
- **Summary:** The calculation's field scale and zero-field behaviour do not match the hot spot.

### E-11: Experimental σxy agrees with Hartree-Fock

**Claim (verbatim).** "the Hall conductivity σxy extracted from the measured Rxx and Rxy shows a qualitatively similar field dependence (Fig. 4F), in qualitative agreement with the Hartree-Fock result." (p.5)

**Internal evidence.** Fig. 4F stops at ±100 mT; Fig. 4E spans ±10 meV. Inverting Fig. 4A,B values for any geometry factor from 0.5 to 2 gives σxy(1 T)/σxy(0.1 T) ≈ 5–8: σxy rises where Rxy falls. The small decline within 100 mT at some fillings does not continue. The geometry factor used for Fig. 4F is not stated (P-3).

**Literature.** Not needed.

**Alternatives.** A common bell shape within a chosen window.

**Standard practice.** Same physical field axis for both (P-15).

**Strongest reading.** Both have a Hall conductivity of order 0.1 e²/h in some window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4A,B,E,F
- **Would settle it:** σxy over the full field range of Fig. 4B beside the calculation converted to tesla.
- **Summary:** The resemblance depends on the field windows plotted.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 7 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-07
- Registry changes made in this phase: none
