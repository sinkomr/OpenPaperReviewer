# Phase 3: group D, relation to Nernst response and the FL-SM crossover

### D-01: significance near 25 K

**Claim (verbatim).** "More importantly, the eMChA becomes significant around the crossover temperature TFL ~ 25 K from the Fermi liquid (FL) to strange metal (SM) in the normal state" (Abstract)

**Internal evidence.** V2ω at 500 µA rises on cooling, is largest at 20 ± 1 K at every field (Fig. 3d) and falls below. γ (Fig. 3f, 9 T) is about 0.03 at 40 K, 0.10 at 30 K, 0.19 at 25 K, 0.32 at 20 K and 0.45 near 10 K: it reaches half its maximum near 23 K. That supports "becomes significant around 25 K" for the signal, though nothing happens sharply at 25 K.

**Literature.** T_FL ≈ 25 K is from ref. [9] [C-001].

**Alternatives.** The words "the eMChA" assume the signal is intrinsic, which is not established (B-05). A Nernst voltage would also grow near this temperature.

**Standard practice.** An onset defined by a stated criterion (P-12).

**Strongest reading.** The B-odd second-harmonic signal becomes significant on cooling through about 25 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: Fig. 3d,f; Fig. 4a
- **Would settle it:** The heating exclusion of B-05.
- **Summary:** The second-harmonic signal does become significant around 25 K; that it is eMChA rests on B-05.

### D-02: hump

**Claim (verbatim).** "A rare nonmonotonic hump behavior of the eMChA at around TFL" (Main text p. 7)

**Internal evidence.** Fig. 3f: γ, which the paper calls the measure of eMChA strength, increases monotonically on cooling to about 12 K. Figs. 3d and 4a show the hump in V2ω, at 20 K. Since V2ω ∝ γ R I² B, the hump arises from R(T) rising by a factor of about 10 from 10 to 80 K (Fig. 2h) while γ falls.

**Reply from the paper.** p. 3 defines the eMChA as R2ω, p. 7 goes on to speak of the "second-harmonic signal", and Fig. 4a labels ΔV2ω "eMChA". In that sense the hump is shown, at both currents.

**Literature.** Not needed.

**Alternatives.** The recomputed γ of C-02 (0.41, 0.46, 0.19 at 10, 20, 30 K) has at most a weak maximum, within reading error, and no peak at 25 K.

**Standard practice.** Compare the coefficient, not the raw voltage.

**Strongest reading.** The second-harmonic voltage (R2ω) at fixed current is nonmonotonic with a maximum near 20 K; the coefficient γ is not shown to be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; Fig. 3d
- **Would settle it:** γ(T) with error bars.
- **Summary:** The hump is shown in V2ω at fixed current, peaking at 20 K; the coefficient γ in Fig. 3f has no maximum there.

### D-03: correspondence

**Claim (verbatim).** "These observations reveal a direct correspondence between the nonlinear response, Nernst response, and FL-SM transition in 2M-WS2" (Abstract)

**Internal evidence.** Fig. 4a overlays ΔV2ω (maximum near 20 K) on ν from bulk crystals (25 K) and Γtr. Two of the three come from another study and other samples. The two curves differ in shape: at 10 K ΔV2ω keeps about 60% of its maximum, ν about a quarter.

**Literature.** Ref. [9] ties the Nernst peak to the crossover [C-001].

**Alternatives.** A Nernst voltage from self-heating would make V2ω follow ν(T) weighted by R(T) and the inverse thermal conductance: a correspondence with a trivial cause (B-05).

**Standard practice.** Both quantities on the same flake (P-7).

**Strongest reading.** The temperature ranges where the two quantities are large overlap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c; C-001
- **Would settle it:** Nernst coefficient and V2ω on the same device.
- **Summary:** V2ω and the bulk Nernst coefficient are both large between about 15 and 40 K; their maxima differ and no shared cause is shown.

### D-04: same dependence

**Claim (verbatim).** "both signals peak around the FL-SM transition temperature TFL ~ 25 K [Fig. 4(a)] with the same magnetic field/temperature dependence [Figs. 4(b) and 4(c)]" (Main text p. 6-7)

**Internal evidence.** Fields: Fig. 4b shows V2ω/B and Fig. 4c ν = N/B, both nearly independent of B, which says only that both voltages are linear in B. Temperatures: Fig. 4b (another device) is largest at about 27-35 K, device #1 at 20 K (Fig. 3d), ν at 25 K. V2ω/B at B = 0 is 0/0, so the continuous colour through B = 0 in Fig. 4b must be interpolated; the processing is not described. The two colour maps have different scales and palettes.

**Literature.** [C-001] reports ν nearly field independent.

**Alternatives.** Any Hall-like or Nernst-like voltage is linear in B.

**Standard practice.** Normalised line cuts on common axes (P-10).

**Strongest reading.** Both are linear in B and both have a broad maximum between 20 and 35 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; Fig. 4a-c
- **Would settle it:** Normalised ν(T) and V2ω(T) of all devices on one axis.
- **Summary:** Both are roughly linear in B; temperature profiles and peak positions differ between the panels and between devices.

### D-05: parity against T

**Check.** At 10 K, ±9 T: +0.34 and -0.19 µV, an even part of 0.075 µV, 28% of the odd part; at 20 K ±0.43 µV. Fig. 4a's ΔV2ω at 10 K (0.53 µV) matches these. An even-in-B second harmonic at low temperature points to a further contribution (for example a contact thermoelectric voltage; speculation) that the paper does not discuss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Show the symmetric part against T and explain it.
- **Summary:** Antisymmetric at 20 K and above; at 10 K the curves read +0.34 and -0.19 µV at ±9 T.

### D-06: phase regions

**Check.** Ref. [9] gives FL, a strange metal at about 25-120 K and a third regime above 200 K [C-001]. The paper says 180-300 K (p. 6) and shades from 120 K (Fig. 4a), leaving the text with no label for 120-180 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 4a; C-001
- **Would settle it:** Use one boundary.
- **Summary:** The FL and strange-metal ranges match ref. [9]; the bad-metal onset is 180 K in the text, 120 K in the shading and above 200 K in ref. [9].

### D-07: Nernst in ref. [9]

**Check.** Ref. [9] reports a Nernst coefficient up to 3.7 µV K⁻¹ T⁻¹ peaking at 25 K for the gradient along b, and about 0.05 with a 14 K peak along c [C-001] (preprint read; published title differs).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. [9] reports this, for the thermal gradient along b.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
