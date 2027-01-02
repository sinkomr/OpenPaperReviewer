# Group B: Polarized neutron reflectometry

### B-01: Interfacial layer in direct growth

**Claim (verbatim).** "When BT is deposited directly onto LSMO, an intermediate interfacial layer forms between the two materials." (Abstract; Table I)

**Internal evidence.** Adding a nonmagnetic layer lowers χ² from 2.57 (SI Model 2) to 2.01 (Model 3), so something between LSMO and BT is needed. The layer is 10.2 ± 2.0 nm with an LSMO roughness of 9.0 ± 1.0 nm, so roughness and thickness are comparable, and the ρN profile in Fig. 2a falls smoothly from 3.8 to about 1.9 with no plateau. The SI states 0–10 nm fit ranges for both the added layer and the roughness; the quoted values sit at or near those limits, and the final ranges are not given.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Interdiffusion gradient, rough or islanded BT on LSMO, or lateral non-uniformity averaged by PNR. None is excluded.

**Standard practice.** Cross-section STEM/EELS or XRR with PNR co-refinement, and reported parameter bounds and correlations (P-12, P-10).

**Strongest reading.** In this sample the LSMO/BT boundary is broad and of intermediate nuclear SLD over roughly 10 nm, unlike the seed sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; SI Figs. 6, 7
- **Would settle it:** Cross-sectional STEM-EELS of both stacks.
- **Summary:** Fits favour a graded region between LSMO and BT; a distinct layer is not shown.

### B-02: Secondary magnetic phase from PNR

**Claim (verbatim).** "Polarized Neutron Reflectometry modeling reveals that this reconstructed region stabilizes a secondary magnetically ordered phase that is coupled to the underlying ferromagnetic LSMO layer." (Abstract)

**Internal evidence.** The one direct test in the SI goes the other way: a nonmagnetic interface (Model 3) gives χ² = 2.01, a magnetic one (Model 4) 2.27, and magnetic interface plus dead layer (Model 5) 2.04. As the SI describes them, Model 4 contains Model 3 (it only frees the interface ρM, in a range that includes 0), so a worse χ² points to an unconverged search, and differences of this size cannot rank the models. Model 6 (1.69, not shown) adds a surface layer to the magnetic model; no nonmagnetic counterpart is reported. The SI says BT is nonmagnetic up to Model 6, but Table I gives BT a moment, and the text quotes χ² = 1.93.

The authors can answer that Table I gives the interface ρM as 0.85 ± 0.09 (300 K) and 1.61 ± 0.11 (110 K), far from zero, and that the best fits keep it magnetic. Those intervals hold within the chosen model; they do not compare it with a zero-moment version of the same model. The interface also overlaps the graded region of the rough LSMO boundary, where its parameters can trade off against roughness. PNR at 0.7 T measures in-plane magnetization depth profiles; it does not identify a phase or a coupling.

**Literature.** Reporting priors, bounds and posteriors for reflectometry models is the published advice [C-014].

**Alternatives.** LSMO-derived Mn spread by intermixing with the same magnetic order as the film; magnetic roughness of LSMO; model degeneracy between ρN and ρM at a graded boundary. None excluded.

**Standard practice.** Converged fits of matched models with and without interfacial ρM, with posteriors and model-selection evidence (P-12, P-13).

**Strongest reading.** A magnetized graded interface is one profile compatible with the data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: SI pp. 5–6, Figs. 7–9; C-014
- **Would settle it:** Refit the final direct-growth model with interfacial and BT ρM fixed to zero and free, same layers and bounds, and report both with posteriors.
- **Summary:** The paper's own model sequence does not show that the interface must be magnetic, or a separate phase, or coupled.

### B-03: Moment beyond LSMO in both modes

**Claim (verbatim).** "In both cases, Polarized Neutron Reflectometry reveals a spatially extended magnetic moment beyond the LSMO layer." (Conclusions)

**Internal evidence.** For the seed sample the only layer beyond LSMO with a moment is BT: ρM = 0.16 ± 0.18 ×10⁻⁴ nm⁻² at 300 K (consistent with zero) and 0.43 ± 0.20 at 110 K (about 2σ). The seed ρM profile in Fig. 2b decays across the rough (5.4 nm) LSMO boundary, as roughness of the LSMO magnetization would. For direct growth Table I gives interface ρM 0.85 ± 0.09 and 1.61 ± 0.11, but see B-02 for the model comparison.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Magnetic roughness; no moment in BT.

**Standard practice.** Report χ² and evidence with BT ρM fixed to zero (P-13).

**Strongest reading.** Within the chosen models, the direct-growth profile carries moment past the nominal LSMO edge; the seed sample does not clearly do so at 300 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2b
- **Would settle it:** Same refits as B-02, for both samples.
- **Summary:** Only model-dependent for direct growth; in the seed sample the room-temperature BT moment is zero within error.

### B-04: Seed layer sharpens the interface

**Claim (verbatim).** "the introduction of a tellurium seed layer results in a sharper LSMO-BT interface" (Abstract; Table I)

