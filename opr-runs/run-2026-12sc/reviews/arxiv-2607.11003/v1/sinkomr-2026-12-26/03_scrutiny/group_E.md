# Phase 3: Group E, Interpretation and mechanism

### E-01: δ from c-axis

**Claim (verbatim).** "suggesting an increase in the oxygen deficiency parameter 𝛿 in YBa2 Cu3 O7−δ from 0 to approximately 0.5" (Results, p. 7)

**Internal evidence.** The measured change in c is 0.022 Å. The resistive midpoint of 75 K is above the roughly 60 K that δ ≈ 0.45-0.5 gives in bulk YBCO.

**Literature.** For crystals, c = 11.763 Å at 6+x = 6.45 and 11.783 Å at 6.35, and Tc is on the 60 K plateau for x = 0.5-0.75. The published c-to-p relation [C-008] gives p ≈ 0.17 at 11.691 Å and p ≈ 0.14 at 11.713 Å (p = 11.491y + 5.17 × 10⁹ y⁶, y = 1 − c/11.8447), against p ≈ 0.1 for 6+x = 6.5. Films on STO tend to have c no larger than crystals at equal doping [C-014], which does not move the estimate toward δ = 0.5.

**Alternatives.** Strain, cation disorder and peak-fit error also move c by 0.02 Å.

**Reply from the paper.** The reflectometry puts the deficiency in the top layer only (δ ≈ 0.1 below, 0.45 above, p. 6), so one c value could average two layers. The paper reports a single c of 11.713 Å and no second component, and draws δ from that value (p. 7), so the XRD as reported does not give δ ≈ 0.5. An unresolved, weaker component at larger c is not excluded. The verdict does not rest on the resistive Tc, which could come from the less deficient layer.

**Strongest reading.** The longer c is consistent with a modest oxygen loss (Δδ of order 0.1-0.2).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4; paper: Fig. 4; C-008
- **Would settle it:** Spectroscopic hole-doping measurement, or an O2 anneal of the trilayer to see whether c and Tc recover.
- **Summary:** A 0.022 Å change corresponds to a much smaller oxygen change; δ = 0.5 would mean c near 11.75 Å and Tc near 60 K.

### E-02: origin of the elongation

**Claim (verbatim).** "This slight elongation of the c-axis is attributed to strain relaxation effects at the interface, because of oxygen depletion" (Results, p. 7)

**Internal evidence.** No in-plane lattice data, no anneal and no thickness series separates strain from oxygen loss.

**Strongest reading.** c is slightly longer in the trilayer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Reciprocal-space map plus an oxygen anneal.
- **Summary:** Strain relaxation and oxygen loss are both asserted and not separated.

### E-03: percolation and grain decoupling

**Claim (verbatim).** "This significant difference between 𝑇𝑐 from the R(T) curve and that of the ZFC magnetization of the YBY film, reflects BTO-induced progressive decoupling of superconducting YBCO grains" (Results, p. 8)

**Internal evidence.** The only evidence is the gap between the two transition temperatures and the small moment. No current or field dependence, AC susceptibility, critical current or microscopy of the grain network is shown.

**Literature.** A percolation picture of cuprates exists [C-007], but it concerns intrinsic nanoscale inhomogeneity, not BTO-induced decoupling.

**Alternatives.** (1) The M piece differs from the R piece, or is damaged or small: p. 8 calls them curves of "the same film", but no piece, dimensions or orientation is given, and the signal is about 60 times weaker than the single film's. (2) Field orientation or size differing between the two M(T) runs: not excluded. (3) The current path uses whichever YBCO layer or region has the highest Tc while the moment is dominated by another: not excluded. (4) The paper's account of zero resistance without screening between 68 and 55 K is a filamentary path of higher-Tc regions (p. 8). That is possible, but no measurement tells it apart from (1)-(3).

**Standard practice.** Jc(H,T) or AC susceptibility versus drive on the same patterned piece (P-17, P-19).

**Reply from the paper.** The reference film agrees in both probes and the trilayer does not (p. 9), and both trilayer curves are of "the same film" (p. 8). This establishes the difference (D-08), not that grains exist that the BTO has decoupled: no grain, weak-link or field dependence is measured.

**Strongest reading.** Transport and ZFC magnetisation of the trilayer disagree; inhomogeneity is one possible reason.

Headline: this is the discussion's central reading of the data and the basis of the conclusion that the two probes separate percolative artefacts.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5; paper: p. 3; C-007
- **Would settle it:** R(T), M(T) and AC susceptibility on the same specimen with known geometry, then each YBCO layer separately.
- **Summary:** No measurement of grains or weak links; geometry, specimen and layer-selection explanations are untested.

### E-04: percolation threshold

