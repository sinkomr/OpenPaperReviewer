# Phase 3: Group C, EPC matrix elements

### C-01: EPC measured

**Claim (verbatim).** "we report experimental measurements of phonon mode-resolved EPC in Weyl semimetal Td-WTe2" (Abstract)

**Internal evidence.** Linewidths are measured; |g|^2 = Gamma_EPC/(2|Im chi|) combines them with a DFT subtraction and a calculated chi. Figs. 3 and 4 carry no error bars. Multiplying back, plotted values imply widths from about 0.0014 meV (LM1 on Gamma-X at 17 K: 2 x 2.1 meV^2 A^2 x 0.33 A^-2 eV^-1) to about 0.9 meV (LM2 on Gamma-Y at 297 K).

**Literature.** The scheme of combining linewidths with a measured electronic structure has precedent [C-006]. Resolution is 1.3-1.7 meV at APS 30-ID [C-002].

**Alternatives.** Sub-resolution fitted widths may be fit artefacts.

**Standard practice.** Propagated uncertainties and resolvability limits (P-3, P-4, P-18). Needed.

**Strongest reading.** IXS energies and linewidths at two temperatures, plus model-derived estimates of |g|^2 that are meaningful at most where Gamma_EPC is resolvably non-zero.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; C-002
- **Would settle it:** Uncertainties on every |g|^2, with non-resolved widths given as upper limits.
- **Summary:** The values are hybrid experiment-model estimates without uncertainties, many from widths not shown to be resolvable.

### C-02: Anisotropy

**Claim (verbatim).** "The EPC matrix elements show strong directional anisotropy" (Abstract; Sec. III)

**Internal evidence.** |g|^2 on X-S-Y (up to 1.4x10^5 meV^2 A^2) exceeds most values on X-Gamma-Y by one to two orders. Fig. 2 shows no comparable directional contrast in linewidth. Fig. 5 shows -Im chi of about 0.001-0.027 on X-S-Y against about 0.1-2.5 near Gamma. The contrast therefore comes from the denominator, as the paper's own text notes ('comparable linewidths ... require substantially larger EPC').

**Literature.** Anisotropy of carrier-phonon dynamics in WTe2 is plausible on symmetry grounds.

**Alternatives.** Widths that are alike everywhere are also what a resolution floor would give; dividing them by a strongly q-dependent chi then creates anisotropy.

**Standard practice.** Show Gamma_EPC by direction with uncertainties beside chi (P-4).

**Strongest reading.** If the fitted widths and the model chi are right, |g|^2 is much larger on the zone boundary.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, 4, 5c-d
- **Would settle it:** Plot Gamma_EPC with errors against q and repeat the division with varied mu and smearing.
- **Summary:** The contrast in |g|^2 follows largely from the calculated susceptibility, not from measured widths.

### C-03: Temperature dependence

**Claim (verbatim).** "The EPC matrix elements show strong directional anisotropy and temperature dependence." (Abstract)

**Internal evidence.** Many points in Figs. 3 and 4 differ by several-fold; many others agree. Example: the largest rise on X-S (17 K/297 K = 31 in |g|^2) corresponds to 2.6 in Gamma_EPC (0.069 to 0.18 meV); the remaining factor of 12 is the calculated drop of chi (0.012 to 0.001 A^-2 eV^-1).

**Literature.** No independent temperature-dependent |g|^2 is available.

**Alternatives.** Choice of mu; fit noise at sub-resolution widths.

**Standard practice.** Uncertainties and a mu sensitivity test (P-4, P-10). Needed.

**Strongest reading.** Under this model several modes have different |g|^2 at 17 and 297 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, 5
- **Would settle it:** The same uncertainty analysis as C-01, plus mu variation.
- **Summary:** Reported values differ between temperatures, but significance is not shown and part comes from the modelled chi.

### C-04: X-S stronger at 17 K

**Claim (verbatim).** "along the X-S path, the coupling is stronger at 17 K than at 297 K" (Sec. IV; Fig. 3)

**Internal evidence.** Read from Fig. 3 (10^3 meV^2 A^2, +/- 5%), from X toward S: 297 K 4.4, 2.9, 37; 17 K 1.1, 91, 143. The first q reverses the stated order by a factor of 4. Implied Gamma_EPC at that q: 0.19 meV (297 K) against 0.042 meV (17 K).

**Literature.** None.

**Alternatives.** The first point may be read as scatter, but no uncertainty is given to say so.

**Standard practice.** State the exception and give errors (P-14).

