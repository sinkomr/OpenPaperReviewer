# Group D: Near sites, geometry and coupling

### D-01: Near-site counts

**Check.** Rebuilding the Y sublattices of LiYF4 (4 at 3.73 Å) and KY3F10 (4 at 3.92 Å, 4 at 4.24 Å) from recalled lattice parameters reproduces Table 1. K2YF5 was not rebuilt. Table 1 cites experimental structures while the calculation used unidentified Materials Project entries.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduced for two hosts.

### D-02: Millisecond decay from no-near configurations

**Claim (verbatim).** "The model shows that the resolved millisecond-timescale decay is dominated by arrangements without occupied acceptor sites within 4.5 Å of the donor" (Abstract)

**Internal evidence.** Recomputed for LiYF4 at 5% with the paper's parameters for s = 6, 6.5, 8 and 10: at 1 ms and later more than 99.9% of the signal comes from donors with no acceptor within 4.5 Å. Near-pair times for KY3F10 and K2YF5 (about 1 to 3 µs) lead to the same result.

**Literature.** Not applicable.

**Alternatives.** This is a property of the model, which assumes random occupation; clustering would change it.

**Standard practice.** The abstract says it is what the model shows. (P-4)

**Strongest reading.** The claim as written, for the model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: eq. 5; Table 2
- **Summary:** Reproduced by independent calculation.

### D-03: Microsecond components

**Claim (verbatim).** "whereas arrangements containing acceptors within this distance have rapid decay components on microsecond timescales." (Abstract)

**Internal evidence.** Near-pair times 1/C_CR are about 1 µs (K2YF5), 1.6 to 3 µs (KY3F10) and, for LiYF4 at its selected s = 6.5, 36 µs. Nothing before 30 µs is measured.

**Literature.** Not applicable.

**Alternatives.** The speeds depend on the fitted s, which is weakly determined.

**Standard practice.** A measurement with microsecond resolution would test it. (P-21)

**Strongest reading.** Within the model the components are microseconds to tens of microseconds, far faster than the millisecond decay. For LiYF4 about 43% of a near pair survives to the 30 µs fit start, so 'largely before the resolved fit window' (Sec. 4) is only marginal there.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2.4; Fig. 8
- **Summary:** A model statement that holds in the loose sense; not observed.

### D-04: Pair-transfer times

**Check.** 1/1.634e4 = 61.2 µs, 1/1.543e5 = 6.48 µs, 1/2.3e6 = 0.43 µs. My curves also reproduce Fig. 8 (0.94, 0.78, 0.62 at 15 µs).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed.

### D-05: Time resolution limits s

**Check.** The exponent moves with fit start (Table 2), and the laser scatter removes the first 30 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Borne out by the paper's own fit-start test.

### D-06: Limitation not discussed before

**Claim (verbatim).** "To our knowledge, this limitation has not been explicitly discussed in previous analyses of Sm3+ cross-relaxation [16, 15, 14]." (Sec. 3.2.4)

**Internal evidence.** Asserted.

**Literature.** [14], [15] and [16] could not be opened [C-001, C-002, C-003]. [31], from 1995, already states that decay curves cannot separate two interaction models for Sm3+ [C-006].

**Alternatives.** Not applicable.

**Standard practice.** A literature search.

**Strongest reading.** Not judged; the related general ambiguity is long known.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001; C-002; C-003
- **Would settle it:** The full texts of [14]–[16].
- **Summary:** The sources could not be opened.

### D-07: Site sums

**Check.** My sums give KY3F10/LiYF4 = 1.075 against 1.06 from Table 3, within the difference expected from the lattice parameters. The K2YF5 sum was not rebuilt.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratio of the two recomputed sums agrees.

### D-08: Host-dependent coupling

**Claim (verbatim).** "the results indicate that cross-relaxation reflects both the distribution of acceptor sites and host-dependent effective coupling strengths." (Abstract; Secs. 3.2.5, 4)

**Internal evidence.** Table 3 gives s = 6 coefficients of 1.00, 0.70, 3.81 (K2YF5, LiYF4, KY3F10). But s = 6 fits K2YF5 about three times and KY3F10 about 1.8 times worse in RMS than the best s (Fig. 7), which the paper does not mention beside Table 3. Using the s = 8 and s = 10 values (Fig. 7, Fig. 8, Table 2), KY3F10 stays largest (about 4 and 9 times K2YF5), while LiYF4 against K2YF5 goes from 0.7 to about 1.5.

**Literature.** Not applicable.

**Alternatives.** Actual Sm content is not measured; inferred 10% values differ from nominal by factors of 0.64 to 1.22. On synthetic data at s = 6, assuming a concentration 36% too high lowers C_CR by 1.8 times. Surface quenching and particle size are confounded with host, as the paper says. Migration, favoured for LiYF4 by the paper's own IH+hop fit, is left out.

**Standard practice.** Measure composition (ICP) and show the comparison over s (P-22). (P-8, P-17, P-22)

**Defence pass (Phase 7).** The claim does not order K2YF5 and LiYF4: Sec. 3.2.5 calls their coefficients similar and only KY3F10's larger, and Sec. 4 draws the comparison between LiYF4 and KY3F10. That contrast holds at s = 6, 8 and 10. A concentration error of the size the 10% fits suggest changes C_CR by about two, against a factor of five or more between these two hosts, and both are nanoparticles of similar size. Table 3 at s = 6 alone and unmeasured composition remain caveats.

**Strongest reading.** The claim as written: similar site sums for LiYF4 and KY3F10 but a clearly larger coupling in KY3F10, and a geometry difference between K2YF5 and LiYF4 at similar couplings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 3; Fig. 7; Sec. 3.2.5
- **Summary:** KY3F10's larger coupling holds at s = 6, 8 and 10; Table 3 at s = 6 and unmeasured composition are caveats.

### D-09: Mean-rate ratios

**Claim (verbatim).** "relative average cross-relaxation rates across possible dopant arrangements of approximately 1 ∶ 1.48 ∶ 8.59 at equal Sm3+ occupation." (Sec. 3.2.5)

**Internal evidence.** The products of Table 3 entries are 1, 1.48 and 8.57, matching. No uncertainty is given.

**Literature.** Not applicable.

**Alternatives.** The arithmetic mean rate is dominated by near pairs whose rates the data do not resolve, and it uses s = 6.

**Standard practice.** Show the ratios at other exponents. (P-15)

**Strongest reading.** They are the s = 6 model values, not host properties.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 3; Fig. 7
- **Would settle it:** The same ratios at each scanned exponent.
- **Summary:** Arithmetic is right; the values hold only for s = 6.

### D-10: Near count is not enough

**Claim (verbatim).** "Near-site count alone is therefore not sufficient to explain the host dependence." (Sec. 4)

**Internal evidence.** LiYF4 and KY3F10 have similar distance-weighted sums, yet KY3F10 decays far faster at equal nominal concentration.

**Literature.** Not applicable.

**Alternatives.** A large difference in actual Sm content or surface quenching could mimic this; both nanoparticle hosts share the surface issue, and the inferred 10% values suggest LiYF4 holds no less Sm than nominal.

**Standard practice.** Composition measurement would close it. (P-19)

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Table 3
- **Summary:** Similar geometry sums but very different decays.

## Group D summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none
