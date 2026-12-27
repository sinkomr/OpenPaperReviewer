# Group D: Electrons and flat bands

Plot values were read from panels cropped at 330 dpi. "Digitized" and "refit" refer to work done for this review.

### D-01: electron signal decays

**Check.** Read as a time constant of the 59.3 eV signal, this is what Fig. 3d shows: a loss of about 46% of the bleach. The scatter is large, as the ± 0.4 ps reflects. The word "thermalization" conflicts with D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The electron bleach falls from about 2.5 to 1.35 with the quoted time constant.

### D-02: little or no electron thermalization

**Claim (verbatim).** "there is little to no electron thermalization, while the holes do thermalize" (p. 8; also pp. 7, 11, 20)

**Internal evidence.** The CB features at 47.8 and 59.3 eV do not move visibly, and the late spectra fit with an unchanged Ee. Against that: the 59.3 eV bleach drops by about 46% with τ = 0.8 ps (Fig. 3d), whereas Fig. S5c predicts the same bleach for all Eh when Ee is fixed. Fig. 3b hides this because each curve is normalized. Also, Ee is 2.0 eV at Re and 3.1 eV at Se at all delays. Electrons 1.9 eV above the band edge at Se for 2.3 ps, and only 0.8 eV above it at Re, are hard to reconcile, since the CBs are shared and mainly Re.

**Literature.** In WS2 a decay of the integrated signal was read as recombination [C-007].

**Alternatives.** Fast electron cooling within the first 70 fs step; electron loss by recombination; low sensitivity, since the paper says Se states "can only be weakly distinguished". None is excluded.

**Standard practice.** A null result needs a stated sensitivity (P-6).

**Strongest reading.** No electron shift is resolved after 0.07 ps. That is weaker than no thermalization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. S5c; p. 8; SI p. 19
- **Would settle it:** Position and area of the 59.3 eV bleach against delay, with the smallest detectable shift stated.
- **Summary:** No energy shift of the electron bleach is resolved, but its amplitude halves in 0.8 ps, which the fixed-electron model does not give.

### D-03: flat conduction bands inferred

**Claim (verbatim).** "we infer the existence of flat conduction bands" (Abstract; p. 11; "confirm" on p. 3)

**Internal evidence.** Fig. 1c gives a lowest CB about 0.29 eV wide, so individual bands are narrow. The step from data to flat bands does not follow. The CBs form a nearly unbroken stack from 0.46 to 2.5 eV, and electrons can cool through it from band to band however flat each band is. A missing shift would need a cooling bottleneck, which narrow bands in a dense stack do not provide.

**Literature.** Published theory also finds relatively flat bands, in both the conduction and valence bands [C-002]. Photoemission shows the valence band is itself very narrow at 300 K [C-001], yet holes are said to thermalize, so flatness does not predict the absence of thermalization in this material.

**Alternatives.** Cooling before 70 fs; poor sensitivity; electron loss.

**Standard practice.** Band dispersion is normally measured by momentum-resolved methods; this probe integrates over momentum.

**Strongest reading.** The calculation, like earlier ones, has narrow CBs, and the data do not conflict with that. The experiment does not confirm it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; pp. 3, 11; C-002; C-001
- **Would settle it:** A measurement of conduction-band dispersion, for example two-photon or inverse photoemission.
- **Summary:** Narrow conduction bands are in the calculation; the measured lack of an electron shift does not demonstrate them.

### D-04: valence bands much more dispersive

**Claim (verbatim).** "suggesting that the VBs are much more dispersive, with more delocalized electronic states than the CBs" (p. 11)

**Internal evidence.** In Fig. 1c the highest VB spans about 0.38 eV and the lowest CB about 0.29 eV (each ± 0.03 eV). That is more dispersive, not much more.

**Literature.** Ref. 40, listed but not cited in the text, reports a valence bandwidth of 120 ± 30 meV at 70 K falling to about 10 ± 20 meV at 300 K, attributed to polarons [C-001]. On the other side, zero-temperature calculations give a lighter hole than electron, 0.61 against 1.26 m0 [C-002], so a modest difference near the band edges is plausible.

**Alternatives.** Polaronic narrowing of both bands.

**Standard practice.** The measurement temperature is not stated. If it is room temperature, the photoemission result applies to the valence band edge. No measured conduction bandwidth is available for comparison, so the claim is unproven at 300 K, not disproved.

**Strongest reading.** At the static-lattice DFT level the VB edge is somewhat more dispersive than the CB edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-001; C-002
- **Would settle it:** State the sample temperature and compare with the measured valence bandwidth.
- **Summary:** The calculated valence edge is somewhat more dispersive (width larger by about a third, lighter mass), not much more, and photoemission finds it nearly flat at 300 K.

### D-05: electron localization

**Claim (verbatim).** "Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2" (Title (the electron half; the hole half is judged in C-05 and C-06))

**Internal evidence.** The text contains no statement that electrons localize and no localization length, mobility or trapping signature. The nearest is the comparison in D-04. Page 9 says photoexcited electrons "are distributed on both Re and Se atoms".

**Literature.** Polaronic effects in this material are documented for the valence band [C-001] and for excitons [C-009]. References 40 and 41, on polarons, are in the list but are not used in the text.

**Alternatives.** An unresolved energy shift has several causes (D-02) and says nothing about spatial extent. The authors could reply that heavy electrons in narrow bands are what "localization" means here; a heavy mass (1.26 m0 in published theory [C-002]) is a property of the calculated ground state, not a localization seen after excitation.

**Standard practice.** Localization is shown by transport, by a polaron signature in the spectra, or by momentum-resolved width.

**Strongest reading.** Electrons show no resolved energy shift. That is not a narrower form of localization but a different statement, so the title claim has no supported form in this paper.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: title; pp. 9, 11
- **Would settle it:** A probe of electron mobility, real-space extent or polaron formation after excitation.
- **Summary:** No measurement of electron localization is reported, and the body never argues for it beyond "more delocalized" valence states.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-04
- Registry changes made in this phase: none
