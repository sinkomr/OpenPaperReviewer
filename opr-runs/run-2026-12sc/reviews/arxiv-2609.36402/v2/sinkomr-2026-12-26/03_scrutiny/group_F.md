# Group F: Derived parameters, correlations and significance

### F-01: Upper critical field at zero temperature

**Claim (verbatim).** "upper critical field Hc2 (T), irreversibility field Hirr (T), and depairing current density Jd (MA/cm2 ), all at T = 0 K" (Table I caption; Hc2 17.8 to 54.2 T)

**Internal evidence.** Fig. S3: H || c data reach 6-9 T and extend down only to about 0.75 Tc (0 %) to 0.87 Tc (10 %). The WHH curve with alpha = 0 is then carried to T = 0, so the value is essentially 0.69 Tc times the near-Tc slope. The resistive transitions broaden strongly in field (Fig. S1), so the slope depends on the 0.8 rho_n criterion. No alternative criterion or uncertainty is given.

**Literature.** WHH's single-band s-wave form is not established for these films; not checked against a source in this run.

**Alternatives.** Differences in transition broadening between films (quality, connectivity) would change the slope and so Hc2(0), xi, Jd and Gi.

**Standard practice.** Criterion dependence and higher fields or lower temperatures (P-6, P-14).

**Defence.** WHH extrapolation is common practice, the Fig. S4b caption says the values are extrapolated, and p. 5 calls Table I's values approximations. The rise in the near-Tc slope with Ca is measured. The finding stays Major because Gi, and so the S-Gi correlation stated in the abstract without that caveat (F-03), depends on these values.

**Strongest reading.** The initial slope of Hc2 at the 0.8 rho_n criterion rises with Ca; the T = 0 values are estimates of unknown error.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; paper: Table I
- **Would settle it:** High-field transport to lower T/Tc, or at least Hc2 slopes for several criteria.
- **Summary:** Zero-temperature Hc2 of 17.8 to 54.2 T is extrapolated from at most 9 T near Tc with no uncertainty.

### F-02: Depairing current density rises with Ca

**Claim (verbatim).** "Jd increases from approximately 88 to 163 MA/cm2 , accompanied by an increase in Jc (1 T) from approximately 0.097 to 0.194 MA/cm2 at 4.2 K" (Sec. II, p. 9; Fig. 6a)

**Internal evidence.** Jd is proportional to 1/(lambda^2 xi). Between x = 0 and 0.10, lambda contributes (157.0/152.8)^2 = 1.06 and xi contributes 4.30/2.46 = 1.75, product 1.85. xi comes from Hc2(0) (F-01). lambda is a straight line through two literature values from powders (157 nm at x = 0, 154.5 nm at x = 0.06), extrapolated to 0.10.

**Literature.** 157 nm matches Khasanov, Karpinski and Keller's J. Phys.: Condens. Matter study (156 nm; table value 40.6 um^-2) [C-001], not the cited Phys. Rev. B paper, whose preprint lists a near-Tc amplitude of 34.3 um^-2 (171 nm) [C-002]. The published Phys. Rev. B text was not opened. The 6 % value [46] could not be checked beyond the abstract [C-003].

**Alternatives.** A steeper doping dependence of lambda (the same group's pressure data change lambda^-2 by 44 % for a 5 K rise in Tc [C-001], where pressure also changes the effective mass) would change the Jd factor; a faster fall of lambda with x would make the Jd rise larger.

**Standard practice.** Propagate lambda and Hc2 uncertainties (P-2).

**Defence.** The sign of the Jd rise is robust: the near-Tc Hc2 slope rises with Ca, and a steeper fall of lambda would only enlarge it. The Conclusions (p. 9) speak of 'the estimated depairing current density Jd' and quote only the measured Jc values, so they stand with an uncertainty added. Severity is therefore Minor.

**Strongest reading.** Jc(1 T, 4.2 K) rises from about 0.097 to 0.194 MA/cm2; Jd probably rises, by a factor that is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Table I; paper: Fig. S4; C-001; C-002
- **Would settle it:** Measured lambda on these films, and F-01's test.
- **Summary:** Jc roughly doubles as measured, but the Jd rise rests almost wholly on the extrapolated coherence length.

### F-03: Jc–Jd and S–Gi correlations

**Claim (verbatim).** "We find positive correlations between Jc and Jd , and between S and Gi" (Abstract; Fig. 6)

**Internal evidence.** Jd rises monotonically with x and Jc(1 T) rises overall (Fig. 6a). In Fig. 6b the ordering of S follows that of Gi (2.5 and 5 % coincide near 1/sqrt(Gi) = 10.8, S = 0.064). Gi recomputes from Table I. Its inputs are Hc2(0) (F-01), literature lambda and gamma measured only at 0.96 Tc2. T/Tc = 1/4 is about 20 K for the 2.5 % film, whose 1 T data in Fig. 4a stop near 16 K, so that point appears extrapolated, without saying so.

**Literature.** A Gi^1/2 floor for S is proposed by Eley et al. [C-008]; carrier-tuned Jc-Jd and S-Gi trends are reported for (Y,Gd)123 [C-009].

**Alternatives.** Correlation through a common dependence on x, with n = 5 films.

**Standard practice.** Uncertainties on Jd and Gi, no unmarked extrapolation (P-4, P-13).

**Strongest reading.** Across these five films the estimated Jd and Gi order with measured Jc and S; the strength of the relation is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: Fig. 6; paper: Table I; paper: Fig. 4a; C-008; C-009
- **Would settle it:** Uncertainties on Jd, Gi and replicate films.
- **Summary:** Five points do order as stated, but both abscissae derive from extrapolated or borrowed inputs and Jc carries the thickness confound.

### F-04: Ca substitution is an effective route

**Claim (verbatim).** "Together, the increases in Jd and Jc , accompanied by reduced creep, establish Ca substitution as an effective route for improving the superconducting performance of Y124" (Sec. II, p. 9)

**Internal evidence.** The 10 % film has higher Tc, higher Jc and slower creep above about 15 K than the undoped film. Intermediate films creep faster than undoped (D-01). Thickness varies (B-02).

**Literature.** Grain-boundary benefits of Ca in Y123 are a separate effect not tested here.

**Alternatives.** Growth-to-growth variation.

**Standard practice.** Replicates at matched thickness (P-4, P-7).

**Strongest reading.** Ca at 10 % is a promising route: the one film at that level outperforms the one undoped film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; paper: Table S1
- **Would settle it:** Replicated 0 % and 10 % films at matched thickness.
- **Summary:** Shown for 10 % against 0 % film; creep is not reduced at 2.5-5 %, and the Jc gain is not isolated from thickness.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: none
