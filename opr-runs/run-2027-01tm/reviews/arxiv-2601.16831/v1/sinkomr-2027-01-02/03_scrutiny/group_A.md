# Group A: Samples, structure and ambient-pressure properties

### A-01: EDX compositions

**Check.** Values are reported as a routine EDX result; no spectra, standards or number of spots are given, and the quoted (2) is a precision, not an EDX accuracy. Ge-site sums are 1.91, 1.77, 1.81 (P-1, P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Summary:** Routine EDX values; spectra and standards are not shown.

### A-02: Antisite defects

**Claim (verbatim).** "The deviation from ideal stoichiometry of 2 : 2 : 5 suggests that there are some GeBi antisite defects in this series of materials, consistent with previous study [60]." (Sec. III, p. 3)

**Internal evidence.** x = 0 has Ge 1.91 and Bi 2.11, cation sum 4.02; the Mn crystals have sums 3.95 and 3.98. An excess of Bi with a Ge-site deficit is what Bi-on-Ge antisites (Bi_Ge) would give. The sentence prints Ge_Bi, which in standard notation, and in ref. 60, is Ge on a Bi site: the opposite net substitution. Mixing in both directions is possible, but the deviation does not indicate Ge_Bi. EDX cannot show which site an atom occupies.

**Literature.** Qian et al. [C-001] report both Ge/Bi site mixing and large Ge vacancies (Ge1.59(3)Bi1.94(2)Te5 for their parent crystal). The paper cites the study for antisites only; the present compositions, with almost no cation deficit, differ from it.

**Alternatives.** Vacancies, a Ge-rich or Bi-rich second phase in the probed volume, or EDX quantification bias give similar deviations; none is excluded.

**Standard practice.** Refinement or WDS with standards (P-14). Not needed for the headline claims.

**Strongest reading.** The crystals are off stoichiometry with Bi in excess and Ge deficient; Bi-on-Ge antisites are a plausible reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-001
- **Would settle it:** Correct the notation to Bi_Ge; site-resolved refinement, or a composition measurement with standards (WDS) on these crystals.
- **Summary:** Excess Bi points to Bi on Ge sites, not Ge on Bi as printed; the cited study also found 11-20 % Ge vacancies.

### A-03: c-axis orientation

**Check.** Fig. 1b shows reflections (002)-(0015) with no unindexed peaks at the plotted scale; each is a Cu K-alpha doublet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Fig. 1b shows only (00l) reflections.

### A-04: c-axis values

**Check.** Bragg: d(009) = 1.5418/(2 sin(theta)) (the paper's wavelength), c = 9d. 2theta = 47.07, 47.32, 47.48 deg gives 17.37, 17.29, 17.23 Å (+-0.01), within 0.01 Å of the text. Qian et al. [C-001] report 17.352 to 17.223 Å over a similar doping range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-001
- **Summary:** Recomputed from the (009) positions: 17.37, 17.29, 17.23 Å.

### A-05: Ionic-size explanation

**Claim (verbatim).** "consistent with the smaller size of Mn ion than that of Ge ion" (Sec. III, p. 3)

**Internal evidence.** No ionic radii, bond lengths or reference are given. The c values themselves are sound (A-04).

**Literature.** No source was opened that settles the radii; the tables could not be reached in this run. From recollection only (unverified, and not used as a basis): Shannon six-coordinate radii are about 0.83 Å for high-spin Mn2+ and 0.73 Å for Ge2+, which is the opposite ordering. Qian et al. [C-001] report the same c contraction.

**Alternatives.** The contraction could also follow from a change in bond ionicity, the Ge lone pair, or the different cation deficiency (Ge-site sum 1.91 versus 1.77-1.81).

**Standard practice.** State the radii used and their source (P-13).

**Strongest reading.** c decreases with x; the reason is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, no radius or source given
- **Would settle it:** Quote tabulated radii for the coordination and charge states concerned, or compute the relaxed structure.
- **Summary:** No radius or source is given, and the size ordering needs checking.

### A-06: Structure type

**Claim (verbatim).** "crystallizes in a layered rhombohedral structure with space group P3m1 (No. 164)" (Sec. III, p. 3)

**Internal evidence.** Space group No. 164 has a primitive hexagonal lattice; the paper itself calls it "trigonal" two sentences later.

**Literature.** Qian et al. [C-001] describe the same nonuple-layer structure.

**Alternatives.** None: this is wording.

**Standard practice.** Correct the term.

**Strongest reading.** Layered trigonal structure, P-3m1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III; C-001
- **Would settle it:** Replace "rhombohedral" with "trigonal".
- **Summary:** P-3m1 is a trigonal primitive space group, not rhombohedral.

### A-07: AFM order with Mn

**Claim (verbatim).** "Doping Mn into Ge2Bi2Te5 introduces an antiferromagnetic order at ambient pressure" (Abstract)

**Internal evidence.** Fig. 1c shows maxima in chi_c near 6.4 K and 11.8 K with little ZFC-FC splitting, absent at x = 0.

**Literature.** Qian et al. [C-001] find A-type AFM by neutron diffraction at x = 0.47.

**Alternatives.** A spin glass would give history dependence, which is small here; a minority magnetic phase would not give a sharp cusp of this size in both crystals.

**Standard practice.** H parallel ab data and heat capacity would strengthen it (optional, P-4).

**Strongest reading.** AFM order at ambient pressure in the Mn-doped crystals.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; C-001
- **Summary:** Susceptibility cusps at x = 0.25 and 0.49, agreeing with neutron work on this series.

### A-08: TN values

**Claim (verbatim).** "The Néel temperature TN increases gradually from 6.0 K to 11.8 K when the x increases from 0.25 to 0.49, in agreement with the results in the literature [60]." (Sec. III, p. 3)

**Internal evidence.** Fig. 1c maxima: 6.4 +- 0.2 K and 11.8 +- 0.3 K. The text gives 6.0 and 11.8 K, Fig. 4 plots 6.0 and 11.0 K. A derivative criterion could explain 6.0 K but none is stated.

**Literature.** Qian et al. [C-001]: 6.0 K at x = 0.33 and 10.8 K at x = 0.47, so agreement is approximate and at different x.

**Alternatives.** None needed.

**Standard practice.** State the criterion and uncertainty (P-2).

**Strongest reading.** TN rises from about 6 K to about 11-12 K with x.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c; paper: Fig. 4; C-001
- **Would settle it:** State the TN criterion and reconcile Fig. 4 with the text.
- **Summary:** Trend holds; Fig. 4 plots 11.0 K for x = 0.49 and no TN criterion is given.

### A-09: Metallic behaviour

**Check.** Figs. 3a,c show rho falling from 300 K in the low-pressure curves, with low-temperature upturns in the Mn crystals (x = 0.25 minimum near 17 K in Fig. 1d). Full-range ambient data are in Fig. S1b, not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 3a, 3c
- **Summary:** Metallic overall, with low-temperature upturns that "in general" allows for.

### A-10: Kinks near TN

**Check.** Fig. 1d shows a shoulder near 6-7 K (x = 0.25) and a kink near 13 K (x = 0.49). Qian et al. [C-001] report the same kind of drop and reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-001
- **Summary:** Features near 6-7 K and 13 K match the susceptibility transitions.

### A-11: Paramagnetic parent

**Claim (verbatim).** "For Ge2Bi2Te5, which is paramagnetic at ambient pressure" (Sec. III, p. 4)

**Internal evidence.** chi_c of x = 0 is positive, about 2.4e-3 falling to 1e-3 emu/mol/Oe (read from the x20 curve), and rises on cooling.

**Literature.** No source opened for the expected susceptibility.

**Alternatives.** A dilute magnetic impurity (possibly Mn carry-over), holder background or a units error could give this; a closed-shell semiconductor with few carriers would be expected to be weakly diamagnetic (recollection, unverified).

**Standard practice.** Background-subtracted M(H) (P-12). It matters because x = 0 is the non-magnetic reference.

**Strongest reading.** No magnetic order in the parent down to about 2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** Curie-Weiss fit and field-dependent magnetization of the parent crystal, with the holder background.
- **Summary:** The measured chi is positive with a low-temperature upturn; its origin is not analysed.

### A-12: TI status

**Claim (verbatim).** "Theoretical predicts that Ge2Bi2Te5 is TI with a single Dirac cone [45], which has been confirmed experimentally by our recent work [59]." (Sec. I, p. 1)

**Internal evidence.** Not tested in this paper.

**Literature.** Kim et al. [C-006] find Ge2Bi2Te5 a topological insulator with a Dirac cone. Tian et al. [C-007] report ARPES and calculations, with the Dirac point 290 meV above EF.

**Alternatives.** The crystals are hole-doped metals, so the surface state is not at EF.

**Standard practice.** Nothing further for a citation.

**Strongest reading.** Ge2Bi2Te5 has a topologically non-trivial band structure at ambient pressure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Summary:** Both references report what they are cited for; ref. 59 is an unreviewed preprint.

## Group A summary

- Verdicts: 7 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07, A-12
- Registry changes made in this phase: none
