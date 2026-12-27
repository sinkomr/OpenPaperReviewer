# Group A: Sample, interface superconductivity and moiré

### A-01: Growth and layer structure

**Check.** Fig. 1D-E show an atomically resolved, Te-terminated hexagonal surface with a moiré period of about 3 nm, which fits a thin Bi2Te3 film on FeTe. The numbers "20 unit cell" and "1QL" are stated, not shown: no cross-section, step-height histogram or diffraction is in the main text, the Methods section the text points to is absent, and Fig. S3A is not supplied. The topography does not by itself distinguish 1QL from thicker islands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D-E, p. 3 ("see details in Methods"; no Methods section)
- **Would settle it:** a step-height measurement of island thickness (STM or STEM cross-section) and the growth recipe.
- **Summary:** A moiré-patterned Bi2Te3 surface is shown; 1QL and 20 UC rest on unseen Methods and supplementary data.

### A-02: Neither constituent superconducting alone

**Check.** The statement is imported from refs 31-33; refs 31 (He et al.) and 32 (Qin et al.) were not opened [C-019, C-020, unverified]. Yi et al. open with "a non-superconducting antiferromagnet (FeTe) is interfaced with a topological insulator" [C-004], so the statement matches the literature on this heterostructure family. Yan et al. [C-003] report that FeTe is superconducting once interstitial Fe is removed ("stoichiometric FeTe is inherently a superconductor"), so "FeTe is not superconducting" holds for the Fe-rich as-grown films this paper calls Fe1+yTe, not for FeTe in general. The bare-FeTe spectrum (Fig. S3D) is not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with ref 33 and with Yan et al. for as-grown FeTe; refs 31, 32 unopened; own bare-FeTe spectrum not seen.

### A-03: Superconductivity confined to the covered regions

**Check.** The evidence is a line profile across an island edge and spectra on bare FeTe in Fig. S3D-F, which were not supplied. Fig. 3A shows a vortex pattern only inside the dashed island boundary, which agrees but is not a spectroscopic test of the surrounding FeTe. The claim underlies "number tuned by island size" (D-02).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3A; Figs. S3D-F not supplied
- **Would settle it:** Fig. S3D-F, or spectra across the island edge at the vortex field.
- **Summary:** The spectroscopic evidence is in supplementary figures that were not supplied; Fig. 3A is only consistent.

### A-04: Gap and dip energies

**Check.** Values with no uncertainties come from a Dynes fit in Fig. S3B (not supplied). Reading the 0 T spectrum in Fig. 2I (red, 300 dpi crop, +/-0.1 meV): the dip minima are at -4.4 and +4.4 meV, matching "4.4 meV"; the outer coherence peak is at about -3.1 meV (positive side about +2.9), matching 2.92; the inner peak is at about -2.2 meV, 0.35 +/- 0.1 meV above the quoted 1.85 meV. Fig. 1I gives an "inner gap" of 1.55-1.85 meV along one line, so 2.2 meV in Fig. 2I lies outside it. The two spectra may differ in position and temperature (1.6 K and 0.4 K are both mentioned), which the paper does not say.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2I (red curve), Fig. 1I, p. 4
- **Would settle it:** the fit in Fig. S3B with uncertainties, and the position and temperature of each spectrum.
- **Summary:** Outer peak and dip agree with Fig. 2I; the inner peak reads about 0.35 meV higher there than the quoted 1.85 meV; no uncertainties.

### A-05: Gap modulation follows the moiré period

**Claim (verbatim).** "the superconducting gap size and the amplitude of coherent peaks along the moiré direction exhibit clear modulations with same period of moiré pattern" (p. 4)

**Internal evidence.** Fig. 1H-I: along a 12.5 nm line the extracted inner gap (axis "Gap size (mV)") scatters between 1.55 and 1.85 meV; the sine fit runs from about 1.57 to 1.78 (peak-to-peak 0.2 +/- 0.05 meV, about 12% of the gap); fit maxima near 0.8, 4, 7.2, 10.2 nm, a spacing of 3.1 +/- 0.2 nm against the quoted 2.9 nm, about four periods. The topographic moiré cell in Fig. 1D-E is consistent. The amplitude of the coherence peaks is visible in Fig. 1H as brightness changes but not quantified.

