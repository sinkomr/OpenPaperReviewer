# Group D: Localization, orientation and dipole results

### D-01: The 31 × 1 × 4 nm localization region

**Claim (verbatim).** "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm, as shown in Fig. 2(c)." (p. 4)

**Internal evidence.** Consistent between Abstract, Introduction, Results, Conclusion and Fig. 2c (230 to 261 = 31 nm; 6 to 10 = 4 nm; −157 to −156 = 1 nm). The region is the set of grid configurations that pass an interval-overlap test on six observables (B-01). What is not given: (i) the uncertainty on the 200 µV gate-referred shift, which is the only observable that pulls the lever-arm solution (z up to the spacer, Fig. 2b) into the oxide (Q-1); (ii) any confidence level for the combined region (calculation: six tests at 95 % each would give a joint 0.95^6 = 0.735 if the tests were independent; the overlap rule loosens this by an unquantified amount; the five lever arms are not independent, being from one joint fit [15]); (iii) a 1 nm lateral width equal to the 1 nm grid spacing (Q-3); (iv) a systematic budget beyond εr and sensing-dot electron number (B-03), with gate geometry from a nominally identical device (A-01) and a mirrored P3/P4 occupancy.

**Why the x width may be narrow.** Fig. 2d puts the result at the P/SS2 gate boundary, and the SS2 lever arm is 0.005 ± 0.05 µeV/mV against −5.6 for P. A narrow sliver is what a zero-crossing of the SS2 lever arm would give. This is speculation from the figure, not a finding: it assumes the crossing line is what fixes the x range, and if so the x position would follow the gate-edge placement in the model (roughly one-for-one, if the line tracks the edge) and might shift with εr. Falsified by a sensitivity run in which the x range moves by less than about 1 nm for a few-nm change in gate-edge position.

