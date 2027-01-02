# Group D: Magnetometry

### D-01: M(T) excess to 318 K

**Claim (verbatim).** "In the patterned sample, a pronounced ferromagnetic-like increase in M (T ) emerges immediately above TN and persists up to a temperature, TC of approximately 318 K, whereas the uniformly strained control reverts directly to a paramagnetic state above TN." (p. 4, Fig. 4a)

**Internal evidence.** At 150 K and 100 Oe the patterned film reads 0.0054 and the uniform film 0.0014 mu_B/f.u.; the excess closes near 318-330 K. The published Fig. S6 shows ZFC/FCW splitting for the patterned film below that temperature. The uniform 150 K value is within a factor 1.5 of the Gd3+ Curie estimate 0.0009 [C-015], so this panel's scale is sensible. T_C has no stated criterion or uncertainty.

**Literature.** Fig. S6 is from the published version [C-014].

**Alternatives.** What causes the excess is judged in D-02.

**Standard practice.** One film of each kind (P-10); no ZFC of the control.

**Strongest reading.** One patterned film shows a small excess moment, about 0.004 mu_B/f.u. at 100 Oe, persisting to about 320 K and absent in one uniform film.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-014: Fig. S6
- **Summary:** The excess is visible in Fig. 4a for the one patterned film.

### D-02: gradients induce ferromagnetism

**Claim (verbatim).** "we demonstrate that transverse strain gradients ∂εzz /∂x induce near-room-temperature ferromagnetic response" (Abstract)

**Internal evidence.** The attribution rests on one patterned and one uniform film (Fig. 4). They differ not only in gradient: the patterned film also went through resist, mask, development and residue (Fig. 5a shows residual photoresist), with XRD-defined stripe alignment; no lithography is described for the uniform film. Total excess is about 0.004 mu_B/f.u. at 100 Oe. Assuming, for illustration, a 4 x 4 mm film of 20 nm (area not stated), that is about 2x10^-7 emu, a size that about 1 ng of iron would give (v1 states only a ~1.5 mm length, for the nanodiffraction sample; a smaller film means a smaller moment). Iron's much higher Curie point would not itself give a 318 K onset, but other contaminants or secondary phases are not excluded.

**Literature.** Trace handling contamination and substrate effects are known sources of spurious room-temperature ferromagnetic signals in thin films [C-016]. Ref 18 and ref 10 report strain-gradient magnetism in bent membranes, without isolating its cause beyond estimates [C-001, C-002].

**Alternatives.** (i) Processing contamination: nothing excludes it. (ii) A secondary phase from processing or implantation through a mask: laboratory XRD would not see a trace. (iii) Damage at stripe edges: not tested by the uniform control. (iv) Subtraction error: see D-04.

**Standard practice.** Needed: a film processed with the same lithography but not implanted, or implanted uniformly; strip-resist repeat; several films; dose or period dependence of the moment (P-4, P-12). A moment scaling with edge length would be decisive.

**Strongest reading.** A He-patterned GdAuGe film shows a weak ferromagnetic-like response up to about 320 K that a uniform film does not; that the gradient induces it is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5a, Methods A; C-016
- **Would settle it:** Magnetometry on a lithography-processed, unimplanted (or unmasked-implanted) film and on patterns with at least two stripe periods, moment proportional to boundary length.
- **Summary:** One film, confounded control and no scaling test of the gradient.

### D-03: hysteresis at 150 K

**Claim (verbatim).** "The strain-patterned samples exhibits a pronounced nonlinearity and hysteresis in the isothermal magnetization (M (H)) which are hallmarks of a ferromagnetic behavior" (p. 5, Fig. 4b)

**Internal evidence.** Fig. 4b shows an S-shaped loop with coercivity about 11 mT. Its scale does not agree with Fig. 4a. At 10 mT the loop branches are about +0.07 and -0.02 mu_B/f.u., and remanence is 0.044; the field-cooled value at 100 Oe and 150 K is 0.0054, 8 times below the remanence. A ferromagnet cooled in 100 Oe should not hold far less moment than its remanence on the same sample and axis. The uniform film disagrees by a similar factor (D-04).

**Literature.** None needed.

**Alternatives.** Trapped field in the magnet shifts a loop of this width by little but not negligibly; substrate subtraction can create S-shapes; different specimens or normalisations for panels a and b would explain the factor and are not mentioned.

**Standard practice.** Raw moment in emu, subtraction shown, loops at several temperatures including above T_C (P-6, P-12).

**Strongest reading.** The patterned film gives a nonlinear, hysteretic loop at one temperature whose absolute scale is inconsistent with the M(T) data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Raw M(H) in emu before and after subtraction, at 150 K and above 340 K, and the M(T) point measured in the same run.
- **Summary:** Loop shape is shown; its scale conflicts with Fig. 4a.

