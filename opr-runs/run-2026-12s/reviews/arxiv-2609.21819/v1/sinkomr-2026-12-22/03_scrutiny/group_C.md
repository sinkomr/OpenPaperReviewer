# Group C: TEM and STEM-EELS

### C-01: Crystalline FeHCF grain

**Check.** Fig. 5b shows fringes and an FFT consistent with a [111] zone of a cubic lattice (g = -202 and -24-2 are both normal to [111] and to each other). The statement concerns the field of view; the XRD peaks support crystallinity more widely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** Fringes and sharp FFT spots are visible.

### C-02: All films cubic

**Claim (verbatim).** "Structural characterization (TEM and XRD) confirmed a cubic lattice crystal structure for all films" (Abstract)

**Internal evidence.** FFT spots and XRD positions index on a cubic cell. FeHCF and CoHCF XRD show only (111) and (222), a single family. CoHCF (222) has a strong shoulder near 36.3°, which the paper calls a potential split. TEM precision is stated as 10.0-10.5 Å.

**Literature.** [48] is a study of powders and thermal expansion; it finds most such analogues cubic [C-008].

**Alternatives.** Rhombohedral or monoclinic distortion, or two cubic phases.

**Standard practice.** Several reflection families or an XRD geometry that records them, and a profile fit (P-11).

**Strongest reading.** All films are crystalline with a face-centred cubic-like framework at the resolution used.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 9; paper: Sec. 3, p. 8
- **Would settle it:** Grazing-incidence or 2D XRD with a full-pattern refinement, especially of CoHCF.
- **Summary:** Cubic-type indexing fits, but the precision cannot exclude small distortions and the CoHCF split peak is unexplained.

### C-03: TEM too coarse for contraction

**Check.** The 0.5 Å spread exceeds the 0.12 Å XRD difference. The abstract's wording that TEM and XRD confirmed a systematic contraction ignores this limitation (see D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3, p. 7
- **Summary:** The stated range 10.0-10.5 Å is wider than the differences sought.

### C-04: TEM lattice constants

**Check.** The XRD values (10.01-10.13 Å) lie inside this range. The number of images and the FFT calibration are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 7
- **Summary:** Agrees with XRD and with the accepted range for these frameworks.

### C-05: Uniform FeHCF EELS maps

**Check.** Fig. 6c shows no lateral structure beyond noise inside the film. Carbon and K are mapped together, which the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Summary:** The FeHCF maps show no segregation within their noise.

### C-06: Near-stoichiometric Co film

**Claim (verbatim).** "This uniformity, together with a quantified Fe:Co atomic ratio of about 1:1 (7 at.% Fe and 7 at.% Co), confirms the chemical homogeneity and near-stoichiometric composition of the film, consistent with previous EDX measurements." (Sec. 3, p. 8)

**Internal evidence.** Table 2: Fe/Co = 7.3/6.8 = 1.07; EDX 5.6/6.0 = 0.93. But C/N = 33.6/18.7 = 1.80, C/(Fe+Co) = 2.4 (3 expected for cyanide per metal in MCo[Fe(CN)6]), K/Fe = 2.51 (maximum 2), O 15.4 at.% against 5.6 by EDX.

**Literature.** None.

**Alternatives.** C contamination, C/K edge overlap, N loss under the beam, FIB redeposition.

**Standard practice.** Standards or cross-sections, uncertainties (P-7, P-8).

**Defence pass.** The Abstract and Sec. 4 claim a homogeneous element distribution, not a stoichiometry; Table 2 does give Fe:Co near 1. Narrowing this sentence leaves those conclusions standing. The effect of the composition data on the K+ and water arguments is rated under B-07 and F-08.

**Strongest reading.** Fe and Co are present in about equal amounts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Table 1
- **Would settle it:** EELS quantification against a reference of known composition.
- **Summary:** Fe:Co near 1 agrees with EDX; the rest of the composition is far from any stoichiometry.

### C-07: Fe:Ni ratio

**Claim (verbatim).** "The quantified Fe:Ni ratio of approximately 4:3 (4 at.% Fe and 3 at.% Ni) is consistent with the expected 1:1 stoichiometry and aligns with previous EDX measurements." (Sec. 3, p. 8)

**Internal evidence.** Table 2: 4.2/3.3 = 1.27. With the stated ±1 at.% on each, the ratio spans about 0.7-2.3, which includes 1:1. EDX gives 4.4/5.0 = 0.88.

**Literature.** None.

**Alternatives.** Ni L edge at 855 eV has low counts in Fig. 8b.

**Standard practice.** Uncertainty on the ratio (P-7).

**Strongest reading.** Fe:Ni is of order unity; a deviation from 1:1 cannot be tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Table 1
- **Would settle it:** Longer acquisition on the Ni L edge or ICP analysis.
- **Summary:** Compatible with 1:1 only because the error is large; EDX has the opposite excess.

### C-08: EELS error of 1 %

**Claim (verbatim).** "It should be noted, however, that these results are affected by the critical need for background subtraction, which may introduce variation up to one percent." (Sec. 3, p. 8)

**Internal evidence.** Row sums of Table 2: FeHCF 42.4+28.8+8.8+12.3+14.9 = 107.2; CoHCF 100.1; NiHCF 100.1. C and N should be equal for cyanide but differ by 13.6, 14.9 and 17.4 at.%. Against EDX, K in FeHCF differs by 11.1 and O in NiHCF by 19.5 at.%.

**Literature.** None needed.

**Alternatives.** A transcription error in the FeHCF row explains the sum but not C/N or the disagreement with EDX. The two methods sample different volumes.

**Standard practice.** A propagated uncertainty from the fit windows and cross-sections (P-7).

**Defence pass.** The sentence (Sec. 3, p. 8) attributes the 1 % to background subtraction only; it does not bound the total error. The row sum and C/N therefore do not contradict it as worded, but no estimate or method supports the figure. No conclusion in the Abstract or Sec. 4 rests on it.

**Strongest reading.** Background subtraction is one error source; its size is not shown, and the total error is clearly larger than 1 at.%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Table 1
- **Would settle it:** Check the FeHCF row and report uncertainties including background-window and cross-section choices.
- **Summary:** No estimate supports the 1 % figure, and the total error is evidently much larger (row sum 107.2 %, C/N 1.5-1.8).

### C-09: Beam stability

**Claim (verbatim).** "While FeHCF and CoHCF exhibits excellent stability under the electron beam, structural disturbances in the NiHCF film are observed" (Sec. 3, p. 7)

**Internal evidence.** Fig. 5 shows fringes for all three; no time series or dose is given. The paper elsewhere reports beam cracking of FeHCF.

**Literature.** None.

**Alternatives.** Different dose, thickness or zone axis.

**Standard practice.** Dose rates and before/after images (P-5).

**Strongest reading.** An operator observation that is not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Images at recorded cumulative dose for each film.
- **Summary:** No dose series or image of the disturbance is shown.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
