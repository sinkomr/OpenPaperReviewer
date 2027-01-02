# 03 Scrutiny, group E: Temperature and aging

### E-01: Hybridization gap grows on cooling

**Check.** Fig. 5b,d shows ΔHyb rising from about 21 meV at 22 K to 50 meV at 13 K, zero at 24-25 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear monotonic trend with error bars.

### E-02: ΔHyb follows the neutron order parameter

**Claim (verbatim).** ""we find excellent agreement between the temperature evolutions of √I110 (reflecting the magnetic order parameter) and the experimentally observed hybridization gap ∆Hyb"" (Results, p. 7; Fig. 5d)

**Internal evidence.** Fig. 5d overlays ΔHyb and sqrt(I110) on independently scaled axes. The neutron crystal is a separate sample under 25 MPa; few neutron points lie between 13 and 28 K. Near TN the neutron points stay finite at 23-24 K while ΔHyb is zero at 24 K.

**Literature.** Schrunk et al. had reported that a NdBi surface-band splitting follows the AFM order parameter [C-003].

**Alternatives.** Any two order-parameter-like curves with a free vertical scale agree well at low T.

**Standard practice.** P-2: no quantitative comparison.

**Strongest reading.** Both quantities grow similarly below about 23 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d; C-003
- **Would settle it:** Fit both with the same functional form and compare TN and exponent.
- **Summary:** The overlay uses a free scale and different samples, so the agreement is qualitative.

### E-03: Exponent matches 3D Ising

**Claim (verbatim).** ""The obtained critical exponent β closely matches the theoretical magnetic order parameter for a 3D Ising model"" (Supp. Note 12; Fig. S12)

**Internal evidence.** Fig. S12 gives β = 0.32(6), TN = 22.8(7) K, from about nine temperatures between 13 and 22 K, well below the critical region.

**Literature.** Tabulated 3D exponents are 0.326 (Ising), 0.347 (XY) and 0.366 (Heisenberg) [C-011]. All lie within 0.32 ± 0.06.

**Alternatives.** Other universality classes; a non-critical mean trend over a wide reduced-temperature range.

**Standard practice.** P-2.

**Strongest reading.** β is compatible with 3D universality classes and disfavours 2D Ising.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Note 12, Fig. S12; C-011
- **Would settle it:** Data close to TN with an exponent uncertainty below 0.02.
- **Summary:** The error bar covers 3D Ising, XY and Heisenberg values alike.

### E-04: ΔHyb as a probe of surface magnetism

**Claim (verbatim).** ""the observation of a hybridization gap between the surface bands indicates that the surface magnetism evolves in tandem with the bulk magnetic order, at least on a freshly cleaved surface"" (Results, p. 7)

**Internal evidence.** The argument: neutrons see bulk order; ΔHyb between surface bands follows it; so surface order follows bulk order. The paper also says SS1 itself emerges in a bulk gap opened by bulk exchange (p. 8), and the TSS reaches 2-4 nm into the crystal (p. 10), several atomic layers.

**Literature.** None of the opened sources shows that ΔHyb measures the topmost-layer moment.

**Alternatives.** ΔHyb may follow the exchange field of the subsurface and bulk layers that the states sample, with no information specific to the top layer.

**Authors' strongest reply.** Contamination, a surface perturbation, closes ΔHyb while the bulk order is unaffected (Fig. 5f), and the states are localised within 2-4 nm (Fig. S8). This shows that ΔHyb responds to the surface condition, not that the response is a loss of top-layer moment: broadening or an adsorbate potential is not excluded (E-06).

**Standard practice.** P-5: no surface-sensitive magnetic probe and no calculation of ΔHyb with a disordered top layer.

**Strongest reading.** ΔHyb tracks magnetic order in the near-surface region sampled by these states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 7-10, Fig. S8
- **Would settle it:** A slab calculation of ΔHyb and the Dirac gap with only the top layers disordered, or a surface-magnetic probe on an aged surface.
- **Summary:** The states extend several layers, so ΔHyb is not shown to isolate surface magnetism.

### E-05: ΔHyb vanishes after four hours

**Claim (verbatim).** ""the ∆Hyb vanished four hours after the sample was cleaved"" (Results, p. 8; Figs. 5f, S13)

**Internal evidence.** Figs. 5f and S13: the in-gap ratio rises from about 0.27 to 1.23; the gap fills with diffuse intensity. The black arrows also appear at 3 h.

**Literature.** None needed.

**Alternatives.** Filling by broadening or disorder, or a smaller unresolved gap, would look similar; a closed crossing with sharp branches is not clearly resolved in Fig. S13d.

**Standard practice.** P-6: the ratio's definition is given; no fitted ΔHyb against time and one time series.

**Strongest reading.** The hybridization gap is no longer resolved by about 3-4 h in the series shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5f, S13
- **Would settle it:** Fitted peak positions and widths at each time.
- **Summary:** Data show filling of the gap; zero ΔHyb is not fitted.

### E-06: Broadening ruled out

