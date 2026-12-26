# Phase 3: Group C, composition and doping

### C-01: Hole doping by delithiation

**Claim (verbatim).** "Secondary ion mass spectroscopy (SIMS) and X-ray photoelectron spectroscopy (XPS) show that the resulting phase is hole-doped through de-lithiation during the reduction." (Abstract, p.1)

**Internal evidence.** XPS on the polished layer gives Li0.96±0.225NbO1.83±0.187 (p.7), which shows no Li deficiency, though its uncertainty and range (Li0.61-1.13) do not exclude one. The delithiation evidence is a Li2+/NbO+ ratio 12-22 times below the LiNbO3 control (Fig. 5a), a comparison across different matrices, near the surface only, after an NH4Cl/methanol wash. The paper says the Li stoichiometry deeper in the sample "requires additional study" (p.6) and later that the average Li composition is "largely unchanged" (p.11). SIMS also shows a large H increase, which by the paper's own account is electron doping. No Hall or thermopower measurement fixes the sign of the carriers. The average Nb valence +3.86 is not compatible with the XPS composition (+2.70, C-06).

**Literature.** Superconductivity in Li1-xNbO2 is reported for Li-deficient material [C-005], so hole doping is a reasonable hypothesis. Howard et al. report that even water removes Li from LiNbO2 [C-001].

**Alternatives.** Li loss or H uptake during the wash or air exposure; SIMS matrix effects; surface oxidation raising the XPS Nb valence. Nothing in the paper excludes these.

**Standard practice.** A washed, unreduced or unwashed-reduced control and a bulk composition measurement (P-3, P-11).

**Strongest reading.** The reduced surface differs from LiNbO3 in Li-cluster yield and H content, and the Li is unevenly distributed. That the superconducting phase is hole-doped by delithiation is not shown. It is rated Critical because no narrower form of the hole-doping statement is established by these data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs 5 and 6, p.7 composition; C-001
- **Would settle it:** Hall or Seebeck sign together with a bulk Li determination (ICP-OES, NMR or neutron diffraction) on the measured layers.
- **Summary:** XPS gives Li/Nb near 1, the composition and valence do not balance, and carrier sign is not measured.

### C-02: Li2+/NbO+ ratio

**Check.** Fig. 5a: control about 5-6, reduced 0.25-0.4 below 100 s, a factor of 12-22. This is at least what the text says. It is a secondary-ion ratio, not a concentration.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Below the surface layer the ratio is at least an order of magnitude under the control.

### C-03: H-/NbO2- increase

**Claim (verbatim).** "the reduced LiNbO2 samples show almost an order of magnitude increase in the H- /NbO2- ratio" (Sec. 2.1, p.6, Fig. 5b)

**Internal evidence.** Fig. 5b (log scale): control about 0.02-0.04, reduced 2 falling to 0.9. The factor is about 30-80, between one and two orders of magnitude. The text therefore understates the H signal, which matters for the doping balance (C-01).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** The H-/NbO2- ratio rises by well over an order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** State the ratio from the profile data.
- **Summary:** The plotted increase is about 30-80 times, not almost ten times.

### C-04: SIMS shows delithiation and hydrogenation

**Claim (verbatim).** "After reduction, SIMS shows that both delithiation and hydrogenation have occurred during the process." (Sec. 2.1, p.6)

**Internal evidence.** Fig. 5 shows lower Li2+/NbO+ and higher H-/NbO2- than the LiNbO3 control to the depth sputtered (about 600 s; depth not converted to nm). The paper states that SIMS probes only the upper region.

**Literature.** Water treatment is reported to remove 10-11 % of Li from LiNbO2 [C-001].

**Alternatives.** Ion yields differ between an insulating oxide and a metallic lower oxide; a dimer ion such as Li2+ depends non-linearly on Li content; the NH4Cl/methanol wash and air can add H and remove Li. No control separates these from reduction.

**Standard practice.** Matrix-matched standards for quantitative statements (P-11).

**Strongest reading.** The near-surface region of the reduced, washed sample probably contains more H and less or redistributed Li than LiNbO3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Sec. 5.1-5.2
- **Would settle it:** SIMS of an LiNbO3 crystal and an LiNbO2 standard put through the same wash, or ion-implanted standards; nuclear reaction analysis for H.
- **Summary:** Near-surface ion ratios change strongly, but cross-matrix ratios and no wash control limit the inference.

### C-05: Average Nb valence +3.86

**Claim (verbatim).** "The ratio of Nb5+ and Nb3+ gives an average oxidation state of +3.86." (Sec. 2.1, p.7, Fig. 6c)

**Internal evidence.** The fit (Fig. 6c) splits the signal into Nb5+ and a doublet at about 203.7 eV (text: 203 eV) labelled Nb3+. With 5x + 3(1-x) = 3.86 the Nb5+ fraction is 0.43. The polished surface was evidently exposed to air; no transfer conditions are given. The same section's composition, Li0.96NbO1.83, implies Nb +2.70.

