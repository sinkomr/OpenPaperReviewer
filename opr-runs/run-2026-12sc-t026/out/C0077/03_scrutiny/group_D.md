# Scrutiny, group D: Vortex scaling and exclusion of carriers

### D-01: Ratio saturates at 0.001-0.1 k_B

**Check.** Fig. 2e,f: the high-field ratio is at most about 0.07 k_B and falls to about 0.001 k_B at 25 K, so "one to two orders" covers the upper temperatures and understates the fall at the lowest ones. Recomputed at 60 K, 9 T: 2.07e-15 Wb x 3.3e-7 V/K / 1.0e3 Ohm = 6.8e-25 J/K = 0.05 k_B.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f; Supp. Fig. S5c
- **Summary:** Recomputation agrees with Fig. 2f.

### D-02: Comparable to reported vortex entropy

**Claim (verbatim).** "comparable in scale to reported vortex transport entropy15." (p.5)

**Internal evidence.** Phi0 N/R_sheet is the entropy per vortex for the whole 15 nm film, about 13 unit cells thick: the peak 0.07 k_B corresponds to about 0.005 k_B per unit-cell layer.

**Literature.** Ref. 18 reports a peak of about k_B ln 2 = 0.69 k_B per vortex per layer in several superconductors [C-006], about two orders above this. Smaller values do occur away from the peak and in cuprate films.

**Alternatives.** Patterning and the use of total magnetoresistance, which includes a non-vortex part, lower the ratio.

**Standard practice.** Compare the same normalization, per layer (P-12).

**Strongest reading.** The ratio is small compared with k_B, within the broad spread of reported values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-006
- **Would settle it:** Quote the per-layer value against named measurements on YBCO.
- **Summary:** Per layer it is about 100 times below the reported peak.

### D-03: High-T vortex regime

**Claim (verbatim).** "the observed scaling relation, 𝑁𝑁 ∝ Δ𝑅𝑅sheet , at high temperatures (𝑇𝑇 > 𝑇𝑇N0) identify a regime in which mobile vortices account for both the Nernst signal and magnetoresistance." (p.5; Fig. 2e)

**Internal evidence.** Above about 30 K the ratio is nearly field independent above about 5 T at each temperature. It is not constant in temperature (about 0.069 k_B at 70 K, 0.020 at 45 K, 0.006 at 30 K), so the "scaling" is a field proportionality at fixed T with a fitted T-dependent coefficient.

**Literature.** A positive Nernst signal of this kind is the accepted signature of vortices or superconducting fluctuations [C-004].

**Alternatives.** Amplitude fluctuations also give a positive N near the onset [C-004, C-008]; the Seebeck change tracks dR in the same way (Fig. S5b) without being a vortex-entropy signal (E-04). Proportionality of N and dR at high field does not show that all of dR is vortex flux flow.

**Standard practice.** P-12.

**Strongest reading.** Mobile vortices or superconducting fluctuations plausibly produce the positive Nernst signal; a share of the magnetoresistance may come from them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f; Supp. Fig. S5b; C-004; C-008
- **Would settle it:** An independent estimate of the vortex entropy to compare with the ratio.
- **Summary:** Vortex Nernst plausible; "accounts for both" not tested.

### D-04: Scaling breaks on cooling

**Claim (verbatim).** "breaking the vortex-dominated Nernst-magnetoresistance scaling observed at higher temperatures." (Abstract, p.1; p.5; Fig. 2f)

**Internal evidence.** Fig. 2f: Phi0 N/dR falls from 0.069 k_B at 70 K through 0.042 (60 K), 0.025 (50 K), 0.0155 (40 K) and 0.0063 (30 K) to about 0.001 (25 K) and zero within resolution at 20 K. Most of the fall happens inside the regime the paper calls vortex dominated. The steeper last step is at the 10 nV/K floor, where N at 25 K sits, so no break can be resolved there.

**Literature.** A vortex Nernst signal that vanishes at low temperature is familiar [C-004]; the transport entropy is set by the core entropy [C-004] and must vanish as T goes to 0.

**Alternatives.** Ordinary decrease of vortex entropy with temperature, with flux flow or creep continuing to carry charge. The absence of N at low T is then a small S_v, not a change of dissipative object. No model of S_v(T) is offered against which a "breakdown" can be judged.

