# Phase 3: Group B, Thermal analysis

### B-01: Tg rises with Bi

**Check.** Table 3 matches. No DSC curves are shown; the 2 °C step from 12 to 17 at.% is within ordinary DSC reproducibility, the 23 °C step from 6 to 12 is not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table 3 values agree with the text; no thermograms or uncertainty.

### B-02: Tg and Bi coordination

**Claim (verbatim).** "These values are consistent with a highly connected network in which Bi, like Sb or As, acts as an element with intermediate coordination of three [58]." (Sec. 4.1, p. 13)

**Internal evidence.** The values do not exclude threefold Bi, but also do not select it: Ge and S contents change along the series too.

**Literature.** The Ref. 58 abstract concerns fragility of Ge-As-S [C-002] and says nothing about Bi.

**Alternatives.** Tg changes from the loss of S-S links as S excess falls (19 to -2.5 at.%) explain the rise without any statement about Bi coordination.

**Standard practice.** Checklist P-7

**Strongest reading.** The Tg trend is compatible with threefold Bi.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 3; C-002
- **Would settle it:** Nothing from Tg alone; the structural data of Sec. 4.4 are the relevant test.
- **Summary:** Tg does not determine a coordination number, and Ref. 58 studies Ge-As-S, not Bi.

### B-03: Non-monotonic fragility

**Claim (verbatim).** "In the Ge-Bi-S series, fragility evolves non-monotonically with Bi content. Increasing Bi from 6 to 12 at.% raises m from 30.76 to 36.63" (Sec. 4.1, p. 13; Conclusion, p. 21)

**Internal evidence.** Only the final m values are given, to four figures, with no thermograms, Moynihan plots or uncertainties. From Eqs. 1-2, the Tg shift between 8 and 30 °C/min is dTg ≈ Tg^2 R ln(30/8)/Ea, with Ea = m R Tg ln10: 10 K (m = 30.8), 9 K (36.6), 17 K (18.8). If each onset is good to ±1 K, the slope, and so m, is uncertain by very roughly 1.4 K divided by dTg, or 8-16 % (my estimate; the ±1 K is an assumption). The 6 to 12 at.% step (19 %, 5.9 units) is smaller than the combined uncertainty (about 7 units), so it is within error. The drop from 36.6 to 18.8 (about three combined uncertainties) would survive.

**Literature.** Ref. 58 reports that m in Ge-As-S follows S excess or deficiency [C-002]; values near 19 are low but not impossible for a sulfide, so this is not used against the claim.

**Alternatives.** Unmatched cooling and heating rates, baseline choice in the onset, or a sample-dependent thermal lag would change m; the paper gives no information to exclude them.

**Standard practice.** Kinetic fragility normally comes with the ln(beta) fits and an uncertainty (P-17).

**Strongest reading.** Ge20Bi17S63 has a markedly lower fitted m than the other two Ge-Bi-S glasses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3, Secs. 2.2, 4.1
- **Would settle it:** Show thermograms and ln(beta) versus 1/Tg for each glass with fit uncertainties on m, from repeated runs.
- **Summary:** The low m at 17 at.% is probably outside error; the rise from 6 to 12 at.% is not shown to be.

### B-04: MYEGA viscosity curves

**Claim (verbatim).** "All investigated compositions exhibit the characteristic non-Arrhenius behavior of chalcogenide glass-forming liquids. The differences in curvature of the viscosity plots reflect large variations in fragility" (Sec. 4.1, p. 13; Fig. 3)

**Internal evidence.** I recomputed Eq. 3 at Tg/T = 0.6: log eta = 5.1 (m = 18.8) and 2.0 (m = 36.6), as plotted. The curvature is therefore a restatement of m through the MYEGA form; it is not independent evidence of non-Arrhenius behaviour. At m = 18.8 the curve is close to Arrhenius (the Arrhenius value is 12 + 3.3 = 15.3).

**Literature.** No outside result is needed for this check.

**Alternatives.** None relevant beyond what is said above.

**Standard practice.** Nothing further required.

**Strongest reading.** With the fitted m values, the MYEGA form gives curves of different curvature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3, Fig. 3
- **Would settle it:** Viscosity measurements on the liquids.
- **Summary:** Fig. 3 is calculated from m and an assumed limit, not an observation of viscosity.

### B-05: Sb substitution

**Claim (verbatim).** "Relative to Ge22Bi6S72, the replacement of S, mainly, by Sb in the quaternary glass lowers m by about 5 and raises Tg by 19 °C." (Sec. 4.1, p. 13)

**Internal evidence.** 286 - 267 = 19 °C; 30.76 - 25.50 = 5.3. By the estimate under B-03 the difference in m is about one combined standard error.

**Literature.** No outside result is needed for this check.

**Alternatives.** None relevant beyond what is said above.

**Standard practice.** Checklist P-13

**Strongest reading.** Tg rises by 19 °C and the fitted m is lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 3
- **Would settle it:** Uncertainties on m.
- **Summary:** The arithmetic holds; a difference of 5 in m is within the likely error.

