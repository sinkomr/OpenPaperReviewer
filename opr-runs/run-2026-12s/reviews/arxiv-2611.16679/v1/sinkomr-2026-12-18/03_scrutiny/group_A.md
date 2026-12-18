# Group A: Samples, spectra and defects

Citation ids used in Phase 3 (full records in Phase 4 and `citations.json`): C-001 Balatsky et al. (arXiv:cond-mat/0411318); C-002 Chi et al. (arXiv:1710.09089); C-003 Chi et al. (arXiv:1710.09088); C-004 Li et al. (arXiv:1108.0069); C-005 Fan et al. (arXiv:1504.02185); C-006 Liu et al. (arXiv:1712.06724); C-007 Huang et al. (arXiv:1606.07057); C-008 Chen et al. (arXiv:1810.06414); C-009 Ge et al. (arXiv:1903.07670); C-010 Gu et al. (arXiv:1803.10708); C-011 Liu et al., PRL 123, 036801 (ref. 22, not opened); C-012 Chi et al., PRB 94, 134515 (ref. 33, not opened); C-013 Yang et al., Nat. Commun. 10 (ref. 28, not opened).

### A-01: Gap values

**Check.** Fig. 1a inset labels Δ1 and Δ2 on one spectrum. The Gaussian-fit histogram that gives 11.1 ± 0.1 and 17.5 ± 0.1 meV is in S1 (missing). The ±0.1 meV is a fit uncertainty on the mean of a histogram; the spread of the gap across the film, which the text says "exhibit[s] spatial variations", is not stated in the main text. Away-from-defect spectra in Fig. 1e-f show inner features near ±10-11 meV and outer features near ±15 meV (read off the plot, ±1.5 meV), so the quoted Δ2 = 17.5 meV is at the upper end of what these spectra show, within the stated variation. The values are comparable with those in ref. 21 (inner ±10 meV, outer ±16 meV) [C-006].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a inset, Fig. 1e-f; C-006
- **Would settle it:** the S1 histogram with its width and the number of spectra
- **Summary:** The fitted gap values rest on a supplementary histogram that was not available; the values look plausible.

### A-02: T_c from ARPES

**Check.** The 60 K value is attributed to the authors' ARPES in ref. 28 (not opened, C-013); no T_c measurement of the films studied here is shown. The STM gaps in Fig. 1a-e show a superconducting state, but not its transition temperature. The comparison with 65 K (ref. 10) is a citation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4, no data shown
- **Would settle it:** the ARPES or STM temperature series for the films used here
- **Summary:** T_c is imported from another paper that was not opened; nothing in this paper measures it.

### A-03: Preparation

**Check.** The capping, transfer and two-step anneal are described with temperatures, times and air exposure. The route (Se capping, anneal to remove Se, then 460-480 °C to reach superconductivity) is the route stated for obtaining the gap spectrum of Fig. 1a inset, and the spectra show a double-gap structure typical of the system (compare C-006 Fig. 1). Sample-to-figure mapping and number of films are not stated (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The preparation is described in enough detail and the resulting spectra are superconducting.

### A-04: Defect densities

**Check.** Fig. 1b shows a high-density region. Scale bar 6.0 nm is about 50 px wide in a panel about 248 px wide, so the field is about 30 nm square (about 900 nm²); 1.5 × 10^13 cm^-2 = 0.15 nm^-2 gives about 130 defects, and Fig. 1b shows on the order of 100 bright spots (counted by eye, ±30%). The as-grown value 5.0 × 10^11 cm^-2 and the preparation dependence are in S2 (missing).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; S2 not available
- **Would settle it:** S2 with image sizes and defect counts
- **Summary:** The high density is plausible from Fig. 1b; the comparison with as-grown films is in missing material.

### A-05: Defect types and site

**Check.** Fig. 1c-d show dumbbells whose centres lie between two top-layer Se atoms, as in ref. 29 (C-007: dumbbell with Fe-site centre) and ref. 21 (C-006: "the center located at the Fe site beneath the top Se layer"). The 90% share and the five types are in S3 (counts not given in the main text).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c-d; C-006; C-007
- **Would settle it:** the counts per type from S3
- **Summary:** The dumbbell appearance and Fe-site centre are shown and agree with earlier work; the 90% share is not shown here.

### A-06: Type A is an Fe vacancy

**Strongest reading.** The STM appearance of type A is the dumbbell that ref. 29 assigned to an Fe vacancy by DFT [C-007]. Whether the DFT in S4 reproduces the images, and the bound state, cannot be judged.

**Check.** The only evidence is S4 (missing). The cited literature disagrees about which dumbbell is which. Ref. 21 (opened) reports that the dumbbell it assigns to Fe vacancy shows enhanced coherence peaks and "the zero bias conductance (ZBC) remains at zero", disappears on annealing at 450-480 °C, and that the dumbbell with "an in-gap bound state ... 3 meV below Fermi level" survives that anneal and is assigned to the Se_Fe antisite [C-006]. In this paper type A has an in-gap state at −2.7 meV and the films were annealed at 460-480 °C (p. 11), while type B (Fig. 1d labelled Se_Fe) has a state at −8.3 meV near the inner coherence peak. By ref. 21's spectra and annealing behaviour the assignment of A and B could be the other way round. The paper itself says the assignment is "still under debate". The abstract says "Fe-vacancy defects".

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4, S4 not available; C-006
- **Would settle it:** S4, with the DFT bound-state spectrum and local moment for V_Fe and Se_Fe on the film
- **Summary:** The assignment rests on missing S4, and ref. 21 assigns the dumbbell with an in-gap state to Se_Fe; the conclusions do not need the assignment.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06 (defect identity)
- Registry changes made in this phase: none
