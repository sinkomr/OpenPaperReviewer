# Group D: Zero-field muSR

### D-01: Smooth decay down to 30 mK, no oscillation

**Check.** Fig. 2a shows monotonic curves from 75 K to 0.03 K, all starting at about 0.24, with no oscillation visible within the error bars to about 9 us.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** raw ZF asymmetries are smooth and monotonic at all temperatures

### D-02: No long-range magnetic order

**Check.** Long-range order with a uniform field would give a precession of two thirds of the asymmetry or a strong, sharply temperature-dependent relaxation. Neither is seen: lambda changes smoothly (Fig. 2b) and the initial asymmetry is the same at 0.03 K and 75 K (Fig. 2a). The standard inference holds for the bulk of the sample volume.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a-b
- **Summary:** no precession, no loss of initial asymmetry, no transition in lambda(T)

### D-03: Absence of the 1/3 tail means no freezing

**Claim (verbatim).** "The absence of such a 1/3-tail in our 30-mK dataset suggests the absence of spin freezing in this system, even at the lowest temperatures" (Sec. III, p. 5)

**Internal evidence.** At t of about 8 us, 0.03 K, Fig. 2a reads about 0.085 +- 0.01 (reading from the crop). The long-time level of a fully frozen sample would be A_b' + (0.24 - A_b')/3, where A_b' is the true non-sample background. With the paper's A_b' = 0.07 that is 0.127, above the data. With A_b' = 0 it is 0.08, which would match the data. The conclusion therefore rests on the value of A_b (see D-04). Three further observations narrow it: the initial asymmetry is not reduced at low T (no fast-relaxing missing fraction); the decay is still falling at 8 us without flattening; and LF measurements show relaxation persisting in fields up to 3.5 T (E-01), which a static distribution of a few mT cannot give.

**Literature.** Ref. 18 [C-002] reports a single-exponential ZF relaxation down to 48 mK and no oscillations, consistent with this.

**Alternatives.** A frozen minority volume fraction (the paper allows "slowly fluctuating internal fields aligned along the initial muon-spin direction" in the background) cannot be excluded; a very small static field (below roughly 0.13 mT, from gamma_mu x B x t of order 1 at 9 us: B = 1/(2 pi x 135.5 MHz/T x 9 us) = 0.13 mT; Phase 3 had 0.5 mT, a slip) would not show a tail within 9 us.

**Standard practice.** A baseline measured independently (for example on a silver mask), or a fit with A_b free (P-28, P-22).

**Strongest reading.** The ZF data show no loss of initial asymmetry, no oscillation and a continuing decay at 8 us, so a frozen state of the bulk is not seen; the specific 1/3-tail argument depends on A_b and is not demonstrated by itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Eq. (4), Sec. III p. 5; C-002
- **Would settle it:** a ZF fit with A_b free or an independent background run
- **Summary:** exclusion of freezing is credible but the 1/3-tail test depends on the assumed background

### D-04: A_b = 0.07 is sample-holder background

**Claim (verbatim).** "and Ab ≈ 0.07 represents the non-relaxing background contribution from muons stopping in the sample holder." (Sec. III, p. 5)

**Check.** The paper's next sentences say A_b is "well above the level typically expected on FLAME for such a large sample" and that it "could also reflect a substantial contribution from slowly fluctuating internal fields". No background run is shown, the value is held fixed at all temperatures in Eq. (4) and in the LF fits, and the same ambiguity enters beta (D-08) and the freezing argument (D-03). The paper states the doubt itself, so the effect is limited to Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 5, Eq. (4)
- **Would settle it:** a background measurement (empty or silver-masked holder) or a fit with A_b free
- **Summary:** the sample-holder assignment is not shown and the paper doubts it

### D-05: lambda and beta saturate below 0.3 K

**Check.** Fig. 2b: lambda is 0.30-0.31 us^-1 from 0.03 to about 0.3 K; Fig. 2c: beta is 0.85-0.87, both read to +-0.01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b-c
- **Summary:** both quantities are flat below 0.3 K in Fig. 2b-c

### D-06: Persistent, gapless dynamics

**Claim (verbatim).** "The absence of any further suppression of λ at low temperatures argues against a fully gapped ground state and indicates a persistent, gapless spin dynamics" (Sec. III, p. 5)

**Internal evidence.** lambda stays at 0.3 us^-1 over a decade from 0.3 K to 0.03 K (Fig. 2b). A gap larger than about k_B x 30 mK would suppress it, so the data limit any gap to below that scale for the relaxing channel. A plateau of lambda is the standard signature used in the cited works.

**Literature.** The same inference is made in Refs. 25, 30, 31 of the paper (not opened); Ref. 18 [C-002] finds a dynamic ground state.

