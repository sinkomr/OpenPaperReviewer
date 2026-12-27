# Phase 3: Group F, Interpretation and significance

### F-01: Drude excluded

**Claim (verbatim).** "in the region of low-frequency s-polarized evanescent waves the Drude response function is excluded by the data" (Abstract)

**Internal evidence.** The claim rests on phase (D-03, D-04: agreement once conventions match) and magnitude (C-02: deficit of unknown origin). A genuine failure of the Drude response would have to change the magnitude by 10-40% while leaving the phase within a few degrees at five frequencies. The remaining phase residual (up to 5 degrees) exceeds the quoted errors, but it too has no control against the apparatus (B-03).

**Literature.** Induced-field measurements above conductors are routinely modelled with local conductivity [C-007].

**Alternatives.** Calibration scale, geometry, background handling, sensor core interactions. None is excluded by a control measurement.

**Standard practice.** A second conductor, thickness or high-frequency control, and an end-to-end field standard (P-4, P-14).

**Strongest reading.** The phase data are consistent with Drude; the magnitudes are 9-41% lower than computed for an unexplained reason.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Figs. 4-7; Sec. III; C-005
- **Would settle it:** The high-frequency and direct-field controls of C-02 and B-01.
- **Summary:** The qualitative evidence is a sign artefact and the magnitude deficit has no control against calibration error.

### F-02: Explains the Casimir puzzle

**Claim (verbatim).** "Keeping in mind that just the s-polarized evanescent waves are responsible for the Casimir puzzle, our results highlight the causes for its emergence." (Abstract; Sec. VIII)

**Internal evidence.** Sec. VII states that the Casimir contribution comes from ck/omega of 1e2-1e4 and this experiment from 1e7-1e9. Frequencies also differ: 75-314 rad/s here, against roughly 1e10-1e13 rad/s implied by the paper's ck/omega interval at k of order 1/(500 nm) (my estimate). The conclusion does not carry that difference.

**Literature.** The theoretical attribution of the puzzle to s evanescent waves [C-001] does not transfer a result between regimes.

**Alternatives.** Even a real low-frequency anomaly need not persist at Casimir scales.

**Standard practice.** A stated scaling law linking the regimes.

**Strongest reading.** No information on the Casimir puzzle follows from these data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** paper: Sec. VII; Figs. 4-7
- **Would settle it:** A response model fitted here that predicts the force data, after the controls above.
- **Summary:** It rests on F-01, and the probed region is far from the Casimir one, as the paper itself states.

### F-03: Puzzle arises from s evanescent waves

**Check.** The authors' review-type article states the attribution [C-001]; the other references were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Consistent with the cited theory as reported in an opened source.

### F-04: No passivity constraint for evanescent waves

**Claim (verbatim).** "passivity impose some stringent constraints on the phase of the reflection coefficients only in the region of the propagating waves and do not impose any constraint in the region of evanescent ones [85]" (Sec. VIII)

**Internal evidence.** Sec. VIII uses this to leave the phase of R_s free.

**Literature.** Gralak et al. say their particular sufficient condition on r gives no simple condition for evanescent waves [C-004]. For real frequency and wave vector, the power entering the surface in an evanescent field is proportional to Im r, so a passive medium has Im r >= 0 (with exp(-i omega t)); the evanescent energy density is written with Im r [C-005]. Derivation: with E proportional to e^(-qz) + r e^(qz) and z toward the surface at 0, the time-averaged flux is S_z = q Im(r) |E0|^2 / (omega mu0).

**Alternatives.** None.

**Standard practice.** Check any reported response against passivity (P-12).

**Strongest reading.** Kramers-Kronig relations give no simple phase retrieval for evanescent waves; passivity still fixes the sign of Im R_s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** Not needed; the derivation is elementary.
- **Summary:** Passivity fixes the sign of Im R_s for evanescent waves; the cited paper says something narrower.

### F-05: Nonlocal response is needed

**Claim (verbatim).** "the desired response functions should be spatially nonlocal and possess the double pole in their transverse part" (Conclusions)

**Internal evidence.** With l = v_F/gamma, v_F about 1.6e6 m/s (textbook value, not checked here) and gamma = 1.93e13 rad/s, l is about 80 nm. With k about 20 per m, (kl)^2 is about 3e-12: ordinary nonlocality cannot give a 10% effect. A new long-range nonlocality would be needed, argued only by analogy with graphene.

**Literature.** Not tested in any opened source.

**Alternatives.** Instrumental scale error.

**Standard practice.** A quantitative model compared with the data.

**Strongest reading.** A hypothesis without support from these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VIII; Fig. 4
- **Would settle it:** A specific model that predicts the measured magnitudes, after controls.
- **Summary:** At wave numbers of 1/h, nonlocal corrections in copper are negligible, and the data motivating them do not stand.

### F-06: Plasma success is fortuitous

**Claim (verbatim).** "an agreement of the Lifshitz theory using the plasma model with measurements of the Casimir force is due to a fortuitous closeness of the plasma model to the still unknown response function of metals to the s-polarized evanescent waves within the characteristic frequency domain contributing to the Casimir force" (Conclusions)

**Internal evidence.** The data show the plasma model is far off at tens of hertz, which is expected. They say nothing about the region of ck/omega 1e2-1e4, at wave numbers and frequencies many orders higher.

**Literature.** Not testable from the opened sources.

**Alternatives.** Other explanations of the force data exist and are not examined.

**Standard practice.** A measurement in the relevant region.

**Strongest reading.** The plasma model fails at tens of hertz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VII; Fig. 8
- **Would settle it:** A test at the Casimir wave numbers and frequencies.
- **Summary:** Nothing here measures the response in the Casimir region.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
