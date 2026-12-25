# Group E: Quantification

### E-01: Magnetic spin Hall angle

**Claim (verbatim).** "We obtain a magnetic spin Hall angle of 𝜃MSH = (3.8 ± 0.6)%" (Abstract; Results p. 7; Table S1)

**Internal evidence.** Mean and standard error of D1–D4 recompute (3.75 ± 0.58). σρ with ρ = 70.488 µΩ·cm gives 3.26, 3.99, 4.90, 2.26 % against 3.3, 4.45, 4.90, 2.35 %: D2 differs by 0.46 points (11 %). Individual errors (0.10–0.14) are far smaller than the device spread (2.35–4.90). x_PMA is not reported and the Cu and Py parameters are only referred to supplementary Refs. [2,3], so θ cannot be recomputed. λ is insensitive to those parameters; θ is not, unless they are fixed by the reference signal (with that constraint, assumed λ_Py of 3–8 nm and λ_Cu of 700–2000 nm move the required x by under 10 %). θ is normalised to a bulk multilayer conductivity although absorption is near the surface (B-03). Under that constraint, D1's 3.3 % needs x ≈ 0.075 if Fig. 3 is D1.

**Literature.** Eq. (S2) follows the absorption analysis also used in [C-003].

**Alternatives.** Interface conversion would make a bulk angle the wrong quantity.

**Standard practice.** Propagate model inputs (P-2); explain device spread (P-10).

**Strongest reading.** Under a bulk transparent-interface model, an effective |θ| of a few per cent (2.4–4.9 % across four devices), with model uncertainty not included in the error bar.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: Note 2; C-003
- **Would settle it:** Give x_PMA, λ_Cu, λ_Py, α_Py, ρ_Py, propagate them, and fix the D2 entry.
- **Summary:** An effective, model-dependent value, not recomputable from the paper; one table row is inconsistent.

### E-02: Comparable to Pt

**Check.** Pt angles of about 2–14 % are reported in the cited source. Read against C-003; no alternative changes the reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Pt angles of about 2–14 % are reported in the cited source.

### E-03: Ratio of MSHE to SHE

**Claim (verbatim).** "the TRSodd tensor component responsible for the MSHE reaches (23 ± 4)% of the magnitude of the distinct TRS-even component" (Results, p. 7)

**Internal evidence.** 3.8/16.5 = 0.230 with quadrature error 0.038, as quoted. Numerator is D1–D4 (⊥ state), denominator D5 (∥ state). Per-device MSHE values give ratios from 0.14 to 0.30.

**Literature.** Not needed.

**Alternatives.** Device-to-device variation of λ and interface.

**Standard practice.** Same-device ratio (P-7).

**Strongest reading.** The odd response is a sizeable fraction, very roughly 0.15–0.3, of the even one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: Table S2
- **Would settle it:** Per-device ratios on devices measured in both configurations.
- **Summary:** Ratio of a four-device mean to one other device; devices and magnetization states differ.

### E-04: Definition of the amplitudes

**Claim (verbatim).** "The signal amplitudes Δ𝑅𝑀𝑆𝐻𝐸 and Δ𝑅𝑀𝐼𝑆𝐻𝐸 , defined as the differences between the corresponding resistances measured for the +y and -y" (Results, p. 5 (same wording for SHE, p. 7))

**Internal evidence.** The text defines ΔR as the difference of the two states; Figs. 3 and 4 label that difference 2ΔR. The figure labels and the usual convention point to ΔR being the half step, so this looks like a text error; whether Eq. (S2) used the half step cannot be checked without x_PMA.

**Literature.** The half-step convention is used in [C-003].

**Alternatives.** None.

**Standard practice.** One definition (P-9).

**Strongest reading.** ΔR is half the measured step.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; paper: Fig. 4
- **Would settle it:** State ΔR as half the difference.
- **Summary:** Figures label the full difference 2ΔR.

### E-05: Device geometry

**Claim (verbatim).** "The edge-to-edge separation between Py electrodes is 600 nm while the edge-to-edge separation between the PMA and each Py electrode is 250 nm" (Experimental details, p. 3)

**Internal evidence.** Note 2 gives L = 582 nm, d = 207 nm and t_Py = 30 nm, against 600, 250 and 20 nm on p. 3. With w_PMA = 99 nm, d = 207 nm leaves 276 nm on the other side, so the spacing is not symmetric.

**Literature.** Not needed.

**Alternatives.** Design against measured values explains the lengths, not the thickness.

**Standard practice.** One set of values (P-7).

**Strongest reading.** The nominal design is as stated on p. 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Note 2
- **Would settle it:** Say which values are design and which measured; correct the Py thickness.
- **Summary:** SEM values are L = 582 and d = 207 nm; Py thickness is 20 nm in the text and 30 nm in Note 2.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry Depends on lines
- Registry changes made in this phase: none
