# Phase 3: Group A: Setup and classification of the two states

### A-01: Electron temperature

**Check.** No data or reference is given, and the measurements were made on other devices. Saturation in Fig. 1b begins near 110 mK, far above 20 mK, so the main argument against a simple electron-temperature floor does not hinge on this number (derivation: 110/20 ≈ 5.5).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 7
- **Would settle it:** A citation or a thermometry trace for this wiring configuration.
- **Summary:** Earlier thermometry is asserted with no data or reference.

### A-02: new phase-diagram result

**Claim (verbatim).** "finding regions of gate space with zero-resistance superconductivity alongside others with finite saturation resistance" (Abstract; Figs. 1b, 2c,g,i)

**Internal evidence.** Fig. 1b shows ρxx at zero within about ±2 Ω below about 45 mK at one point, and 6.3 ± 1 Ω constant from 13 to about 110 mK at another (read from 350 dpi crop). Fig. 2i shows four flat traces near 8 Ω against a 31 Ω normal state. ED Fig. 1c-g repeats the features on three contact pairs.

**Literature.** Finite saturation in rhombohedral graphene is also reported in [C-006] and [C-003].

**Alternatives.** Series or contact resistance is disfavoured by the four-terminal geometry and by zero resistance on the same probes. Extrinsic noise as a cause of the finite value is a separate question (E-02); it does not change what is measured.

**Standard practice.** Temperature sweeps and three contact pairs are what is needed (P-12, P-14). Not every finite-resistance point saturates (C-05).

**Strongest reading.** As written: both kinds of region exist.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 2i; ED Fig. 1
- **Summary:** Zero and finite low-temperature resistance are both shown directly.

### A-03: phase-diagram topology

**Claim (verbatim).** "At zero magnetic field, these regions appear as isolated pockets in gate space" (Abstract; Fig. 1a; ED Fig. 7a)

**Internal evidence.** Fig. 1a and ED Fig. 7a show a lower pocket (Vt ≈ 0.7-1.6 V) separate from the narrow region near Vt ≈ 3 V; ED Fig. 1c shows the same on three contact pairs.

**Literature.** None needed.

**Alternatives.** Gate-scan artefacts are excluded by the agreement between probe pairs.

**Standard practice.** Maps at zero field are shown.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; ED Fig. 7a
- **Summary:** Separate low-resistance pockets are visible in the zero-field maps.

### A-04: superconducting-like phenomenology in both states

**Claim (verbatim).** "otherwise exhibit strikingly similar phenomenology, including abrupt transitions to the normal state as temperature, perpendicular magnetic field, and current are raised above critical values" (Abstract; Fig. 1c-h)

**Internal evidence.** Fig. 1c-e (SC) and f-h (AM) show domes in (Vb, T), (Vb, B⊥) and (Idc, B⊥). The temperature step is sharp in Fig. 1b for both. The field boundary of the AM pocket (Fig. 1g) is a visible but broader edge.

**Literature.** Not needed.

**Alternatives.** Both could be read as superconducting correlations of different coherence; the sentence is descriptive and does not decide this.

**Standard practice.** The same three tuning axes are used for both (P-7). The two examples are not otherwise alike: the SC point is electron doped with a normal resistance of 280-480 Ω, the AM point hole doped (n = -1.25e12 cm^-2) at 31 Ω (Fig. 1b), and the SC pocket shows hysteresis that the AM does not (stated on pp. 3 and 8).

**Strongest reading.** As written, for the threshold behaviour.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c-h
- **Summary:** Temperature, field and current thresholds are shown for both pockets.

### A-05: Hall resistance

**Check.** ED Fig. 2d-f show ρxy vanishing in the SC pocket; ED Fig. 2j-k show a small, noisy finite ρxy in the AM pocket. The maps are at B∥ = 30 mT, not zero, and are not antisymmetrised in B⊥; the text's geometric-mixing explanation is offered as a possibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2
- **Summary:** ED Fig. 2 shows this at 30 mT in-plane field.

### A-06: Small in-plane field

**Check.** ED Fig. 2 reproduces the pockets at 30 mT and ED Fig. 3 shows the hysteresis in B⊥ sweeps at zero field largely gone at 50 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Figs. 2-3
- **Summary:** The 30 and 50 mT data show the features without hysteresis.

### A-07: Silicon-gate independence

**Claim (verbatim).** "the sharp boundary between the SC and AM, as well as all other properties of the system, do not depend on the silicon gate voltage" (Methods, p. 8; ED Fig. 1b)

**Internal evidence.** ED Fig. 1b: seven traces from Vsg = -10 to +20 V overlap at Vt = 2.30 V; -20 V is stated to be unusable.

**Literature.** Not needed.

**Alternatives.** Temperature, field and current dependences could still depend on contact doping; nothing shows they were measured at several Vsg.

**Standard practice.** A single representative cut is a fair control (P-6) but does not cover "all other properties".

**Strongest reading.** ρxx along Vb at Vt = 2.30 V is independent of Vsg between -10 and +20 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 1b
- **Would settle it:** The same overlay for R(T) at one AM point.
- **Summary:** Shown for one cut of ρxx only, not for all properties.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