**Literature.** Howard et al. give 204.1 eV for Nb3+ and see a Nb5+-like component from an over-oxidized surface in pristine LiNbO2 crystals [C-001]. A niobium-film study lists NbO at 203.6 eV and Nb at 202.1 eV [C-012].

**Alternatives.** The 203.7 eV doublet could be NbO-like Nb2+; the Nb5+ component could be a native oxide formed after polishing, which XPS (a few nm) weights heavily.

**Standard practice.** Reference-anchored assignments and control of air exposure (P-10).

**Strongest reading.** The polished surface contains both strongly reduced Nb and Nb5+; the bulk average valence is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c and p.7 composition; C-001; C-012
- **Would settle it:** Depth-profiled or in-vacuum-cleaved XPS, or bulk-sensitive Nb K-edge XANES with standards.
- **Summary:** The low-energy doublet's assignment, the surface origin of Nb5+ and charge balance are all open.

### C-06: XPS bulk stoichiometry

**Claim (verbatim).** "the elemental ratio calculated from XPS in the bulk of the LiNbO2 sample suggests a stoichiometry of Li0.96" (Sec. 2.1, p.7)

**Internal evidence.** The paper notes the Li 1s / Nb 4s overlap and a range Li0.61-Li1.13. Charge balance of Li0.96NbO1.83 gives Nb = 2×1.83 - 0.96 = +2.70, against +3.86 from Nb 3d; reaching +3.86 would need about 1.2 hydride ions per Nb or a large surface oxygen excess. Fig. S2c shows the polished surface has two large O 1s components, so which oxygen was counted matters and is not stated.

**Literature.** Not needed.

**Stated caveat.** The paper words this as a suggestion and states the uncertainties, range and line overlap (p.7); what remains is a clarification, and the doping consequences are carried by C-01 and C-05.

**Alternatives.** Surface hydroxide, carbonate or native oxide; fitting constraints.

**Standard practice.** Bulk analysis is needed for a bulk stoichiometry (P-10).

**Strongest reading.** The polished surface has Li/Nb of order one with large uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7, Fig. 6d, Fig. S2c
- **Would settle it:** ICP-OES with O analysis on dissolved, mechanically separated reduced layers.
- **Summary:** It is a surface composition with overlapping lines and does not balance with the stated Nb valence.

### C-07: Li-rich as-reduced surface

**Check.** Fig. S1a shows a dominant Li 1s peak (Li:Nb about 7:3) and Fig. 5a a ratio near 100 at the surface; both indicate Li enrichment there. S1's caption points to "Figure 3(a)" where Figure 5(a) is meant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 5a, S1a
- **Summary:** The as-reduced surface shows a dominant Li 1s peak and a high SIMS Li signal.

### C-08: No metallic Nb clusters at the surface

**Claim (verbatim).** "our conclusion that no metallic niobium clusters are formed at the surface during the hydride treatment process." (Sec. 2.1, p.7)

**Internal evidence.** Fig. 6c and S1b show no resolved 202 eV peak, which argues against much metallic Nb in the outermost few nanometres of those samples. It says nothing about Nb beneath an oxide or hydroxide crust. Fig. 3 has an unfitted 38.5° peak and Fig. 4b its strongest peak at 38.6°.

**Literature.** Nb metal 3d5/2 is near 202.1 eV [C-012].

**Alternatives.** Buried Nb; Nb covered by surface compounds (the as-reduced surface is Li-rich, C-07).

**Standard practice.** P-9, P-10.

**Strongest reading.** XPS does not detect metallic Nb in the outermost few nanometres of the measured samples (Fig. 6c, S1b), and powder XRD shows no major Nb phase (Fig. 3). Absence of Nb clusters in the surface region as a whole is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 3, 4b, 6c, S1b
- **Would settle it:** Surface XRD with Nb indexed or excluded; magnetization of the sample after removing the surface layer.
- **Summary:** XPS excludes much Nb only in the outer nanometres; the peak at the Nb position is unaddressed.

### C-09: Local Li deficiency induces superconductivity

**Claim (verbatim).** "while the average Li composition remains largely unchanged, significant lithium deficiency is present locally in the sample, inducing superconductivity in approximately 77% of the LiNbO2 volume." (Sec. 3, pp.11-12, Fig. S3)

**Internal evidence.** Fig. S3 is a single 6Li+ intensity map, brightest at the field edges, with no stated sputter depth and no comparison map of LiNbO3. It shows clustering of Li signal, not a measured deficiency in the matrix. An average of Li ≈ 1 with deficient grains would require Li-rich regions holding the excess; their amount is not measured. The 77 % is a shielding number (E-02).

**Literature.** Not needed.

**Alternatives.** Topography and crater-edge effects; Li compounds from the wash or air on the surface.

**Standard practice.** P-11.

**Strongest reading.** The Li signal is laterally inhomogeneous.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, p.11
- **Would settle it:** Correlated local Li mapping and local superconductivity (for example scanning SQUID or STM) on a polished interior.
- **Summary:** One lateral Li map with no depth or composition scale cannot show where Li is deficient or that it causes superconductivity.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