**Literature.** Ref 41 (Wang et al. 2026) is cited as "previous work"; not opened.

**Alternatives.** A set-point effect (the constant-current set point at 10 mV changes with the local density of states) and tip-height or drift artefacts could modulate extracted peak energies at the lattice-related period; no spectra at fixed height are shown. One line cut at one location is shown. A real moiré dependence of tunnelling matrix elements would also give a periodic apparent gap.

**Standard practice.** Several line cuts and positions, the gap map, and a control for the set point (P-30). Not shown, but the observation as stated (a periodic variation of the extracted gap) is what the figure shows.

**Strongest reading.** One line cut shows a gap that varies by about 12% with a period near the moiré period.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1H-I
- **Summary:** One line cut shows the inner gap varying by about 12% with a 3 nm period matching the moiré cell; location count is one.

### A-06: The moiré "imprints" modulation on two gaps

**Check.** Only the inner gap is analysed (Fig. 1I). The outer gap (2.92 meV) is not tracked. Causation by the moiré potential is inferred from the matching period; the cited refs 38-40 concern other moiré systems. The sentence "imprints a periodic modulation on two distinct superconducting gaps" is therefore narrower: the inner gap modulates with the moiré period.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1H-I
- **Would settle it:** the outer-gap energy tracked along the same line, and a second location.
- **Summary:** Only the inner gap is tracked; "two gaps" and a causal "induces" go beyond Fig. 1I.

### A-07: "Stoichiometric" interface

**Claim (verbatim).** "Here we realize a stoichiometric moiré superconducting interface by growing high-quality one quintuple layer (1QL) Bi2Te3/FeTe heterostructure using molecular beam epitaxy" (p. 3)

**Internal evidence.** No composition, defect density or interstitial-Fe measurement is given. The paper's own topology argument calls the film "as-grown Fe1+yTe" (p. 6, Fig. S6) and says the Bi2Te3 growth "may produce an effect analogous to Te annealing" (p. 6), which is a hypothesis. Those two statements do not agree with the plain meaning of "stoichiometric" for FeTe (Fe:Te = 1:1 without interstitial Fe). In the narrower sense of "non-alloyed" (two binary compounds, not Fe(Te,Se)) the word holds, but then it is a property of the material family, not a result of this work.

**Literature.** Yan et al. [C-003] show that interstitial Fe disrupts "the ideal 1:1 stoichiometry" in as-grown FeTe, that Te annealing removes it, and that the resulting stoichiometric FeTe films are superconducting with Tc about 13.5 K; the same paper notes that superconductivity appears when FeTe is interfaced with Te-based compounds and suggests a Te-rich atmosphere "may play a crucial role". So the Te-rich growth mechanism is plausible, but Yan et al. do not measure this heterostructure.

**Alternatives.** FeTe in the heterostructure remains Fe-rich (interstitial Fe present) and the superconductivity and vortex states arise from a different state; nothing in the paper excludes this.

**Standard practice.** STM/STS of the FeTe surface before capping or interstitial-Fe counts, EDX/XPS, or spin-polarised STM as in Yan et al. (P-29).

**Strongest reading.** A non-alloyed Bi2Te3/FeTe heterostructure with moiré modulation; the interstitial-Fe-free (stoichiometric) character of the FeTe layer is a plausible, untested hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6 ("as-grown Fe1+yTe", "may produce an effect analogous to Te annealing"); C-003
- **Would settle it:** an interstitial-Fe count (STM of the FeTe layer under the island or a Te-annealed reference) and a composition measurement.
- **Summary:** "Stoichiometric" is asserted in title-level claims but not measured; the paper's own text calls the film Fe1+yTe and the Te-annealing effect a hypothesis.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-01, D-02), A-05, A-07 (D-03, E-05, F-01)
- Registry changes made in this phase: none
