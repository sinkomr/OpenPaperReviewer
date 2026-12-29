# Group G: Wireless, fatigue and damage sensing

### G-01: Wireless transmission

**Claim (verbatim).** "allowed the living metamaterial to transmit its mechanical state wirelessly over distances up to 10 cm" (Abstract)

**Internal evidence.** p.19: traces held periodic artifacts, were grouped by artifact phase, band-filtered at 0.5 Hz and "recombined based on synchronization with the wired reference". A narrow band filter at the drive frequency plus reference alignment can return a periodic output from noise or machine pickup. SNR is not monotonic (10.32 dB at 5 cm, 11.76 dB at 10 cm).

**Literature.** None.

**Alternatives.** Pickup from the test frame; common ground; processing.

**Standard practice.** P-24. The paper states artifact sensitivity (p.16) and the need for receiver validation (p.18), but the abstract still presents transmission as achieved.

**Strongest reading.** With a wired reference, a drive-frequency component that decreases with distance can be recovered.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.19; paper: Fig. 5c
- **Would settle it:** Blind detection from the receiver alone, with runs that load a dead or disconnected lattice and process them the same way.
- **Summary:** A receiver signal falling with distance was extracted using the simultaneous wired signal; no no-signal null or reference-free detection is shown.

### G-02: Attenuation values

**Check.** With the wired level of about 512 mV: 101/512 gives an 80 % reduction; 214, 134 and 38 mV likewise give 58, 74 and 93 %. These are recovered amplitudes (see G-01), one sweep.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.16; paper: Fig. 5c
- **Summary:** The percentages recompute from the stated amplitudes; they inherit the processing concern of G-01.

### G-03: Cyclic stiffening

**Check.** 1.333/1.037 = 1.285; the per-1000-cycle steps recompute. One specimen. Absolute values share the B-02 problem.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.16; paper: Fig. 5d-h
- **Summary:** Loops and values are shown; 28.5 % recomputes.

### G-04: Conditioning not damage

**Claim (verbatim).** "repeated deformation likely consolidated the fungal network, increased contact between the mycelium and TPU walls, reduced local micro-slip" (p.16)

**Internal evidence.** 5000 cycles at 1 Hz is 83 min. The paper words this as likely.

**Literature.** Drying stiffens lignocellulosics [C-002].

**Alternatives.** Drying; viscoelastic set of TPU.

**Standard practice.** P-8.

**Strongest reading.** Modulus rose during cycling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.16; C-002
- **Would settle it:** Weigh before and after; repeat with a killed specimen.
- **Summary:** No mass or moisture was tracked during the test in ambient air, so drying is an untested alternative.

### G-05: Stabilization after 5000 cycles

**Claim (verbatim).** "After 5,000 cycles, both the mechanical and electrical responses showed no major additional change" (p.17)

**Internal evidence.** Fig. 5i ends at 5 k cycles; the last step still rose 2.0 % in E.

**Literature.** None.

**Alternatives.** The sentence may mean "by" 5000 cycles.

**Standard practice.** P-16.

**Strongest reading.** Changes slowed over the last intervals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.16-17; paper: Fig. 5i
- **Would settle it:** Data past 5000 cycles, or delete "After".
- **Summary:** No data beyond 5000 cycles are presented, and p.16 says the test was stopped there.

### G-06: Damage sensitivity

**Claim (verbatim).** "This larger electrical sensitivity indicates that the voltage output is not only governed by global stiffness, but also by local contact-separation kinematics" (p.17)

**Internal evidence.** 814/1001 = 0.813; 1.271/1.333 = 0.954. Wired amplitude varied 512-552 mV in the distance sweep.

**Literature.** None.

**Alternatives.** Disturbed pins or remounting; drying.

**Standard practice.** P-18.

**Strongest reading.** In this trial the voltage dropped more than the modulus.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.17; paper: Fig. 5l
- **Would settle it:** Repeated notches and sham re-mounting on replicates.
- **Summary:** One notch gave -18.7 % in voltage and -4.7 % in E, but amplitude drifted 4-8 % without damage and no repeat or sham handling is shown.

## Group G summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
