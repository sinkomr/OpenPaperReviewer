# Group F: DFT

### F-01: DFT gaps of the three phases

**Check.** Fig. 14 shows valence maxima at Γ and conduction minima away from Γ at about 0.35-0.45 eV for all three; settings (PBE-D3, cutoffs, k-grids) are stated. Input files are said to be in the ESI, which was not reached.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 14
- **Summary:** The band plots show gaps of this size with VBM at Γ.

### F-02: DFT overestimates K gap; vacancies

**Claim (verbatim).** "the significant overestimation of the indirect bandgap of K0.5WTe2 in DFT is not expected." (p8)

**Internal evidence.** The paper reports no experimental indirect gap for K: p9 says the indirect treatment gives no meaningful value, and the K fit parameters are not printed. The only K value is a direct one, 0.431 eV, which p9 calls close to DFT (0.35-0.4 eV indirect, about 0.5 eV direct). p8 also calls the experimental K gap "very small".

**Literature.** None needed.

**Alternatives.** p8 may refer to an unreported small indirect value (Rb and Cs parameters give 0.30 and 0.085 eV), or may predate the optical analysis.

**Standard practice.** Report the experimental value being compared and make p8 and p9 agree.

**Strongest reading.** Compared with the reported direct gap, the DFT direct gap (about 0.5 eV) is somewhat higher; an overestimate of the indirect gap is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p8, p9
- **Would settle it:** State the experimental indirect K gap, or delete the passage.
- **Summary:** No experimental indirect K gap is reported, and p9 says DFT and experiment agree closely.

### F-03: Charged layers reproduce the distorted structure

**Check.** Charged: 2.783-2.805 and 3.118 Å; experiment (K): 2.825, 2.860, 3.160 Å; neutral: 2.827-2.834 Å. The agreement in pattern holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S11
- **Summary:** Reported W-W values track the experimental pattern.

### F-04: Strain drives gap closure

**Check.** p9 states metallic at -2 % and a zero-gap semimetal at +2 % (Fig. 17). Relaxation constraints under strain are not described. A zero gap at +2 % is a closure, not strictly a metal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 17, p9
- **Summary:** Band plots show metallic (-2 %) and zero-gap (+2 %) states.

### F-05: Pristine WTe2 behaves similarly under strain

**Check.** No figure, table or citation supports it; WTe2 is already semimetallic unstrained. Showing the calculation or citing a source would settle it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p10
- **Would settle it:** Show the strained pristine-WTe2 bands.
- **Summary:** No calculation or reference is given for this statement.

## Group F summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, E-03, F-01
- Registry changes made in this phase: none
