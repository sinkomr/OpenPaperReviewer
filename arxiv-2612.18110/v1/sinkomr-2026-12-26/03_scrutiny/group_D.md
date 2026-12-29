# Phase 3: Group D, Muon spin relaxation

### D-01: High-temperature relaxation is nuclear

**Check.** Bu et al. give 3.6 G and 0.048(5) µs^-1 for PrZnAl11O19 [C-004]. Fig. 4b,c read about 0.030 µs^-1 and 4 G at 120 K, consistent within errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-004
- **Summary:** A few-gauss Kubo-Toyabe field is what Al nuclear dipoles give, and matches the Zn compound.

### D-02: Gaussian-broadened Gaussian model fits all spectra

**Check.** Fig. 4a curves follow the data. The text first writes A0·KT·exp(−λt), then a GbG form; it does not say which gives Fig. 4b,c, and gives no GbG width ratio, background or fit statistic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 6
- **Would settle it:** State the single model used, all parameters and fit quality.
- **Summary:** Curves follow the data, but the extra width parameter, background and asymmetry are not reported and two models are described.

### D-03: Persistent fluctuations down to 0.27 K

**Claim (verbatim).** "The µSR measurements are consistent with persistent fluctuations down to 0.27 K" (Abstract, p. 1)

**Internal evidence.** Fig. 4: the long-time signal keeps decaying at 0.27 K, fitted λ ≈ 0.19 µs^-1, flat below 10 K. Fig. 6a: a slow decay remains at 100 G and is gone at 400 to 800 G. The initial fast drop is quasi-static (D-10), so λ is a rate measured on the remaining tail and depends on the model.

**Literature.** Bu et al. found the corresponding tail in the Zn compound and discussed fluctuating electron moments with quasi-static, possibly hyperfine-enhanced nuclear fields [C-004].

**Alternatives.** Slow dynamics of hyperfine-enhanced nuclei rather than electrons; the paper says it cannot separate them.

**Standard practice.** P-18: global ZF and LF fit with a fluctuation rate.

**Strongest reading.** A weak dynamic relaxation persists to 0.27 K, of electronic or nuclear origin.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 6; C-004
- **Summary:** A slow relaxation of the long-time signal persists to 0.27 K; 'consistent with' is as far as the data go.

### D-04: Arrhenius behaviour above 40 K

**Claim (verbatim).** "follows an Arrheniustype behavior, λ ∝ exp(−Ea /kB T ), above 40 K, with an activation energy Ea /kB = 54(5) K" (Sec. III, p. 6)

**Internal evidence.** exp(−Ea/kBT) increases with temperature. Fig. 4b and Fig. 5 show λ decreasing with temperature (ln λ from −2.56 at 40 K to −3.50 at 120 K). Slope from those two points: 0.94/(0.01667 K^-1) = 56 K, so the magnitude of Ea is right.

**Literature.** None needed.

**Alternatives.** λ above 40 K also contains a nuclear part that the paper says dominates at high T; an offset would change Ea.

**Standard practice.** Five points; state whether a constant offset was tried.

**Strongest reading.** λ rises on cooling roughly as exp(+54 K/T) between 40 and 120 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4b, 5
- **Would settle it:** Correct the sign; test a fit with a constant term.
- **Summary:** The formula has the wrong sign: λ falls on warming, so λ ∝ exp(+Ea/kBT).

### D-05: Local-field width comparable to the Zn compound

**Check.** Fig. 4c: at 2 K about 30 G against 16 G; at 10 K about 21 G against 10 G. The onset of the increase is at higher temperature than in PrZnAl11O19, which the text does not discuss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-004
- **Would settle it:** Comment on the difference in temperature dependence.
- **Summary:** Endpoints are similar, but between 2 and 10 K the Mg compound's width is about twice the Zn one.

### D-06: No evidence of bulk static electronic order

**Claim (verbatim).** "with no evidence of bulk static electronic order." (Abstract, p. 1)

**Internal evidence.** Figs. 4a, 6a: no precession; 400 G recovers the asymmetry at 0.27 K. A static field of 30 G is about two orders of magnitude below the roughly kG fields that ordered µB-scale moments give at a muon site (order-of-magnitude recollection).

**Literature.** Bu et al. report the like for PrZnAl11O19 [C-004].

**Alternatives.** Disordered weak static moments are a different question (D-07).

**Standard practice.** Adequate for long-range order.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, 6; C-004
- **Summary:** No oscillations appear down to 0.27 K and modest longitudinal fields decouple the signal.

### D-07: No 1/3-tail recovery, so no static freezing

**Claim (verbatim).** "no oscillations or recovery of the “1/3” tail are observed, indicating the absence of detectable long-range magnetic order or static spin freezing down to the lowest measured temperature within the experimental sensitivity." (Sec. III, p. 6)

