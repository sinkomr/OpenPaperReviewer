# Group E: Interpretation and mechanism

Passages re-read: pp. 5–8; Fig. 3.

### E-01: NDP/ERDA combination links local changes to the total inventory

**Claim (verbatim).** "The combination of these complementary measurements therefore links the locally resolved changes in the lithium depth profile to the independently determined total lithium inventory." (p. 8)

**Internal evidence.** NDP was measured once, "Prior to the application of an electric voltage" (pp. 3–4), so it cannot show conservation during or after biasing; conservation rests on ERDA integrals alone (C-04). The one NDP value disagrees with the ERDA inventory by 15–23× (A-03), so it does not link to the ERDA profiles either. The p. 8 conclusion that "The conservation of the total lithium content, together with the reversible changes … demonstrates" internal redistribution therefore rests on ERDA only.

**Alternatives.** —

**Standard practice.** NDP before and after biasing, and an ERDA–NDP inventory cross-check (P-13, P-27).

**Strongest reading.** ERDA alone shows a redistribution with its own integral conserved within ≈ 3–4%; NDP contributes one pre-bias number that does not match ERDA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-03
- **Basis:** paper: pp. 3–4 (NDP only before bias); paper: Figs. 2–3 vs p. 4
- **Would settle it:** NDP measured after the bias sequence, with an inventory consistent with ERDA.
- **Summary:** NDP was measured only before biasing and disagrees with ERDA, so it links nothing to the bias result.

### E-02: Recovery excludes trapping, decomposition and beam effects

**Claim (verbatim).** "The recovery of the original lithium distribution excludes irreversible lithium trapping at the interface and suggests that the observed change results from reversible internal lithium redistribution rather than decomposition, permanent cathode delithiation, or beam-induced migration or loss." (p. 6)

**Internal evidence.** C-07 supports recovery within the scatter after one cycle. That excludes a persistent change in the Li profile larger than ≈ 2 at.% at ERDA's depth resolution (tens of nm, A-04). It does not exclude: a thin (few-nm) interphase below the resolution; beam effects that depend on bias (e.g. beam-enhanced mobility during the biased measurement) and relax afterwards; or a 1 V measurement taken on a different spot (not stated). No fluence, spot or beam-current data are given (P-25); Mathayan et al. [C-002] (abstract) report "significantly higher beam damage in batteries" for ToF-ERDA than for other ion-beam methods, so the point needs measurement, not argument.

**Strongest reading.** No irreversible Li-profile change above the ERDA resolution and scatter after one +1 V/0 V cycle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-002
- **Would settle it:** A fluence series at 0 V on one spot, and biased measurements repeated on fresh spots.
- **Summary:** Recovery after one cycle excludes large persistent changes, not sub-resolution interphases or bias-coupled beam effects.

### E-03: Reversible interfacial ionic polarization rather than loss or interphase

**Claim (verbatim).** "indicating reversible interfacial ionic polarization rather than irreversible lithium loss or permanent interphase formation." (abstract)

**Internal evidence.** "Reversible" is supported for one cycle (C-07), "rather than irreversible lithium loss" within ≈ 3–4% (C-04). "Interfacial" is not: the depletion spans the LCO range and the accumulation a band deeper that is wider than the whole LAGP layer, with 40–85% of it below the LAGP (C-02). "Ionic polarization", as the paper frames it (space charge, p. 7; "space-charge formation", abstract), has a magnitude test (P-15, P-29). The displaced charge density is σ = 2.06 × 10^15 × 1.602 × 10^−19 C = 330 µC/cm² with the paper's NDP inventory, or ≈ 7000 µC/cm² with the ERDA inventory (D-01). An uncompensated charge separation σ across distance d at 1 V requires σ ≤ ε0 εr V / d. Calculation, 1 V, ε0 = 8.85 × 10^−14 F/cm:

| εr \ d | 0.3 nm | 1 nm | 3 nm | 10 nm | 30 nm |
|---|---|---|---|---|---|
| 5 | 15 | 4.4 | 1.5 | 0.44 | 0.15 |
| 10 | 30 | 8.9 | 3.0 | 0.89 | 0.30 |
| 30 | 89 | 27 | 8.9 | 2.7 | 0.89 |
| 100 | 295 | 89 | 30 | 8.9 | 3.0 |

(µC/cm²). The observed displacement is tens of nm (Li centroid shift ≈ 208 × 10^15 at./cm² ≈ 23 nm; depletion and accumulation centres ≈ 100–300 nm apart). At d ≥ 10 nm the electrostatic limit is ≤ 9 µC/cm² even for εr = 100: 330 µC/cm² exceeds it 37–750 times (εr 100 to 5), and the ERDA-based value 800–16000 times. The result is most sensitive to d and εr; it scales linearly with V and fails only if d is sub-nm, which Fig. 3 excludes. So the observed Li movement cannot be an uncompensated space charge: it must be compensated by electrons (external current through the Cu collectors, or internal redox), i.e. a faradaic or pseudocapacitive process, or the profile change is not a real Li displacement. Neither possibility is tested: no current, charge or impedance was measured (P-28).

