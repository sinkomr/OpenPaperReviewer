# Scrutiny, group E: Vortex trapping, moat recommendation and context

### E-00: Flux trapping background

**Check.** The preprint of [8] states the same problem and etched-moat remedy [C-005]. The other sources cited in Sec. 1 were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Established background.

### E-01: TDGL trapping

**Claim (verbatim).** "A time dependent Ginzburg-Landau simulation indicates that an implanted region can capture and hold a vortex." (Abstract)

**Internal evidence.** Fig. 6 shows vortex cores in two weakened discs after 2000 τ0 with ε = 0.667. Disc size, strip size, ξ, κ, field, drive and code are not given, and the change in resistivity is not modelled. One snapshot does not itself show the history.

**Literature.** Pinning at regions of weakened superconductivity is ordinary Ginzburg-Landau physics.

**Alternatives.** Trapping at notches also appears.

**Standard practice.** Parameters and a time series (P-2, P-23).

**Strongest reading.** As written, for a 2D model with assumed parameters; it says nothing about pinning strength, as Sec. 3.5 notes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5; paper: Fig. 6
- **Summary:** As a hedged model statement it holds: a locally weakened disc traps a vortex.

### E-02: Written region traps

**Claim (verbatim).** "The TDGL simulation of Section 3.5 shows that the region written at the lowest fluence captures and holds a vortex." (Sec. 3.6)

**Internal evidence.** Only Tc (7.4 K) is taken from the experiment; geometry and other parameters are not the written region's or are not stated.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-23.

**Strongest reading.** A disc with the line's Tc can hold a vortex in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.5
- **Would settle it:** State parameters and simulate the written geometry.
- **Summary:** The simulation has circular discs with an assumed ε, not the written line.

### E-03: Lowest useful implant

**Claim (verbatim).** "In a 100 nm film at 70 keV, the lowest fluence that produced a separate line transition, 4.5 × 10¹⁷ ions/cm² in the beam spot, reduced TC of the implanted region to 7.4 K and removed only about 8 nm of the film." (Sec. 3.6)

**Internal evidence.** Tc 7.4 K matches Fig. 4c. Sec. 2.3 states trench depth was measured only on 200 nm chips; Fig. 2 is for 200 nm. See B-06 for the shoulder at 9.1e16.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-19.

**Strongest reading.** At 4.5e17 the 100 nm line has Tc 7.4 K; an equivalent line on 200 nm film is 8 nm deep.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Sec. 2.3; paper: Fig. 4c
- **Would settle it:** AFM on the 100 nm chip.
- **Summary:** The 8 nm depth was measured on the 200 nm chip, and the lower fluence also shows a shoulder.

### E-04: Recommended implant

**Claim (verbatim).** "From these results we suggest a starting ion energy and fluence for implanted moats in a 100 nm Nb ground plane at 4.2 K" (Abstract)

