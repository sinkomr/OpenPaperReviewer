# Group B: Techniques and pristine state

### B-01: NDP capability

**Check.** The capture reaction is nuclear, so its yield does not depend on chemical state. The abstracts of [8] and [11] [C-008, C-011] and the text of [9] [C-009] use NDP for Li profiles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established property of the 6Li(n,alpha) reaction; consistent with the abstracts opened.

### B-02: NDP depth resolution

**Check.** Tens-of-nm resolution is the usual figure for NDP of solids; the paper states it as a limitation of its own method.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated limitation consistent with normal NDP practice.

### B-03: ERDA nm resolution

**Claim (verbatim).** "the ToF-ERDA technique (Time-of-Flight Elastic Recoil Detection Analysis) enables the acquisition of quantitative multi-element depth profiles with high sensitivity to lithium and nanometer-scale resolution" (p. 3 (also abstract))

**Internal evidence.** No resolution is stated or measured. In Fig. 3 the Li edges span of order 1000e15 at/cm2 (rise from about 1000 to 2000e15), which may be partly real layer structure.

**Literature.** The abstract of [13] [C-013] gives an ideal Li depth resolution of 120e15 at/cm2 for conventional TOF-ERDA with a solid-state energy detector and light primary ions such as O at grazing incidence, about 10 nm at 1e23 atoms/cm3, and reports significantly higher beam damage in batteries for TOF-ERDA. Its conditions differ from 45 MeV iodine here.

**Alternatives.** Straggling, multiple scattering, roughness and interdiffusion broaden buried profiles.

**Standard practice.** Quote resolution versus depth (P-10).

**Strongest reading.** ToF-ERDA can give multi-element profiles including Li, with resolution of unstated size at the buried interface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-013; paper: Figs. 2, 3
- **Would settle it:** A measured Li depth resolution at 2000-4000e15 at/cm2 for this geometry and beam.
- **Summary:** Quantitative multi-element profiling is plausible; nanometre resolution at the buried depth is not shown.

### B-04: NDP lithium inventory

**Claim (verbatim).** "yielded a total lithium areal density of 2.21 ± 0.08 × 1016 atoms cm−2" (p. 4)

**Internal evidence.** Recomputed from Fig. 3: the integral of Li concentration over the depth axis is 5.0-5.2e17 Li/cm2 for each of the four curves (digitised; about ±10%), about 23 times 2.21e16. From Fig. 2, Co (about 19 at.% over a width of about 1500e15) is about 3e17 /cm2, so LiCoO2 alone should hold Li of that order. 2.21e16 equals only about 7 nm of dense LiCoO2 (3.1e22 Li/cm3).

**Literature.** None needed.

**Alternatives.** A wrong ERDA concentration or depth scale, or an NDP value that is not the total inventory. Either way the two "complementary" numbers cannot both be as stated. A likely reply is that the value is the 6Li density alone (the NDP nuclide, natural abundance about 7.6%): total Li would then be about 2.9e17 /cm2, near the Fig. 2 estimate and within a factor of about 2 of Fig. 3. The paper calls it total lithium (p. 4) and does not say so. ERDA and NDP probe different areas, but lateral variation of this size is not reported.

**Standard practice.** Show the spectrum and compare the two inventories (P-9).

**Strongest reading.** A number was obtained by NDP; it is not consistent with the ERDA profiles as plotted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 2, p. 4
- **Would settle it:** Show the NDP spectrum, state whether the number is total Li or 6Li only, and reconcile it with the integrated ERDA profile.
- **Summary:** The plotted ERDA profiles integrate to about 23 times this value.

### B-05: Architecture resolved

**Claim (verbatim).** "The resulting elemental profiles shown in Fig. 2 clearly resolve the multilayer architecture" (p. 4)

**Internal evidence.** Peaks of Cu, Co, P, Fe and Cu appear in order. Co, P, Ge and Fe overlap over hundreds of 1e15 at/cm2; P peaks near 9 at.% only.

**Literature.** None.

**Alternatives.** Interdiffusion or depth broadening.

**Standard practice.** Mark interfaces (P-10).

**Strongest reading.** The layer sequence is identifiable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Profiles with stated layer boundaries and resolution.
- **Summary:** Layer order is visible, but the layers overlap broadly and boundaries are not defined.

### B-06: Li located at interface

**Claim (verbatim).** "Lithium is concentrated primarily at the cathode/electrolyte interface" (p. 4)

**Internal evidence.** In Fig. 2 Li and Co nearly coincide, both peaking near 1900e15 at about 19-21 at.%. The electrolyte elements peak near 3000-3200e15, where Li is about 5 at.%.

**Literature.** None.

**Alternatives.** The text may mean the cathode side of the interface; the profile still shows a layer-wide LiCoO2 distribution, not an interfacial excess. The companion sentence (signal extends into Fe2O3) is weakly visible in Fig. 2 and clearer in Fig. 3.

**Standard practice.** Compare Li with layer markers (P-7).

**Defence.** The 0 V curves of Fig. 3 peak near 2500e15, closer to the electrolyte than Fig. 2 does, so the authors could place Li near the interface on that figure. The claim cites the pristine state, where Fig. 2 shows Li tracking Co.

**Strongest reading.** Lithium is mainly in the Co-containing layer.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Profiles with interface positions marked.
- **Summary:** In Fig. 2 the lithium follows the cobalt, i.e. it is in the cathode layer.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
