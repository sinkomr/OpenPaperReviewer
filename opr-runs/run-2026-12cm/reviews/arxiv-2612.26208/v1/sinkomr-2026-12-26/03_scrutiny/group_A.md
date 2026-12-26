# Phase 3: Group A, Motivation and prior work

### A-01: Aperture size needed near Tλ

**Claim (verbatim).** "Observation of Josephson oscillations near the λ-transition temperature in superfluid 4He requires aperture sizes comparable to the helium healing length of the order of several nm." (Abstract)

**Internal evidence.** The paper's own formula ξ = 0.3 nm (1 − T/Tλ)^−0.67 gives about 52 nm at Tλ − T = 1 mK (t = 4.6e-4), not several nm. Page 3 itself gives 0.3 to 70 nm.

**Literature.** Hoskinson et al. report the Josephson regime at Tλ − T = 0.8 mK with 38 ± 9 nm apertures [C-022].

**Alternatives.** 'Several nm' would apply far from Tλ, which is not 'near the λ-transition'.

**Standard practice.** Not needed beyond internal consistency (P-10).

**Strongest reading.** Apertures must be comparable to ξ; near Tλ that is tens of nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I B, healing-length formula; C-022
- **Would settle it:** State the temperature window meant.
- **Summary:** ξ diverges at Tλ; Josephson behaviour was seen with 38 nm apertures.

### A-02: Healing-length formula

**Claim (verbatim).** "The healing length of superfluid 4He is given by ξ = 0.3 nm/(1 − T /Tλ )0.67 , where Tλ = 2.1768 K denotes the superfluid transition temperature18 ." (Sec. I B, p.2)

**Internal evidence.** Stated without derivation.

**Literature.** The abstract of Henkel, Smith and Reppy gives ξs = ξs,0 (1 − T/Tλ)^−ν with ν = 0.67 ± 0.04 and ξs,0 = 4.0 ± 0.5 Å [C-018]. Hoskinson et al. use 0.34 nm [C-022].

**Alternatives.** The 0.3 nm may be a rounded 0.34 nm from later Berkeley work.

**Standard practice.** A constant taken by citation should match the cited source.

**Strongest reading.** The power law with exponent 0.67 and a prefactor of 0.3 to 0.4 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-018; C-022
- **Would settle it:** Cite the source of the prefactor used.
- **Summary:** Exponent matches; the cited paper gives a 0.40 ± 0.05 nm prefactor, not 0.3 nm.

### A-03: Coupling regimes

**Check.** Hoskinson et al. show a linear (phase-slip) current-phase relation at ξ/d = 0.4 and a near-sinusoidal one at ξ/d = 1.8 [C-022].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-022
- **Summary:** Matches the current-phase relations measured by Hoskinson et al.

### A-04: Temperature stability requirement

**Claim (verbatim).** "observing Josephson oscillations in superfluid helium through apertures of approximately 50 nm remains difficult. It requires sub-microkelvin temperature stability below the λ -transition19,32 ." (Sec. I B, p.3)

**Internal evidence.** No estimate is given.

**Literature.** Hoskinson et al. stabilised to ±50 nK [C-022, C-032]; that shows what was used, not what is needed. Sukhatme et al. [C-019] could not be opened.

**Alternatives.** At Tλ − T ≈ 1 mK a 1 % change in ξ corresponds to about 15 µK (dξ/ξ = 0.67 dT/(Tλ − T)), so a much looser stability might suffice.

**Standard practice.** A stated requirement normally comes with its error budget.

**Strongest reading.** Such experiments have been run with sub-µK stability.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-022; C-032
- **Would settle it:** A sensitivity estimate of ξ/d against temperature.
- **Summary:** Cited groups used about 50 nK stability, but that it is required was not shown in what was opened.

### A-05: Sato et al. array

**Check.** Confirmed in the preprint of Ref. 25 [C-025].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-025
- **Summary:** The source states N = 4225, about 30 nm diameter, 50 nm film.

### A-06: Sato et al. mass-flow amplitude

**Claim (verbatim).** "Mass-flow amplitudes reaching approximately 10−10 kg/s during phase slips were observed at selected oscillation frequencies." (Sec. I B, p.3)

**Internal evidence.** Stated by citation only.

**Literature.** Figure 2 of the preprint plots measured I_slip from about 4 to 14 nanograms per second, i.e. at most 1.4e-11 kg/s. The calculated fully synchronous value reaches about 4.4e-11 kg/s [C-025].

**Alternatives.** The published version was not opened; a change of one order of magnitude there is unlikely.

**Standard practice.** Recomputed: 14 ng/s = 14e-12 kg/s.

**Strongest reading.** Mass-current amplitudes of order 1e-11 kg/s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-025
- **Would settle it:** Correct to about 1e-11 kg/s, or point to the figure that shows 1e-10.
- **Summary:** Source Fig. 2 shows measured slip amplitudes of about 4 to 14 ng/s, near 1e-11 kg/s.

### A-07: Varoquaux deflections

**Claim (verbatim).** "superfluid mass flow can induce deflections of approximately 1 nm in a 7.5 µm-thick aluminized Kapton membrane." (Sec. I B, p.3)

**Internal evidence.** Citation only.

**Literature.** Only the one-sentence abstract of Ref. 23 was reachable [C-023].

**Alternatives.** None testable.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-023
- **Would settle it:** The source's diaphragm description.
- **Summary:** Full text of the source was not available.

### A-08: Zhao et al. observations

**Claim (verbatim).** "Zhao et al.26 investigated aperture arrays and reported Josephson oscillations at frequencies around 200 Hz, accompanied by membrane deflections of up to approximately 3 nm" (Sec. I B, p.3)

**Internal evidence.** Table I also lists Ref. 26 as a device.

**Literature.** The abstract says a mathematical model of a superfluid interference gyroscope is established and the Josephson frequency is numerically analysed [C-026]. It mentions no experiment. The full text was not reached, so whether it contains measurements, and the values 200 Hz and 3 nm, are unchecked.

**Alternatives.** The full text could include measurements that the abstract omits, and 'reported' can cover computed values.

**Standard practice.** Simulated and measured values should be told apart.

**Strongest reading.** Ref. 26 modelled such a device; the paper's 'reported' does not say whether the values were measured.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-026
- **Would settle it:** The full text of Ref. 26.
- **Summary:** The abstract describes a model and numerical analysis; the full text, with the quoted 200 Hz and 3 nm, was not reached.

### A-09: Patterson et al. pores

**Check.** Confirmed from the abstract [C-012], which also reports near-conical holes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-012
- **Summary:** The abstract states reproducible exit-side diameters of 18 to 100 nm.

### A-10: Fürjes grounding

**Check.** Confirmed in the open full text [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-011
- **Summary:** The source reports variation reduced to about 5 nm (5–8 %).

### A-11: Rola stirring ratios

**Claim (verbatim).** "at 80 ◦ C, the reported ratio R(100) /R(110) was 1.817 without stirring and 1.305 with stirring." (Sec. I A, p.2)

**Internal evidence.** Background value.

**Literature.** Not opened [C-008].

**Alternatives.** None testable.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** The source's table.
- **Summary:** The source could not be opened.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
