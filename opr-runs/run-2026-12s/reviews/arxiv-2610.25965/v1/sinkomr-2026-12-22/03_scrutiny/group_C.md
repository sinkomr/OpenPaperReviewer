# Group C: Magnetism and FMR

### C-01: Loop similarity shows PMA

**Check.** Similar IP and OOP loops at 300 K do not by themselves give an anisotropy; Fig. 3b,c have little in-plane data. FMR (Table 2) does give Hu = 94 mT for 20 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Table 2
- **Would settle it:** Loops to saturation in both geometries with anisotropy fields.
- **Summary:** A perpendicular anisotropy term exists by FMR, not clearly from the loops.

### C-02: Ms below bulk

**Check.** Fig. 3a saturates near 90 kA/m; Table 2 gives 90±5.5. The substrate subtraction and film volume are not described (P-10). MBE LuIG on GGG also shows reduced 4 pi Ms (1609 Oe, 128 kA/m, against 1815 Oe bulk) [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Value shown with uncertainty.

### C-03: Ms deficit from the Gd layer

**Claim (verbatim).** "possibly due to the presence of the interfacial Gd-doped LuIG layer" (Sec. 2.2)

**Internal evidence.** No calculation is given. Dilution estimate with bulk M_b = 140 kA/m and layer fraction f: M = (1-f) M_b + f M_l. For 20 nm, f = 3.5/20 = 0.175: even a zero-moment layer gives 115.5 kA/m; reaching 90 needs M_l = (90 - 115.5)/0.175 = -146 kA/m. For 7 nm, f = 0.5 gives M_l = (75 - 70)/0.5 = +10 kA/m.

**Literature.** Strained LuIG without an emphasised Gd layer also has reduced Ms [C-009]; reduced Ms from interfacial layers in YIG/GGG is reported [C-006]. The cited ref 28, on an interdiffused GdIG-like layer under YIG, attributes its own low saturation value to Ga substituting for Fe [C-008]; Ga is not examined here. Ref 29 is given by title only and was not read.

**Alternatives.** Strain, off-stoichiometry (the 3 % cell expansion, A-08), thickness error, subtraction error. None is excluded.

**Standard practice.** P-4, P-2.

**Strongest reading.** The layer can account for part of the deficit (about half or less at 20 nm unless it opposes the bulk strongly at 300 K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; C-009
- **Would settle it:** Polarized neutron reflectometry or XMCD depth profile.
- **Summary:** The interlayer alone does not plausibly explain the 20 nm deficit.

### C-04: PMA owed to strain, stronger than shape anisotropy

**Claim (verbatim).** "The presence of PMA in our epitaxial LuIG(111) thin films is therefore owing to the large in-plane strain ε|| (~ 1.8 %), which is stronger than the shape anisotropy." (Sec. 2.2)

**Internal evidence.** Table 2: mu0 Meff = +19.4±0.2 mT for 20 nm, which is no net PMA (the text says so a paragraph later); -3.2±0.4 mT for 7 nm; -58.3 mT only with Pt. The two bare films have nearly equal in-plane strain (1.86, 1.82 %) and Hu (94, 97 mT), and Pt adds about 55 mT without a change of strain.

**Literature.** Tensile strain on (111) LuIG (negative magnetostriction) favouring perpendicular anisotropy is the standard expectation (recalled).

**Alternatives.** Growth-induced anisotropy, off-stoichiometry and the Pt interface are not separated from strain.

**Standard practice.** P-4: a strain series (other substrates or relaxed film).

**Strongest reading.** There is a uniaxial anisotropy of about 95 mT that nearly cancels shape anisotropy in the bare films; net PMA is established only for Pt/7 nm (and marginally for 7 nm).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; Sec. 2.2
- **Would settle it:** Magnetometry/FMR on a strain series.
- **Summary:** Bare 20 nm film has no net PMA in the paper's own FMR numbers.

### C-05: g factor

**Check.** 27.87 GHz/T / 13.996 = 1.991; 27.84 gives 1.989. Jermain et al. report |gamma|/2pi = 2.77(2) MHz/Oe, g = 1.98 [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes and agrees with the cited value within its precision.

### C-06: Meff as fraction of Ms

**Check.** 19.4/113 = 17 %, not 15 % (P-7).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table 2
- **Would settle it:** Correct the number.
- **Summary:** The ratio is 17 %.

### C-07: Net PMA with Pt

**Check.** Kittel fit in Fig. 3e gives -58.3 mT; Hu/(mu0 Ms) = 152.3/94 = 1.62. Uncertainty is statistical from the fit of the main peak of a multi-peak spectrum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the FMR fit.

### C-08: FMR agrees with loops

**Check.** For Meff = -58 mT the in-plane direction is hard, and M/Ms at 20 mT would be about 0.34. The in-plane data of Fig. 3c reach about 65-70 of about 80 kA/m at 20-25 mT (reading ±20 kA/m, noisy). The bare-film in-plane data stop at 5 mT for 7 nm (P-7, P-8).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Table 2
- **Would settle it:** In-plane and OOP loops to at least 200 mT with better signal to noise.
- **Summary:** Loops are too noisy and short to support the agreement, and Pt/7 nm looks softer in-plane than FMR implies.

### C-09: Damping upper bound, 20 nm

**Check.** Fig. 3f is flat within scatter; an upper bound is the appropriate statement. Table 2 nevertheless lists 0.001±0.0008 as a value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated as a bound in the text.

### C-10: Spin pumping doubles damping

**Check.** alpha = 0.002±0.0005 and 0.004±0.001 differ by about 1.8 combined standard uncertainties; Pt/7 nm points in Fig. 3f plateau and are not linear (P-11). Spin pumping is the established mechanism for Pt on garnets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; Table 2
- **Would settle it:** Broader-band FMR (to 20 GHz or more) on single-peak samples.
- **Summary:** Direction is plausible; the factor of two is weakly determined.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