**Internal evidence.** The fitted LSMO roughness is 5.4 ± 0.4 nm against 9.0 ± 1.0 nm, and the seed data give χ² = 2.12 with or without an interfacial layer (Models 7, 8). The profiles in Fig. 2 show the difference directly.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Growth-to-growth variation: one sample of each.

**Standard practice.** STEM would confirm; that is an added check, not needed for the comparison of these two samples (P-11).

**Strongest reading.** As written, for the two samples measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; SI Figs. 10, 11
- **Summary:** Roughness 5.4 ± 0.4 versus 9.0 ± 1.0 nm, and no interfacial layer is needed for the seed sample.

### B-05: Interface magnetization exceeds LSMO

**Claim (verbatim).** "The magnetization at the interface is enhanced with respect to the magnetization of LSMO, which may indicate that manganese species diffuse and accumulate at this layer." (p. 4)

**Internal evidence.** Table I gives 0.85 vs 0.69 (300 K) and 1.61 vs 1.35 (110 K). The interface ρN (3.02) is well below LSMO (3.81), which suggests dilution rather than Mn accumulation, although ρN alone does not fix composition. Moment above that of optimally doped LSMO in a diluted, disordered region would need strong evidence.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Correlation of the interface ρM with ρN, thickness and LSMO roughness in the fit.

**Standard practice.** Posterior correlations and a Mn depth profile (P-12, P-10).

**Strongest reading.** The chosen model places a larger ρM in the interface than in LSMO.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Table I
- **Would settle it:** STEM-EELS Mn profile plus PNR refit.
- **Summary:** The enhancement exists only inside an unvalidated model and no chemical profile shows Mn accumulating.

### B-06: Alternative models were worse

**Claim (verbatim).** "alternative models with the fixed zero ρN at the interface and BT resulted in less optimal fits" (p. 4)

**Internal evidence.** Read as ρM (ρN = 0 has no physical meaning here, so this appears to be a typo). In SI Model 3, interface, BT and oxidized BT have ρM fixed to zero: χ² = 2.01. Model 4 (magnetic interface) gives 2.27 and Model 5 2.04. Lower values (1.69 for Model 6; 1.93 in the main text) come from models that add a surface layer and have no zero-moment twin. The sentence is therefore true of Models 1–3 against the final fit, which is the authors' best reply, but that comparison changes more than the moment.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None that would change the verdict.

**Standard practice.** Matched nested models (P-13).

**Strongest reading.** Adding a surface layer and other parameters to a magnetic-interface model gives the best reported fit; no like-for-like comparison shows that zero moment is worse, and the like-for-like pairs shown go the other way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI pp. 3–6, Figs. 7–9
- **Would settle it:** Report Model 6 with interface ρM fixed to zero.
- **Summary:** Zero-moment fits are worse only than fits that also add layers; Model 3 (2.01) beats its magnetic counterparts (2.27, 2.04).

### B-07: Seed sample magnetization higher

**Check.** Agrees in sense with magnetometry at 300 K (1.85 vs 1.34 µB/Mn). The difference is much smaller at 110 K, and magnetometry reverses it there (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** LSMO ρM is 1.01 versus 0.69 at 300 K and 1.53 versus 1.35 at 110 K.

### B-08: Moment persists into BT (seed)

**Claim (verbatim).** "the magnetization persists within the BT layer, suggesting a partial incorporation of magnetic species within the BT layer or emergent magnetization through the proximity effect" (p. 4)

**Internal evidence.** The 300 K value is zero within its uncertainty; 110 K is about 2σ. No fit with BT ρM fixed to zero is reported for the final seed model. The paper says PNR alone cannot separate incorporation from proximity.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** LSMO magnetic roughness leaking into the BT bin; zero moment.

**Standard practice.** Model comparison with BT ρM = 0 (P-13).

**Strongest reading.** A small BT moment at 110 K is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Refit with BT ρM fixed to zero; XMCD at low temperature.
- **Summary:** Seed BT moment is 0.16 ± 0.18 at 300 K and 0.43 ± 0.20 at 110 K, not a demonstrated moment.

### B-09: BT totals match HRXRD

**Check.** Holds for the direct sample, which the sentence is about. The seed sample gives 11.0 + 5.3 = 16.3 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 15.4 + 4.7 = 20.1 nm against about 20 nm for the direct sample.

### B-10: Best-fit quality and thickness

**Claim (verbatim).** "The optimal fit reaches the figure of merit χ2 = 1.93." (p. 4, Fig. 2a)

**Internal evidence.** Fig. 2a and the text give 1.93; SI p. 5 says Model 6 is presented in the main text and yields χ² = 1.69. The difference may be joint versus single-temperature refinement, but this is not stated.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None that would change the verdict.

**Standard practice.** State which data and parameters each χ² refers to (P-6, P-12).

**Strongest reading.** A fit of χ² ≈ 2 is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; SI p. 5
- **Would settle it:** State the final model, data sets and bounds.
- **Summary:** The text gives 1.93 while the SI calls Model 6, presented in the main text, the best at 1.69.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
