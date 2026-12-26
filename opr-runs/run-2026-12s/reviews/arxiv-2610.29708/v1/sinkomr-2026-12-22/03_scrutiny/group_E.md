# Group E: Polarized inelastic scattering

### E-01: Isotropy within the kagome plane

**Check.** At (0,0,1.5), M_y = M_par and M_z = M_perp coincide point by point at 1.5 and 300 K (Figs. 5(a),(d)), and the raw SF_yy and SF_zz agree (Figs. S5(a), S6(a)). The geometry factors were checked: theta = 90, 27.6 and 14.6 degrees give the stated compositions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5(a), 5(d), S5, S6
- **Summary:** M_y and M_z coincide within errors at (0,0,1.5) at both temperatures.

### E-02: In-plane dominance at low temperature

**Claim (verbatim).** "the in-plane component Mab dominates while the c-axis component Mc is nearly absent" (Abstract; Sec. III.D; Figs. 5(c),(g)-(i))

**Internal evidence.** At 1.5 K M_y at (2,0,0.5) scatters about zero above 4 meV while M_z is 10-30; the raw SF_zz is far below SF_xx and SF_yy (Fig. S5(c)). At 2-3 meV M_y is comparable to M_z (Fig. 5(c)) or about 0.4 of it (Fig. 6(b)), a range the abstract does not exclude but the Introduction does ("above 3 meV").

**Literature.** Transverse spin waves about c-axis moments are in-plane, so this is the expected pattern.

**Alternatives.** Leakage and nuclear scattering are handled by the six-channel subtraction.

**Standard practice.** Appropriate method with both channel sets (P-6).

**Strongest reading.** At 1.5 K the response above about 3 meV is in-plane.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5(c), 5(h), 5(i), 6(b), S5
- **Summary:** M_y at (2,0,0.5) is near zero above about 4 meV while M_z is large.

### E-03: Growth of the c-axis component on warming

**Claim (verbatim).** "Upon warming, Mc gradually grows markedly" (Abstract; Sec. III.D; Figs. 5, 6)

**Internal evidence.** At 3 meV M_y rises from about 25 to 115 (Fig. 6(a)), 4.6-fold, less than the Bose factor of 9.1; chi''_y goes from about 22 to 13 (Fig. 6(b)). M_y also contains 0.064 M_par: with M_par = M_z = 940 that is 60 of the 115, leaving M_c about 59 (M_c/M_z = 0.06). At 10 meV M_c = (42 - 24)/0.936, about 19, comparable to its uncertainty. The SF and NSF estimates of M_y also disagree: at 300 K and 3 meV, SF_xx - SF_yy is about 23 but NSF_yy - NSF_xx about 88 (Fig. S9). Broad M_y near 2-7 meV at 300 K (Fig. 5(f)) exceeds its 1.5 K value in raw counts.

**Literature.** None needed.

**Alternatives.** Thermal population and in-plane admixture explain much of the rise.

**Standard practice.** Temperature trends of anisotropy are compared as chi'' after geometry correction (P-13).

**Strongest reading.** c-axis fluctuation intensity appears in counts at 300 K; an increase of c-axis susceptibility is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6(a)-(d), S9, Eqs. (5)-(6)
- **Would settle it:** Report M_c after subtracting the in-plane admixture and applying the Bose factor, with uncertainties from both channel sets.
- **Summary:** Raw intensity grows, but no more than thermal population; chi'' of M_c does not grow at 3 meV.

### E-04: c-axis component weaker even at 300 K

**Claim (verbatim).** "remains much weaker than Mab even at 300 K" (Abstract; Figs. 5(f), 6)

**Internal evidence.** M_y/M_z is about 0.1-0.2 (0.4 at the 2 meV point) at 300 K, and part of M_y is in-plane admixture, so M_c is smaller still. Fig. S6 titles its columns (1,0,1.5) and (2,0,1.5) while its caption and Fig. 5 say L = 0.5. At L = 1.5, theta = 38 degrees and pure isotropic in-plane scattering would give M_y/M_z of at least 0.38 at (2,0,L), above the observed values, so the titles are probably wrong. If L = 1.5 were right, M_c would be smaller and the claim would still hold.

**Literature.** Consistent with transverse fluctuations about an ordered c-axis moment.

**Alternatives.** No alternative reverses the inequality.

**Standard practice.** Appropriate (P-6).

**Strongest reading.** M_c is well below M_ab at 300 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5(f), 6(a), 6(c)
- **Summary:** M_y is a small fraction of M_z at all measured energies at 300 K.

### E-05: Incoherent background independent of temperature

**Claim (verbatim).** "remains nearly temperature independent" (SM section C; Fig. S9)

**Internal evidence.** At 3 meV sigma_Inc rises from about 0 at 1.5 K to about 185 at 300 K. From the raw points (SF_yy 585 + SF_zz 148 - SF_xx 608) x 3/2 = 188, consistent with the plot. That is about 20 % of M_z and larger than M_y. (Fig. 6(a) plots the sum, not the average, of the SF and NSF differences: twice Eq. (4).) An isotropic incoherent background should not behave this way, so the channels carry a temperature-dependent inconsistency. Separately, Figs. S5(h)-(j) and S6(h)-(j), labelled 1.5 K and 300 K, plot the same sigma_Nuc and sigma_Inc points; the 300 K raw values do not reproduce them (at 2 meV, (186+186-380) x 3/2 = -12 against about 9 plotted).

**Literature.** None needed.

**Alternatives.** Counting noise cannot produce a monotonic rise of this size.

**Standard practice.** The background terms are the internal check of this method (P-13).

**Strongest reading.** The incoherent term is not temperature independent at 3 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9(g)
- **Would settle it:** Explain the rise (channel inconsistency, multiple scattering or polarization drift) and propagate it into M_y.
- **Summary:** Fig. S9(g) shows the incoherent term rising from about zero to about 185 counts between 1.5 and 300 K at 3 meV.

### E-06: Gapless in-plane excitations

**Claim (verbatim).** "gapless in-plane Mab dominates at 1.5 K" (Conclusions; Abstract ("gapless excitations"); Sec. IV)

**Internal evidence.** No point below 2 meV is shown, and intensity falls from the maximum near 8-10 meV towards 2 meV (Fig. 5(a)). Moments held along c by anisotropy imply a gap for transverse modes in a simple easy-axis antiferromagnet; the paper's proposed XY-like exchange with weak pinning still gives a nonzero gap. The text also speaks of two gaps (D-02).

**Literature.** A comparable claim in YbFe6Ge6 used 0.14 meV resolution [C-001].

**Alternatives.** A gap below 2 meV; the resolution tail of a gapped mode.

**Standard practice.** Gapless claims need the resolution to be stated (P-11).

**Strongest reading.** Any in-plane gap is not resolved above about 2 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5(a)-(c), 4(e); C-001
- **Would settle it:** Measure the zone-centre spectrum with about 0.1 meV resolution at 1.5 K.
- **Summary:** In-plane intensity extends down to 2 meV, the lowest energy measured; a gap below that is neither seen nor excluded.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-06
- Registry changes made in this phase: none
