# Group B: Identification of vortices and strings

### B-01: 3D phase reconstruction

**Claim (verbatim).** "we demonstrate the utility of Bragg Coherent Diffractive Imaging (BCDI) to reconstruct the three-dimensional internal phase distribution of DyInO3 microparticles" (Abstract)

**Internal evidence.** Complex-valued 3D reconstructions of four particles are shown, with PRTF curves and reciprocal-space comparisons. The phase maps vary strongly and wrap many times.

**Literature.** BCDI reconstruction of hexagonal manganite nanocrystals has been reported [C-002].

**Alternatives.** The reliability of fine phase detail is a separate question (B-04).

**Standard practice.** Independent-start reproducibility of the phase field would normally be shown for such strongly wrapped phases (P-10); only the PRTF is given.

**Strongest reading.** BCDI yields a 3D phase field and morphology for these particles.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; Supplementary Figs. S.12, S.13
- **Summary:** 3D phase fields were reconstructed; fine-scale reliability is judged separately.

### B-02: Visualisation of topological strings

**Claim (verbatim).** "providing a direct volumetric visualisation of one-dimensional topologically protected strings" (Abstract; title)

**Internal evidence.** The strings meant are the vortex lines of the trimerisation domain network (Fig. 1b; p.3). The measured reflection is (112) of the trimerised cell (p.16; d = 2.804 Å reproduces |Q| and 2θ). For (112), h − k = 0, so the translations that relate the three trimerisation antiphase domains give Q·t = 2π×integer: their structure factors are identical. A structure-factor calculation for this review with the P63cm positions of [C-001] gives, over the six domain states, only two phases, 0.009 rad apart (0.937 and 0.946 rad), for (112); for the superlattice reflection (212) it gives six distinct phases. So a six-state vortex cannot produce a 2π phase winding at (112).

**Literature.** In the BCDI study the paper cites, domain contrast in YMnO3 appeared in (212) and was absent in the (110) and (111) maps (both h = k) [C-002].

**Alternatives.** The windings seen may be dislocations (b a parent-lattice vector gives Q·b = 2π×integer), which form 3D lines and appear as phase vortices [C-004], or phase-retrieval artefacts [C-005], which nothing shown excludes. Grinding in a mortar (p.15) is a plausible source of dislocations. An author might reply that the cores are partial dislocations tied to the domain network; that would be imaging a displacement field, not the six domain states, and the paper shows no such tie.

**Standard practice.** A superlattice reflection (h − k ≠ 3n), or two or more reflections, and reproducibility tests (P-8 to P-10).

**Strongest reading.** The reconstructions contain line-like phase singularities; they are not shown to be, and at (112) cannot be imaged as, the ferroelectric vortex strings.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Methods, p.16, reflection (112); Fig. 1b; C-001; C-002
- **Would settle it:** BCDI on a superlattice reflection such as (212) of the same particle, with the singularities compared against those at (112).
- **Summary:** At (112) the six domain states give essentially no phase contrast, so the windings cannot be the ferroelectric vortex strings.

### B-03: Winding as six-state cycling

**Claim (verbatim).** "The 2π winding of the reconstructed phase represents the system cycling through the six degenerate structural trimerisation states, identifying the singular space where these domains meet as topological strings." (Sec. 2, p.5)

**Internal evidence.** The reconstructed phase is Q·u (p.3), a projection of atomic displacement. Fig. 1b's Φ is the phase of the trimerisation order parameter. The text equates the two without a derivation. A 2π change of Q·u at (112) is a displacement of 2.80 Å along Q; the Dy buckling that separates the states is below about 0.4 Å (from z = 0.595 and 0.565 in [C-001], c = 12.3 Å). The domain-state calculation under B-02 gives no 2π progression at (112).

**Literature.** [C-002] assigns domains by structure-factor phase steps at (212), not by a winding equal to Φ.

**Alternatives.** A dislocation or artefact vortex gives 2π winding without any domain states [C-004].

**Standard practice.** Simulate the BCDI phase of a six-domain vortex at the measured reflection (P-8).

**Strongest reading.** None beyond the existence of phase windings.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2, p.3 and p.5; Methods, p.16–18; C-001; C-002
- **Would settle it:** Forward-simulate a trimerisation vortex at (112) and compare.
- **Summary:** The BCDI phase Q·u is not the order-parameter phase; at (112) it does not cycle with the six states.

### B-04: All windings are strings

**Claim (verbatim).** "All the observed phase windings in each slicing plane, including the ones from the other crystals, are generated by the topological strings." (Sec. 2, p.7)

**Internal evidence.** Windings are visible. In S.6–S.9 many circled cores lie at or near the particle edge, where amplitude is low and phase least constrained. The supplement itself notes that some circles could be points on a wrapping line (S3).

**Literature.** Dislocations give the same phase-vortex signature [C-004].

