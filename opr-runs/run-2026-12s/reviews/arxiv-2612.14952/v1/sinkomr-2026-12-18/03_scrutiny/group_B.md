# Group B: Edge backscattering length, dielectric and training

### B-01: HfO₂ device has a consistently lower peak resistance

**Check.** Fig. 1: SiO₂/Si₃N₄ peaks run from ≈ 120 kΩ to ≈ 74 kΩ to ≈ 86 kΩ; HfO₂ peaks from ≈ 60 to ≈ 44 to ≈ 53 kΩ (± 2 kΩ), so HfO₂ is lower in every cycle. The text values 120→74 and 60→44 kΩ match. The raw curves are shown, so the observation is directly checkable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1 shows the HfO₂ peak below the SiO₂/Si₃N₄ peak in every training cycle.

### B-02: λ trajectory with training

**Claim (verbatim).** "With successive training cycles, λ increases from (3.0 ± 0.4) to (5.2 ± 0.1) µm for SiO₂/Si₃N₄ and from (5.0 ± 0.9) to (7.8 ± 0.9) µm for HfO₂, before decreasing again." (p. 4)

**Internal evidence.** Fig. 2 read at 300 dpi: SiO₂/Si₃N₄ λ(−2 V) ≈ 3.0, maximum ≈ 5.2 at −5.5 V, ≈ 4.4 at −10 V; HfO₂ ≈ 5.0 at −0.5 V, 7.8 at −1.5 V, plateau ≈ 7.2 for −2 to −5 V, ≈ 6.0 at −10 V. All agree with the text. The HfO₂ maximum is one point 0.6 µm (0.7σ) above its neighbours; the "decreasing again" of HfO₂ (7.2 → 6.0) is 1.2 µm, about 1.3σ of the band. The quoted ± are fit uncertainties from the covariance matrix; the cycle-to-cycle scatter of neighbouring SiO₂/Si₃N₄ points (≈ 0.1–0.3 µm) is larger than the quoted ± 0.1 µm on the maximum.

**Literature.** [C-006] method not opened; [C-001] and [C-002] use the same relation.

**Alternatives.** Part of the HfO₂ "peak" is noise on a plateau; part of the rise could be a gradually increasing parasitic edge channel (see B-04).

**Standard practice.** Report device-to-device and repeat-cooldown spread as well as fit errors (P-3, P-20).

**Strongest reading.** In these two devices, the fitted λ rises with the first few training cycles and then falls slowly, to the values read from Fig. 2 within ± 0.1 µm; the HfO₂ optimum is a broad plateau at ≈ 7.2 ± 0.8 µm, not a sharp maximum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 5; C-001
- **Summary:** values reproduce from Fig. 2; the HfO₂ "maximum" is within the band of a plateau.

### B-03: 100 % and 77 % training gains, 7.8 µm

**Claim (verbatim).** "Gate training increases these lengths by about 100 % for SiO₂/Si₃N₄ and 77 % for HfO₂, reaching 7.8 µm with HfO₂." (Abstract, p. 1)

**Internal evidence.** The reference is the mean of the down-sweeps (2.6 and 4.4 µm), defined on p. 4 but not in the abstract. Recomputed: 5.2/2.6 = 2.00 (+100 %); 7.8/4.4 = 1.77 (+77 %). Propagating the quoted fit errors: SiO₂/Si₃N₄ 2.00 ± 0.16; HfO₂ 1.77 ± 0.42, so +77 ± 42 %. Using the HfO₂ plateau (7.2) instead of the single maximum gives +64 %. The abstract does not say that the HfO₂ value is the maximum of a series. The first-cycle up-sweep already differs from the down-sweep (3.0 against 2.6 µm), so part of the "increase" is a sweep-direction effect from the first cycle.

**Literature.** Gate training raising edge transport is reported for HgTe [21] (not opened) and by Ref. [12] (C-001) for this system.

**Alternatives.** Selection of the best of many noisy cycles biases the ratio upward; the same figure applies to either dielectric.

**Standard practice.** Quote the gain with its uncertainty and say which state is the reference (P-4, P-22).

**Strongest reading.** The best fitted λ after training is about 2.0 (SiO₂/Si₃N₄) and 1.6–1.8 (HfO₂) times the mean down-sweep value, with the HfO₂ ratio uncertain by ± 0.4.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 and p. 4
- **Summary:** the percentages follow from the quoted values; the HfO₂ gain carries ≈ ± 40 percentage points that the paper does not state.