**Alternatives.** A plateau of lambda can also come from weakly coupled "orphan" spins or glassy low-energy modes, which disorder produces. This does not change "persistent", but "gapless" in the sense of intrinsic excitations is not separated from them.

**Strongest reading.** Spin dynamics at the muon frequency persist to 30 mK without a gap on that scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** lambda is constant over a decade of T, which excludes a gap above about 30 mK

### D-07: Field width and fast-fluctuation regime

**Claim (verbatim).** "the fluctuating field distribution width is estimated to be ∆ ∼ 2.75(1) × 108 s−1 , validating the fast fluctuation regime ν ≫ ∆." (Sec. III, p. 6)

**Check.** Recomputed: nu = sqrt(6) x 0.5 meV x 0.5 / hbar = 2.449 x 7.60 x 10^11 s^-1 x 0.5 = 9.3 x 10^11 s^-1 (confirmed from the typeset formula); Delta = sqrt(lambda x nu / 2) = sqrt(1.6 x 10^5 x 9.3 x 10^11 / 2) = 2.73 x 10^8 s^-1, equal to 0.32 T r.m.s. The arithmetic is right. The uncertainty is not: lambda = 0.16(1) us^-1 gives +-3 % on Delta (+-0.08 x 10^8), not +-0.01 x 10^8. The "validation" of nu >> Delta (ratio 3400) uses the assumed nu, so it is not an independent check. T = 6-75 K compares with J1/kB = 5.8 K, so the high-T limit is marginal at the low end.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p. 6, Eq. (5)
- **Would settle it:** an uncertainty on Delta that includes the uncertainty of nu
- **Summary:** arithmetic reproduces, uncertainty is understated and nu >> Delta follows from the assumed nu

### D-08: beta < 1 at all temperatures

**Claim (verbatim).** "whereas our data show β < 1 at all temperatures, indicating a persistent distribution of relaxation rates." (Sec. III, p. 6; Fig. 2c)

**Internal evidence.** Fig. 2c shows beta of 0.91-0.98 for T >= 6 K, with several points at or above 0.95 within their error bars (+-0.02), and 0.82-0.87 below 6 K. The text two paragraphs earlier calls beta "close to unity (0.9 <= beta <= 1)" at these temperatures. So beta < 1 is clear below about 6 K but compatible with 1 above. A_b is held fixed at 0.07 (D-04), and beta is coupled to it.

**Literature.** Ref. 18 [C-002] reports beta = 1 at 48 mK with a different spectrometer and time window.

**Alternatives.** The different beta at base temperature could come from the fixed background, the time window, or the sample.

**Strongest reading.** beta is 0.82-0.87 below 6 K and about 0.9-0.98 above; "at all temperatures" is too strong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Sec. III p. 5-6
- **Summary:** beta is clearly below 1 only under about 6 K; text calls it near unity above

### D-09: Distributed rates understood as Zn/Ga disorder

**Claim (verbatim).** "This latter distribution can be understood in terms of Zn/Ga site disorder." (Sec. III, p. 6)

**Check.** The argument is qualitative (disorder near the Yb-O-Yb path gives g-factor and exchange randomness; a continuum of muon sites). Nothing in the paper tests it: no crystal with different disorder, no model of the muon sites for the mixed structure, and the Supplement says the two-component description is "phenomenological" and not "direct evidence for two well-defined muon stopping sites". Heterogeneity can also arise in an ordered system, for instance from several muon sites (the DFT+mu work of Ref. 18 [C-002] finds several candidate sites).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 6, Suppl. p. 14
- **Would settle it:** the same measurement on crystals with different Ga/Zn mixing, or a muon-site calculation for the mixed structure
- **Summary:** a plausible link, not tested by anything in the paper

### D-10: Dynamics persist to 30 mK without freezing

**Claim (verbatim).** "Complementary µSR measurements further show that the spin dynamics persist down to 30 mK, with no signs of spin freezing." (Abstract; Sec. III)

**Internal evidence.** ZF: no precession, no loss of initial asymmetry, smooth lambda(T) with a plateau (Fig. 2a-c). LF at 0.1 K: relaxation persists to 3.5 T (Fig. 2d-e), which excludes a static origin (E-01). The 1/3-tail test is baseline-dependent (D-03) but is not the only evidence.

**Literature.** Ref. 18 [C-002] reports no order and a dynamic ground state to 48 mK.

**Alternatives.** Persistent dynamics also occur in disordered magnets (the paper says similar behaviour "has also been observed in Yb(Mg/Zn)GaO4"); that bears on interpretation (F-02), not on the observation.

**Strongest reading.** In a sample of two co-aligned crystals, the muon relaxation is dynamic at 30 mK with no sign of static freezing in the bulk volume.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-e; C-002
- **Summary:** no precession or missing fraction, lambda plateau, LF relaxation to 3.5 T

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-05, D-10
- Registry changes made in this phase: none