**Internal evidence.** The paper's own function A0·KT(t)·exp(−λt) has a 1/3 tail: with A0 = 0.25 and λ = 0.19 µs^-1 it is 0.083·exp(−0.19t) = 0.057 at 2 µs and 0.039 at 4 µs. Fig. 4a and the ZF curve of Fig. 6a at 0.27 K sit at about 0.04 to 0.06 there. The GbG form damps the dip, not the tail. So absence of a distinct recovery is what broadened quasi-static fields also give, and by itself it does not indicate absence of static freezing. It does not show freezing either. In the authors' favour: the claim is limited to the experimental sensitivity, Δ rises smoothly without anomaly (Fig. 4c), Fig. 3 shows no anomaly, and Sec. IV states that an intrinsic slowly fluctuating contribution cannot be excluded.

**Literature.** Bu et al. read the corresponding spectra of the Zn compound as showing static, disordered magnetism, probably of hyperfine-enhanced nuclei [C-004].

**Alternatives.** Weak static electronic moments, static hyperfine-enhanced nuclear moments, or both.

**Standard practice.** P-18.

**Strongest reading.** No long-range order. Quasi-static random fields of about 30 G are present; their origin (nuclear or weakly frozen electronic) is not decided.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 6a; C-004
- **Would settle it:** A global ZF+LF fit that bounds the static electronic moment.
- **Summary:** A missing tail recovery does not test for freezing: the signal sits where a 1/3 tail damped by the fitted λ would be. Freezing is neither shown nor excluded.

### D-08: Longitudinal fields decouple progressively

**Check.** Fig. 6a,b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Fig. 6 shows exactly this.

### D-09: Local fields are weak

**Check.** Δ/γµ about 30 G (Fig. 4c); LF of 400 G is more than ten times that and decouples (Fig. 6a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4c, 6a
- **Summary:** About 30 G, removed by a few hundred gauss.

### D-10: Quasi-static contribution is small

**Claim (verbatim).** "These results indicate that the quasi-static contribution is small" (Sec. III, p. 6)

**Internal evidence.** Δ = γµ × 30 G = 2.56 µs^-1 against λ = 0.19 µs^-1. At 1 µs the exponential alone would take 0.04 of the 0.25 asymmetry; with static 30 G fields as well the loss is 0.21, so the exponential is about 20 % of it (Monte Carlo of Gaussian static fields). The same static width, with λ held at its zero-field value, reproduces the LF levels of Fig. 6a at 20 to 100 G to within about 0.03 in asymmetry.

**Literature.** Bu et al. speak of observed static magnetism for the Zn compound [C-004].

**Alternatives.** In context ('Nevertheless, the local fields remain relatively weak', Sec. III, p. 6) 'small' means small in field strength, which is right (D-09). As a share of the relaxation it is not small; the paper itself calls the nuclear (quasi-static) relaxation dominant.

**Standard practice.** P-18.

**Strongest reading.** The static fields are weak in gauss; the word should not be read as a small share of the signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 6
- **Would settle it:** Report the static and dynamic fractions from a global fit.
- **Summary:** Small in field strength (about 30 G), but not as a share of the relaxation: the static width is about 13 times λ.

### D-11: Plateau parallels other frustrated magnets

**Check.** Khatua et al. report a λ plateau in TbBO3 and compare with NaYbO2 [C-008]. Yb(BaBO3)3 appears in the preprint's reference list (an NMR study) but not in its comparison text; the published version was not opened, so no verdict is drawn from that. NdZnAl11O19 plateau below about 15 K confirmed [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008, C-009
- **Summary:** The TbBO3 preprint reports the plateau and cites NaYbO2; Yb(BaBO3)3 was not found in its text.

### D-12: Weak fields may come from hyperfine-enhanced Pr nuclei

**Claim (verbatim).** "The weak, readily decoupled quasi-static fields may originate from hyperfine-enhanced Pr nuclear moments." (Sec. III, p. 6)

**Internal evidence.** No estimate is given. Order of magnitude (mine): bare 141Pr (4.3 nuclear magnetons) at 2.5 Å gives about 1.4 G; a Van Vleck susceptibility of order 0.2 emu/mol and a hyperfine field of order 100 T per µB (recalled, unverified) give an enhancement of a few tens, so tens of gauss.

**Literature.** Discussed for Pr3BWO9 [C-010] and PrZnAl11O19 [C-004].

**Alternatives.** Weak static electronic moments.

**Standard practice.** An estimate from the measured susceptibility would strengthen it (optional).

**Strongest reading.** As written ('may').

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-010, C-004
- **Summary:** A 'may' statement with a known precedent; the size is not estimated in the paper.

### D-13: muSR does not exclude singlet ground states

**Check.** Follows from D-06; a singlet with hyperfine-enhanced nuclei can give static nuclear fields.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III; C-010
- **Summary:** Follows from D-06 and the hyperfine alternative.

## Group D summary

- Verdicts: 8 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