**Claim (verbatim).** "exceeds the critical percolation threshold (𝑓𝑐 ≈ 0.5–0.6) in two- and three-dimensional networks" (Results, p. 8)

**Literature.** Reference 33, cited in the next sentence, states site-percolation thresholds of about 0.3 (3D) and 0.6 (2D) [C-007].

**Internal evidence.** The next sentence says a minority fraction can form the path, which a threshold of 0.5-0.6 would not allow.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Use the threshold for the stated dimensionality.
- **Summary:** The cited work gives about 0.3 in three dimensions and 0.6 in two.

### E-05: ZFC as volume average

**Claim (verbatim).** "In contrast, the ZFC magnetization reflects a volume-averaged diamagnetic response" (Results, p. 8, Eq. 1)

**Internal evidence.** Eq. 1 is asserted. In the Meissner and critical states the moment comes from currents circulating around connected regions; a closed superconducting loop or sheet screens everything it encloses, whatever that interior is. ZFC signal therefore depends on connectivity, geometry and demagnetisation, not only on the local volume fraction.

**Alternatives.** Not applicable.

**Strongest reading.** For fully decoupled grains small compared with the sample, the ZFC moment sums grain contributions; that case is not shown to apply.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1
- **Would settle it:** Field-cooled and ZFC data with drive or field dependence to establish whether grains are decoupled.
- **Summary:** Screening currents are non-local, so a ZFC moment is not an integral of a local susceptibility and overstates superconducting volume.

### E-06: carrier-density gap law

**Claim (verbatim).** "where spatial variations in the hole concentration 𝑛ℎ induced by interfacial polarization and strain lead to local suppression of superconductivity" (Results, p. 9, Eq. 2)

**Internal evidence.** Eq. 2 is not used: no n_h, n_QCP or gap value is given.

**Literature.** The cited thin-film doping study reports critical current against carrier density [C-010]; the expression was not found in its text.

**Strongest reading.** Tc of YBCO depends on hole doping, which is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 2; C-010
- **Would settle it:** A source or derivation for Eq. 2 and an estimate of the induced Δn_h.
- **Summary:** Eq. 2 is not found in the cited work and nQCP and nh are never evaluated.

### E-07: Josephson weak links

**Claim (verbatim).** "the BTO/YBCO interfaces effectively form Josephson weak links between superconducting regions, broadening the transition and decoupling grains" (Results, p. 9)

**Internal evidence.** No critical current, field dependence or I-V data. The BTO layer separates the YBCO layers along z; it does not by itself make links between grains within a layer.

**Strongest reading.** Weak links are a possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Jc(H) on patterned bridges in each layer.
- **Summary:** No weak-link signature was measured.

### E-08: transition width 20 K

**Claim (verbatim).** "yielding a large apparent transition width ΔTc ≈ 20 K38" (Results, p. 9)

**Internal evidence.** Fig. 5b: onset near 55 K and still falling at 9 K, so the magnetic width exceeds 40 K. 20 K equals 75 K minus 55 K, a difference between two probes and two definitions.

**Literature.** The attached reference concerns ferroelectric field-effect modulation [C-003].

**Reply from the paper.** The sentence sets the higher-Tc regions seen by transport against the majority seen by magnetisation (p. 9), so "apparent transition width" means the separation TcR − TcM = 75 − 55 = 20 K. That separation is in Figs. 4 and 5b; only the name "width" is wrong.

**Strongest reading.** The resistive and magnetic transition temperatures of the trilayer are about 20 K apart.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; paper: Figs. 4, 5b
- **Would settle it:** State the definition of the width.
- **Summary:** 20 K is the separation between the resistive and magnetic Tc, not a width; the magnetic transition is still incomplete 46 K below onset.

### E-09: reference film agrees in both probes

**Check.** Onsets 86 K (M) and 89 K (R). The magnetic transition is much broader than the resistive one, so "identical" holds for onsets only. One film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Onsets agree to a few kelvin.

### E-10: strain contribution

**Claim (verbatim).** "(1) Minimal strain effect (𝑐YBCO = 11.71 Å, 𝜖𝑐 ≈ +0.25%, Δ𝑇𝑐 < 2 K)" (Results, p. 9)

**Internal evidence.** ε_c = (11.713 − 11.68)/11.68 = 0.28%. No in-plane strain or dTc/dε is given.

**Strongest reading.** The out-of-plane strain is small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** In-plane lattice parameters and published dTc/dε values.
- **Summary:** The bound of 2 K has no derivation and in-plane strain was not measured.

### E-11: underdoping dominates

**Claim (verbatim).** "(2) underdoping dominates 𝛿 ≈ 0.45 (YBa2 Cu3 O6.55 ) from BTO growth oxygen loss" (Results, p. 9)

