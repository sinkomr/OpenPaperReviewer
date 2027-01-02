# Review of "Approaching Landauer's limit in a single superconducting vortex memory bit"

| | |
|---|---|
| Paper | arXiv:2610.37753v1 (listing also gives doi:10.1038/s41467-026-77988-x) |
| Notices on the paper | none found on the arXiv listing; the publisher page was not opened |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (cloud session) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives single vortices in pinning double wells of a Nb film, measures the first-harmonic displacement with a SQUID-on-tip, and converts its out-of-phase part into work per cycle. The measurement idea is sound and the weak-drive data show noise-assisted two-state (stochastic-resonance) behaviour convincingly, with hopping rates checked independently by noise spectra. The weaker part is the step from these data to a memory bit. The erasure cost is computed for one low-barrier well (#3) with a model whose well separation is about four times smaller than the measured displacement (a difference that projection on the force might explain), and the text quotes "about 5 times" the Landauer limit at 150 kHz where the paper's own Fig. 6b reads about 12. The most important point: "within an order of magnitude" holds roughly for the simulated low-barrier wells #3 and #4, not for the other two double wells analysed, and those two low-barrier wells forget their state in well under a millisecond.

**In plain language.** The experiment can sense how little energy is lost when a tiny magnetic whirlpool in a superconductor is pushed between two resting spots. That part works. The suggestion that this makes a memory using nearly the least energy physics allows is much weaker: the cheapest version cannot hold information for long, and versions that can hold it cost tens of times the minimum, though still far less than earlier devices quoted in the paper.

## 2. What the paper establishes

- **Measuring work without thermometry** (A-04, A-02, E-07). For a sinusoidal force only the first out-of-phase harmonic does net work, so lock-in images give W per cycle. A phase reference on a vortex-free line and a tilted-well null support it.
- **Two-state dynamics** (A-08, C-07, C-08, C-01, C-02). Telegraph noise identifies double wells; weak-drive work peaks with frequency; rates from noise spectra (7±2, 3±1 kHz) agree with fits (5±1, 3.1±0.4 kHz).
- **Low dissipation** (E-01, D-01). Measured average work spans about 2e-24 to 3e-20 J per cycle, well below the 1e-19 to 1e-18 J of the cited vortex works, and falls as a strong drive is slowed.
- **Thermodynamic consistency of the model** (D-05, D-06, D-07). The simulated single-shot cost tends to k_BT ln2 in the slow limit, and the factor of four between protocols is explained correctly. This review reproduced the Fig. 6b black curve from the stated parameters.
- **Robustness and side effects** (A-01, A-05, A-06, A-07, E-02). DC tilt, tip force and vortex-line bending are each addressed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The erasure cost is narrower, and at the quoted frequency higher, than stated (D-03, D-04)

Fig. 6b, the only erasure calculation, is for well #3. Its quarter-cycle curve reads 1.0 k_BT ln2 at 1 Hz, 5.3 at 1 kHz, 9.5 at 20 kHz and 11.8 at 100 kHz, where it ends. The text says a bit needs "∼ 5 times" the limit "at Ω⁄2𝜋 = 150 kHz"; that is the 1 kHz value. A two-state model built by this review from Supp. Table 1 matches the plotted curve and gives 12.3 at 150 kHz.

![Fig. 6b quarter-cycle values against the number quoted in the text](figures/fig6b_redrawn.png)

*What to look at: the cross (text) lies a factor of about 2.5 below the model line at the same frequency (the plotted curve ends at 100 kHz); dashed and dotted lines mark 10 and 1. Redrawn from Fig. 6b of Fridman et al., arXiv:2610.37753v1 (points digitised from the PDF vector path); the line is this review's model.*

The Discussion also says that "using the double-wells presented here" the cost stays within an order of magnitude. The same model gives about 230 (#1), 55 (#2) and 9.6 (#4) at 150 kHz; the paper's own rule (continuous work divided by four) applied to measured values gives about 190, 60, 10 and 19 for #1 to #4. What stands: a tilt-only reset of simulated low-barrier wells like #3 and #4 costs roughly 10 times k_BT ln2 or less up to 150 kHz (about 12 for #3 at the top). A better-optimised protocol might do better; none is analysed.

#### I-2: The strong-drive simulations do not match the measured values (C-05)

At the largest drive the measured l_Ω is 17 nm for wells #3 and #4 (at low frequency); the simulations give 4.5 and 8.4 nm. The #3 model potential has minima at ±3.47 nm, so it cannot produce more than about 4.4 nm. For #3 the simulated work is up to 5 times the measured one at low frequency and within a factor of 1.5 above 5 kHz; for #4 the measured work is 2 to 4 times the simulated one at all common frequencies. The displacements would agree if the simulation stood for motion projected on the force, with cos θ ≈ 0.26 (#3) and 0.5 (#4); the paper neither says so nor reports θ for these wells, and the work differences would remain. The erasure estimate of I-1 rests on these potentials. Would resolve it: θ for both wells, and potentials that reproduce the measured displacement and work.

#### I-3: The projection to 250 MHz at about 10 k_BT ln2 is not supported (E-04)

Nothing is measured or simulated above 150 kHz. The number matches the measured #3 plateau divided by four (9.8), which the paper assumes will hold over three more decades. By the same rule #4 gives about 20, and the 3×10⁻²¹ J per cycle that Supp. Note 6 uses for #3 gives 19; the simulated single-shot cost is still rising at 100 kHz. In the review's two-state model with the stated parameters, the 174 fN drive leaves the bit unswitched half the time at 250 MHz, and reliable switching needs about 350 fN and 27 to 29 k_BT ln2; that result depends on the potential questioned in I-2. Would resolve it: a simulation with intrawell relaxation at 10 to 500 MHz reporting cost and error rate.

## 4. Minor and cosmetic points

- **C-03:** Eq. (1) lacks a factor l₀ (it is dimensionless as printed). The fits are consistent with l₀².
- **C-04:** well #3 needs l₀ = 3.9 nm for l_Ω and 2.0 nm for W. Hypothesis of this review: Eqs. (1), (2) omit cos θ; the ratio would then give cos θ ≈ 0.26. A measured θ near zero would rule this out.
- **A-03:** with the printed signs the Fig. 1 fit gives a phase lead (negative work), probably a lock-in convention; the cited method paper has minus signs in the image relation [C-001].
- **B-01:** Supp. Fig. 3a does not show proportionality for well #1.
- **B-02, B-03:** "no work below F_c" and "constant at strong drive" hold for some wells and frequencies only.
- **B-04:** the 0.3 kHz plateau of well #3 is 2 to 3 k_BT ln2, not 4.
- **C-06:** the simulated weak-drive floor of well #2 is about five times the measured one.
- **D-02:** measured values below the limit are weak-drive; strong-drive sub-limit values are simulated.
- **E-03:** Supp. Note 6 arithmetic: 3e-21 J gives 15 m/s and 1.3 ns, not 5 m/s and 4 ns; no inputs are given for the 833 MHz of #2, and Fig. 3 values give about 0.4 GHz.
- **E-05 (supported, with a caveat):** hopping at 3 to 7 kHz, wells #3 and #4 keep a bit for only about 70 to 170 µs; retention comes from higher barriers (#2, simulated 10⁻⁶ Hz) at tens of times the limit.
- **E-06:** the topological-qubit remark has no basis in the data.
- No uncertainties on work or force; θ not reported per well; selection of wells not described.
- Cosmetic: sign of ΔE in Supp. Note 1; "Refs. 21, 22" (p. 3) should evidently be 22, 23; Fig. 3a cited where Fig. 4a is meant (p. 7); H_c2 written as H_c in Supp. Notes 4, 6; Eq. (2) peaks at Ω = 2r_k.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Foltyn et al. [C-005], Kalashnikov et al. [C-006], Halbertal et al. [C-007], Raes et al. [C-002, C-003], Bishop-Van Horn et al. [C-004], Gaudenzi et al. [C-011] and Saira et al. [C-012] support their use (read as preprints). Embon et al. [C-001] supports the method but writes its relation with minus signs. Proesmans et al. [C-010] supports the finite-time term as a lower bound for optimal control. Zeldov et al. [C-008] and Gammaitoni et al. [C-009] were reached only as abstracts.

## 7. Methods

Controls are a strength: phase reference, tilted null, undriven noise spectra, DC-tilt variation and a tip-force measurement. Gaps: no uncertainty budget for force and work; θ unreported; simulation inputs that do not reproduce the measured separations for #3 and #4; no error rate or retention in the erasure analysis. Data and analysis scripts are stated as deposited on Zenodo; the archive was not downloaded.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Refit the #3 and #4 potentials to the measured separations (with θ) and rerun Fig. 5 and Fig. 6b.
2. Report single-shot cost, success probability and retention time for every well, ideally one well with both useful retention and its switching energy.
3. Correct the 150 kHz statement, or show the calculation behind it.
4. Simulate or measure switching at MHz rates, with intrawell dynamics.
5. Give θ, force calibration and uncertainties per well; fix Eq. (1) and Supp. Note 6.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: work per cycle without thermometry | established |
| C-07: stochastic resonance for weak drives | established |
| D-01: adiabatic manipulation at strong, slow drive | established |
| D-03: erasure work within an order of magnitude of the limit | established in part |
| E-01: dissipation far below earlier values | established |
| E-05: route to highly efficient memory elements | established, as a possibility |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Vortex as a particle in a 2D potential | 1 | Supported | none | Medium |
| A-02 | Displacement sensitivity | 1 | Supported | none | High |
| A-03 | Image fit and phase convention | 1 | Partially Supported | Minor | Medium |
| A-04 | Work per cycle without thermometry | 2 | Supported | none | High |
| A-05 | Tip force | 1 | Supported | none | Medium |
| A-06 | Robustness to DC tilt | 1 | Supported | none | High |
| A-07 | Single-well dissipation is undetectable | 1 | Supported | none | Medium |
| A-08 | Double well identified by telegraph noise | 1 | Supported | none | High |
| B-01 | Linear response below the critical force | 1 | Partially Supported | Minor | High |
| B-02 | No work below the critical force | 1 | Partially Supported | Minor | High |
| B-03 | Constant work at strong drive | 1 | Partially Supported | Minor | High |
| B-04 | Work as low as four times the Landauer limit | 2 | Partially Supported | Minor | Medium |
| C-01 | Critical force rises with frequency | 1 | Supported | none | High |
| C-02 | Size of the frequency dependence of the work | 1 | Supported | none | Medium |
| C-03 | Equation (1) for the displacement | 1 | Contradicted | Minor | High |
| C-04 | Quantitative agreement with two parameters | 2 | Partially Supported | Minor | High |
| C-05 | Simulations agree with strong-drive data | 2 | Contradicted | Major | Medium |
| C-06 | Simulations capture all features for wells #1 and #2 | 1 | Partially Supported | Minor | Medium |
| C-07 | Stochastic resonance for weak drives | 2 | Supported | none | High |
| C-08 | Independent hopping rates agree with the fits | 2 | Supported | none | High |
| D-01 | Adiabatic manipulation at strong, slow drive | 2 | Supported | none | Medium |
| D-02 | Below the Landauer limit at slow strong drive | 2 | Partially Supported | Minor | Medium |
| D-03 | Erasure work within an order of magnitude of the limit | 2 | Partially Supported | Major | High |
| D-04 | About five times the limit at 150 kHz | 2 | Contradicted | Major | High |
| D-05 | Origin of the factor of four | 1 | Supported | none | High |
| D-06 | Single-shot work stays above the limit | 1 | Supported | none | High |
| D-07 | Half-cycle returns the entropy | 1 | Supported | none | High |
| E-01 | Dissipation far below earlier values | 2 | Supported | none | High |
| E-02 | No earlier quantitative estimate | 1 | Supported | none | Low |
| E-03 | Shuttling time and 250 MHz | 2 | Partially Supported | Minor | High |
| E-04 | About ten times the limit at those frequencies | 3 | Unsupported | Major | Medium |
| E-05 | Highly efficient memory elements | 2 | Supported | none | Medium |
| E-06 | Use as topological qubits | 2 | Unsupported | Minor | Medium |
| E-07 | SOT thermometry cannot see this dissipation | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Embon et al. (2015) | full_text | confirmed |
| C-002 | Raes et al. (2012) | full_text | confirmed |
| C-003 | Raes et al. (2014) | full_text | confirmed |
| C-004 | Bishop-Van Horn (2023) | full_text | confirmed |
| C-005 | Foltyn et al. (2024) | full_text | confirmed |
| C-006 | Kalashnikov et al. (2024) | full_text | confirmed |
| C-007 | Halbertal et al. (2016) | full_text | confirmed |
| C-008 | Zeldov et al. (1994) | abstract | unverified |
| C-009 | Gammaitoni (1998) | abstract | unverified |
| C-010 | Proesmans (2020) | full_text | confirmed |
| C-011 | Gaudenzi et al. (2018) | full_text | confirmed |
| C-012 | Saira et al. (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- Zeldov et al. and Gammaitoni et al. read as abstracts only; all other sources read as preprints.
- The Zenodo archive (about 1 GB) was not downloaded; the simulation code was not inspected.
- The publisher's version and its page were not opened.
- Plotted values were taken from the PDF's vector paths with axes calibrated on rendered ticks (about 5 %).
- The review's simulation omits viscous intrawell dynamics and uses the paper's prefactor of 10¹² Hz.
- Some references of the paper (book chapters, textbook) were not checked.
