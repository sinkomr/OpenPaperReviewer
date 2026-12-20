# Group B: Zero-field µSR of Ba3HoRu2O9

Values "read from" a figure are from panels cropped at 300 dpi; reading uncertainties are in `00_extraction.md`.

### B-01: Two-exponential fits describe the ZF spectra

**Check.** In Fig. 2a the fitted curves follow the data at 100, 46, 10 and 2 K over 0–12 µs within the scatter. No χ² is given and no alternative function is compared (P-10, P-19), so "well fitted" is established as a description of the curves shown, not as evidence that two exponentials are the right model. Above ≈ 50 K the two rates differ by a factor of about three (λ1 ≈ 0.45–0.5, λ2 ≈ 0.16–0.19 µs⁻¹, Fig. 3b), a regime in which two exponentials are hard to separate, which shows in the ±1–2.5 % error bars on A1 and A2 (Fig. 3a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fitted curves follow the four spectra shown; no fit statistic or alternative model is given.

### B-02: Two components at all temperatures taken as a heterogeneous magnetic state

**Claim (verbatim).** "The fact that these two relaxations remain present throughout the entire temperature range suggests that the magnetic state is heterogeneous, with different magnetic regions evolving on different timescales." (p. 3)

**Internal evidence.** Fig. 3a,b show two components at every temperature from 2 to 100 K, including 60–100 K, where the compound is paramagnetic by the paper's own account (Table I, "Paramagnetic" at 50 and 60 K). A feature that is present in the paramagnetic state cannot be evidence for coexisting magnetic phases, which Ref. [18] reports only below TN2 [C-004]. The paper gives a different origin on p. 9: "the crystal geometry dictates the presence of the two relaxation channels" (two muon sites, claim E-05), and lists "multiple muon sites" as an alternative in the sentence before this claim.

**Literature.** None needed.

**Alternatives.** (1) Two muon sites with different couplings: not excluded; adopted by the paper on p. 9. (2) A single distribution of rates: not tested (P-19). (3) Different magnetic regions: nothing in the data requires it at 60–100 K.

**Standard practice.** The two origins are told apart by a quantity that differs between them (P-21); the paper's ratio test is examined in C-09.

**Strongest reading.** Two exponentials are needed, or at least suffice, to describe the relaxation at all temperatures, including in the paramagnetic state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b (two components at 60–100 K); p. 9 (two-site origin); Table I
- **Would settle it:** Fits of all spectra with a single stretched exponential and with two components of fixed amplitude ratio, with χ² for each; an inhomogeneous magnetic state would show as a change that sets in at a magnetic transition, not as a feature present up to 100 K.
- **Summary:** Two components persist to 100 K in the paramagnetic state and the paper itself assigns them to two muon sites, so they do not indicate magnetic regions.

### B-03: Loss of about two thirds of both amplitudes near 10 K

**Check.** Fig. 3a: A1 falls from ≈ 9.5 % (12–20 K) to ≈ 2–3.4 % (2–8 K), and A2 from ≈ 10.5 % to ≈ 1.7–2.4 %; the sum falls from ≈ 20 % to ≈ 4.4–5.4 %, a drop of 73–78 %. This is somewhat more than two thirds, so "nearly a 2/3 drop" is a fair description. A loss of this size means that most muons see static or very slowly fluctuating fields large enough to depolarize them faster than the instrument can follow (P-17, P-18; C-001 gives the one-third long-time value for static random fields). That supports bulk quasi-static magnetism below ≈ 10 K. µSR cannot tell long-range from short-range order; the paper's wording, "nearly long-range", does not claim more than the cited neutron work gives [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The summed amplitude falls from about 20 % to about 5 % across 10 K (Fig. 3a), as expected for bulk quasi-static magnetism.

### B-04: Both rates rise strongly around 10 K

**Check.** Fig. 3b: λ1 rises from ≈ 1.06 µs⁻¹ at 20 K to ≈ 4.7 µs⁻¹ at 10 K; λ2 from ≈ 0.36 to ≈ 0.69 µs⁻¹ at 11 K; both fall again below. The rise coincides with the loss of asymmetry (B-03) and with TN2 of Ref. [18]. That the rise "reflects the development of quasi-static internal magnetic fields" is the standard reading and is consistent with B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both rates peak at 10–11 K in Fig. 3b, together with the loss of asymmetry.

### B-05: Absence of oscillations taken as broad field distribution

**Claim (verbatim).** "The absence of oscillations suggests that the internal fields are broadly distributed, pointing toward multiple local magnetic configurations." (p. 3)

**Internal evidence.** No oscillation is seen at any temperature (Fig. 2a). The paper's next sentence gives the ordinary alternative: "It is also possible that the oscillation frequency lies beyond the time resolution of the ISIS pulse width, as these compounds have large internal fields." The paper's own calculation makes that alternative the expected one: the dipolar fields it computes for the ordered state are 776.8–1678.3 G (p. 9), which correspond to precession at 10.5–22.7 MHz (field × 13.55 kHz/G, from γµ = 2π × 135.5 MHz/T [C-003]). The missing 73–78 % of the asymmetry below 10 K (B-03) shows directly that the static part of the signal lies outside the time window, so its line shape, narrow or broad, is not observed. The Gd compound also shows no oscillation (Fig. 2b) and is described as having a narrow field distribution, so the absence of oscillations does not separate the two cases. The Conclusion (p. 11) nevertheless lists the "absence of coherent oscillation" as indicating a broad distribution, without the caveat.

**Literature.** A pulsed source has "an upper limit on precession frequencies which can be measured" because of the finite pulse width [C-001].

**Alternatives.** (1) Precession too fast for the pulsed source: favoured by the paper's own field values. (2) Broad static distribution: not shown.

**Standard practice.** The width of a static distribution is read from observed precession or its damping (P-17).

**Strongest reading.** No precession is resolved, and the static signal is lost from the time window below ≈ 10 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; p. 9; Fig. 3a; Fig. 2b; p. 11; C-001; C-003
- **Would settle it:** Zero-field spectra at a continuous muon source, where 10–25 MHz precession and its damping can be resolved.
- **Summary:** The paper's own fields (0.8–1.7 kG, 10–23 MHz) and the missing asymmetry put the static signal outside the ISIS window, so no width can be inferred.

### B-06: Maxima of the rates near 10 K as critical slowing down

**Check.** Fig. 3b shows maxima of λ1 (≈ 4.7 µs⁻¹ at 10 K) and λ2 (≈ 0.69 µs⁻¹ at 11 K). A peak of the relaxation rate at an ordering temperature is the usual signature of slowing fluctuations; "indicate" is in keeping with that. Below the transition the fitted rates describe only the surviving quarter of the signal (B-03), so the low-temperature side of the peak is not a simple continuation of the paramagnetic rate, but the location of the maximum does not depend on that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both rates peak at 10–11 K, the usual signature of slowing fluctuations at a magnetic transition.

### B-07: µSR identifies two magnetic energy scales near 46 K and 10 K

**Claim (verbatim).** "The µSR results identify two characteristic magnetic energy scales near 46 and 10 K" (Abstract, p. 1)

**Internal evidence.** The 10 K scale is clear: loss of 73–78 % of the asymmetry and maxima of both rates (B-03, B-04), and in the 2000 G scan maxima at 4–8 K with the amplitude change between 8 and 20 K (Fig. 8b,c). For the upper scale, the ZF rates rise gradually on cooling below roughly 50–60 K: λ1 ≈ 0.45 µs⁻¹ at 90–100 K, 0.5 at 60 K, 0.6 at 48 K, 0.96 at 30 K; λ2 ≈ 0.155, 0.185, 0.245, 0.33 µs⁻¹ (Fig. 3b). So an onset of additional relaxation somewhere between about 45 and 60 K is visible. What marks 46 K specifically is a single temperature point at which λ1 and λ2 lie above their neighbours (0.85 against 0.6 µs⁻¹ at 43 and 48 K; 0.285 against 0.24–0.245) and at which A1 and A2 jump in opposite directions (4.9 and 16.0 % against 9.4 and 11.3 % at 43 K), with error bars of ±1–2.5 % on the amplitudes (Fig. 3a). The opposite jumps at one point are what a trade-off between the two fitted components produces; the paper itself raises this covariance on p. 8. The summed asymmetry is unchanged through 46 K (≈ 20–21 % from 20 K to 100 K), so no static field appears at the muon site there. In the 2000 G scan the corresponding irregularity is at 52–55 K (Fig. 8b,c), not 46 K. The paper gives no fit, criterion or uncertainty for "46 K"; the cited neutron value is ≈ 50 K [C-004]. A gradual rise of the rate above a transition is not by itself a second scale: in the Gd compound, with one transition, λ rises from ≈ 0.4 µs⁻¹ at 50 K to ≈ 2.1 µs⁻¹ at 15 K (Fig. 3d).

**Literature.** Ref. [18] reports TN1 ≈ 50 K from the temperature dependence of a magnetic Bragg peak, and a bifurcation of the heat capacity in field below ≈ 45 K [C-004].

**Alternatives.** A one-point feature from parameter covariance: not excluded, since the paper shows no repeated measurement or constrained fit near 46 K.

**Standard practice.** A transition temperature taken from µSR is normally defined by a criterion applied to several points, with an uncertainty (P-3).

**Strongest reading.** µSR shows a bulk transition to quasi-static magnetism at ≈ 10 K and a gradual increase of the relaxation rates on cooling below roughly 50–60 K, consistent with the ≈ 50 K transition known from neutron diffraction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; Fig. 3d; Fig. 8b,c; p. 8; C-004
- **Would settle it:** ZF runs at 1–2 K steps between 40 and 60 K, fitted with the amplitude ratio held fixed, and a stated criterion for the onset temperature with its uncertainty.
- **Summary:** The 10 K scale is established; the upper scale appears only as a gradual rise of the rates below 50–60 K, and "46 K" rests on one covariant point.

### B-08: Finite relaxation persists up to nearly TN1 ∼ 46 K

**Claim (verbatim).** "finite relaxation remains visible well above the low-temperature transition and persists up to nearly TN1 ∼ 46 K, close to the previously reported transition below 50 K [18]" (p. 3)

**Internal evidence.** Fig. 3b shows finite relaxation at every temperature up to the highest measured: at 100 K λ1 ≈ 0.45 µs⁻¹ and λ2 ≈ 0.155 µs⁻¹, and Fig. 2a shows the 100 K spectrum decaying from ≈ 21.5 % to ≈ 3 % in 12 µs. Finite relaxation therefore does not end near 46 K. What changes near 50–60 K is that the rates stop falling on warming and become nearly constant.

**Literature.** Ref. [18] gives TN1 ≈ 50 K [C-004].

**Alternatives.** Not applicable to an observation.

**Standard practice.** Not applicable.

**Strongest reading.** Temperature-dependent relaxation in excess of the high-temperature value extends from 10 K up to about 50–60 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. 2a
- **Would settle it:** Rewording to say that the rates exceed their paramagnetic plateau below ≈ 50–60 K; relaxation itself is finite up to 100 K.
- **Summary:** Relaxation is finite up to 100 K; only its excess over the high-temperature plateau ends near 50–60 K.

### B-09: Assignment of the two scales

**Claim (verbatim).** "The higher temperature scale around 46 K is likely related to correlated interactions between Ru dimers and Ho moments and their cooperative order, whereas the lower transition near 10 K corresponds to the appearance of quasi-static magnetism." (p. 4)

**Internal evidence.** The second half is what Fig. 3a shows: static fields that remove most of the asymmetry appear only below ≈ 10–12 K. The first half is hedged ("likely") and rests on Ref. [18]. The µSR data add a fact the paper does not discuss: between about 15 K and 46 K the full asymmetry (≈ 20–21 %) is present and relaxes slowly (Fig. 3a; the 30 K spectrum at 25 G in Fig. 5c), so the muons see no static field over most of the sample there. Ref. [18] reports long-range order of both sublattices in that range, with ordered moments of 1.0–1.5 µB on Ho and 0.8–1.6 µB on Ru at 30–11.3 K [C-004]. Scaling the paper's K1 fields (1448–1678 G for 4.95 µB on Ho, p. 9) by 1.04/4.95 gives roughly 300–350 G at 30 K; if static, that would show as 4–5 MHz precession or as lost asymmetry, and neither is seen. How the two fit together (moments fluctuating on the muon timescale, or a small ordered volume) is left open.

**Alternatives.** For the upper scale: paramagnetic slowing on approaching the 10 K transition, without a separate scale; not excluded (B-07).

**Strongest reading.** Quasi-static magnetism at the muon site appears at ≈ 10 K; the higher scale is plausibly connected with the order of Ref. [18].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 3a; Fig. 5c; p. 9; C-004
- **Would settle it:** The 15–46 K spectra, with an account of why order reported below ≈ 50 K gives no static field at the muon above ≈ 12 K.
- **Summary:** The 10 K assignment follows from the data; the 46 K assignment is borrowed from Ref. [18], and µSR shows no static field between 15 and 46 K.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C-07, C-09, E-05, F-01), B-02 (F-01), B-05 (E-07, F-01), B-07 (B-09)
- Registry changes made in this phase: none
