# Phase 3: Group C, Simulation and loss mechanism

### C-01: Uniform loss reproduces the profile

**Claim (verbatim).** "A qualitative convergence between data and simulation at R ≳ 2 mm from the KID center occurs when we introduce a position-independent source of phonon loss to the model." (Sec. III.C)

**Internal evidence.** Fig. 11 models D, E and F (with face or side-wall loss) have small residuals beyond 2 mm; A–C do not. Residuals of about −0.15 to −0.2 near 1 mm remain, consistent with the stated restriction to R ≳ 2 mm.

**Literature.** G4CMP modelling with tuned loss parameters follows Ref. [34] [C-005].

**Alternatives.** Weaker dead-metal sinks were not simulated (see C-04).

**Standard practice.** Statistical uncertainty of the simulation and omitted pair-breaking efficiency would be good to state (P-25).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 11
- **Summary:** Models with a uniform surface loss match the profile beyond 2 mm.

### C-02: Unreflected phonons follow solid angle

**Check.** Fig. 2 shows the zero-bounce band on the analytic solid-angle curve. This is a sound check of the simulation geometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Simulation and analytic geometry agree in Fig. 2.

### C-03: Best-fit model is not unique

**Check.** Fig. 11 shows models D, E and F matching about equally well, so the statement is borne out.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Summary:** Fig. 11 shows several models fitting equally.

### C-04: Sinks cannot describe the loss

**Claim (verbatim).** "Our simulations show that, in any scenario, phonon energy losses at the mounting clamps and patterned films are not sufficient to describe the spatially uniform loss seen in the data." (Sec. III.C; Abstract)

**Internal evidence.** Without an added face loss, each sink was simulated only at its nominal p_abs (models A–C). A weakened Nb value (0.1) appears only together with face loss (F, which has no copper at all). No model has weakened sinks alone. In Fig. 11 the clamp models A and C give ε far below the data (about 0.12–0.16 at 8 mm): these sinks remove too much, not too little. An estimate from Table II: the chance of loss per surface encounter in the well-mixed limit is area fraction × p_abs = 7.6e-3 × 0.745 = 5.7e-3 for Nb and 2.4e-2 × 0.736 = 1.8e-2 for Cu, 3 and 9 times the 2e-3 that the paper infers. With the Nb area implied by the stated volume (2.6 mm², claim A-02) the Nb figure is (2.6/968) × 0.745 = 2.0e-3, equal to the inferred loss.

**Literature.** Ref. [9], by the same consortium, says position data, including an early steered scan, imply much weaker position dependence than its simulation of a related (Mask B) design, suggesting the Al and possibly Nb film absorption probabilities are much lower than nominal [C-002]. Yelton et al. fit the wall absorption probability as a free parameter rather than fixing it [C-005].

**Alternatives.** Dead metal with p_abs below nominal; loss at side walls (model E fits); surface down-conversion on the faces; sub-gap down-conversion in the films. The data do not separate these. Model B (feedline only, nominal) does show a horizontal–vertical difference (about 0.25 against 0.16 at 8 mm) larger than the data's, which disfavours a feedline-only loss at that strength, not at a lower one. The paper argues that loss tied to distinct features leaves residuals near them (App. C); in Fig. 11 the misfit of A–C is mainly one of level at nominal strength, and only a scan over strengths would show whether weaker, diffusively averaged sinks leave a visible shape.

**Standard practice.** Scan the sink absorption probabilities and show that no value reproduces the profile (P-26).

**Strongest reading.** Clamps and films at the simulated strengths do not reproduce the L-scan, and an added uniform surface loss does. Weaker distributed sinks are not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11, Table II, Table III; C-002
- **Would settle it:** G4CMP runs with p_abs,Nb and p_abs,Cu varied and no face loss; or two chips differing only in Nb area.
- **Summary:** Without added face loss only nominal sink strengths were tried; weaker dead metal is not excluded.

### C-05: Crystal losses, not dead metal

**Claim (verbatim).** "we demonstrate that the current monolithic KIPM detector design is limited by unrecoverable phonon losses in the crystal, not dead metal losses" (Sec. I)

**Internal evidence.** The claim rests on C-04 and on the isotropy. The measurement does not locate the loss: a face loss, a side-wall loss and many reflections onto weak sinks all give a flat far field. 'In the crystal' is not what is modelled: the loss is placed on the polished faces or side walls. 'Unrecoverable' is not tested.

**Literature.** Ref. [9] lists surface-mediated down-conversion and dead metal as separate, open loss categories [C-002].

**Alternatives.** As for C-04.

**Standard practice.** A measurement that changes one loss channel (dead-metal area, surface finish, mount) with the rest fixed (P-13).

**Strongest reading.** The data are consistent with a spatially uniform loss of order 0.1–0.2% per surface encounter being the limit; its location and whether dead metal contributes are open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 11, Table II; C-002
- **Would settle it:** The same scan on a chip with a different Nb area or surface treatment.
- **Summary:** The data fit a diffuse loss but do not place it in the crystal or exclude dead metal.

### C-06: Inferred loss probability

**Claim (verbatim).** "we infer a loss probability of approximately 0.2%" (Sec. III.C; Fig. 3)

**Internal evidence.** Read from Fig. 3, ε_off = 0.34 corresponds to p_loss near 0.002 for p_abs ≤ 0.1. With the ΔT estimator (about 0.45–0.48, App. E) the same curves give roughly 0.001–0.0015. The value also assumes all loss is on the two polished faces.

**Literature.** Method follows Ref. [34] [C-005].

**Alternatives.** Loss on side walls or weak sinks (model E, C-04) would give a different number.

**Standard practice.** Quote a range over estimator and loss location (P-4).

**Strongest reading.** Within a face-loss model, p_loss is of order 1e-3, between about 0.001 and 0.003.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; App. E
- **Would settle it:** Settling the estimator (B-02) and loss location (C-04).
- **Summary:** The value moves with the energy estimator and the assumed loss site.

### C-07: Absorption affects efficiency, not position dependence

**Claim (verbatim).** "at a given ploss , raising pabs primarily affects the absolute phonon collection efficiency and not the position dependence" (Sec. III.C; Fig. 3)

**Internal evidence.** Fig. 3 right: the curves for p_abs from 0.01 to 1 nearly coincide (spread about 0.11 in ε_off at p_loss = 0.002, against a change over the full range in p_loss), while Fig. 3 left shows η_on-KID changing by more than an order of magnitude.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Simulation uncertainty not stated.

**Strongest reading.** As written ('primarily').

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Fig. 3 shows the stated weak dependence.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