**Standard practice.** A breakdown is established against a stated expectation for S_v(T) (P-12).

**Strongest reading.** The ratio N/dR decreases continuously on cooling and becomes unresolvably small below about 25 K, while dR stays finite.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-004
- **Would settle it:** Compare S_v(T) with the vortex-entropy expectation for this film, or with an unpatterned film normalized the same way.
- **Summary:** Ratio declines smoothly; no break against any stated expectation.

### D-05: Mobile vortices ruled out

**Claim (verbatim).** "consistently rules out mobile vortices" (Abstract, p.1; Discussion, p.8)

**Internal evidence.** What bounds vortices is N < 10 nV/K with finite dR. With N = S_v rho/Phi0 = (S_v/k_B) x 6.68 nV/K per Ohm x rho: at 20 K, 9 T, dR is about 1 kOhm, so S_v < 0.0015 k_B per vortex (film). That is a real bound on flux flow in AM at that temperature, 45 times below the 70 K value. It is not a bound on vortex motion with small entropy. The other two arguments (BKT, activated model) show no data (D-07, D-08).

**Literature.** Refs. 6 and 18 do not give a minimum vortex entropy at T far below Tc [C-002, C-006]. S_v is set by the core entropy [C-004]. Quantum-vortex descriptions of anomalous metals exist [C-001]; ref. 25 (not opened here) is cited by the paper for Nernst work in an anomalous metal.

**Alternatives.** Low-entropy vortex motion at T much below Tc, including quantum creep or motion in weak links. In the two-fluid relations [C-005, Eqs. 12-13] such motion with small Hall angle still gives finite R and S with negligible N: the paper's fingerprint. Nothing measured separates this from "no vortices".

**Standard practice.** Excluding a carrier needs its predicted signal size computed and shown to exceed the floor (P-10, P-12).

**Strongest reading.** In sample AM below about 20 K, vortex flow with a transport entropy above about 0.0015 k_B per vortex is excluded as the source of the field-induced resistance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,f; C-004; C-001; C-005; C-006
- **Would settle it:** An independent estimate of S_v for vortices in this array at 10-20 K, and a Nernst floor below the predicted signal.
- **Summary:** Only vortices with appreciable transport entropy are bounded.

### D-06: Nanopatterned films respond differently

**Claim (verbatim).** "A qualitatively different response emerges in the nanopatterned films." (p.4; Fig. 1c-f)

**Internal evidence.** SC sample, Fig. 1d (log axis, reading uncertainty about a factor 1.3): rho(3 T) is about 390 Ohm at 60 K, 190 at 55 K, 85 at 50 K, 36 at 45 K, 2 at 30 K. With the AM sample's S_v/k_B (Fig. 2f, 9 T) in N = (S_v/k_B) x 6.68 nV/(K Ohm) x rho this predicts about 110, 41, 14, 5 and 0.1 nV/K; measured about 110, 53, 17 and below 10. The SC window is what vortex flow would give with this floor. The AM and INS films keep a resistance of order 1 kOhm or more to 2 K with N unresolved (Figs. 1e,f, p.4), which the pristine film does not.

**Literature.** N proportional to rho times S_v is the relation the paper uses [C-006].

**Alternatives.** For SC, small rho: no new mechanism is needed. The estimate assumes S_v of SC is like that of AM, which the agreement at 50-60 K supports.

**Standard practice.** Predicted vortex signal compared with the floor (P-12).

**Strongest reading.** AM and INS films stay resistive with N below the floor, unlike the pristine film; the SC film's window is expected from ordinary vortex flow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 2f; C-006
- **Would settle it:** Plot Phi0 N/rho with its upper limit for the SC sample against the AM and pristine values.
- **Summary:** Holds for AM and INS; the SC window is expected from vortex flow.

### D-07: No BKT transition

**Claim (verbatim).** "This absence of the expected BKT transition shows that conventional thermal vortex-antivortex unbinding cannot account for the low-temperature resistive state34, 35." (Discussion, p.8)

**Internal evidence.** The exponent a in V ~ I^a is described but no I-V curve, a(T) plot or fit appears in the main text or in Supplementary Figs. S1-S7; no ancillary files are on the preprint listing.