**Alternatives.** Dislocations, stagnation artefacts [C-005], noise in weak-amplitude voxels and colour-map interpolation at ±π (S1) are not excluded for any core.

**Standard practice.** No amplitude-at-core analysis, no second reflection, no core-by-core reproducibility test (P-9, P-10). The PRTF over 10 starts (p.17; S5) is shell-averaged and does not show that a given core recurs.

**Strongest reading.** Some phase singularities exist in the reconstructions; their origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2, p.7; Supplementary S3, Figs. S.6–S.9; C-004
- **Would settle it:** Amplitude profiles at the cores plus recurrence of each line in independent reconstructions.
- **Summary:** No test separates trimerisation vortices from dislocations or reconstruction artefacts.

### B-05: Two vortices of opposite sense

**Claim (verbatim).** "The two vortices’ cores are separated by approximately 130 nm in the cross-section plane and their windings are opposite to one another." (Sec. 2, p.7; Fig. 3s,v)

**Internal evidence.** Cuts b–r show a full colour cycle around Vortex 1, near the particle surface. Vortex 2 (v–x) sits next to a wrap line and is less clear. The separation exceeds the 30.8 nm resolution of Crystal A.

**Alternatives.** An artefact pair of opposite sense would look the same.

**Standard practice.** Phase shown with amplitude and a circulation integral would settle sense (P-10).

**Strongest reading.** Phase windings of apparently opposite sense are seen at two points in Crystal A.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b–x
- **Would settle it:** Compute the phase circulation on closed loops around both cores in independent reconstructions.
- **Summary:** Windings are visible, clearly for one core; reproducibility and circulation are not shown.

### B-06: Core localisation precision

**Claim (verbatim).** "The vortices’ cores’ locations are determined with a precision of up to 1.47±0.60 nm." (Sec. 2, p.7; Methods, p.18)

**Internal evidence.** The figure is the scatter of manually picked points reduced by averaging; how it was computed is not given. It measures picking repeatability on one reconstruction. The stated voxel step is 5.8–14.5 nm. The analogy with super-resolution centroiding assumes a known point-spread function and an isolated emitter, neither established.

**Alternatives.** Systematic error from phase retrieval, support and colour mapping is not included.

**Standard practice.** Spread of core position across independent reconstructions (P-10).

**Strongest reading.** The hand-picked centroid of one core can be repeated to a few nm (not shown).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p.18
- **Would settle it:** Core positions from independent reconstructions and independent pickers.
- **Summary:** Picking scatter is not the positional accuracy of a phase singularity.

### B-07: Core counts

**Claim (verbatim).** "this manual tracing procedure has identified at least 387, 113, 76, and 276 vortex cores for Crystals A, B, C, and D, respectively" (Methods, p.18)

**Internal evidence.** No list of coordinates, per-slice images or counts per sweep direction are supplied, so the numbers cannot be checked.

**Standard practice.** A coordinate table or deposit would normally accompany manual counts (P-1).

**Strongest reading.** Counts are as reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p.18
- **Would settle it:** Deposit the picked coordinates and the reconstructed volumes.
- **Summary:** The underlying coordinates are not available.

### B-08: Winding and reconnection in four crystals

**Claim (verbatim).** "Our results reveal the winding direction of isolated and looped strings that reconnect within the volumes of four crystals." (Abstract)

**Internal evidence.** Sense of rotation is discussed for two cores each in A and B and marked in Fig. 3. No winding directions are tabulated or shown per string for C or D. Reconnection is illustrated mainly by the hand-drawn loop in Fig. 3y. Short loops are also mentioned for Crystal B (p.7–8; S.8 caption), and D's parallel strings are said to share one sense (p.14), without per-line data.

**Alternatives.** As for B-04.

**Standard practice.** A table of charge per string and checks of charge conservation at junctions (P-5).

**Strongest reading.** Winding sense is indicated at a few cores, and one loop is drawn in Crystal A.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Fig. 3; Supplementary Figs. S.2–S.4
- **Would settle it:** Charge of every traced line in all four crystals.
- **Summary:** Senses are shown at only a few cores; reconnection rests mainly on drawn or briefly mentioned loops.

### B-09: Loop and counter-winding

**Claim (verbatim).** "Specifically, the segment of the string that returns through the slabs corresponds to the vortices that necessarily wind in the opposite direction to the initial core." (Discussion, p.14; Fig. 3y)

**Internal evidence.** The geometric statement is correct: a line of fixed charge that turns back crosses a plane with opposite apparent sense. That the two cores belong to one line rests on a smooth rod drawn across slabs 600 nm apart in the display, extending outside the particle; the intervening data are not shown.

**Alternatives.** Two separate defects of opposite sense would give the same two slices.

**Standard practice.** Show the continuous core trajectory through every intermediate slice.

**Strongest reading.** If the cores are one line, they must appear with opposite sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3y
- **Would settle it:** A contiguous slice series following the loop.
- **Summary:** The geometry is right; the connection itself is drawn rather than shown.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