### B-04: HfO₂ yields longer λ than SiO₂/Si₃N₄

**Claim (verbatim).** "Replacing SiO₂/Si₃N₄ with HfO₂ as the gate dielectric yields longer edge backscattering lengths in Hall bars." (Abstract, p. 1)

**Internal evidence.** The evidence is one Hall bar per dielectric (A-01): at the CNP, Gedges ≈ 13 µS (SiO₂/Si₃N₄) and ≈ 19 µS (HfO₂) at Vg,min = −5 V (Fig. S1), λ = 5.0 and 7.4 µm. The comparison conflates dielectric material with thickness (≈ 100 against ≈ 75 nm), deposition, gate distance, device and fit configuration set (4 against 8). The training states are matched in Vg,min, not in induced charge: a rough series-capacitance estimate (my calculation, assuming ε = 5.5 and 17.5 for the stacks as given on p. 3, thicknesses from SI S1, a 40 nm AlSb barrier of ε = 10.9 [Ref. [46], C-002] plus a 5 nm GaSb cap of ε ≈ 15.7 in series, and charge taken as C·|Vg,min| from Vg = 0, ignoring the shift of the CNP with training; C = ε0/Σ(dᵢ/εᵢ), e.g. 100/5.5 + 40/10.9 + 5/15.7 = 22.2 nm) gives ≈ 4.0 × 10⁻⁴ and ≈ 1.07 × 10⁻³ F/m², so −5.5 V on SiO₂/Si₃N₄ and −1.5 V on HfO₂ (the λ maxima) induce ≈ 1.4 and ≈ 1.0 × 10¹² cm⁻², within a factor 1.4 of each other, while the same Vg,min in the two devices differs by a factor ≈ 2.7 in charge (2.3–3.1 over the paper's permittivity ranges 5–6 and 15–20). The Vg,min axes of Fig. 2 are therefore not directly comparable. The quoted errors are fit errors only. Ref. [12] (C-001) reports bulk resistivities of approx. 2 and more than 100 MΩ/sq (a factor above 50) for two Hall bars of 10 and 70 µm length from the same material family, and itself attributes the difference in the temperature of quantization between devices to device-to-device variation in residual bulk conductivity, i.e. device-to-device variation can be large (the ">100" is a bound and the bars differ in length).
Edge identification: the paper treats all fitted edge conductance as helical. Ref. [46] (C-002), by the same group, reads a sudden jump of the fitted edge conductance at one back-gate voltage, equivalent to λ from about 6 to 8 µm, as either a sudden increase of λ ("hardly explainable") or, "more simply", the onset of an additional parasitic edge channel; the case differs from the present one (dual-gated device, a jump at a field threshold, not a gradual rise with training), so it is an analogy, not a finding about these bars. Fig. S1 shows Gedges rising by a factor of 5–8 within 1–2 V of the CNP (read ± 20 %), where the bulk turns on and the fit can trade edge against bulk conductance, so this rise is only weak evidence of a parasitic edge path; λ is taken at the CNP minimum. No length scaling, field or temperature dependence of the edge is shown here, so the larger Ge of the HfO₂ bar (+46 %) could include a non-helical edge path from the different dielectric/mesa interface.

**Literature.** [C-001], [C-002] as above; the paper's own mechanism citations [36,54] and [55] are hedged (B-08, F-03).

**Alternatives.** (1) Thickness/gate distance; (2) interface-trap density of ALD against PECVD films; (3) device-to-device variation; (4) parasitic edge conduction; (5) fit differences. The paper excludes none by measurement.

**Defence pass (Phase 7).** The authors' strongest reply: HfO₂ is longer in all three states (B-05) and the raw resistance of the HfO₂ bar is lower in every cycle (B-01, Fig. 1), which does not depend on the fit; the mechanism is offered only as "suggests" and "one possible contribution", and the paper says the "relative contributions remain unclear" because the electrostatic environment depends on the full multilayer, gate and mesa (p. 5). This answers the mechanism (B-08) but not the attribution: the abstract and conclusion attribute the difference to "replacing" the dielectric, while SI S1 (p. 16) shows the stacks also differ in thickness and one device per stack is compared. The review keeps what the reply establishes (a larger fitted edge conductance in this HfO₂ bar at every stage) and Major severity: the headline claim must be narrowed to this pair, and survives in that form.

**Standard practice.** A dielectric comparison needs matched geometry and processing or more than one device per condition (P-28, P-20, P-6); edge identification needs a length-, field- or temperature-dependent test (P-25).

**Strongest reading.** In one pair of Hall bars from wafer A at 4.2 K, the HfO₂-gated bar showed a larger fitted edge conductance, equivalent to λ = 4.4–7.8 µm against 2.6–5.2 µm; the effect of the dielectric material as such is not separated from thickness, processing and device variation, and the fitted edge conduction is not shown to be purely helical.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S1, S3, Fig. S1, Fig. 2; C-001; C-002
- **Would settle it:** several Hall bars per stack on one wafer with matched thickness, or the same bar re-gated; plus a length-dependent or field-dependent test of the edge.
- **Summary:** one device per dielectric, with thickness, processing and edge identification uncontrolled; the dielectric attribution is not established.

### B-05: HfO₂ longer in all three states

**Claim (verbatim).** "Importantly, HfO₂ exhibits longer backscattering lengths than SiO₂/Si₃N₄ in all three states: at the optimum (7.8 versus 5.2 µm), after the first training cycle (5.0 versus 3.0 µm), and in the down sweeps (4.4 versus 2.6 µm)." (p. 4)

**Check.** The numbers are those of Fig. 2. Differences with combined fit errors: 2.6 ± 0.9, 2.0 ± 1.0, 1.8 ± 0.9 µm (2.9σ, 2.0σ, 2.0σ). The "first training cycle" values are taken at different Vg,min (−0.5 V for HfO₂, −2 V for SiO₂/Si₃N₄), read from Fig. 2. The statement holds for these two devices; whether it is caused by the dielectric is B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** true for these two devices at about 2σ of the fit error; causal reading is judged in B-04.

### B-06: λ correlates with hysteresis width

**Check.** Fig. 2a (SiO₂/Si₃N₄): λ peaks at −5.5 V where ΔV leaves zero and then falls from 5.2 to ≈ 4.4 µm while ΔV reaches ≈ 6 V: a clear pattern. Fig. 2b (HfO₂): λ stays at its ≈ 7.2 µm plateau from −2 to −5 V while ΔV grows from ≈ 0.8 to ≈ 4.2 V, and falls to ≈ 6.0 µm only as ΔV reaches ≈ 8.7 V; the correlation is weaker than "closely". ΔV is a monotonic function of Vg,min, so any non-monotonic λ(Vg,min) has the same relation to it; no correlation coefficient or test is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** clear for SiO₂/Si₃N₄, loose for HfO₂ (λ flat while ΔV grows fivefold); no statistic.

### B-07: Two competing processes

**Check.** The paper presents this as what the correlation "points to" and says the microscopic origin of the hysteresis "remains unresolved". The only evidence is B-06. Ref. [44] (C-004) reports training raising the quantum scattering time and the drop of τq for Vmin below −5 V correlating with hysteresis, which is consistent but concerns τq, not λ. Alternatives (a monotonic improvement plus a growing parasitic contribution; a gate-field effect on the band structure, which Ref. [46] notes; or fit instability at large ΔV) are not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** independent measurement of the trapped-charge landscape (capacitance–voltage, noise, τq) in the same device through the training sequence.
- **Summary:** a hedged mechanism resting on one correlation; the paper states its limit.

### B-08: Permittivity suppresses Coulomb-potential fluctuations

**Check.** An argument by citation ([36,54]); no estimate of the size of the effect for a gate stack of ε ≈ 17.5 against 5.5 at 75–100 nm from a well that sits behind a 45 nm barrier and cap of ε ≈ 11 and 15. For charges at the oxide/semiconductor interface the relevant screening factor is (ε_s + ε_ox)/2, i.e. roughly (15 + 5.5)/2 ≈ 10 against (15 + 17.5)/2 ≈ 16, a factor ≈ 1.6 (my estimate, ε_s ≈ 15 assumed). The paper also says interface-trap physics depends on the oxide ([51–53]); a change in defect density, which the paper says the mechanism avoids, is not ruled out. The text says "potentially" and "could".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a calculation of the potential-fluctuation amplitude for the two stacks, or devices with different ε at equal thickness.
- **Summary:** a hedged mechanism without an estimate; its premise, a dielectric effect, is itself the unsettled B-04.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04 (E-01, E-02, E-03, E-04)
- Registry changes made in this phase: none