**Literature.** Refs. 34 and 35 were not opened.

**Alternatives.** Field-induced vortices dominate at finite B and are not addressed by a zero-field BKT test.

**Standard practice.** Show the I-V data (P-11).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Discussion p.8; Supp. Figs. S1-S7
- **Would settle it:** I-V curves and a(T) down to 2 K.
- **Summary:** No I-V data are supplied.

### D-08: Activated-vortex model fails

**Claim (verbatim).** "the temperature dependence of the ℎ/2𝑒𝑒 magnetoresistance oscillations cannot be reproduced by thermally-activated vortex model36." (Discussion, p.8)

**Internal evidence.** No oscillation amplitude versus temperature and no model curve are shown; Fig. S2d shows raw oscillations for AM only. The Discussion points to Supp. Fig. S7, which is a set of Nernst maps.

**Literature.** Ref. 36 was not opened.

**Alternatives.** Quantum creep or a parallel channel could cause the deviation.

**Standard practice.** Show the data and the fit (P-11).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Discussion p.8; Supp. Fig. S7
- **Would settle it:** Amplitude versus T with the activated-model curve.
- **Summary:** Neither data nor fit is supplied.

### D-09: Amplitude fluctuations and pair breaking ruled out

**Claim (verbatim).** "amplitude fluctuations, and pair breaking as the dominant decoherence channel" (Abstract, p.1)

**Internal evidence.** The h/2e oscillations down to 2 K show pairs survive, so pair breaking has not removed all pairing. No estimate is made of the Nernst or resistive signal expected from amplitude fluctuations or from pair-broken quasiparticles at T far below the onset.

**Literature.** Ref. 37 computes Gaussian amplitude fluctuations above Tc, with a response that grows as Tc is approached [C-008]; it says nothing about T far below Tc. That little signal is expected there is the reviewer's judgement.

**Alternatives.** A parallel quasiparticle channel (D-10) fed by pair breaking in the damaged links: finite R and S, N and R_xy below resolution.

**Standard practice.** P-10, P-13.

**Strongest reading.** Some Cooper pairs with phase coherence around a unit cell survive in the resistive state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Supp. Fig. S2d; C-008
- **Would settle it:** A quantitative estimate of each channel's signal against the floor.
- **Summary:** Pairs survive; dominance of other channels not tested.

### D-10: Distinct from quasiparticle conduction

**Claim (verbatim).** "these observations distinguish the Nernst collapse below the 𝑇𝑇N0 from that observed in conventional metals where quasiparticle conducts." (p.5)

**Internal evidence.** The observations in the sentence are the h/2e oscillations, which a conventional metal lacks, and the zero Hall signal. Neither bounds a parallel quasiparticle channel. For quasiparticles N is of order S tan(theta_H) or smaller. At or below 25 K, S is about 2 uV/K or less (Fig. 2d); taking tan(theta_H) below 1e-4 (noise of Fig. 2a, which stops at 40 K) gives N of order 0.2 nV/K, fifty times below the floor; even 1e-3 gives only 2 nV/K.

**Literature.** The quasiparticle Nernst coefficient scales with mobility over Fermi energy [C-004], which is very small for a dirty film.

**Alternatives.** A low-mobility quasiparticle channel shows finite R and S, R_xy and N unresolvable: the same four-fold pattern. A zero Hall angle removes the need for a Sondheimer cancellation but does not make N large.

**Standard practice.** Estimate the expected quasiparticle signal (P-10). This is an order-of-magnitude estimate, not a calculation of alpha_xy.

**Strongest reading.** The oscillations show pair transport that an ordinary metal lacks; they do not show that the finite R and S, or the small N, are not from quasiparticles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,d; Supp. Fig. S2d; C-004
- **Would settle it:** A bound on the fermionic conductance, such as a Lorenz-ratio measurement.
- **Summary:** Pairs distinguish the state; the null itself does not exclude quasiparticles.

### D-11: Zero Hall need not mean zero Nernst

**Check.** Nernst depends on alpha_xy, which is even under charge conjugation; ref. 37 (preprint) computes a Gaussian-fluctuation alpha_xy that does not require particle-hole asymmetry [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Standard result.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-05, D-09, D-10
- Registry changes made in this phase: none
