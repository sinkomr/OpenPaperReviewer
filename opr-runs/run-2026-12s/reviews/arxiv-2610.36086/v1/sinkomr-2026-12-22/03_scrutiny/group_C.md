# Group C: Scope and interpretation

### C-01: Snapshot limitation

**Check.** Trajectories are built from saved files only, so unsaved views are absent. The stated selection bias toward saved areas follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from using only saved files.

### C-02: Lens parameters absent

**Check.** A.4 shows empty focus, defocus, lens-current and stigmation fields; the stated limit on alignment tasks follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The example entry has empty lens, focus and stigmator fields.

### C-03: Context for choosing SI

**Claim (verbatim).** "These trajectories contain the context for choosing to acquire an SI in a particular area and the settings used for acquisition." (Sec. 4)

**Internal evidence.** The limitations in Sec. 3 say live search scans and operator inputs are missing and lens parameters absent; A.4 has no dwell time or camera length. The conclusion restates the claim without these limits. No example analysis or model shows that the preceding frames determine the SI choice.

**Literature.** Not applicable.

**Alternatives.** The choice may rest on live views, the sample owner's question or prior knowledge, none recorded.

**Standard practice.** A baseline showing the trajectory carries predictive information (P-5, P-8).

**Strongest reading.** Trajectories record the saved images that preceded each SI and whatever settings the files hold. The authors could answer that Sec. 1 calls the trajectories "partial" and Sec. 3 states what they miss. The Sec. 4 sentence drops that qualification and says they contain the context for the choice, so the conclusion goes beyond the stated limitation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3 limitations; A.4
- **Would settle it:** A baseline that predicts SI location or settings from the preceding frames better than chance.
- **Summary:** Trajectories hold only saved frames and incomplete settings; no test shows SI choices can be predicted from them.

### C-04: Only feasible route

**Claim (verbatim).** "reconstructing partial trajectories from these datasets is the only feasible way of building a large trajectory corpus in the near term" (Sec. 1)

**Internal evidence.** The reason offered is expensive time on few instruments. No estimate compares prospective logging of live sessions, which instrument programming interfaces could allow.

**Literature.** Not examined beyond the paper's own references.

**Alternatives.** Prospective logging during routine use; pooling across facilities.

**Standard practice.** A cost or yield comparison.

**Strongest reading.** Mining archives is a cheap, immediately available route.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1
- **Would settle it:** An estimate of trajectory yield from prospective logging against archive mining.
- **Summary:** Cost of instrument time is given as the reason; other routes are not examined.

### C-05: Coverage conclusion

**Check.** Magnification, session length and energy loss span orders of magnitude in Fig. 2, and about 50 elements appear in Fig. A.2, unevenly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2 and Fig. A.2 show broad ranges, with catalyst elements dominating.

### C-06: Figure 1 analysis example

**Check.** Fig. 1 shows Cu and Pt maps and spectra. No Cu edge analysis or composition is shown, and the "Electronic Structure" panel is an illustration of atomic orbitals credited to Wikimedia.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** The Cu L-edge with reference spectra and the quantified composition.
- **Summary:** Maps are shown, but no oxidation-state analysis or composition estimate; the orbital graphic is not data.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