**Internal evidence.** Rests on C-05 (SLD) and E-01 (c-axis). Bulk YBCO at 6.55 has Tc near 60 K, below the measured resistive 75 K. The layer said to be underdoped is the top one, grown after the BTO, not the one exposed to BTO growth from above.

**Literature.** c = 11.713 Å corresponds to p ≈ 0.14 [C-008].

**Alternatives.** Disorder, interdiffusion (Ti or Ba into YBCO), strain.

**Strongest reading.** Some oxygen deficiency in the trilayer is plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4-9; C-008
- **Would settle it:** Ex-situ O2 anneal of the trilayer: recovery of Tc would show oxygen loss.
- **Summary:** δ = 0.45 conflicts with c and Tc, and no test ties oxygen loss to the BTO growth step.

### E-12: roughness and coherence length

**Claim (verbatim).** "(3) roughness gradient (0.4→1.2 nm) reduces effective top YBCO thickness below coherence length 𝜉𝑁" (Results, p. 9)

**Internal evidence.** The top YBCO layer is about 140-150 nm thick (Fig. 3b, p. 5). Subtracting a roughness of about 1 nm, or even 4 nm, leaves more than 130 nm. The coherence length of YBCO is of order 1-2 nm (field background, not needed for the argument since ξ_N would have to exceed 130 nm). 0.4 nm appears nowhere else. ξN is not defined; if it meant a normal-state coherence length far longer than that of YBCO, a change of about 1 nm would still not take a 140 nm layer across it unless ξN happened to lie within that 1 nm.

Severity: the paper calls underdoping the dominant cause (p. 9, item 2), and neither the conclusion (p. 10) nor the abstract mentions roughness, so removing item (3) leaves them as written.

**Strongest reading.** Interfaces and surface are rough on the nm scale.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Fig. 3b; paper: p. 6
- **Would settle it:** A thickness series, or removal of the item.
- **Summary:** A roughness near 1 nm cannot bring a layer about 140 nm thick below a coherence length of nanometres.

### E-13: ferroelectric-superconducting coupling

**Claim (verbatim).** "𝑇𝑐 suppression in YBCO/BTO/YBCO reveals ferroelectric-superconducting coupling" (Conclusion, p. 10)

**Internal evidence.** The evidence is one trilayer compared with one bare YBCO film. The two differ in the BTO layer's presence, extra growth steps, total thickness, oxygen exposure history and surface roughness. The discussion's numbered causes of the suppression are strain, oxygen loss and roughness (p. 9), none of which involves polarisation. The polarisation state of the trilayer at low temperature is not measured, and the conclusion itself proposes gating as future work (p. 10).

**Literature.** Coupling is demonstrated elsewhere by reversing the polarisation and seeing Tc move [C-002] [C-003].

**Reply from the paper.** Pages 8-9 say the BTO polarisation can electrostatically change the hole density in the adjacent YBCO (Eq. 2). This is stated as a possibility: no polarisation state, induced carrier density or affected depth is measured or estimated, and the published demonstration on a cuprate used ultrathin films [C-002], whereas the layers here are about 140 nm.

**Alternatives.** Oxygen loss, interdiffusion, growth-induced disorder, strain, contact to a different layer: none excluded.

**Standard practice.** Switch the polarisation in situ, or compare with a paraelectric spacer (SrTiO3) grown identically (P-18).

**Strongest reading.** The trilayer has a lower Tc than a single film; its cause is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5; paper: pp. 7-10; C-002
- **Would settle it:** A YBCO/SrTiO3/YBCO control grown identically, and Tc of an ultrathin YBCO/BTO device for the two polarisation states.
- **Summary:** No polarisation switching or non-ferroelectric control; the electrostatic effect is only proposed, and the listed causes of suppression are strain, oxygen loss and roughness.

### E-14: probes separate artefacts

**Claim (verbatim).** "combined transport and magnetization distinguish intrinsic effects from percolative transport artifacts" (Conclusion, p. 10)

**Internal evidence.** Disagreement shows inhomogeneity or a measurement difference. It does not by itself assign the suppression to an intrinsic coupling.

**Strongest reading.** Combining probes reveals a discrepancy that transport alone would miss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** A control sample analysed the same way.
- **Summary:** The two probes disagree but nothing identifies which part is intrinsic.

### E-15: need for several probes

**Claim (verbatim).** "These findings highlight the need to combine multiple techniques to characterize BTO/YBCO heterostructures" (Abstract)

**Internal evidence.** Transport alone would report about 75 K; magnetisation shows no diamagnetism until about 55 K. Whatever the cause, a single probe would mislead.

**Literature.** Routine good practice.

**Alternatives.** A geometry or specimen difference would still argue for checking.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two probes give very different results for the trilayer.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 9 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-13
- Registry changes made in this phase: none
