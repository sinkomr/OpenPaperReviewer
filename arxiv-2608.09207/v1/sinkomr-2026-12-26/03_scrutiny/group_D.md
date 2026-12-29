# Group D: model and mechanism

### D-01: Representative parameters

**Claim (verbatim).** "we first used a representative set of parameters (𝜇 = 0 and 𝛼 = 0.02 𝑡) to examine how the superconducting DOS evolves" (p. 8)

**Check.** Fig. 4 caption: "(a-d) μ = −1.0 t". The digitised mu = -1 curve of Fig. 4f coincides with the alpha = 0.02 curve of Fig. 4e, so the figure uses -1 t and the text is likely wrong. This matters because mu = 0 and mu = -1 behave differently at large J (Fig. 4f).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; Fig. 4 caption; Fig. 4e,f
- **Would settle it:** Correct the text or the caption.
- **Summary:** The Fig. 4 caption gives mu = -1.0 t for the same panels.

### D-02: Gap fills as J grows

**Claim (verbatim).** "As J increases, in-gap spectral weight gradually develops, accompanied by a simultaneous suppression of the coherence peaks." (p. 8, Fig. 4a-d)

**Check.** From the vector curves, DOS(0)/mean DOS(+-0.02 t) is 0.02, 0.06, 0.08 and 0.29 at J = 0, 0.3, 0.76 and 1.94 t, and the peaks fade. Model details (size, broadening, texture) are not given, so this was not reproduced (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The four panels show the trend.

### D-03: Reproduces experiment at 2-3 t

**Claim (verbatim).** "When J reaches the strong-coupling regime, such as 2 t to 3 t, the gap becomes nearly fully filled and the coherence peaks are largely removed, reproducing the main spectral evolution observed experimentally" (p. 8, Fig. 4d)

**Internal evidence.** In Fig. 4d (J = 1.94 t) DOS(0) is 0.058, against 0.20 at +-0.02 t and 0.31 averaged over |E| > 0.05 t: ratio 0.29, where the experiment on Fe gives 0.92-0.98. The coherence peaks are indeed gone. Fig. 4e gives 0.57 at the same J and parameters; the two differ by a factor of two, probably because an averaged window was used (p. 9 says "averaged in-gap DOS"; the caption defines single energies). With windows of |E| < 0.01 t and 0.02 t +- 0.005 t this review gets 0.92 from the same curve, so the value depends on the definition. In Fig. 4e the ratio reaches about 0.9 only at J of about 2.5-3 t, and 0.98-0.99 at 3.5-3.9 t for alpha up to 0.1.

**Literature.** No outside source bears on the calculated curves.

**Alternatives.** Averaging windows, DOS broadening or finite size could explain the difference between panels; none is specified.

**Standard practice.** One stated definition applied to model and experiment, and spectra at J = 2-3 t shown with experimental broadening (P-4, P-11).

**Authors' best reply.** The claim is about "the main spectral evolution" at J of "2 t to 3 t", the calculation is "not intended as a direct fit" (p. 8), and near J = 3 t the plotted ratio at mu = -1 t is about 0.84-0.91, close to experiment. The qualitative match therefore stands; what needs correcting is that the one spectrum shown (J = 1.94 t) is not "nearly fully filled".

**Strongest reading.** Coherence peaks vanish by J = 1.94 t and the subgap region fills progressively; near-complete filling needs J of about 3 t or a wide averaging window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, 4e, caption
- **Would settle it:** Plot J = 3 t spectra convolved with the experimental resolution, and state the windows used in 4e,f.
- **Summary:** At J = 1.94 t the plotted DOS still has a deep zero-energy minimum, unlike the experiment.

### D-04: Robustness to alpha

**Claim (verbatim).** "the ratio shows a similar increase with J for different 𝜇 and 𝛼" (p. 9, Fig. 4e,f)

**Check.** Fig. 4e: the four alpha curves overlap. Fig. 4f: below J = 1 t the curves are low and rise broadly, but at J = 1.7-2.2 t the mean ratio is 0.24-0.74 depending on mu.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** Converged calculations for several mu.
- **Summary:** Holds for alpha; for mu the onset and large-J behaviour differ strongly.

### D-05: Approach to 1 for all mu

**Claim (verbatim).** "and approaches 1 in the strong-coupling regime. This robust trend indicates that the superconducting-gap quenching is mainly controlled by the onsite exchange coupling J, rather than by fine tuning of 𝜇 and 𝛼." (p. 9, Fig. 4f)

**Internal evidence.** Digitised Fig. 4f for J between 2 t and the axis end at 4 t: mu = 0 ranges 0.14-1.12 (0.14 at J = 3.9 t), mu = -2 0.42-0.82 (0.42 at 3.9 t), mu = -4 0.23-1.09, mu = -5 0.17-0.74; only mu = -1 rises almost steadily (0.61-0.99). The vector file also holds points at J of about 4.4 t, outside the plotted axis, where mu = 0, -1 and -2 are 0.94-0.99 but mu = -4 and -5 are 0.71-0.84. For alpha at mu = -1 (Fig. 4e) the ratio is 0.64-1.10 for J of 3-4 t, and 0.83-0.99 at 3.5-3.9 t.

**Literature.** No outside source needed: this is the paper's own figure.

**Alternatives.** The swings may be finite-size or sampling noise in a single-energy ratio; if so the figure does not establish a limit at all.

**Standard practice.** Convergence in system size, k-points and broadening (P-11).

**Authors' best reply.** A single-energy ratio is noisy, and some curves return to near 1 beyond the plotted range. That reply cannot cover mu = -5 (never above 0.74 in the figure) or show a limit from the figure as published.

**Strongest reading.** At mu = -1 t the ratio tends to about 1 for J of about 3.5 t and above, for the alpha values shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** Recompute Fig. 4f with converged sampling and averaged windows.
- **Summary:** Several mu curves in Fig. 4f do not approach 1 and swing between about 0.1 and 1.1.

### D-06: Superconductivity quenched in the model

**Claim (verbatim).** "Tight-binding calculations reveal that with increasing exchange coupling, the gap is progressively filled up and eventually superconductivity gets quenched." (Abstract; conclusions)

**Internal evidence.** The Hamiltonian (p. 7) has a constant pairing Delta = 0.02 t on every site; no self-consistency is described. The calculation therefore shows what exchange does to the spectrum, not whether pairing survives. Filling is near complete only for large J and depends on mu (D-03, D-05). The J values needed are about 100-150 times Delta.

**Literature.** Ref. [17] notes that magnetic moments suppress the self-consistent order parameter non-uniformly (C-001), which a fixed Delta cannot capture.

**Alternatives.** A single-layer model with moments on every pairing site is the strongest possible coupling geometry; a model with Ir layers between the Fe and the pairing region could keep a gap.

**Standard practice.** Self-consistent Delta or a stated reason for fixing it, convergence checks (P-11).

**Strongest reading.** In this fixed-Delta model, the spectral gap and coherence peaks are progressively destroyed as J grows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7 Hamiltonian; Fig. 4; C-001
- **Would settle it:** A self-consistent calculation on a multilayer geometry.
- **Summary:** The model shows gap filling in the DOS at large J for some parameters, with the pairing term held fixed.

### D-07: Exchange is the cause

**Claim (verbatim).** "we identify the strong direct exchange coupling as the main factor responsible for the quenching of superconductivity on the Fe islands." (p. 3; title; p. 9)

**Internal evidence.** The support is that a model containing exchange can fill the gap at large J, plus the argument that stray fields are too weak (D-08). No quantity fixes J for this interface, the authors state the calculation is not a fit, and no experiment varies the magnetism.

**Literature.** Strong gap filling by Shiba bands is reported for Fe monolayers directly on Nb(110) (C-006), which supports exchange as a candidate; here about 5 nm of Ir lies in between but the Fe touches the Ir.

**Alternatives.** (i) The tip mainly samples Fe-derived states that are weakly paired, whatever the pairing below; (ii) a metallic overlayer draining pairing without magnetism; (iii) disorder or intermixing from room-temperature deposition. None is excluded by a non-magnetic overlayer control or a structural analysis.

**Authors' best reply.** Stray fields are argued away, Fe in contact with Nb gives Shiba bands (C-006), and a single non-magnetic metal layer on a proximitized film would normally be expected to keep a gap (a general proximity-effect argument, not checked against a source here). This makes magnetism the likeliest cause; it does not measure the exchange strength or separate tip selectivity and disorder.

**Standard practice.** A non-magnetic monolayer control on the same Ir film, or a second magnetic state, or temperature dependence (P-3).

**Strongest reading.** Exchange coupling to the Fe moments is a likely contributor to the filled gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7-9; C-006
- **Would settle it:** Same measurement on a non-magnetic monolayer (for example a noble or 4d metal) on the same Ir/Nb film.
- **Summary:** Exchange is a plausible cause, but the alternatives are not separated by any measurement.

### D-08: Not a stray-field effect

**Check.** The estimate in B-04 (decay factor of order 1e-3 or smaller beyond 1 nm) supports this, although no number is given in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A compensated 1 nm texture has a negligible long-range stray field.

### D-09: Quenching unexpected

**Claim (verbatim).** "The complete quenching of superconductivity on a nano-skyrmion lattice is unexpected for an atomic magnetic layer on a superconducting surface. In previous studies of monolayer ferromagnetic or antiferromagnetic films on superconductors, superconducting gap features could often still be resolved" (p. 7)

**Check.** Ref. [45] (C-006) reports spectral weight throughout the gap on all three Fe/Nb(110) island types at the expense of the coherence peaks. Ref. [47] (C-007) finds CrBr2 insulating and weakly coupled; [11] has an oxide spacer (C-008); [13] is a metallic Mn layer on Nb with a nodal, gapless topological phase (C-009). Gap features are indeed often resolved, but strong filling by a metallic Fe layer is precedented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006, C-007
- **Would settle it:** Compare only directly coupled metallic layers.
- **Summary:** Some cited layers are decoupled or insulating, and Fe directly on Nb already shows weight throughout the gap with suppressed peaks.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
