# Group D: Vacuum annealing

### D-01: Annealing changes the DOS

**Check.** Fig. 3: the annealed curve (red) lies above the pristine one (black) by a factor of about 1.5 on the plateau (5.5–7.3 eV), about 50 at 4.0 eV (1 × 10¹⁵ against about 2 × 10¹³, ± 0.15 decade), and reaches the noise floor at about 2.1 eV, against about 3.8 eV for the pristine film (reading ± 0.1 eV). The change is far larger than the scatter of the points. The Fermi-level arrows move by about 0.4 eV (4.3 to 4.7), which the paper does not discuss. It is one annealed sample; Fig. S3 shows the DOS of a treated film changing by factors of 2–4 over two days, so the annealed spectrum depends on the time since annealing, which is not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Large change between pristine and annealed spectra in Fig. 3; one sample, timing not stated.

### D-02: Trapped-electron density, annealed against non-annealed

**Claim (verbatim).** "the trapped-electron density, calculated by integrating the irradiation-induced DOS increase over 2–5 eV, was nearly two orders of magnitude higher in the annealed sample" (p. 5)

**Internal evidence.** Fig. 4(a) (annealed): the 100 V curve lies above the annealed curve by 0.1–0.7 decade between 5 and 2.7 eV. My estimate from the 300 dpi crop: about 3 × 10¹⁶ cm⁻³ eV⁻¹ difference near 5 eV over about 0.5 eV, falling to about 2 × 10¹⁵ near 3.5 eV over 1 eV, so the integral is about 1–2 × 10¹⁶ cm⁻³, matching the quoted 10¹⁶. It is dominated by the 4.5–5.2 eV part, where the difference is 15–50 % of a large DOS, so it depends on run-to-run reproducibility of the absolute yield (the lamp, geometry and time are not described); the 48-h change in Fig. S3 is of this size. In Fig. 4(b) (non-annealed) the two curves coincide to within the line width (about 5 %) from 7.4 to 4.5 eV and then differ only inside scatter that reaches 10¹²–6 × 10¹² below 4.2 eV. A difference of that size integrates to about 2 × 10¹³ cm⁻³, so "~10¹⁴" is an upper bound dominated by noise and the true ratio is probably above 10². The pristine curves of Fig. 4(a) and 4(b) differ (different end points and noise), so they come from different sessions or samples; whether the irradiation dose was equal is not stated. The factor is a ratio and does not depend on the absolute DOS scale (A-07), but the label "trapped-electron density" depends on C-03.

**Literature.** None needed.

**Alternatives.** A different dose in the two sessions; a different baseline reproducibility; the non-annealed film's adsorbed water draining injected charge by surface conduction, which gives less trapped charge with the same trap density (this would also bear on D-04).

**Standard practice.** Repeats for each condition with the dose logged (P-20, P-22).

**Strongest reading.** In one pair of runs the irradiation-induced increase of the occupied DOS is at least about two orders of magnitude larger for the annealed film.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), 4(b), p. 5
- **Summary:** Ratio of at least about 10² in one pair of runs; the non-annealed figure is a noise-limited bound.

### D-03: Water removal

**Claim (verbatim).** "These changes may reflect the removal of physisorbed water and partial surface dehydroxylation." (p. 4)

**Internal evidence.** Nothing in the paper measures water or hydroxyl (no XPS, IR, TPD, contact angle). The statement is hedged ("may"), as are the abstract ("suggest") and the conclusion ("may influence").

**Literature.** The paper cites Zhuravlev (Ref. 21; record only, C-014); my recollection, unverified, is that vacuum heating removes physisorbed water at moderate temperature and condenses silanols above about 200 °C, so the candidate is chemically reasonable.

**Alternatives.** Desorption of adventitious carbon or solvent residue from the acetone/isopropanol cleaning (the same 300 °C step removes it); thermal change of the Si/SiO₂ interface or of the oxide itself in 10⁻⁵ Pa; the 0.4 eV shift of the Fermi level arrows (a vacuum-level change from adsorbates or charge); drift after annealing (Fig. S3). The paper tests none of these.

**Standard practice.** An annealing temperature series; re-exposure to water vapour and a return of the pristine spectrum; one surface-chemistry measurement (P-8, P-29).

**Strongest reading.** Annealing at 300 °C in vacuum changes the DOS markedly; water removal is one possible cause, untested.

- **Headline:** no (hedged; no conclusion rests on it)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, no water measurement; C-014 record only
- **Would settle it:** Re-hydrating the annealed film and showing that the pristine spectrum returns, with one hydroxyl or water measurement.
- **Summary:** A plausible, hedged candidate; none of the alternatives is tested.

### D-04: Surface changes strongly influence charging

**Claim (verbatim).** "This marked increase indicates that annealing-induced surface changes enhance electron trapping and strongly influence the charging behavior of SiO₂." (p. 5)

**Internal evidence.** Fig. 4 shows more electron-beam-induced DOS increase after annealing (D-02). That the change is at the surface and not in the oxide or at the interface is not shown (the 100-nm film was annealed through). That annealing-induced surface changes "strongly influence the charging behavior of SiO₂" extends from electron-beam irradiation in vacuum to contact charging, which was not measured. The paper's conclusion states this more softly ("may influence", p. 5).

**Alternatives.** As D-02 and D-03: water as a conduction path rather than a trap, and bulk or interface changes.

**Strongest reading.** Annealed films accumulate more electron-beam-induced occupied DOS; the location and the link to contact charging are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 4, p. 5
- **Would settle it:** Surface-sensitive depth dependence (particles against films) and a contact-charging test on annealed and hydrated films.
- **Summary:** The increase is shown; "surface" and "charging behavior" go beyond the evidence.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
