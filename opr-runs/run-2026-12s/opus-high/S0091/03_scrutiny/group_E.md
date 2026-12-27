# Group E: Mechanism

Passages re-read: Abstract; Discussion pp. 11–12 (including the equation); Conclusion p. 12; Figs. 2K, 4B, 5D–I, 6A–D, S6. The calculations are written out in `05_methods.md` (M-2, M-3).

### E-01: YHO and LSMO form a coupled redox system

**Claim (verbatim).** "YHO and LSMO form a coupled redox system, wherein the ferroelectric switching of YHO is mediated by oxygen exchange across the interface25,34." (p. 11)

**Internal evidence.** Citation only. The paper's own data (Fig. 5D) show a change in Mn L3/L2 after tip cycling, consistent with oxygen exchange, but no measurement ties switching to the exchange.

**Literature.** Ref. 25 shows reversible oxygen-vacancy migration through HZO with LSMO electrodes, intertwined with switching [C-001]. That is HZO in capacitor geometry, not Y:HfO2. Ref. 34 was not read.

**Alternatives.** Not applicable to a citation claim.

**Standard practice.** Not applicable.

**Strongest reading.** Coupled oxygen exchange with LSMO is established for HZO capacitors and assumed here for Y:HfO2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** for Y:HfO2, direct evidence of oxygen exchange tied to switching (e.g. in situ EELS of the interface during cycling)
- **Summary:** Ref. 25 establishes coupled redox for HZO/LSMO capacitors; its transfer to Y:HfO2 is assumed.

### E-02: As-grown LSMO is oxygen deficient

**Check.** No absolute valence or oxygen content is reported. Relative to the scanned state, the pristine ferroelectric LSMO is less oxidized (Fig. 5D). Its c ≈ 3.92 Å exceeds the (384 ± 5) pm measured for virgin LSMO in Ref. 25, where vacancies are said to "cause some lattice expansion even in virgin samples" [C-001]. That fits an oxygen-deficient film, but the paper's STEM c-calibration is not described. The relative statement is supported; the absolute one is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5D, 5E–F; C-001
- **Would settle it:** Mn valence from calibrated EELS (reference spectra) or O content from O-K/EDS on pristine LSMO
- **Summary:** Pristine LSMO is less oxidized than after scanning, but its absolute oxygen deficiency is not measured.

### E-03: Wake-up is uniform LSMO oxidation, manifested as a height increase

**Claim (verbatim).** "wake-up involves uniform oxidation of the LSMO electrode or, equivalently, a uniform transfer of oxygen vacancies from LSMO into YHO. This process leads to oxidation of the LSMO layer, manifested experimentally as a uniform increase in the height of the scanned region (Figure 6B)." (pp. 11–12)

**Internal evidence.** Three things co-occur in the cycled ferroelectric area: lower Mn L3/L2 (D-05), a ≈2.8 nm thickening of the stack with a ≈2 nm dark interfacial layer (S6), and a ≈2.8 nm rise in the surface (Fig. 4B). The paper gives no step that turns oxidation of LSMO into an increase in height. M-3 checks the sign. Oxygen vacancies expand LSMO [C-001], so oxidation contracts it. Scaling the perovskite-to-brownmillerite expansion in Ref. 25 (c′ from 384 to ≈410 pm for Δδ = 0.5) gives about 0.14 per unit δ. Oxidizing 30 nm of LSMO by Δδ = 0.02–0.2 would then lower the surface by ≈0.1–0.8 nm. The observed change is +2.8 nm, opposite in sign and several times larger. S6 locates most of the thickening in the new dark interfacial layer, whose composition is not measured. If oxygen moved only from YHO into LSMO, there would be no net source of volume. An ≈8% thickening of a 34 nm stack (2.80/33.65 nm) points to added material (oxygen or water from the ambient surface under the tip) or to a lower-density interfacial phase.

**Literature.** [C-001] for the reservoir role and the sign of chemical expansion. Ref. 11 reports an oxygen-deficient interfacial layer at HZO/LSMO [C-005], one candidate for the dark layer.

**Alternatives.** (i) The height rise is carried by a new interfacial phase (oxygen-deficient hafnia, as in [C-005], or a reaction layer) and not by LSMO oxidation. (ii) Ambient oxygen or water is taken up through the open surface under the tip, which a capacitor with a W electrode would not allow. Neither is tested.

**Standard practice.** P-8, P-13, P-25: EELS (O-K, Hf/Mn ratios) across the dark layer, and an oxygen balance between YHO, interface and LSMO.

**Strongest reading.** In tip-cycled areas of the ferroelectric film, LSMO becomes more oxidized and the stack thickens by ≈2.8 nm, mostly through a new ≈2 nm interfacial layer. The height increase is not shown to be a manifestation of LSMO oxidation, and the known sign of chemical expansion argues against it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01, D-05, D-06
- **Basis:** paper: Fig. 4B, Fig. 5D, Fig. S6; C-001
- **Would settle it:** EELS composition (O-K, Hf, Mn) across the dark interfacial layer and an oxygen balance for the cycled stack
- **Summary:** Oxidation and a 2.8 nm rise co-occur, but LSMO oxidation should contract the layer; the rise sits in an uncharacterized interfacial layer.

