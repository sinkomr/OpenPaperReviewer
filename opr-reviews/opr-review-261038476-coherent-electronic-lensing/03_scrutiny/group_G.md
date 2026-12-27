# Group G: Superconducting regime, novelty and significance

Passages re-read: abstract, p. 2 para 6, p. 3–4, p. 8–9, Fig. 1c–f.

### G-01: The lensing mechanism determines the Isw fringe pattern

**Claim (verbatim).** "Strikingly, the lensing mechanism determines also the pattern observed in Fig. 1c for the switching current when the Josephson junction operates in the superconducting regime." (p. 8; abstract: "The measured fringe patterns in the switching current indicate that this mechanism affects superconducting transport")

**Internal evidence.** The only link between the Isw map and the lensing analysis is that Isw and G fringes coincide (Fig. 1f, B-07), and that the G maps are analysed as tip-tuned FP (F-02, F-05). No calculation of Isw with the tip is given; the Kwant model is normal-state only. The relative Isw modulation is four times that of G (B-06), so Isw does not follow G in amplitude. The G used for the comparison is itself measured in the dissipative state of the junction at V ≈ 45–90 µV (Fig. 1d), well below 2Δ/e for Nb (Topic 2), so the "normal-state" G and Isw are both properties of the proximitized junction.

**Literature.** FP oscillations of the critical current in ballistic graphene junctions, aligned with those in the normal conductance, are established [C-002], [C-003]. That Isw follows tip-tuned FP resonances is therefore the expected outcome, whatever produces the phase shift in the normal state.

**Alternatives.** Isw could follow the tip through the FP-dependent junction transparency (the [C-002] mechanism) without any specific role of the local phase profile; the data do not separate this from "lensing" because they do not separate lensing from other phase mechanisms in the normal state either (D-05, E-03).

**Standard practice.** An Isw calculation (e.g. from the Kwant model with superconducting leads, or from ABS spectra) compared with the Isw map (P-13).

**Strongest reading.** The tip-induced fringes in Isw coincide in position with those in the junction conductance, so the tip modulates the supercurrent through the same FP interference that it modulates in G.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c–f, p. 8; C-002; C-003
- **Would settle it:** a calculation of Isw(xtip, ytip) with superconducting leads in the existing tight-binding model, compared with Fig. 1c

### G-02: The tip drives Andreev bound states off resonance

**Claim (verbatim).** "Namely, the tip modifies the phase of both the traveling electrons and holes, and if the superconducting phase difference cannot compensate sufficiently, the tip drives the corresponding Andreev bound state off resonance." (p. 8; abstract: "consistent with tip-induced shifts of the resonance conditions for Andreev bound states")

**Internal evidence.** A qualitative argument; no ABS spectrum, current-phase relation or Isw is computed. One step of the argument needs care. In Andreev retro-reflection the hole retraces the electron path [C-009]; within the usual Andreev approximation, the electron and hole wave numbers at energy ε are kF ± ε/ħvF, so an electrostatic potential that changes kF along the path changes both by the same amount and drops out of the phase (ke − kh)L of the closed electron–hole loop. A scalar tip potential therefore acts on ABS through normal backscattering at the p-n interfaces (the FP paths), not through the e–h loop phase itself. The magnetic-field mechanism cited from [C-002] is different: the Lorentz force deflects electrons and holes in opposite directions so that "they can no longer retrace each other". This reasoning is standard but its quantitative application to this device is the reviewer's, not checked against a calculation, so it does not support a negative verdict on its own. What the data show is that Isw is modulated where G is (G-01); they do not discriminate an ABS-resonance picture from a transparency (IcRn-type) picture.

**Literature.** [C-002], [C-009] as above.

**Alternatives.** The FP-modulated transparency changes Ic directly (B-05), with no need for a phase-mismatch argument.

**Standard practice.** A model of the ABS spectrum with the tip, or a measurement sensitive to the ABS phase (current-phase relation, field dependence of the Isw fringes).

**Strongest reading.** The Isw fringes are consistent with the tip modulating the supercurrent through the FP resonances of the cavity, of which ABS resonance shifts are one description; the specific off-resonance mechanism is not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 1c,f; C-002; C-009
- **Would settle it:** a calculation of the ABS spectrum and critical current with the Lorentzian tip, including normal reflection at the p-n interfaces, compared with the Isw map

### G-03: Closed e–h loops and supercurrent suppression, as in [41]