### D-04: 0.2 muB at 0.1 T

**Claim (verbatim).** "The magnetization value reaches ≈ 0.2 µB /f.u. at 0.1 Tesla with coercive field (HC ) of ∼ 100 Oe, measured at 150 K." (p. 5, Fig. 4b)

**Internal evidence.** The value can be read from Fig. 4b (0.21) and H_C (about 115 Oe) agrees. But the same panel gives the uniform paramagnetic film 0.10 mu_B/f.u. at 0.1 T. For free Gd3+ (mu_eff = 7.94 mu_B) at 150 K, M = mu_eff^2 mu_B B / (3 k_B T) = 63.0 x 0.6717 K/T x 0.1 T / 450 K = 0.0094 mu_B [C-015], 11 times less. To give 0.10 a Curie-Weiss fit would need theta of about +140 K, excluded by a 7 K AFM film. Fig. 4a (0.0014 at 0.01 T, i.e. 0.014 at 0.1 T) and the uniform films of Fig. S3 agree with the Curie scale, not with Fig. 4b,c. Fig. 4c at 2 T, H||z: 1.48 against a Curie value of 0.19.

**Literature.** [C-015] for the Curie law and Gd3+ moment; [C-014] Fig. S3 M(T) at 100 Oe (about 0.2 emu/cm^3 = 0.0014 mu_B at 150 K).

**Alternatives.** A normalisation error by a factor near 10 in the M(H) data, or unsubtracted background. The data cannot say which.

**Standard practice.** Stated film volume and raw moments (P-3).

**Strongest reading.** H_C of about 100 Oe stands; the magnetisation axis of Fig. 4b cannot be trusted at the factor-of-ten level.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b; C-015; C-014
- **Would settle it:** Film area, thickness and raw emu for panels a-c.
- **Summary:** Conflicts with Fig. 4a and with Gd3+ paramagnetism by about tenfold.

### D-05: remanence value

**Check.** Read from Fig. 4b rendered at 900 dpi, the branches cross zero field at about +0.040 and -0.048 mu_B/f.u., so the remanence is 0.044 +/- 0.005, about 25 % below the caption value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** The numerical M(H) data.
- **Summary:** The plotted remanence is about 0.044, not 0.06.

### D-06: uniform film linear

**Check.** The black trace is linear on average with no resolvable coercivity. It carries a step-like sawtooth at successive field points that looks instrumental and is not discussed; its absolute slope is judged in D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Shape is linear without resolvable coercivity.

### D-07: local moment larger

**Claim (verbatim).** "Because only a fraction of the film volume in the strain-gradient regions contributes to the ferromagnetic response, the local magnetization within these regions is therefore expected to be substantially larger." (p. 5)

**Internal evidence.** The premise is that only the boundary regions are ferromagnetic. Two boundaries per 10 um period of width w fill f = 2w/10 um. With the paper's modelled w = 20 nm, f = 0.4 % and 0.2 mu_B would need 50 mu_B per Gd (remanence 0.044 would need 11), above the 7 mu_B limit of Gd3+. With w = 750 nm, f = 15 % and 1.3 mu_B. Staying below 7 mu_B needs w of at least about 140 nm, if 0.2 mu_B is right (D-04 gives reason to doubt it).

**Literature.** 7 mu_B is the Gd3+ saturation moment [C-015].

**Alternatives.** The excess moment may sit in the whole implanted stripes, at the surface, or outside the film.

**Standard practice.** Depth- or position-resolved magnetometry (P-5).

**Strongest reading.** If, and only if, the ferromagnetic region is much wider than the modelled strain step, a larger local moment is possible.

**Severity note.** p. 5 words this as an expectation, and with the 750 nm effective width of pp. 3-4 the value stays below saturation (1.3 mu_B). No conclusion rests on the local value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 (20 nm), p. 5; C-015
- **Would settle it:** A quantitative stray-field map (NV or scanning SQUID) giving moment and width at a boundary.
- **Summary:** With the modelled 20 nm width the moment would exceed Gd saturation.

### D-08: defects excluded

**Claim (verbatim).** "uniformly dosed control samples do not exhibit ferromagnetic signatures, indicating that the observed magnetic response is linked to strain gradients rather than being dominated by implantation-induced defects" (p. 5)

**Internal evidence.** The first half holds (B-05). The inference does not follow: the uniform control removes neither lithography nor the implantation through a resist mask (resist sputtering or recoil, edge damage), which exist only in the patterned film.

**Literature.** [C-014] Fig. S3; [C-016] on handling and processing artefacts.

**Alternatives.** Processing contamination; defects or recoil-implanted resist at mask edges.

**Standard practice.** The control has to differ only in the presence of the gradient (P-4).

**Strongest reading.** Uniform He dosing by itself does not produce the signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods A p. 7, Fig. 5a; C-014
- **Would settle it:** The processed-but-gradient-free control of D-02.
- **Summary:** The control does not share the lithography of the patterned film.