### E-04: Height rise arises from LSMO oxidation followed by oxygen migration into the ferroelectric

**Claim (verbatim).** "arising from homogeneous oxidation of the LSMO electrode followed by oxygen migration into the ferroelectric layer during polarization switching." (Abstract S5, p. 1)

**Internal evidence.** Three problems.

1. **The direction of oxygen flow is inconsistent.** The Discussion says wake-up is "uniform oxidation of the LSMO electrode or, equivalently, a uniform transfer of oxygen vacancies from LSMO into YHO" (p. 11), i.e. oxygen moves from YHO into LSMO. The abstract says oxidation of LSMO is "followed by oxygen migration into the ferroelectric layer", i.e. oxygen moves from LSMO into YHO. Both cannot describe one closed exchange. LSMO oxidation together with oxygen entering YHO needs an outside oxygen source, which the paper does not name.
2. **The height link is unshown and runs against the known sign** (E-03, M-3).
3. **The homogeneity basis is weakened.** Scanned region R2 is an outlier (D-06), and the quoted L3/L2 values do not match the figure (D-04). Nothing was measured "during polarization switching": the scans are tip scans, with switching assessed only once afterwards by PFM (C-05).

**Literature.** [C-001] supports oxygen exchange between LSMO and hafnia in capacitors, in either direction depending on polarity.

**Alternatives.** As in E-03. In addition, under a tip in ambient air, oxygen can enter from the gas or water phase. That would reconcile "LSMO oxidized" with "oxygen into YHO", but it is a tip-geometry process, not a device one.

**Standard practice.** P-8, P-13, P-16: one consistent mechanism across abstract and Discussion, backed by an oxygen balance.

**Strongest reading.** In tip-cycled areas of one ferroelectric film, Mn L3/L2 decreases in 8 of 9 regions, a ≈2 nm dark interfacial layer forms, and the surface rises by ≈2.8 nm. The causal sequence in the claim is not established, and its direction of oxygen flow contradicts the Discussion.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01, D-05, D-06, E-03
- **Basis:** paper: Abstract S5 vs p. 11; Fig. 4B; Fig. 5D; Fig. S6; C-001
- **Would settle it:** spatially resolved O-K/Mn-L EELS of YHO, interface and LSMO before and after cycling, giving the direction and amount of oxygen transfer
- **Summary:** The co-occurring oxidation, interfacial layer and height rise are shown; the causal chain is not, and its oxygen direction contradicts the Discussion.

### E-05: Oxygen-rich LSMO regions cannot accept oxygen, explaining device variability

**Check.** No measurement connects any device, or any area under a device, to the local LSMO oxidation state. EELS regions are from tip-scanned areas of one film per type. The proposal fits one pattern in the data that the paper does not use: the leaky film's pristine LSMO is on average more oxidized (D-08). It remains a hypothesis. Testable form: map L3/L2 under individual capacitors of known behaviour on the moderate film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-08
- **Basis:** paper: Fig. 5G, Fig. 1G, p. 12
- **Would settle it:** cross-sectional EELS under ferroelectric and leaky capacitors of the same (moderate) film
- **Summary:** No measurement links individual devices to local LSMO oxidation; the explanation of device-to-device variability is a hypothesis.

### E-06: Inhomogeneous LSMO promotes a competing oxygen-evolution reaction

**Claim (verbatim).** "originating from spatially inhomogeneous oxidation states in the pristine LSMO electrode that promote competing oxygen evolution reactions at the LSMO/Y:HfO2 interface." (Abstract S6, p. 1)

**Internal evidence.** What is shown: pristine leaky LSMO has a wider L3/L2 spread (D-08); tip-scanned leaky areas roughen (B-07), carry transient nA current (B-04) and show dome-shaped interfacial deformation (D-02); after scanning, L3/L2 rises in four of six leaky regions (Fig. 5G), consistent with oxygen loss from LSMO. What is not shown:

- No O2, no void signature (D-02), no oxygen-content change at the interface.
- No polarity test. Roughening begins during a −9 V scan (B-01), when LSMO is the cathode (reading "sample bias" as the LSMO potential against the grounded tip, as the Methods, p. 14, imply), and continues during three further −9 V scans; the largest jump (Fig. 2H, ≈3.1 → ≈15.3 Å) occurs in the +9 V scan, when LSMO is the anode. An oxidation reaction at the LSMO/YHO interface needs LSMO to be the anode, so the polarity evidence is mixed rather than supportive, and the bipolar sequence cannot separate the two (wording revised in Phase 7).
- No evidence that the spread, rather than the mean or other film differences, is the cause (D-10).

The reaction equation (Kröger–Vink, O_O^x → ½O2 + V_O^•• + 2e′) is balanced in mass and charge.

**Literature.** [C-001] establishes that LSMO exchanges oxygen with hafnia under bias. No source cited establishes interfacial OER in this system.

