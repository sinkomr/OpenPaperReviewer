# Group C: Percolation analysis

### C-01: excludes fluctuation origin

**Claim (verbatim).** "neither the Aslamazov-Larkin model (orange curves) nor the Halperin-Nelson model (wine curves) succeeds in reproducing the amplitude and T dependence of the precursor superconducting effects (Fig. 2a-d)." (Results, p. 4)

**Internal evidence.** At x = 0.09 and 3.0 K the data are about 0.22 x 10^6 S/m; e^2/(32 hbar xi_c) eps^-1/2 with xi_c = 3.8 nm, eps = 0.43 gives 3E3 S/m, about 70 times smaller.

**Literature.** Standard Aslamazov-Larkin form as printed in Eqs. S1, S2.

**Alternatives.** Fluctuations in a sample with a Tc distribution (both effects together) are not modelled.

**Standard practice.** Comparison with a free mean-field Tc would be a fairer test.

**Strongest reading.** Homogeneous fluctuation theory with the stated parameters does not give the measured amplitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-d
- **Summary:** The plotted fluctuation estimates lie one to two orders of magnitude below the data over most of the range.

### C-02: links STM gap spread to precursors

**Claim (verbatim).** "the superconducting gap exhibits pronounced spatial variation, in conformity with a distribution of critical temperature and the resulted superconducting precursor effects" (Abstract, sentence 5)

**Internal evidence.** STM gives sigma/mean = 0.05 at x = 0.09 only. The fitted distributions have HWHM 1.2 K on T0 = 1.3 K (x = 0.07) and 0.65 K on 2.0 K (x = 0.09) for the broad part and 0.2 K for the narrow part; no mapping from the gap spread to g(Tc) is attempted. The fit itself fails to reproduce (C-04).

**Literature.** Percolative analyses of this kind follow Pelc et al. [C-009].

**Alternatives.** A Tc distribution from composition variation (B-04) would give the same precursors without any link to the atomic-scale gap map.

**Standard practice.** Predict the precursor curves from the measured gap distribution, or show they are independent.

**The paper's reply.** The narrow component (HWHM 0.2 K, about 8 % of T0 as a standard deviation) is of the same order as the 5 % gap spread. That is an order-of-magnitude match to a fitted value from a fit that does not reproduce; the high-Tc tail that carries the precursor signal is, by the paper's account, too small for STM to see.

**Strongest reading.** At x = 0.09 there is a few-per-cent gap spread, and separately there are broad precursor tails consistent in kind with a Tc distribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, c, 3g; Methods Eqs. 1-2
- **Would settle it:** Local Tc imaging, or gap maps versus temperature, compared quantitatively with the transport distribution.
- **Summary:** Precursor effects and a gap spread are both observed, but no quantitative link is made and the Tc distribution used to fit the precursors is not reproducible.

### C-03: read from data

**Check.** Fig. 2a-d on log scales show near-exponential decay over segments; the x = 0.07 conductivity has two distinct slopes, which the wording "roughly" covers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-d
- **Summary:** Above the bulk transition both quantities fall over several decades, close to exponential within segments.

### C-04: the quantitative basis of the percolation claim

**Claim (verbatim).** "Our two-component EMT modeling (Methods), though being oversimplified, provide a good depiction of the paraconductivity as shown in Fig. 2a and c" (Results, p. 4)

**Internal evidence.** P(T) from Gaussians with sigma = HWHM/1.1774. x = 0.09, T = 3.0 K: the broad term is 0.01 x Q(1.81) = 3.5E-4, the narrow term is negligible, so P = 3.5E-4. In the dilute limit a percolation EMT gives sigma/sigma_n about 1/(1 - P/Ppi), so Delta sigma about sigma_n P/Ppi = 1.22E6 x 1.1E-3 = 1.4E3 S/m, 160 times below the plotted fit and data (2.2E5 S/m). Solving Eq. (2) exactly as printed (its second denominator is dimensionally a different expression from the standard form) gives 1.2E6 S/m, 5 times above; over 2.1-3.5 K it is 1.3 to 20 times above the data. No single R0 from 1E-4 to 3E-3 brings the printed form into agreement at both compositions. Interchanging the weights (broad component 0.99) with the corrected form reproduces the x = 0.09 data from 2.5 to 3.5 K within a factor of about 1.6, but not the x = 0.07 data and not the region near percolation. So the plotted curves were not produced by the model exactly as described; what was used cannot be determined from the paper.

**Literature.** The EMT method follows Pelc et al. [C-009], who also use Ppi = 0.31 but take R0 = 0.005 Rn.

Fig. S5b plots P(T) for the x = 0.09 parameters and agrees with the values of P used here, so the mismatch lies between P(T) and the conductivity, not in the distribution. A form of Eq. (2) with its second denominator made consistent with the numerator gives 0.0012 x 10^6 S/m at 3.0 K, the same failure as the standard form.