### D-09: loop only along x

**Check.** The inset of Fig. 4c shows an open loop for H||z as well as H||x, and the text on p. 5 says H_C is pronounced along both. None of the three curves is flat at 2 T, including H||x.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c inset, p. 5
- **Would settle it:** Background-resolved loops for the three directions.
- **Summary:** The H||z inset and the main text show a loop out of plane too.

### D-10: field-direction anisotropy

**Claim (verbatim).** "HC (inset of Fig. 4c) is pronounced along the strain-gradient direction and in the out-of-plane geometry, while the response perpendicular to the gradient remains paramagnetic-like." (p. 5, Fig. 4c)

**Internal evidence.** At 2 T and 150 K: H||z 1.48, H||x 0.40, H||y 0.11 mu_B/f.u. About 85 % of the film is away from any boundary and should respond almost isotropically (Gd3+ has L = 0): Curie value 0.19 at 2 T. H||y is below that, and H||z is 8 times above it.

**Literature.** [C-015].

**Alternatives.** Background or holder subtraction differing between mounting geometries; demagnetisation does not produce a paramagnet anisotropy of this size at these moments.

**Standard practice.** The same three directions on the uniform control (P-4).

**Strongest reading.** The three mountings give different curves; that the differences belong to the sample is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-015
- **Would settle it:** Uniform and bare-substrate loops in all three geometries with the same subtraction.
- **Summary:** Anisotropy size is not compatible with a mostly paramagnetic Gd film.

### D-11: easy axis and domains

**Claim (verbatim).** "The strain-gradient landscape generates strong internal anisotropy and pinning, stabilizing ferromagnetic-like domains with a preferred easy axis along the gradient direction." (Summary, p. 7)

**Internal evidence.** No domains are imaged: MFM at 0 T shows no boundary contrast (Fig. 5b,f; Fig. S8). In Fig. 4c H||z gives more moment than H||x above about 0.2 T, and no in-plane-versus-out-of-plane analysis separates a ferromagnetic part from the linear background.

**Literature.** None.

**Alternatives.** The loop may come from a phase unrelated to the stripes; its anisotropy would then reflect shape.

**Standard practice.** Torque or angle-dependent magnetometry and domain images (P-7).

**Strongest reading.** Loops differ with field direction (D-10); easy axis, pinning and domains are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 5b; C-014: Fig. S8
- **Would settle it:** Remanent-state imaging and angle-dependent magnetometry with controls.
- **Summary:** No domains or easy axis are demonstrated.

### D-12: prior PM-to-FM reports

**Claim (verbatim).** "A similar paramagnetic-to-ferromagnetic transition has previously been observed in rippled GdAuGe [18] and GdPtSb [10] membranes with mixed longitudinal and transverse strain gradients." (p. 4)

**Internal evidence.** The paper's only support is the citations.

**Literature.** Ref 18 reports for rippled GdAuGe an antiferromagnetic to ferri/ferromagnetic change measured at 2 K, relative to a relaxed film [C-001]; it does not report paramagnetic-to-ferromagnetic behaviour. Ref 10 reports ferri/ferromagnetism at room temperature in rippled GdPtSb whose relaxed film orders near 12 K [C-002], which does fit. Both give bending gradients along the thickness axis (d eps_s/dz).

**Alternatives.** None.

**Standard practice.** Precedent should match temperature and transition.

**Strongest reading.** Strain-gradient-related ferro/ferrimagnetism has been reported for both compounds, at 2 K for GdAuGe and at room temperature for GdPtSb.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** High-temperature data on rippled GdAuGe.
- **Summary:** The GdAuGe precedent is a 2 K AFM-to-FM result.

### D-13: large RKKY shifts

**Claim (verbatim).** "relatively modest structural perturbations can drive shifts of hundreds of kelvin in transition temperatures through changes in the sign and magnitude of the RKKY interaction" (p. 4)

**Internal evidence.** The argument is used to make a 45-fold change of ordering temperature in the same compound plausible.

**Literature.** The abstract of ref 31 reports T_C of Gd5(SixGe1-x)4 rising with pressure up to 275 K, and that a similar volume change through Si doping acts about three times more strongly [C-008]. The starting temperatures are not in the abstract, the system undergoes coupled structural transitions, and full text was not available.

**Alternatives.** In that system the large changes accompany crystal-structure changes.

**Standard practice.** An example in a comparable compound and perturbation.

**Strongest reading.** Ordering temperatures in some Gd intermetallics are very sensitive to pressure and composition; a shift of hundreds of kelvin from a percent-level strain in GdAuGe is not shown by this citation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** A calculation of exchange constants under the gradient.
- **Summary:** Cited case involves another system with structural transitions.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 5 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