**Literature.** [15] (C-001) supplies the inputs; it gives no depth, host or dipole estimate of its own, and lists several candidate hosts. [14] (C-004) triangulates a single implanted Sb donor; its 68 % and 95 % contours (Extended Data Fig. 4) are of the order of 10 nm laterally (the reviewer's reading of the figure; no number is stated), so it is not a benchmark for 1 nm.

**Alternatives.** A different model or occupancy producing the same lever arms at a different place; an oblique dipole (D-08).

**Standard practice.** A localization with a stated confidence region from propagated uncertainties (P-22), validated with a model different from the one inverted (P-23, using C-012 for the term "inverse crime"; unverified judgement beyond that). The synthetic tests (Figs. 3, 7) use the same simulator to generate and invert, with uncertainties unlike the real ones: the real lever-arm intervals are mostly below the high-uncertainty case yet produce a volume of about 124 nm³ against about 7 × 10^5 nm³ there and about 220 nm³ in the reduced-uncertainty case (calculation), which the paper does not explain (Q-10).

**Strongest reading.** Within the nominal model and with the published intervals, the surviving configurations are a vertical dipole of 3 to 4 eÅ at 6 to 10 nm below the surface near the P/SS2 gate edge, spread over about 30 nm along y. The 1 nm width is at grid resolution and has no systematic budget behind it, and the region has no stated confidence level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 to 4, App. B, Fig. 2c, 2d, Fig. 6; C-001; C-012
- **Would settle it:** a sensitivity map of the region to gate-edge position, layer thicknesses, εr, αP and the shift's interval, with a stated joint confidence level; and a convergence test in grid spacing
- **Summary:** a nominal-model region exists, but its 1 nm width and its confidence are not established and no systematic budget supports them

### D-02: Located in the ALD aluminum oxide (Results statement)

**Claim (verbatim).** "Based on the overlap of the configurations consistent with the various experimental measurements, we determine that the TLF is located in the ALD aluminum oxide." (p. 4)

**Check.** Within the model the result sits at z = 6 to 10 nm, with the oxide at 0 to 15 nm (Fig. 1a): 6 nm from the gate/oxide interface and 5 nm from the oxide/cap interface. Fig. 2b shows that the lever arms alone allow oxide and top of spacer, so the oxide assignment rests on the shift, whose interval is not given (Q-1) and whose conversion uses an unsourced αP (A-02). A shift of a few nm in z under plausible changes in εr or αP cannot be excluded from the paper. The statement holds as a model result, with a margin of 5 to 6 nm that has not been tested.

- **Headline:** no (changed from yes: this is the Results statement of the model result; the abstract's headline version is D-04)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2b, 2c, Fig. 1a
- **Would settle it:** the z range of the surviving set under the shift's interval and αP and εr variation
- **Summary:** in the oxide in the nominal model, with a 5 to 6 nm margin whose robustness is untested

### D-03: Consistent with a vertical TLF of 3 to 4 eÅ

**Claim (verbatim).** "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ." (Abstract)

**Internal evidence.** Fig. 8 shows that five lever arms alone leave z-orientation at 3, 4 and 6 eÅ and adding the shift leaves 3 and 4 eÅ. The same number appears in text, abstract and Fig. 8.

**Calculation (rough order-of-magnitude check on magnitude).** For a vertical dipole p in the oxide, the P-gate lever arm is λ = p dE_z/dV. For parallel layers with the 2DEG grounded, E_z = V/d_eff with d_eff = t_ox + t_Si-SiGe·ε_ox/ε_Si = 15 + 52 × 10/12 ≈ 58 nm, so p ≈ λ d_eff = 5.6 × 10⁻³ eV/V × 58 nm = 3.3 eÅ. Varying the oxide εr from 8 to 12 gives d_eff of 50 to 67 nm and p of 2.8 to 3.8 eÅ (up to 4.0 if the electrons sit at the well centre), and the 95 % interval of λ_P (5.0 to 6.0 µeV/mV) moves it by −11 % and +7 %. This is a rough calculation for a TLF under the middle of a gate. It ignores gate edges and screening by neighbouring gates, and the paper places the TLF at the P/SS2 edge (Fig. 2d), where the vertical field of P is smaller than the plate value, so the plate estimate would underestimate p there, by up to about a factor of 2 (reviewer's reasoning, not computed). It agrees with 3 to 4 eÅ at the level of a factor of about 2 if the dipole is vertical, cannot separate 3 to 4 from 6 eÅ, and says nothing about location or orientation. The verdict on D-03 does not rest on it.

**Literature.** [15] (C-001) calls a vertical double well "plausible" and names a horizontal TLF at the P gate edge as an alternative. [18] and [17] (C-005, C-006) report measured dipoles up to 3.3 and 1.7 eÅ in other systems; the result is at or above the largest, which is a caveat on what kind of defect this is, not a contradiction.

**Alternatives.** Oblique dipoles and non-integer magnitudes are not searched (3 axes, 1 Å steps); signs of the displacement and of ε are not stated.

**Strongest reading.** In the nominal model, among axis-aligned orientations and integer-Å magnitudes, only vertical dipoles of 3 and 4 eÅ pass all six tests; an independent estimate gives the right magnitude for a vertical dipole.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Fig. 2b; C-001
- **Summary:** the abstract's hedged statement is what Fig. 8 shows; a rough plate-capacitor estimate gives the same order, about 3 eÅ, for a vertical dipole

### D-04: In the bulk of the ALD oxide, identifying the host material

**Claim (verbatim).** "within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source." (Abstract; Introduction)

**Internal evidence.** The step from a best-fitting position that lies in the oxide layer (the reviewer's wording) to "identifying the material hosting this individual charge-noise source" has no check on the model beyond D-01. The search excludes "the quantum well and the interfaces between layers" (p. 2), which at 1 nm sampling means the planes at the layer boundaries themselves, but it samples the planes on either side, so a boundary-hosted defect in an exact model would still appear at a neighbouring plane; the volume above the oxide (z < 0, gate metal) is not searched, and the abstract's own closing sentence (F-03) is about interfaces. The result is 5 to 6 nm from the nearest interface, which makes an interface host unlikely within the model; the model's accuracy in z is unquantified (D-02, B-03), and the margin has not been tested against the missing systematics. The authors state that further validation of the inferred locations is needed (Conclusion): there is no independent check of any position, by a second TLF or a deliberately placed defect. [2] (C-007) cannot distinguish a bulk-oxide origin from interfaces; [15] names several candidate hosts and takes no position.

**Alternatives.** An interface or near-interface defect with an oblique dipole, matched by a model whose geometry or occupancy is off by a few nm; a defect in the gate metal or at its grain boundaries (z < 0 not searched).

**Strongest reading.** In the nominal model, the TLF's best-fitting position lies within the oxide layer, away from its interfaces; the oxide is then the leading candidate host, a hypothesis that an independent measurement would test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p. 2 (search domain), p. 5 (Conclusion); Fig. 2c; C-001; C-007
- **Would settle it:** an independent location check, for example a second TLF or a deliberately placed defect, as the paper itself suggests, and a z-sensitivity study of the model (B-03)
- **Summary:** the oxide is the model-best location; "identifying the material" is stronger than a model-conditional position, with no validation

### D-05: Lever arms alone place the TLF in the oxide and top of the spacer

**Check.** Fig. 2b shows the lever-arm-only surviving set (vertical, 3, 4 and 6 eÅ) extending from the oxide into the upper spacer. The caption statement matches the figure. The mild point is the "only agreement ... vertically oriented" statement, which depends on axis-aligned orientations only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2b shows the set spanning oxide and top of the spacer

### D-06: The charge-trap model is ruled out

**Claim (verbatim).** "The measurements also rule out the charge-trap model considered in Appendix A." (Introduction)

**Internal evidence.** Appendix A tests three planes (0.1 and 1 nm below the gate-oxide interface and 1 nm above the well) over x ≈ −155 to −50 nm and y ≈ 160 to 285 nm, and the result (at least 2.4 mV against 200 µV, Fig. 5) is the same to within about 1.6 % across the first plane. The mapped x range does not reach the reported x = −157 nm. A trap would need to be within tunnelling range of a gate or reservoir, so the sampled planes cover the physically allowed cases (1 nm below gates; 1 nm above the well); for a 12-fold excess, a few tens of per cent error in the model does not change the conclusion. The conclusion is narrower than "the charge-trap model": it excludes a trap holding a full electron charge at those planes in this model, not a trap with partial or screened charge, or a trap at the oxide/cap interface.

**Strongest reading.** A full-charge trap at tunnelling range from a gate or the well would give a shift about 12 times the measured one; such traps are excluded in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: App. A, Fig. 5; C-001
- **Would settle it:** map traps over the full oxide and spacer volume, including the oxide/cap interface, and include the reported x range
- **Summary:** full-charge traps at the sampled planes are excluded by a factor 12 in the model; other trap configurations were not mapped

### D-07: Trap shift is at least 2.4 mV

**Check.** The Fig. 5 colour bars read 2420 to 2460 µV (0.1 nm), 2600 to 3100 µV (1 nm), 10 to 50 mV (66 nm), all above 2.4 mV, a factor of 12 or more above 200 µV, agreeing with the text. Order of magnitude (calculation): 2.4 mV × 0.053 eV/V = 127 µeV; an unscreened electron charge at an assumed 88 nm from the sensing dot in εr = 10 gives 1.6 meV, so a screening factor of about 0.08 would be needed to reproduce it. This is not an independent check (the factor is free and the distance is assumed); it shows only that the value is not implausible for a charge near metal gates. The measured 200 µV has no uncertainty in [15] (C-001), but a factor of 12 is robust to it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5 shows a trap shift of at least 2.4 mV, 12 times the measured 200 µV, in the paper's own simulation

### D-08: "Determined to be vertically oriented"

**Claim (verbatim).** "The TLF was determined to be vertically oriented, with an electric dipole moment consistent with charge displacements of both 3 Å and 4 Å." (p. 4)

**Check.** The abstract says "consistent with"; the Results say "determined". Only x, y and z orientations were searched, so an oblique dipole is not excluded, and [15] itself names a horizontal TLF near the P gate edge as an alternative. The data exclude the two horizontal axes in the model (Fig. 8). Dipole magnitudes were stepped in 1 Å, so "both 3 Å and 4 Å" means two grid values pass, not a determination.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 (3 axes, 1 Å steps), Fig. 8; C-001
- **Would settle it:** a search over oblique orientations and a finer magnitude grid
- **Summary:** vertical is the only axis-aligned orientation that passes; "determined" is stronger than the search supports

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: D-02 headline changed from yes to no; D-03 reworded to the hedged Abstract sentence and the Results sentence split off as D-08 (both recorded in the registry)