**Check.** [C-002] states that proximity "is mediated by Andreev bound states that consist of electrons and holes travelling along same trajectories but in opposite directions", and that cyclotron motion "deflects electrons and holes in opposite directions so that they can no longer retrace each other", suppressing Ic. The citation supports the general statement; in [C-002] the mechanism is a magnetic field, not an electrostatic tip (see G-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-04: The superconducting off-resonance is "precisely the same" as FP lensing

**Check.** Asserted without calculation. Following G-02, a scalar tip potential cancels in the e–h loop phase and acts through normal reflection at the interfaces, so the normal-state and superconducting cases are related through the FP paths but are not "precisely the same" condition. The statement is plausible as an analogy and not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8–9; C-009
- **Would settle it:** the ABS calculation listed under G-02

### G-05: Novelty relative to earlier SGM on graphene

**Claim (verbatim).** "Differently from previous SGM experiments on graphene-based devices, where the tip was used to create an electrostatic cavity [36, 38], in our work the SGM tip is used to actively control the properties of the n-p-n cavity that already exists in the sample." (p. 2)

**Internal evidence.** The paper cites [36] and [38] for tip-created cavities and lists [33] among earlier SGM work on graphene.

**Literature.** Brun et al. [C-006] confirm the tip-created cavity: "a novel approach to create a movable and tunable circular p-n junction in graphene is proposed, using the polarized tip". Herbschleb et al. [C-004], however, did SGM on a pre-existing graphene p-n-p heterojunction: "The tip-induced perturbation to the heterojunction modifies the condition for resonant scattering, enabling us to detect localized Fabry-Pérot cavities from the focal point of halos". So tip control of an existing graphene FP cavity, with circular halos, has a normal-state precedent. What is new here is doing it in a superconducting junction with a contact-defined cavity, and the local-phase analysis.

**Alternatives.** Not applicable.

**Standard practice.** A novelty statement that places [33] next to [36, 38].

**Strongest reading.** Unlike [36, 38], the tip perturbs an existing n-p-n cavity; this was done before in the normal state [33], but not in a graphene Josephson junction.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-006
- **Would settle it:** rewording that acknowledges [33]

### G-06: Control of coherent transport over hundreds of nanometres, normal and superconducting

**Check.** In the normal state the tip shifts the FP phase of a ~0.45 µm cavity (D-05, broad form), which supports "control … across hundreds of nanometers". In the superconducting state the tip modulates Isw at the same positions (G-01), but how it does so is not shown (G-02). The sentence holds for the normal state and in the narrower, correlational form for the superconducting state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c,f, 2c–f
- **Would settle it:** the Isw calculation listed under G-01

### G-07: SGM controls the quantum phase from coherent transport to superconductivity

**Check.** The concluding generalization rests on G-01, G-02 and G-04. Phase control by the tip in the normal-state FP cavity is shown (D-05 broad form); in the superconducting regime only the co-location of Isw and G fringes is shown, in one device and at one density. "A wide range of mesoscopic phenomena" goes beyond the single system studied (P-14, P-40).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** the Isw calculation of G-01 and the same measurements on a second device or at other densities

### G-08: SGM established as a tunable local lens in superconducting ballistic graphene devices

**Claim (verbatim).** "These results establish SGM as a tunable local lens for controlling interference in superconducting ballistic graphene devices." (abstract)

**Internal evidence.** Established: the tip tunes FP interference in the normal state (D-01, D-02), and Isw is modulated at the same tip positions (G-01). Partly established: that the local action is best described as lensing (E-02, E-03 qualitative; D-04 not excluded; F-05 qualitative). Not addressed: reproducibility in a second device or at other back-gate values (one device, maps at VBG = −20 V only; P-40), and how the superconducting state responds beyond co-location (G-02). "Tunable" is shown through Vtip and position. "Establish" implies a level of generality beyond one device.

**Literature.** Tips as tunable lenses in graphene were proposed in the Veselago (bipolar) sense [C-006]; the phase-plate sense here is new.

**Alternatives.** As in D-05 and G-02.

**Standard practice.** Replication across devices (P-40) and a model of the superconducting response.

**Strongest reading.** In one ballistic graphene Josephson junction, an SGM tip tunes the FP interference of the contact-defined cavity and correspondingly modulates the switching current; a local phase-shift (lensing) model describes the normal-state Vtip dependence qualitatively.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1–3; C-006
- **Would settle it:** the fits of E-03 with Lc fixed and the Isw calculation of G-01, plus the same maps in a second device

### G-09: Global kF shift and local oscillations at fixed kF (abstract)

**Claim (verbatim).** "A global shift of the Fermi wave vector modulates the FP resonances of the cavity, while a local perturbation produces additional oscillations that persist at fixed Fermi wave vector as the tip bias is varied." (abstract)

**Internal evidence.** The global shift is shown by the linear CNP shift (C-04) and the shift of FP stripes with Vtip (Fig. 2b,c). The oscillations at fixed kF,eff are shown in Fig. 2d,g (D-01, D-02). Calling their cause "a local perturbation" is the natural reading of D-02 (a non-uniform tip potential), independent of the specific lensing model.

**Literature.** Not needed.

**Alternatives.** As in D-05; they are all local in the sense used here.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b–g

### G-10: Map fringes arise from two distinct effects of the tip (abstract)

**Claim (verbatim).** "Spatial maps of the superconducting switching current and normal-state conductance reveal circular interference fringes arising from two distinct effects of the SGM tip potential." (abstract)

**Internal evidence.** The fringes are shown (B-02, B-04). The two effects are separated in the tip-parked data (Fig. 2, G-09). In the maps, the separation is argued (F-03 global term gives the shape; F-04 local term distorts it) but the local part is not shown map by map (F-04 Unsupported, F-05 qualitative). The FP origin of the map fringes at off-centre positions lacks a control (F-02). "Normal-state conductance" is a sub-gap dissipative-branch conductance (Topic 2).

**Literature.** Not needed.

**Alternatives.** As in F-02.

**Standard practice.** As in F-02 and F-04.

**Strongest reading.** The maps show circular fringes produced by the tip whose shape follows its global potential; the contribution of the local term to the maps is not separately demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c,e, 2, 3c–j
- **Would settle it:** the ⟨Vtip⟩-only simulation of F-04 and the electron-side maps of F-02

## Group G summary

- Verdicts: 2 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