### B-06: Strongest liquids and stoichiometry

**Claim (verbatim).** "A similar trend is observed: the strongest liquids, Ge20Bi17S63 and Ge21Bi6Sb10S63, are the closest to stoichiometry (slight sulfur deficiency), whereas the sulfur-rich compositions are more fragile." (Sec. 4.1, pp. 13-14)

**Internal evidence.** Table 3: m = 18.77 (Bi17), 21.60 (Sb11), 25.50 (quaternary). The second strongest liquid is Ge21Sb11S68, which has 9.5 at.% excess S. Sulfur excess by my count: Bi6 +19, Bi12 +10, Sb11 +9.5, Bi17 -2.5, quaternary -3. Among Bi-containing glasses the two near-stoichiometric ones do have the lowest m, but m does not rise with excess (Bi6 < Bi12). The next sentences of the paper concede the trend is not monotonic and compare Sb11 with Bi12, but keep the quoted statement.

**Literature.** Ref. 58 reports the stoichiometry dependence for Ge-As-S [C-002].

**Alternatives.** None relevant beyond what is said above.

**Standard practice.** Checklist P-2, P-8

**Strongest reading.** Among the four Bi-containing glasses, the two nearest stoichiometry have the lowest m.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3
- **Would settle it:** Restrict the statement to the Bi-containing glasses, with uncertainties.
- **Summary:** Table 3 gives the S-rich Ge21Sb11S68 (m = 21.6) as stronger than the quaternary (25.5).

### B-07: Role of Bi changing with content

**Claim (verbatim).** "At low and intermediate contents (6-12 at.%), Bi appears to disrupt the network, which increases m, whereas at 17 at.% it seems increasingly integrated through extended Bi-S bonding, which stabilizes the structure and lowers m" (Sec. 4.1, p. 14)

**Internal evidence.** The paper says the hypothesis is "examined below". Table 4: Bi-S = 2.7 (-0.4+0.6), 2.75 (-0.2+0.4), 3.1 (-0.4+0.2) for 6, 12, 17 at.% Bi, ranges that overlap. Table 5 Bi-S 2.62, 2.64, 2.65 Å, and Sec. 4.4 calls distances composition independent. Fig. 12 shows the Bi-S tail beyond 2.95 Å at all three ternary compositions. No result reports extended Bi-S bonding that grows at 17 at.%.

**Literature.** No outside result is needed for this check.

**Alternatives.** The m trend can follow from S excess and S-S chains (Ref. 58) or from error in m.

**Standard practice.** Checklist P-6, P-7

**Strongest reading.** A hypothesis, not tested by the structural results.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 4, Table 5, Fig. 12
- **Would settle it:** A composition-dependent structural quantity (Bi coordination including the long tail, or connectivity statistics) with uncertainties that separate 12 from 17 at.%.
- **Summary:** The structural data show no resolved change in the Bi environment at 17 at.%.

### B-08: Thermal stability

**Claim (verbatim).** "The thermal parameters derived from the DSC measurements were used to evaluate the relaxation behavior, fragility, and thermal stability of the Ge-Bi-S and Ge-Bi-Sb-S glasses" (Sec. 2.2, p. 7; title; Conclusion, p. 21)

**Internal evidence.** DSC covers 50-400 °C. No crystallization temperature, stability range, ageing or decomposition result appears. Sec. 4.1 discusses only Tg, m and computed viscosity.

**Literature.** No outside result is needed for this check.

**Alternatives.** None relevant beyond what is said above.

**Standard practice.** Checklist P-8

**Strongest reading.** Relaxation behaviour (Tg, m) is evaluated; resistance to crystallization is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 2.2, 4.1, Table 3
- **Would settle it:** DSC to above crystallization with Tx and Tx - Tg (or an equivalent index) for each glass, or a title limited to glass transition and fragility.
- **Summary:** Tg and m are reported; no crystallization-based measure of thermal stability is.

### B-09: Network reorganization

**Claim (verbatim).** "These results indicate significant composition dependent changes in network organization and provide evidence for an increasing participation of Bi in the glass structure at high concentrations." (Conclusion, p. 21)

**Internal evidence.** The sentence follows the fragility result. Participation of Bi grows trivially with Bi content (S-Bi 0.25, 0.5, 0.85 in Table 4, the composition times a nearly constant Bi-S number). No change of local organization beyond that is resolved (Tables 4, 5).

**Literature.** No outside result is needed for this check.

**Alternatives.** Simple substitution of an unchanged BiS3-like unit explains Table 4.

**Standard practice.** A structural conclusion needs a structural measurement (P-7).

**Strongest reading.** Narrower form that stands: the fitted fragility varies with composition and Bi-S bonds are more numerous at higher Bi content. Evidence for a reorganization is not there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Secs. 4.1, 4.4, Tables 4, 5
- **Would settle it:** The same structural test as for B-07.
- **Summary:** Fragility alone does not show a structural reorganization, and the structural results do not resolve one.

## Group B summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