**Internal evidence.** The suggestion is 70 keV Si at about 5e17 /cm² in the beam spot, i.e. a line of 5e11 /cm. Its J_C at 4.2 K was not determined (C-08); Tc = 7.4 K gives 4.2/7.4 = 0.57, so suppression at 4.2 K may be modest. Pinning rests on the simulation (E-02); flux was not measured. 'In the beam spot' matters: a 2D moat dosed at 5e17 /cm² would, at the static yield, lose 5e17 × 1.33 / 5.55e22 = 120 nm, more than the film (about 30 nm at the paper's steady-state net yield of 0.33). The paper's broad-beam figure (1e17) is the areal number.

**Literature.** None.

**Alternatives.** Higher fluence may be needed for useful contrast at 4.2 K.

**Standard practice.** Measure J_C at operating temperature and flux trapping (P-10, P-21).

**Strongest reading.** A line fluence of 5e11 /cm at 70 keV is a low-damage starting point for a parameter study of focused-beam lines.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4; paper: Sec. 3.6; paper: Fig. 5c
- **Would settle it:** Field-cooled imaging of moats at several areal fluences.
- **Summary:** No J_C at 4.2 K for that implant, and the number is a beam-spot fluence for a FIB line, not an areal dose.

### E-05: Broad-beam equivalent

**Claim (verbatim).** "In this measure the suggested implant, 5 × 10¹¹ ions/cm, is approximately 1 × 10¹⁷ ions/cm²." (Sec. 3.6)

**Internal evidence.** 5e11 cm⁻¹ / 53e-7 cm = 9.4e16 cm⁻². The abstract and conclusion call it an estimate; the text says it is untested. It inherits the uncertainty of l (A-04).

**Literature.** The outside comparison offered for it is made at the wrong energy per atom (E-06).

**Alternatives.** Not applicable.

**Standard practice.** Broad-beam test.

**Strongest reading.** As written, as an order-of-magnitude conversion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.6
- **Summary:** The division is right and the paper calls it an untested estimate.

### E-06: Nitrogen comparison

**Claim (verbatim).** "nitrogen implantation of 120 nm thick Nb films at 100 keV reduces TC from 9 K to a minimum of 3 K at 1.0 to 1.5 × 10¹⁷ ions/cm² [29], and SRIM gives 2.2 times as many vacancies per ion for 70 keV Si as for 100 keV N, so the two results are of the same order." (Sec. 3.6)

**Internal evidence.** Sec. 2.2 states the SRIM run used 100 keV N ions. The comparison also sets a Tc of 3 K (N) against 7.4 K (Si at 1e17 areal).

**Literature.** The journal abstract of [29] reads: implanted near 5 K with 100 keV N2+ ions; Tc falls from 9 K to 3 K at 1.0–1.5e17 N/cm² [C-001]. Each N carries about 50 keV. Full text not opened.

**Alternatives.** The vacancy ratio at 50 keV per N would differ from 2.2 (not recomputed here); implantation at 5 K also retains more damage than at room temperature. The paper’s "100 keV" is literally the molecular-ion energy, and both fluences are near 1e17, so an order-of-magnitude agreement may survive.

**Standard practice.** Compare at matched energy per atom and matched damage (P-13).

**Strongest reading.** Ion implantation near 1e17 /cm² lowers Nb Tc substantially in both studies; the vacancy-per-ion comparison is made at the wrong energy per atom.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Sec. 3.6
- **Would settle it:** Rerun SRIM at 50 keV per N and compare Tc against displacements per atom.
- **Summary:** The source used 100 keV N2+ molecules (50 keV per N) at 5 K, but SRIM was run for 100 keV N ions.

### E-07: Upper bound

**Claim (verbatim).** "A focused line is flanked by unimplanted Nb, so this fluence is an upper bound for a broad beam." (Sec. 3.6)

**Internal evidence.** Flanking Nb would raise the line Tc, which supports the direction. The fluence also depends on l (A-04), on Si retention, and on how damage from a 2D implant compares; no bound is derived.

**Literature.** None.

**Alternatives.** Surface recession and composition under broad beam differ.

**Standard practice.** Broad-beam measurement, which the paper calls for.

**Strongest reading.** Proximity alone would make a broad beam need no more fluence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.6
- **Would settle it:** A broad-beam fluence series.
- **Summary:** Proximity favours the bound, but retention, sputtering and width assumptions are not bounded.

### E-08: 200 nm needs more energy

**Claim (verbatim).** "A 200 nm film requires a higher ion energy, because the only fluence that modified its full thickness at 70 keV also sputtered almost half the film." (Conclusion)

**Internal evidence.** Sec. 3.3 argues that the plateau and second transition show no undamaged Nb beneath the line; both appear at all four Exp. 1 fluences (Fig. 4b). So by that argument more than one fluence modified the full thickness. 87/200 = 44 % is correct. A higher energy may still be needed for Tc below 4.2 K, which only the top fluence achieves in Fig. 4b.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-12.

**Strongest reading.** At 70 keV only the top fluence brought the 200 nm line Tc below 4.2 K, at the cost of 44 % of the thickness.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Reword, and test a higher energy.
- **Summary:** Sec. 3.3 infers from plateaus, seen at all four fluences, that no undamaged Nb remains.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