**Defence (Phase 7).** The authors could reply that "ionic polarization" need not mean an uncompensated space charge: in a mixed conductor such as LCO, a Li redistribution compensated by electrons is still a (chemical) polarization, and p. 7 says "The microscopic origin of this finite response remains unresolved". This does not rescue the claim as written: the abstract and p. 8 still present the result as "direct evidence for an interfacial ionic polarization process" and as insight into "space-charge formation", so the conclusions go beyond the stated caveat; an electron-compensated process needs the current that was not measured; and "interfacial" fails on the profile alone (C-02).

**Literature.** Swift & Qi [C-001] treat space-charge layers at open circuit and leave widths "to future work".

**Alternatives.** (i) Faradaic charge transfer (partial charging; Li entering Fe2O3 or reducing LAGP) — the direction of motion matches charging; with a stated "+1 V to the anode" it would be the reverse of the field direction for Li+ (C-01), so the polarity convention matters. (ii) Measurement artefacts (B-03, C-01). (iii) Interphase thinner than the resolution (E-02).

**Standard practice.** Chronoamperometry during each bias step, impedance before and after, and a magnitude check against electrostatics (P-15, P-28, P-29).

**Strongest reading.** A reversible, bias-driven redistribution of a few per cent to ≈ 10% of the ERDA-measured Li between the LCO and deeper layers, with no net loss within ≈ 3–4%, in one cycle; its mechanism (space-charge polarization, faradaic exchange or artefact) is not established, and its magnitude is at least ~40 times (NDP-based) and ~800 times (ERDA-based) too large for uncompensated space charge at 1 V over d ≥ 10 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: p. 5 (2.06 × 10^15 cm−2); C-001
- **Would settle it:** The current integrated over each bias step, compared with the ERDA-measured Li displacement.
- **Summary:** Reversibility holds for one cycle; the displaced charge is far beyond 1 V electrostatics, so "polarization" is unestablished.

### E-04: Redistribution over a nanometer-scale region

**Claim (verbatim).** "drives the redistribution of a limited population of mobile lithium ions over a nanometer-scale region" (p. 6)

**Internal evidence.** Fig. 3 shows depletion over ≈ 1450–3300 and accumulation over ≈ 3300–6000 × 10^15 at./cm² (beyond ±1.5 at.%: ≈ 1450–3000 and ≈ 3450–5500), i.e. ≈ 4000–4500 × 10^15 at./cm² in all (≈ 440–500 nm), essentially the whole stack (A-02) (C-02). The paper's own usage fixes what "nanometer-scale" means here: NDP's "few tens of nanometers" resolution is called "insufficient on the nanometer scale" (p. 3), and NDP is said to lack "the depth resolution required to resolve nanometer-scale redistribution within the approximately 450 nm-thick multilayer stack" (pp. 7–8). A change spread over ≈ 450 nm is coarser than that NDP resolution, so Fig. 3 is inconsistent with the claim in the paper's own sense. The ERDA resolution at that depth is not stated (A-04).

**Strongest reading.** Li redistributes over a region of a few hundred nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (extent of the 1 V difference); paper: p. 3 and pp. 7–8 (the paper's use of "nanometer-scale")
- **Would settle it:** A quantified width of the changed region with the depth resolution at that depth.
- **Summary:** The 1 V changes span ~4000–4500 × 10^15 at./cm² (~450 nm), most of the stack, not a nm-scale region.

### E-05: Only a limited mobile population; the majority immobile

**Claim (verbatim).** "the interface selects only a limited population of mobile lithium ions, while the majority of lithium remains immobile on the timescale of the experiment" (p. 6)

**Internal evidence.** The finite fraction (C-06) is equally explained by a limit set by the driving force (1 V, electrostatics or thermodynamics, E-03) or by time (bias duration not given), with all Li equally mobile. No time, temperature or voltage dependence was measured, which is what would separate a selected sub-population from a driving-force or kinetic limit.

**Strongest reading.** Only a fraction of the Li moved at +1 V in the time allowed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 5–6 (no time or voltage dependence)
- **Would settle it:** The redistributed fraction vs bias duration and vs voltage.
- **Summary:** A finite fraction does not distinguish a selected mobile population from a driving-force or time limit.

### E-06: Shallow-well ions respond, deep-well ions do not

**Claim (verbatim).** "Lithium ions associated with shallow potential wells or well-connected migration pathways can respond to the applied field, whereas those trapped in deeper energy minima remain immobile on the experimental timescale." (p. 7)

**Internal evidence.** Offered as an interpretation ("may play an important role", p. 7); no measurement tests it, and the amorphous state is itself unverified (A-01). [23] was located (record matches) but not read (C-007). The paper frames it as a possibility, so at most Minor.

**Strongest reading.** A plausible hypothesis consistent with, but not tested by, the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-01
- **Basis:** paper: p. 7
- **Would settle it:** Temperature dependence of the redistributed fraction, compared with the site-energy distribution of [23].
- **Summary:** An untested energy-landscape hypothesis; the amorphous state it assumes was not shown.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (F-01, F-03, F-04)
- Registry changes made in this phase: none
