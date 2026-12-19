# Group B: Heat capacity and the transition near 141 K

### B-01: small λ-like anomaly in Cp

**Check.** The inset of Fig. 2 (135–145 K) shows a bump peaking at ≈ 139.4 K, about 2–3 J mol−1 K−1 above a baseline that itself rises ≈ 1 J mol−1 K−1 per K, followed by a dip at ≈ 139.9 K. Further wiggles of ≈ ±1 J mol−1 K−1 at ≈ 1 K spacing appear at ≈ 142.5 and ≈ 144 K, with no error bars and no fitted background across the transition (readings ± 0.5 J mol−1 K−1 and ± 0.3 K). The feature is therefore ≈ 1–1.5 % of Cp and only 2–3 times the ripple. Its position (139.4 K) is ≈ 1.6 K below the quoted 141 K and ≈ 1 K below the resistivity dip (140.5 K). The Ta analogue shows a similarly small anomaly (C-002, Fig. 1c), so the size is not unusual for this family. The paper's text is stated as an observation; the measurement uses stacked crystals in grease with an unquantified addenda correction (Methods).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset, p. 10
- **Would settle it:** Cp with error bars and a fitted smooth background through 125–160 K, repeated on a second crystal set.
- **Summary:** a small step-like feature near 139–141 K is present, but its λ shape is not distinguishable from the ripple in the displayed window.

### B-02: transition temperature from ρ and Cp

**Claim (verbatim).** "Resistivity and heat capacity measurements unambiguously identify an antiferromagnetic Néel temperature of TN ∼ 141 K." (Abstract)

**Internal evidence.** Fig. 5a shows a kink at 141 K with a d²ρ/dT² minimum at ≈ 140.5 ± 0.5 K, with undulations of ≈ 1/5 of its depth elsewhere in 130–150 K. This is a clear transport feature of the kind assigned to a magnetic transition by suppression of spin-disorder scattering [66]. The Cp feature is marginal (B-01) and sits ≈ 1 K lower. The Néel temperature "141(1) K" combines the two; the grey band marked in the Fig. 2 inset spans ≈ 138.5–141 K (± 0.3 K), and the Cp bump peaks inside it, below 141 K. The antiferromagnetic character is B-03. **Literature.** The Ta analogue shows a single λ anomaly at 145 K confirmed by neutrons (C-002). **Alternatives.** Any magnetic or structural transition would give a kink in ρ; the Cp anomaly is the corroboration, and it is small. **Strongest reading.** A transition at 140 ± 1.5 K, seen clearly in ρ(T) and consistently, but faintly, in Cp. "Unambiguously" is not met by Cp alone.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2 inset p. 10; Fig. 5a and inset p. 15; C-002
- **Would settle it:** a second crystal set with Cp error bars, and a probe of the order parameter (B-03).
- **Summary:** a transition near 140 K is clear in ρ(T), marginal in Cp; the word "unambiguously" and the quoted ±1 K are not supported by the Cp data.

### B-03: the transition is antiferromagnetic

**Claim (verbatim).** "This feature signals an antiferromagnetic transition, with the Néel temperature, TN , determined to be 141(1) K" (Sec. III C)

**Internal evidence.** Evidence for "antiferromagnetic" is indirect: (i) small net magnetisation, M(5 T, 2 K) = 0.31 μB/Cr against 3 μB/Cr expected (Fig. 4a), with a hysteretic ferromagnetic part ascribed to intergrowths; (ii) a slope change of χ−1 near 141 K (C-03); (iii) the transport kink. None of these is sensitive to the type of order. No neutron, μSR or single-crystal high-field susceptibility along and across c is shown, and the low-field χ(T) shows no cusp at 141 K (it is masked by the ferromagnetic component, Fig. 3a). Fig. 4a shows that M(5 T) roughly doubles in slope from 160 K to 2 K (≈ 0.0097 → 0.02 μB/Cr per T, ± 15 %), which is not what a collinear antiferromagnet with its axis in either direction would simply show; the paper does not discuss it (Q-5). **Literature.** The one set of data on the same lattice with a measured order is the Ta analogue, a 120° noncollinear antiferromagnet with TN = 145 K (C-002). The prediction [22] takes an A-type order from [40] (C-001), which the paper neither states nor checks. **Alternatives.** A-type or noncollinear compensated order, a spin glass or canted state, or an order of a different kind with small moments. **Strongest reading.** A magnetic transition near 140 K to a state with small net moment, compatible with compensated order of unknown type.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Figs. 3, 4a, 5a; C-001; C-002
- **Would settle it:** single-crystal neutron diffraction, or χ(T) at 5–7 T with H ∥ c and H ⊥ c.
- **Summary:** compatible with a compensated order, but the type of order (A-type, 120° or other) is not measured.

