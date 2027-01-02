# Phase 3: Group C, Chiral-helical junctions


### C-01: Offset of bipolar quadrants

**Check.** In Fig. 3d the dashed lines sit near ν_TG = ±1, an offset of about 2.5 units. The comparison with an insulating device points to SI Fig. S3; the insulating device is in Fig. S4. The offset shows a finite-width state at ν = 0; by itself it does not show that the state is helical.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The map shows the two bipolar quadrants displaced along the top-gate axis, as a finite-width ν = 0 state would give.


### C-02: Junction plateaus at ν_TG = ±2

**Claim (verbatim).** "The experimental values show excellent agreement with these predictions at νTG = ±2" (p. 5; Fig. 3e)

**Internal evidence.** Read from Fig. 3e at 600 dpi (±0.02 h/e²): 1.50 at ν_TG = 0, a local maximum of about 1.65 near -2 and 1.60 near +2, falling to about 1.52 near +4 and 1.58 near -4. The step above the ungated value is 0.02-0.15 h/e² against a predicted 0.125. At ν_TG = ±2 exactly the trace is within about 2% of 1.625; elsewhere in the shaded ν = ±2 window it falls to about 1.52-1.54. The review recomputed Eqs. (3)-(7): 13/8 with full interface equilibration, and 5/3 with none. The two differ by 0.04 h/e², less than the variation of the trace, so the data do not test the equilibration assumption in this six-terminal geometry. One device, one field (1.8 T), no uncertainty, no temperature or field dependence of the junction plateau.

**Literature.** Amet et al. [C-003] found that co-propagating states, even with equal spin, did not equilibrate along p-n interfaces in their high-quality device.

**Alternatives.** A few-per-cent rise with top-gate voltage can also come from imperfect transmission of any kind under the gate, or from the drift of contact or bulk conduction with filling.

**Standard practice.** Flat plateaus over a field range, in both signs of ν_TG, with a value that discriminates the model from its limits (P-5, P-6).

**Strongest reading.** Gating the central region to |ν| near 2 raises the resistance by a few per cent, with the sign and rough size expected for partial blocking of one channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e; Eqs. (3)-(7)
- **Would settle it:** The same junction in a two-terminal or non-local geometry, where blocked and equilibrated cases differ by tens of per cent, measured against B.
- **Summary:** Values at ν_TG = ±2 are near 1.62 h/e², but the trace has no flat plateau and the prediction barely depends on the equilibration being tested.


### C-03: Reduced values at ν_TG = ±6

**Claim (verbatim).** "and remain consistent, albeit slightly reduced, at νTG = ±6 , most likely due to partial equilibration between edge states of the N = 0 and N = 1 Landau levels" (p. 5; Fig. 3e)

**Internal evidence.** Blue trace about 1.75-1.90 h/e² near |ν_TG| = 7-10 against 1.95 (the review recomputes 1.958 from Eq. (8)). The dashed 1.95 is drawn over |ν_TG| of about 4-8, where the trace passes from about 1.57 to 1.80.

**Literature.** Equilibration between Landau levels at p-n interfaces depends strongly on field and sample [C-003].

**Alternatives.** Bulk conduction in parallel, invoked in SI C for the two-terminal device, would also lower the value.

**Standard practice.** Field dependence would separate these (P-6).

**Strongest reading.** The resistance rises further at |ν_TG| above 6, to within about 10% of the full-equilibration value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; Eq. (8)
- **Would settle it:** Field dependence of the ±6 plateau.
- **Summary:** The shortfall of 0.05-0.2 h/e² is real; partial N = 0/N = 1 equilibration is one possible cause, not tested.


### C-04: Backscattering quantitatively captured

**Claim (verbatim).** "This controlled backscattering of individual helical edge states, quantitatively captured by a spin-selective equilibration model" (p. 5)

**Internal evidence.** SI C applies the same model to a two-terminal device on BK82 and draws 3/4 and 0.97 h/e² as expected values. Fig. S3d: at ν_TG = ±2 the curves lie between about 0.56 and 0.69 (the ν_BG = 0 black curve about 0.60-0.62); near |ν_TG| = 10 about 0.77-0.80 on the positive side against 0.97. The review finds that in this geometry R = 3/4 for full interface equilibration and 1 for none, so every measured curve lies outside the model's range. The SI does not remark on the shortfall; its bulk-leakage argument is offered for the electron-hole asymmetry of the non-zero ν_BG curves.

**Literature.** None applies beyond the model's own basis [C-003].

The claim sits beside Fig. 3e, where the values at ν_TG = ±2 agree with the model within about 2% and the ν_BG = ±2 traces match their dashed lines closely; there the ν_BG = 0 prediction does not discriminate (C-02), and in the geometry that does discriminate the model fails.

**Alternatives.** A parallel bulk or trivial channel through the gated region, transmission of the helical mode through the 300 nm gate region, or a filling factor under the gate different from the nominal one would each lower R.

**Standard practice.** State the disagreement and add the extra conduction channel to the model, then test it (P-7).

**Strongest reading.** In the six-terminal BK47 device the values are within about 2% of the model at ±2 and about 8% below it at ±6; in the two-terminal BK82 device the model overestimates the junction resistance by 20% or more.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3d; SI C
- **Would settle it:** A two-terminal junction whose plateau reaches 3/4 h/e², or a model with an independently measured leakage channel that reproduces Fig. S3d.
- **Summary:** The paper's own two-terminal junction lies at 0.56-0.69 h/e², below the 0.75-1 range the model allows at ν_TG = ±2.


### C-05: Same-spin mixing taken from Amet et al.

**Claim (verbatim).** "who demonstrated that in high mobility samples, modes with opposite spins do not mix, while those with the same spin mix regardless of valley polarization." (Methods, p. 8)