**Alternatives.** (i) Local dielectric breakdown with heating (the paper invokes Joule heating, D-03) causing deformation and cation transport. (ii) Surface electrochemistry at the tip in ambient (oxygen evolution or water electrolysis at the top surface under −9 V sample bias), consistent with the onset polarity. (iii) Volume change from reduction of LSMO (vacancies expand it [C-001]). None is excluded by a measurement.

**Standard practice.** P-8, P-12, P-13, P-24: a reaction pathway claim normally includes detection of the product (or of the void it leaves), the polarity dependence, and exclusion of breakdown.

**Strongest reading.** On one leaky film, whose pristine LSMO has a scattered (and on average more oxidized) Mn valence, high-field tip scanning produces localized interfacial deformation, transient current and LSMO reduction in several regions. The specific pathway, interfacial oxygen evolution, is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-03, D-02, D-08, D-10
- **Basis:** paper: Fig. 2A, 2E, 5C, 5G, S7; p. 11; C-001
- **Would settle it:** unipolar biased scans (+9 V only vs −9 V only) on fresh leaky areas followed by EELS t/λ and O-K maps of the resulting features
- **Summary:** Localized bias-driven interfacial degradation is shown on a film with scattered LSMO valence; oxygen evolution is not detected, and the polarity evidence (onset at −9 V, largest jump at +9 V) does not single out the interfacial pathway.

### E-07: Electron generation from the reaction produces the transient leakage

**Claim (verbatim).** "The accompanying electron generation produces leakage which is transient." (Abstract S7, p. 1)

**Internal evidence.** The paper's evidence is Fig. 2K: 30–50 nA streaks in the strip being roughened (B-04, B-05). A Faradaic budget (M-2) tests whether reaction electrons can carry this current. Complete removal of all lattice oxygen from 30 nm LSMO plus 10 nm YHO supplies at most ≈4.2 × 10³ e⁻/nm², at 2 e⁻ per O. The charge per area delivered under a tip of contact radius a moving at speed v is σ ≈ 2I/(π a v). Over a sweep of I = 10–50 nA, a = 10–50 nm and v = 1–45 µm/s (scan size 4.5 µm read from Fig. 2; the scan rate is not stated), σ = 1.8 × 10⁴–2 × 10⁷ e⁻/nm² in a single pass. That is 4 to 4,800 times the total lattice-oxygen capacity, typically 10²–10³ times. So nearly all of the measured current must be ordinary electronic conduction, or a reaction drawing on an outside reservoir such as surface water, not electrons released by lattice-oxygen evolution. Device-level leakage in Fig. S2A persists over repeated loops, so the "transient" character is not shown for devices. The Discussion's weaker wording, "contributes directly to the measured leakage current" (p. 12), fits the calculation only if the contribution is a small fraction of the total. If "produces leakage" is read causally (the reaction opens conducting paths that then carry ordinary current), the budget does not apply, but that causal link is not measured either (added in Phase 7).

**Literature.** None cited for the electron-source claim.

**Alternatives.** Conduction through a transient conducting path (breakdown filament or locally reduced region) that forms while the film deforms and opens when it delaminates or blisters. This fits both the transience and the magnitude. Nothing excludes it.

**Standard practice.** P-12, P-15: a Faradaic attribution normally comes with a charge balance against the reacted amount.

**Strongest reading.** At tip scale, nA leakage is transient and coincides in space and time with roughening (B-04, B-05). The electrons cannot be mainly reaction electrons from lattice oxygen, whatever the unstated scan parameters within the swept range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-04, E-06
- **Basis:** paper: Fig. 2K (30–50 nA), Fig. 2I–J (scan size), Fig. S2A; calculation M-2 in 05_methods.md
- **Would settle it:** the integrated charge through the strip compared with the oxygen lost from it (EELS O-K before and after)
- **Summary:** Transient tip-scale leakage is shown, but the charge passed exceeds what lattice-oxygen evolution can supply by ≥4× (typically 10²–10³×).

### E-08: Conduction only while oxygen is released; reverts to insulating

**Check.** The conduction pattern is as in B-04 and B-05 (one map, nA sensitivity). "While oxygen is being released" assumes the reaction (E-06), which is not detected, and the charge budget (E-07) shows the current is not mainly reaction-borne. "Reverts to an insulating state" holds at the ≈1 nA level of the 0–55 nA map.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-04, E-06
- **Basis:** paper: Fig. 2K
- **Would settle it:** time-resolved current at a fixed tip position through the roughening event, with a logarithmic amplifier
- **Summary:** Current coincides with active roughening in one map; the link to oxygen release is assumed and "insulating" means below ~1 nA.

### E-09: Robust switching requires complete suppression of OER

**Check.** This follows only if the OER pathway (E-06) and its role in leakage (E-07) hold. Neither is demonstrated. No experiment varies the OER pathway independently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-06, E-07
- **Depends on:** E-06, E-07
- **Basis:** paper: p. 12
- **Would settle it:** a film in which OER is suppressed by a single controlled change, with yield measured
- **Summary:** The design rule rests on a reaction pathway that is not demonstrated.

## Group E summary

- Verdicts: 0 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-06, E-07
- Registry changes made in this phase: none