### B-04: magnetic entropy 9.7 J mol−1 K−1

**Internal evidence.** The non-magnetic reference is a Debye + γT fit to 145–270 K (θD = 502(3) K, N = 13) extrapolated to 0 K; the data lie above the fit by ≈ 4–6 % of Cp at 30–120 K in Fig. 2 (reading ± 2 %). The Cmag construction is in the Supplement (not supplied). No uncertainty is given. **Calculation.** For θD = 502 K and 13 atoms, the Debye entropy from 2 to 270 K is ≈ 258 J mol−1 K−1; the Debye entropy integral over 20–145 K of a lattice reference scaled by a fractional error ε changes Smag by ≈ 110 ε J mol−1 K−1 (ε = 1 %: 1.1; ε = 2 %: 2.2 J mol−1 K−1). A grease-mass error of order 1 % acts as ε ≈ 1 %. So the stated 9.7 J mol−1 K−1 carries at least ± 1–2 J mol−1 K−1 (10–25 %) from the reference alone, before the model error of a single-θD Debye curve for a 13-atom cell with optical modes. **Sanity check.** R ln 3 = 9.13 J mol−1 K−1, so 9.7 does not even distinguish S = 3/2 (11.53) from S = 1 within this uncertainty; the magnitude is consistent with Cr3+ only if S is taken from μeff. **Strongest reading.** A broad excess of order 10 ± 3 J mol−1 K−1 above a Debye reference, of the right size for the Cr moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 9–10
- **Would settle it:** an uncertainty budget, or a measured non-magnetic isostructural reference, if one can be grown.
- **Summary:** the entropy is of the right order but carries an unquantified ±10–25 % or more from the lattice reference.

### B-05: most of the entropy released well below TN

**Check.** The statement follows from the shape of the residual Cmag = Cp − Debye(145–270 K), which is positive between ≈ 30 and 120 K in Fig. 2. That residual is the lattice-reference mismatch plus any magnetic contribution; a single-θD Debye curve fitted above TN (including short-range-order entropy above TN) and extrapolated 145 K downwards cannot separate the two to the 4–6 % level the residual has (B-04). A broad Cmag below TN with a small λ anomaly is plausible for a quasi-two-dimensional, partly itinerant magnet, but this is not shown by this analysis. The Ta analogue's anomaly is also small (C-002).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2; B-04 calculation
- **Would settle it:** a measured isostructural non-magnetic reference.
- **Summary:** the "below TN" distribution of the entropy rests on a Debye extrapolation whose error is the same size as the effect.

### B-06: γ and β

**Check.** The Cp/T against T² line in the inset of Fig. 2 spans T² ≤ 65 K² (T ≤ 8 K) and fits the points visibly. The quoted uncertainties are fit uncertainties. β = 0.336 mJ mol−1 K−4 gives θD ≈ 422 K for 13 atoms/f.u. by (12π⁴NR/5β)^(1/3) (calculation), against 502 K from the 145–270 K fit; the difference is typical of a Debye model applied to a multi-atom cell and magnon contributions. The comparison to other members [55] was not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the low-temperature fit is shown and its stated values follow from it.

### B-07: heat-capacity match to Cr1/3TaS2 [56]

**Check.** [56] reports the heat capacity of Cr1/4TaS2 normalised to CrTa4S8, not Cr1/3TaS2 (C-002, ref_56). By eye, Cp(200 K) ≈ 245–250 J mol−1 K−1 in both, and both anomalies are small, so the comparison with the Cr1/4 compound is plausible. No overlay or number is given, and "suggesting a similar strength of magnetic exchange interactions and comparable phonon spectra" is an inference not tested (a similar Cp magnitude is expected near the Dulong–Petit limit for any compound with 13 atoms/f.u.).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C p. 10; C-002
- **Would settle it:** an overlay with the source data and the correct compound name.
- **Summary:** the comparison holds roughly for Cr1/4TaS2; the compound is misnamed and the exchange inference is untested.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
