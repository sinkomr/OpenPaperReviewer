# Group D

### D-01: Nonlinear Hall means multiband

**Check.** Fig. 5a-e show clear curvature below 100 K; multiband transport in GdV6Sn6 is reported in [48] [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-004
- **Summary:** Curvature visible; agrees with earlier work.

### D-02: Positive slope above 100 K

**Check.** Fig. 5a-e show linear, positive-slope ρyx at 200 and 300 K; with the sign convention of Eq. (2) this is hole-like in the Hall response. It does not show that only one carrier type conducts (D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Slope and linearity are as stated.

### D-03: Two-band fit quality

**Check.** The fits are in Fig. S3, not supplied. Simultaneous ρxx and ρxy fitting is the practice ref. [51] describes [C-010].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; C-010
- **Would settle it:** Fig. S3.
- **Summary:** Fits are only in the missing supplement.

### D-04: Carrier densities at 100 K

**Check.** Fig. 5f plots n_e 1.1-1.4 × 10^21 and n_h 0.24-0.54 × 10^21 cm^-3, without uncertainties. Their reliability depends on the unseen fits; at μB ≈ 0.27 a four-parameter fit can be strongly correlated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 5f
- **Would settle it:** Fit curves with parameter uncertainties and correlations.
- **Summary:** Values rest on fits that cannot be inspected.

### D-05: Mobilities at 100 K

**Claim (verbatim).** "The extracted electron and hole mobilities at 100 K are 157 cm2/V-s and 300 cm2/V-s respectively for GdV6Sn6, which drops by nearly 1/3 in NdV6Sn6." (p. 8, Fig. 5g)

**Internal evidence.** Fig. 5g: µe ≈ 157 and µh ≈ 300 cm^2/Vs for x = 0, as stated; x = 1 has µe ≈ 94 (−40 %) and µh ≈ 213 (−29 %). No uncertainties.

**Literature.** None cited.

**Alternatives.** Fit degeneracy between n and µ; not assessable without Fig. S3.

**Standard practice.** Uncertainties on fit parameters (P-2).

**Strongest reading.** Both mobilities are lower in NdV6Sn6, by about 30-40 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g
- **Would settle it:** Fit parameters with uncertainties.
- **Summary:** Electron mobility drops by about 40 %, not a third; no uncertainties.

### D-06: Single-band analysis above 100 K

**Claim (verbatim).** "Above 100K where transport is dominated by holes, the linear ρyx(H) allows for direct estimation with a single-band model" (p. 9, Fig. 5f,g)

**Internal evidence.** Fig. 5f (lower) gives n_h from 2.6 × 10^22 to 2 × 10^23 cm^-3. With a 242 Å^3 cell holding one formula unit, that is about 6 to 48 holes per formula unit, and about 75 to 600 times the 100 K two-band densities. Linearity in B does not imply one band: at low µB any number of bands gives linear ρyx, and partial cancellation of electron and hole terms makes |RH| small and 1/(e RH) large.

**Literature.** Ishikawa et al. quote 2.4 × 10^22 cm^-3 at 320 K assuming one carrier, as an estimate [C-004]. Pokharel et al. fit the Hall data of nonmagnetic YV6Sn6 with a single band above 150 K [C-001], a precedent for the practice; it does not make the large values here densities. The multiband formula of [51] [C-010] shows RH mixing both carriers.

**Alternatives.** Compensation between carriers explains the large apparent densities; the paper's own 100 K fit finds two carrier types.

**Standard practice.** Keep a multiband description, or present 1/(e RH) as an effective Hall number (P-10).

The 100 K two-band densities (p. 8, Fig. 5f) vary only about two-fold with x, so the inference of a little-changed electronic structure keeps some support.

**Strongest reading.** ρyx is linear above 100 K and its slope gives an effective Hall number, not the hole density or mobility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f,g; Table 1
- **Would settle it:** A two-band or multiband analysis at 200 and 300 K with ρxx.
- **Summary:** 1/(e R_H) in a multiband metal is not a carrier density; values reach tens of holes per formula unit.

### D-07: Density and mobility insensitive to Nd

**Claim (verbatim).** "Both carrier density and mobility do not show very strong variation with increasing Nd concentration." (p. 9, Fig. 5f,g)

**Internal evidence.** Fig. 5f,g: at 200 K n_h runs from ≈ 2.6 × 10^22 (x = 0) to ≈ 2 × 10^23 (x = 0.5), a factor of about 7; µh runs from ≈ 4 to ≈ 0.5 cm^2/Vs, a factor of about 8 (log axes). At 100 K n_h varies by about 2.2.

**Literature.** None.

**Alternatives.** The variation probably reflects the invalid single-band reduction (D-06), so the data neither show constancy nor a real change.

At 300 K n_h is flat for x ≥ 0.05, and at 100 K the two-band densities (p. 8, Fig. 5f) vary about two-fold, so the hedged inference on electronic structure survives without the quoted sentence.

**Standard practice.** A defensible quantity compared with uncertainties (P-6).

**Strongest reading.** ρ(T)/ρ(300 K) curves nearly coincide above 100 K (Fig. 3); that is weak, indirect evidence of similar transport.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5f,g, p. 9
- **Would settle it:** Multiband parameters with uncertainties across x.
- **Summary:** The paper's own Fig. 5f,g vary by factors of 7 to 8.

### D-08: No visible magnetic Hall contribution

**Check.** Fig. 5 shows no step in ρyx at the field where M saturates. No decomposition ρyx = R0 B + RS M or upper bound is given, so "none discernible" holds only at the plotted scale, and ordinary-Hall curvature could hide a small term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** An upper bound on the anomalous term.
- **Summary:** No step visible, but no bound is given.

### D-09: Berry-curvature cancellation

**Claim (verbatim).** "cancellation of Berry-curvature contributions near the Fermi level could suppress the anomalous Hall response." (p. 9)

**Internal evidence.** No calculation or measurement of Berry curvature. Estimate of the expected signal: from Fig. 5f,g, ρ(300 K) = 1/(n e µ) ≈ 1/(2.6×10^22 cm^-3 × 1.6×10^-19 C × 2.9 cm^2/Vs) ≈ 83 µΩ cm; Fig. 3 gives ρ(2 K) of a few per cent of that or less, about 2 µΩ cm. For an anomalous conductivity σAH ≤ 10^3 Ω^-1 cm^-1, ρAH ≈ σAH ρ^2 ≤ 10^3 × (2×10^-6)^2 Ω cm = 0.004 µΩ cm, against ≈ 0.8 µΩ cm at 9 T in Fig. 5a.

**Literature.** Pokharel et al. give ρ(0) = 2.20 µΩ cm for GdV6Sn6 [C-001]. The AHE review [C-017] gives the scaling regimes. Ref. [52] does attribute the suppressed anomalous Hall conductivity of Mn2CoGa to opposite spin-channel contributions [C-008], in a different material.

**Alternatives.** A high-conductivity metal makes ρAH = σAH ρ^2 very small even for an ordinary σAH. This explains the observation without cancellation and is not considered.

**Standard practice.** Convert to σxy and bound the anomalous part (P-11).

The paper hedges ("could suppress"), names extrinsic mechanisms and asks for further study (p. 9), and its conclusion does not rest on this.

**Strongest reading.** No anomalous Hall signal is resolved; that is expected at this resistivity and needs no special mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5; C-001; C-017
- **Would settle it:** A bound on σAH from σxy(B) and M(B) at 2 K.
- **Summary:** An ordinary anomalous Hall term would be far below the plotted resolution.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