**Alternatives.** A typographical error in Eq. (2), a different definition of Xi or u, or a different normalization in the code. Any of these could restore the fit; the parameters and their interpretation would then differ from those stated.

**Standard practice.** State the exact equation and parameter definitions and give code (P-1, P-8).

**Strongest reading.** The data fall steeply and roughly exponentially, as percolation models can describe; this particular fit and its parameters are not verified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods Eqs. 1-2; Fig. 2a, c; Note 5
- **Would settle it:** The fitting code, or the corrected equation and definitions that regenerate Fig. 2a, c.
- **Summary:** Eqs. (1), (2) with the quoted parameters do not reproduce the plotted curves: at x = 0.09, 3.0 K they give 0.0014 (standard form) or 1.2 (as printed) against data of 0.22 x 10^6 S/m.

### C-05: arithmetic from stated parameters

**Claim (verbatim).** "these values yield Tπ = 1.5 K for x = 0.07 and 2.1 K for x = 0.09." (Supplementary Note 5, p. 29)

**Internal evidence.** x = 0.07: P(T) = 0.999 Q((T - 1.3)/0.153) + 0.001 Q((T - 1.3)/1.019) = 0.31 gives z = 0.50, T = 1.376 K. At 1.5 K, P = 0.096. x = 0.09 gives 2.085 K.

**Literature.** None needed.

**Alternatives.** Rounding cannot account for 0.12 K; a different width definition could.

**Standard practice.** None.

**Strongest reading.** Tpi is about 1.4 K for the stated x = 0.07 parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Note 5; Methods Eq. 1
- **Would settle it:** The fitting code.
- **Summary:** P(Tpi) = 0.31 with the quoted x = 0.07 parameters gives 1.38 K, not 1.5 K; x = 0.09 agrees (2.09 K).

### C-06: used to explain why probes miss the high-Tc tail

**Claim (verbatim).** "before the Ξ2 term kicks in, the Ξ1 distribution only contributes to about 0.1% of the total volume fraction" (Results, p. 5)

**Internal evidence.** With the stated x = 0.09 parameters P(2.75 K) = 8.7E-4, as claimed. The paraconductivity at that temperature (0.55 x 10^6 S/m) requires P of roughly 0.1 in the same EMT, about 100 times more (C-04).

**Literature.** None needed.

**Alternatives.** A broad component carrying most of the weight would make the high-Tc fraction far larger.

**Standard practice.** Parameter uncertainties and degeneracy analysis.

**Strongest reading.** The statement is a property of the quoted parameters, not a measured fraction. The paper itself says the widths are not specific parameters (Note 5, Fig. S5c, d), so no conclusion depends on the exact 0.1 %.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. S5b; Eqs. 1-2
- **Would settle it:** A reproducible fit with uncertainty on u.
- **Summary:** The 0.1 % follows from the stated weights, but those parameters do not reproduce the fit they were said to come from, so the data do not establish it.

### C-07: assigns the second component to proximity effect

**Claim (verbatim).** "This notwithstanding, the EMT analysis describes the superconducting precursors in the charge-striped CsV3Sb5-xSnx quite satisfactorily. The proximity effect simulated by the inclusion of g2" (Supplementary Note 5, p. 29)

**Internal evidence.** g2 is added to follow the steep rise near Tcs; no observable distinguishes proximity coupling from a narrow bulk Tc distribution.

**Literature.** None.

**Alternatives.** An ordinary narrow bulk transition plus a weak high-temperature tail.

**Standard practice.** A test such as field or current dependence predicted by each.

**Strongest reading.** Two width scales are needed to follow the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Note 5
- **Would settle it:** A measurement that separates proximity coupling from the bulk distribution.
- **Summary:** Attributing the second Gaussian to proximity effect is an assumption with no independent test.

### C-08: independent support for grains

**Claim (verbatim).** "The concurrence of irreversible diamagnetism and heavily dissipative transport strongly implies a picture of heterogeneity that disconnected superconducting grains scatter inside a metallic environment." (Results, p. 4, Figs. 2e, f, S9)

**Internal evidence.** Repeated in two further x = 0.09 crystals (Fig. S9) and seen at x = 0.07 (Fig. S5e). The main panels plot one sweep branch on a log axis; the inset shows loops. No x = 0.06 or 0.12 control is shown.

**Literature.** None needed.

**Alternatives.** Surface barriers, trapped flux, field misalignment between torque and transport.

**Standard practice.** The same measurement on a composition outside phase II as control.

**Strongest reading.** Irreversible magnetic response extends into the resistive regime at x = 0.07 and 0.09.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, f, S9
- **Would settle it:** Torque hysteresis versus resistivity on a phase I or III crystal.
- **Summary:** Torque signals persist where resistance is near normal in several crystals; field angle, crystal identity and other sources of irreversibility are not addressed.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