**Strongest reading.** At two of three measured q on X-S the model value is larger at 17 K, by 31 and 4; in linewidth, by 2.6 and 1.6.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Uncertainties on the three X-S points.
- **Summary:** True at two of three q; at the point nearest X the 297 K value is about four times larger.

### C-05: S-Y enhanced at 297 K

**Claim (verbatim).** "while along the S-Y path it is enhanced at 297 K" (Sec. I, p. 2; Sec. IV; Fig. 3)

**Internal evidence.** S-Y: 297 K 11, 26, 46; 17 K 6.0, 2.9, 24: all three higher at 297 K, by 1.9, 8.7 and 1.9. Implied widths are about 0.02-0.5 meV, below the likely resolution, and no uncertainty is shown.

**Literature.** None.

**Alternatives.** Fit noise; choice of mu.

**Standard practice.** Errors (P-3).

**Strongest reading.** The three model values are higher at 297 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5d
- **Would settle it:** Uncertainties on the three S-Y points.
- **Summary:** The plotted values agree with the statement but their significance is not established.

### C-06: Gamma-directions consistent

**Claim (verbatim).** "Along X-Γ-Y the coupling strengths remain comparatively consistent between the two temperatures, with the exception of LM1 along Γ-X." (Sec. IV; Fig. 4)

**Internal evidence.** Read from Fig. 4 (+/- 10%), 17 K/297 K on Gamma-Y: TM1 0.044; TM3 0.014 and 0.21; TM4 about 0.07; TM2 0.14 and 0.22; LM2 0.15; LM3 0.23-0.30. Of 22 paired Gamma-Y points read, 9 differ by more than a factor of 3.

**Literature.** None.

**Alternatives.** The authors may say 'comparatively' means relative to the zone boundary. The median change is about 2.7-fold on Gamma-Y (22 pairs) against 4-fold on X-S-Y (6 pairs), a weak contrast. If Gamma-Y factors are within uncertainty, most X-S-Y ones are too.

**Standard practice.** A quantitative criterion for 'consistent' (P-15).

**Strongest reading.** About half or more of the Gamma-Y points agree within a factor of 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** A stated criterion and uncertainties applied equally to all directions.
- **Summary:** Only part of the points agree; several Gamma-Y points differ by factors of 5 to 70.

### C-07: LM1 range

**Claim (verbatim).** "Along the Γ-X direction, LM1 has 2-3 orders of magnitude temperature dependence (Fig. 4(a))" (Sec. III, p. 5)

**Internal evidence.** 297 K/17 K at the five LM1 q on Gamma-X: 7.6, 31, 107, 4.9, 3.1, i.e. log10 = 0.9, 1.5, 2.0, 0.7, 0.5. Only one point reaches 2; none reaches 3.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Quote the range shown (P-15).

**Strongest reading.** LM1 changes by up to about two orders.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Correct the text or the plot.
- **Summary:** The plotted ratios span 0.5 to 2 orders of magnitude.

### C-08: Transverse modes small

**Claim (verbatim).** "while for all the transverse modes the dependences are relatively small (Fig. 4 (c-g))" (Sec. III, p. 5)

**Internal evidence.** TM3: 73x and 5x; TM1: 23x; TM4: about 14x; TM2: 7x. Panels (c) and (d), included in the cited range, are longitudinal modes. These changes exceed several that the paper treats as significant on the zone boundary.

**Literature.** None.

**Alternatives.** Read as Gamma-X only, TM1 there does change little (at most 1.6-fold); but the cited panels (c)-(g) are all Gamma-Y, and the sentence before calls every branch there relatively insensitive. Large uncertainties could make the changes insignificant, which would equally apply to the boundary results.

**Standard practice.** Text consistent with figure (P-14).

**Strongest reading.** Some transverse points change little.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Uncertainties, and corrected text.
- **Summary:** Transverse modes show changes up to about 70-fold.

### C-09: Overall comparable

**Claim (verbatim).** "Overall, the EPC strength remains comparable between 17K and 297 K when considering all directions." (Sec. I, p. 2)

**Internal evidence.** No sum, average or coupling constant is computed.

**Literature.** None.

**Alternatives.** Arithmetic and geometric means of these points can differ strongly because of the large zone-boundary values.

**Standard practice.** Define the measure (P-15).

**Strongest reading.** Changes go in both directions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** A q-weighted average with uncertainty at each temperature.
- **Summary:** No aggregate measure or weighting is defined.

## Group C summary

- Verdicts: 0 Supported, 6 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