**Internal evidence.** The model applies the assumption to interfaces between ν = 0 and ν = ±2 where electron-like and hole-like modes meet.

**Literature.** Amet et al. [C-003] (preprint read): in the unipolar regime same-spin states equilibrate regardless of valley; in the bipolar regime co-propagating states, even with the same spin, do not equilibrate along p-n interfaces, attributed to a ν = 0 stripe.

**Alternatives.** The interface here adjoins a ν = 0 region at lower field, so the bipolar result need not transfer.

**Standard practice.** State which regime of [38] is used and why.

**Strongest reading.** Spin-selective equilibration is a reasonable working assumption, supported by [38] for unipolar regions only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** A geometry that distinguishes mixed from unmixed interfaces (see C-02).
- **Summary:** The cited work shows this for same-sign regions; along p-n interfaces it reports that even same-spin states did not equilibrate.


### C-06: Jump in the two-terminal device

**Claim (verbatim).** "This jump in resistance is associated with the backscattering of one helical edge channel at the chiral-helical junction." (SI C; Fig. S3d)

**Internal evidence.** Resistance steps up from 0.50 at ν_TG = 0 to about 0.56-0.69 at ±2 in every curve.

**Literature.** Step structure of this kind is familiar from chiral junctions [C-010].

**Alternatives.** A change in parallel bulk conduction under the gate would also give a step.

**Standard practice.** Temperature and field dependence (P-6).

**Strongest reading.** Gating raises the two-terminal resistance in the direction expected for partial backscattering of one channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3d
- **Would settle it:** As in C-04.
- **Summary:** A symmetric step at |ν_TG| ≈ 2 is seen; its size is well below full removal or full equilibration of one channel.


### C-07: Direct and definitive evidence of helical edges

**Claim (verbatim).** "provides direct and definitive experimental evidence of helical edge states in the QHTI phase of screened graphene." (p. 5; Conclusion)

**Internal evidence.** The evidence for helical counting comes mainly from the contact-configuration plateaus (B-01, B-02). The junction adds a response of the right sign whose size differs from the model (C-02, C-04).

**Literature.** Non-local transport is the usual further discriminator between edge and bulk conduction [C-001, C-004]; none is reported.

**Alternatives.** Bulk or trivial-edge conduction in parallel, which the paper's own SI invokes away from neutrality.

**Standard practice.** Non-local measurements and quantized junction plateaus (P-1, P-5).

**Strongest reading.** Plateau counting plus the gate response support helical edge transport.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3e, S3d
- **Would settle it:** Non-local resistance in the same Hall bar, and junction plateaus on their predicted values.
- **Summary:** The junction data are consistent with helical edges but are not quantitative enough to be definitive.


### C-08: Selective transmission or backscattering of one channel

**Claim (verbatim).** "we demonstrate mode-resolved control via gate-defined chiral-helical junctions that selectively transmit or backscatter a single helical channel" (Abstract)

**Internal evidence.** Qualitatively, both devices show the resistance rising when the gated region is set to ν = ±2. Quantitatively see C-02 and C-04. No measurement resolves spin or which channel is reflected.

**Literature.** Chiral-helical lateral junctions with gate control were measured in HgTe [C-007].

**Alternatives.** Partial transmission of both channels, or bulk leakage.

**Standard practice.** Discriminating geometry and flat quantized plateaus (P-5).

**Strongest reading.** A top gate tunes a helical/quantum-Hall junction and changes the resistance in the expected direction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3e, S3d
- **Would settle it:** Non-local or two-terminal junction values that match one-channel backscattering.
- **Summary:** Gate control of the resistance is shown; that exactly one channel is backscattered with the other fully transmitted is inferred and quantitatively unconfirmed.


### C-09: Not available in time-reversal-symmetric QSH systems

**Check.** A chiral quantum Hall channel requires broken time-reversal symmetry, so the statement as worded holds. It does not cover QSH materials placed in a magnetic field, where such junctions have been made [C-007]; see C-10.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1; C-007
- **Summary:** A chiral channel needs broken time-reversal symmetry, so a time-reversal-symmetric system cannot host the junction.


### C-10: Previously inaccessible probe

**Claim (verbatim).** "This capability provides a distinct and previously inaccessible probe of helical edge states in QSH systems." (p. 5)

**Internal evidence.** No prior junction work is discussed.

**Literature.** Calvo et al. [C-007] tuned a lateral junction in an inverted HgTe quantum well between quantum-spin-Hall-like helical and quantum Hall chiral regimes. It is not cited.

**Alternatives.** Not applicable.

**Standard practice.** Cite and distinguish prior junctions (P-12).

**Strongest reading.** A quantized-plateau graphene platform for chiral-helical junctions, complementing earlier HgTe work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** A comparison with prior junction experiments.
- **Summary:** Gate-defined junctions between helical and quantum Hall states were studied before in HgTe under magnetic field; the graphene realization is the new element.


### C-11: Bulk leakage explains electron-hole asymmetry

**Claim (verbatim).** "consistent with the described bulk leakage picture." (SI C)

**Internal evidence.** A qualitative argument from the ordering of the curves with V_BG; the curves do order monotonically with V_BG.

**Literature.** No independent measurement of the channel is cited.

**Alternatives.** Electron-hole asymmetry of contact doping or of transmission under the gate.

**Standard practice.** A model with a fitted leakage conductance applied to all curves (P-7).

**Strongest reading.** The ordering is compatible with a filling-dependent parallel channel.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI C
- **Would settle it:** Fit one leakage conductance per V_BG to the whole of Fig. S3d.
- **Summary:** The proposed bulk channel is not independently measured or modelled.


## Group C summary

- Verdicts: 2 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-08
- Registry changes made in this phase: none
