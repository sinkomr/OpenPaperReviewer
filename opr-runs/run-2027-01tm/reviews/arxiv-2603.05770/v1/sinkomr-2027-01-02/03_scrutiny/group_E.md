# Group E: Interpretation

### E-01: Coercivity rises at negative gate

**Check.** Read from Fig. 4(c) (±0.005 T): S5-F coercive field about 0.027 T at -8 V and 0.035 T at 0 and 8 V. S6-F: about 0.022 T at -6 V and 0.035 T at -3 V. The AHE amplitude part is covered by C-03. Zener-model monotonicity of TC with hole density is standard [C-002].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d); C-002
- **Would settle it:** Extracted coercive fields versus Vg.
- **Summary:** The coercive field does not increase monotonically toward negative gate.

### E-02: Non-monotonic TC needs DSM interaction

**Claim (verbatim).** "This non-monotonic behavior cannot be explained solely by hole-mediated ferromagnetism in the In1−x Mnx As alone, suggesting an interaction between the Dirac semimetal and the ferromagnetic semiconductor." (Abstract, p. 2)

**Internal evidence.** S6-F: one point 1 K below the maximum on the hole side (±1 K bars). S5-F: a 2 K bump with ±1 K bars, on an extraction judged unsupported (C-05). The only shown Arrott plot cannot give TC.

**Literature.** Ref. [33] finds ferromagnetic RKKY coupling near the Dirac point for impurities on a two-dimensional topological-insulator surface [C-008]; carrying it to this film is a hypothesis.

**Alternatives.** Gate dependence of ρxx and shunting (E-03); gate leakage or hysteresis; inhomogeneous depletion of a disordered InMnAs layer; impurity-band ferromagnetism, which the paper names; multi-component AHE, which the authors' preprint considers for similar devices [C-004]. None is tested.

**Standard practice.** For a mechanism claim: a resolved peak with repeats, independent TC, and a control device without Cd3As2 under the same gate (P-3).

**Strongest reading.** A hint of a maximum near the resistance peak, not resolved above the temperature step.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(d,f); C-008
- **Would settle it:** A gated InMnAs-only control and finely spaced, validated TC(Vg) on both sides of neutrality.
- **Summary:** The non-monotonicity is not resolved and ordinary explanations are not excluded.

### E-03: AHE tuning shows control of FM order

**Claim (verbatim).** "We observe highly efficient voltage-tuning of the AHE in electrically-gated devices that indicates effective control of the hole-mediated FM order via charge transfer between the layers." (Conclusions, p. 10)

**Internal evidence.** For parallel sheets, σxx and σxy add, so ρxy ≈ σxy,FM/σxx,total². Gating the Cd3As2 channel changes ρxy by ρxx² even if the magnetic layer is untouched. Estimated ρxy/ρxx² (ρxx at 2 K, loops at 6 K): S5-F 0.9, 0.6, 0.75, 0.96, 1.5 (1e-6 S) from -8 to 8 V, not falling toward positive gate; S6-F 1.35, 1.3, 1.0, 0.87, 0.9 from -6 to 6 V, a 1.5-fold change against 4.5-fold in ρxy. S6-F remanence ratio is nearly constant from -6 to 3 V and falls from about 0.3 to 0.17 at 6 V. In S5-F the remanence-to-saturation ratio rises from about 0.5 at -8 V to about 0.96 at 8 V (read from the raster, ±0.05). A common resistance factor cannot change a loop's normalized shape, so the gate does act on the magnetic Hall signal, although in S5-F the loop is squarer where there are fewer holes.

**Literature.** Gate control of hole-mediated ferromagnetism in III-Mn-V layers is established [C-001; C-003], which makes some control plausible but does not measure it here.

**Alternatives.** The resistance effect above is the main one and is not addressed. Anomalous Hall coefficient changes with carrier density and multi-component AHE are others.

**Standard practice.** Analyse σxy, or ρxy scaled by ρxx, and confirm magnetization by a method independent of transport.

**Strongest reading.** The gate strongly tunes the anomalous Hall resistance and changes the shape of the hysteresis loops (Fig. 4(c,d); "both the magnitude and width of the hysteresis loop vary with Vg", p. 9), so it affects the magnetic response. How much of the resistance change is magnetic, and that it is control of ferromagnetic order by charge transfer, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b,c,d)
- **Would settle it:** Simultaneous ρxx and ρxy at 6 K versus Vg converted to σxy, plus magnetization-sensitive measurements on gated devices.
- **Summary:** The gate changes loop shape, so it affects the magnetic response; much of the resistance change can come from channel resistance, and charge-transfer control is not shown.

### E-04: TC and AHE amplitude peak near CNP

**Claim (verbatim).** "The enhancement of both TC and the AHE amplitude close to the CNP suggests that the gate-voltage tuning of the AHE cannot be trivially attributed to varying hole density in the In1−x Mnx As layer." (Conclusions, pp. 10-11)

**Internal evidence.** With VCNP = -4 V, S5-F anomalous Hall half-amplitude is 4.25 Ω at -8 V against 3.1 Ω at -4 V; S6-F, which has no loop at -4 V, is no smaller at -6 V (20.5 Ω) than at -3 V (20 Ω). S5-F has no maximum at neutrality and S6-F shows none. The premise for AHE amplitude is therefore contrary to the paper's own loops; the TC premise is unsupported (C-07).

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** The AHE resistance follows the sheet resistance, which saturates on the hole side (E-03).

**Standard practice.** A plot of AHE amplitude against Vg.

**Strongest reading.** AHE resistance is larger on the negative-gate side, consistent with either hole density or ρxx.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d)
- **Would settle it:** AHE amplitude and σxy versus Vg with points either side of -4 V.
- **Summary:** The AHE amplitude is not enhanced at the CNP; it keeps rising or saturates below it.

### E-05: Excess conductance argues against InMnAs alone

**Claim (verbatim).** "We also recall our earlier comment about the AHE conductance in the heterostructures noticeably exceeding the sum of the Hall conductances of the individual layers. This provides additional support for the view that the AHE is not solely due to a contribution from the InMnAs layer." (Discussion, p. 10)

**Internal evidence.** The excess is seen for S4 and probably S5 (B-07), not S6, and refers to ungated samples, not to the gated devices.

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** InMnAs modified by overgrowth or charge transfer would also give an excess, with all the AHE from InMnAs.

**Standard practice.** Compare InMnAs capped with a non-Dirac layer.

**Strongest reading.** Anomalous Hall conductance in the stack is not a simple sum of the separate films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Capped-InMnAs control of matched thickness.
- **Summary:** The excess shows the stack differs from separate films, not which layer is responsible.

### E-06: Dirac electrons likely mediate FM

**Check.** The paper itself says it has no rigorous model. The cited theory concerns a topological-insulator surface [C-008]. The evidence offered is E-02 and E-04, which do not stand. The word likely goes beyond the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10; C-008
- **Would settle it:** A TC or coercivity difference between gated devices with and without Cd3As2.
- **Summary:** No observation distinguishes this from hole-mediated or transport explanations.

### E-07: PNR detects Cd3As2 magnetization

**Check.** Only the sentence and the sample description are available. The PNR sample differs from the devices (56 nm Cd3As2) and was measured at 7 K in an in-plane field. The Methods place the analysis in SI IV, the text in V.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10
- **Would settle it:** Reflectivity curves, model comparison and confidence intervals.
- **Summary:** The reflectivity data and fits are not supplied.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
