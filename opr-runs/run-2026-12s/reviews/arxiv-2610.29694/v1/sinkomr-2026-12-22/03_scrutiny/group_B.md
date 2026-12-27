# Phase 3: Group B, Magnetometry and X-ray reflectivity

### B-01: PMA retained

**Check.** Out-of-plane loops switch sharply and in-plane loops saturate only near 0.4 T, at both states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Out-of-plane loops switch sharply and in-plane loops saturate only near 0.4 T, at both states.

### B-02: Ms increase

**Claim (verbatim).** "Whilst the saturation magnetisation (Ms ) was observed to increase by ∼ 20 ± 5%" (Sec. 3.1, p. 2, Fig. 1(b))

**Internal evidence.** Saturation values read from the panel: 555 to 643 emu/cc out of plane (+16 %), 515 to 630 in plane (+22 %), about ±2 % reading error. The two geometries differ by up to 7 % on the same state, which is comparable to the quoted ±5 %.

**Literature.** No outside value is relied on.

**Alternatives.** Sample-area or filling-factor error between separate pieces could contribute; the paper applies shape corrections (Sec. S1.1).

**Standard practice.** Number of pieces and area uncertainty are not given (P-2).

**Strongest reading.** Ms rises by roughly 15-25 % after 350 °C.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b)
- **Summary:** Read from Fig. 1(b), the ratio is 1.16 (out of plane) to 1.22 (in plane), within the quoted range.

### B-03: Anisotropy unchanged

**Claim (verbatim).** "there was little to no change in magnetic anisotropy. Normalised in-plane hysteresis curves overlay perfectly indicating no change to the effective anisotropy field (Hk )." (Sec. 3.1, p. 2)

**Internal evidence.** The inset overlay supports unchanged Hk. Review calculation: Keff = µ0·Ms·Hk/2 with µ0Hk ≈ 0.35 T gives 9.4e4 J/m³ at Ms = 535 kA/m and 1.11e5 J/m³ at 636 kA/m (±0.05 T on Hk changes both equally).

**Literature.** Standard Stoner-Wohlfarth relation.

**Alternatives.** Not applicable.

**Standard practice.** Anisotropy is normally quoted as an energy density (P-11).

**Strongest reading.** The anisotropy field is unchanged; the anisotropy energy rose.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Would settle it:** Report Keff for both states from the in-plane and out-of-plane loop areas.
- **Summary:** Hk is unchanged, but with Ms up about 20 % the effective anisotropy energy Keff = µ0 Ms Hk/2 is up about 20 %.

### B-04: Anisotropy relation

**Claim (verbatim).** "we should expect a reduction in the effective anisotropy according to the relation" (Sec. 3.1, p. 3, Eq. (1))

**Internal evidence.** For E(θ) = Keff sin²θ - µ0 Ms H sin θ, saturation along the hard axis occurs at µ0Hk = 2 Keff/Ms, with Keff = Ki/tFM - µ0Ms²/2. Units check for both forms, so only the factor differs. The qualitative deduction that Ki/tFM rose survives: with the factor restored it goes from about 2.74e5 to 3.65e5 J/m³ (+33 %).

**Literature.** No source needed.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Ki/tFM increased if Hk is unchanged and Ms rose.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Would settle it:** Correct to µ0Hk = 2Ki/(Ms tFM) - µ0 Ms.
- **Summary:** Eq. (1) gives Keff/Ms, which is half the anisotropy field; the factor of 2 is missing.

### B-05: Improved Co/Pt interface

**Claim (verbatim).** "This is consistent with an improved Co/Pt interface which explains a simultaneous increase in Ms and Ki ." (Sec. 3.1, p. 3)

**Internal evidence.** Only Ms and a deduced Ki are offered. The multilayer reflection near 4.9° in Fig. S2(b) falls by more than half after 350 °C, which is not what sharper chemical interfaces would ordinarily give.

**Literature.** A study of Pt/CoB/Ir and Ir/CoB/Pt stacks annealed at 150-300 °C reports rising anisotropy attributed to thermally induced CoPt alloying [C-010], that is, more mixing.

**Alternatives.** CoPt alloying (higher Ki with more mixing), boron redistribution out of CoB (higher Ms), proximity moment in Pt, or an error in the nominal magnetic thickness. None is excluded.

**Standard practice.** Attributing a change to interfaces needs a structural probe of them (P-7).

**Strongest reading.** Ms and, by inference, Ki rose; the cause is open. The abstract and Sec. 4 make no statement about the interface, so dropping this explanation leaves them as written (Minor).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(b); Fig. 3(b); C-010
- **Would settle it:** Fitted XRR/PNR with free interface parameters at both states, or cross-section STEM-EELS/EDS including boron.
- **Summary:** No interface measurement supports it; CoPt alloying, changes in the CoB or in Pt polarisation are untested, and the multilayer XRR peak weakens.

### B-06: XRR of the multilayer unchanged

**Claim (verbatim).** "the ML contribution to the XRR is very similar for all anneal temperatures." (Sec. 3.2, p. 3)

**Internal evidence.** The peak at 2θ ≈ 4.9° corresponds to d = 18 Å, close to the 19 Å Pt/CoB/Ru period, and is not a Bi2Se3 00l reflection ((003) is at 9.3°). In Fig. S2(b) its height falls by a factor of about 2.5 (±20 % reading) with little change in width, while the substrate-normalised comparison removes a global scale. Fig. 2(a), offset curves on a log axis spanning many decades, also shows a changed fringe pattern at 4-6° but cannot be read quantitatively. The 200 °C curve in Fig. S2(a) keeps a clear peak.

**Literature.** No outside source needed.

**Alternatives.** A change of the Bi2Se3 layer or surface roughness can change the fringes and damp the peak; that would still be a change of the profile the model holds fixed.

**Standard practice.** A shared structural model is justified by fitting both data sets, not by visual similarity (P-8).

**Strongest reading.** The multilayer period survives to 350 °C; its reflectivity does not stay the same.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2(b); Fig. 2(a)
- **Would settle it:** Fit XRR at 20 and 350 °C with the multilayer parameters free, or co-fit PNR and XRR with separate nuclear profiles and compare evidence.
- **Summary:** In the substrate-normalised overlay the multilayer reflection near 4.9° drops from about 330 to 130 counts after 350 °C.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05
- Registry changes made in this phase: none