**Claim (verbatim).** ""the spectral peak width remained nearly constant throughout these measurements. This rules out surfacedegradation-induced spectral broadening"" (Results, p. 9)

**Internal evidence.** No peak widths are tabulated or plotted against time. Fig. S13d (4 h) has visibly more diffuse intensity between the bands than S13c (30 min), and Supp. Note 13 describes "progressive spectral filling" (read from the images at 300 dpi). SS1 at -0.12 eV stays sharp.

**Literature.** None needed.

**Alternatives.** Adsorbate scattering can broaden states differently: those near the top layer more than others. Band filling or surface potential changes could also merge weak shoulders.

**Standard practice.** P-5, P-6.

**Strongest reading.** Some bands stay sharp for four hours. That the features in question did not broaden is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9, Figs. 5f, S13, Supp. Note 13
- **Would settle it:** MDC and EDC widths of the TSS and SS1 at each time, and a test that broadening the fresh data does not reproduce the aged data.
- **Summary:** No width measurement is given, and the aged map shows more diffuse intensity.

### E-07: A direct link between surface magnetism and the Dirac gap

**Claim (verbatim).** ""through temperature dependence and controlled surface contamination, we establish a direct linkage between surface magnetism and the Dirac gap"" (Abstract, p. 2)

**Internal evidence.** Temperature: Fig. 5a-e and S12 follow ΔHyb only; no Γ̄ gap against temperature is shown anywhere. Aging: one time series at 15 K in which the Γ̄ shoulders merge (3 h mark) as ΔHyb fills (4 h). The abstract calls the contamination "controlled"; the text says "natural surface contamination" (p. 9). No coverage, species or repeat is reported. Surface magnetism is not measured; its loss is inferred from ΔHyb (E-04). Estimate: 4 × 10^-11 Torr for 14 400 s is 0.6 langmuir, a sub-monolayer dose at most unit sticking.

**Literature.** Non-magnetic Dirac-point gaps occur, so temperature dependence through TN is the usual test [C-008, C-009]. Honma et al. showed such a temperature dependence for their Γ̄ feature [C-001].

**Alternatives.** Adsorbate-induced band bending or doping, disorder broadening, beam or spot drift over four hours, changed matrix elements. SS1's fixed energy argues against a large rigid shift; the others are not excluded.

**Standard practice.** P-4, P-5, P-7, P-12.

**Strongest reading.** On one surface the Γ̄ double shoulder and the hybridization gap both faded over 3-4 h. Temperature data link ΔHyb, not the Dirac gap, to magnetic order.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 9, Figs. 5, S13; C-008; C-009
- **Would settle it:** The Γ̄ gap against temperature through TN on fresh cleaves, with fits.
- **Summary:** The temperature series does not track the Dirac gap; the link rests on one aging series and an inferred surface magnetism.

### E-08: Gap only with surface magnetic order

**Claim (verbatim).** ""demonstrating that the gap opens only in the presence of surface magnetic order"" (Abstract, p. 2)

**Internal evidence.** "Only" needs a state without surface order shown to be gapless. The PM EDC (Fig. 3a) is one broad peak that merges surface and bulk weight, and the text says it has a shoulder (p. 5); it is not fitted. The aged surface gives one broad mark (Fig. 5f). No intermediate temperatures are analysed for the gap.

**Literature.** Gaps at Dirac points without magnetic order are documented in other topological insulators [C-009].

**Alternatives.** An unresolved or non-magnetic gap persisting in PM or on the aged surface; both are within the widths of about 18 meV.

**Authors' strongest reply.** Time-reversal symmetry requires a gapless Dirac point in the PM phase, as the calculations show (Fig. S10a,b). That is a theoretical expectation, not the demonstration the sentence claims, and it does not cover the aged surface below TN.

**Standard practice.** P-4, P-12.

**Strongest reading.** Two separate shoulders are not resolved on the aged surface, and no clean two-peak structure is seen in PM.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5, 9, Figs. 3a, 5f; C-009
- **Would settle it:** Same three-peak and single-peak fits to PM data near TN, with an upper bound on any residual splitting.
- **Summary:** No spectrum is shown to be gapless to better than the claimed gap when magnetic order is absent.

### E-09: The two closures coincide

**Claim (verbatim).** ""The Dirac gap closure is coincident with the hybridization gap closure"" (Results, p. 9)

**Internal evidence.** Fig. 5f marks the Γ̄ feature as single at 3 h; the text gives ΔHyb vanishing at four hours and says both that the Dirac gap "disappeared after three hours" and that the peaks merge "after four hours" (p. 9).

**Literature.** None needed.

**Alternatives.** Two features that both degrade with exposure coincide without sharing a cause.

**Standard practice.** P-9.

**Strongest reading.** Both disappear within the same 3-4 h span in one series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, Figs. 5f, S13
- **Would settle it:** Finer time sampling with fitted values.
- **Summary:** The timing is stated inconsistently and sampled coarsely.

## Group E summary

- Verdicts: 1 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-04, E-05, E-06, E-07
- Registry changes made in this phase: splits or merges, or none: none
