# Phase 3: Group C, Hall effect and carriers

### C-01: nonlinear Hall

**Claim (verbatim).** "A pronounced nonlinear field dependence of ρxy is observed up to 35 K, indicating multiband transport." (p. 6, Fig. 4a,b; Abstract)

**Internal evidence.** ρxy turns over near 5-6 T from 5 to 25 K. The 35 K curve is weakly nonlinear and an order of magnitude smaller than at 25 K, which the paper does not comment on.

**Literature.** Two-band analyses of this kind are used in PrAlSi [C-006].

**Alternatives.** An anomalous Hall term would follow M(H), which is nearly linear (Fig. S2), so it cannot by itself give the turnover; this is not discussed.

**Standard practice.** Showing ρxx and ρxy refitted together would support it (P-15). Checklist: P-7, P-8.

**Strongest reading.** ρxy is nonlinear at low temperature, which points to more than one carrier type.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The 5-25 K curves bend strongly; multiband conduction is the natural reading.

### C-02: Hall sign reversal

**Check.** Fig. 4b: at 9 T ρxy = +0.18, 0.0, -0.25, -0.42 µΩ cm at 35, 50, 100, 200 K. The interpretation is worded as a suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** The slope is positive at 35 K, near zero at 50 K and negative at 100 and 200 K.

### C-03: two-band parameters

**Claim (verbatim).** "The extracted electron and hole carrier densities at 5 K are ne = 7.64 × 1019 cm−3 and nh = 7.66 × 1019 cm−3 , while the corresponding mobilities are µe = 13.85 cm2 V−1 s−1 and µh = 1.90 cm2 V−1 s−1" (p. 7, Eq. 3, Fig. 4a)

**Internal evidence.** Direct evaluation of Eq. 3 (n in m^-3, µ in m² V^-1 s^-1): RH = (nh µh² - ne µe²)/[e(nh µh + ne µe)²] = -6.2e-8 m³/C. At 9 T ρxy = -55.7 µΩ cm; Fig. 4a shows +2.0 µΩ cm with a maximum near 6 T. Since µB = 0.012 at 9 T, no curvature is possible. Eq. 2 gives MR(9 T) = 0.002 %, against 2.8 % measured for H ∥ c, and ρxx(0) = 5.2 mΩ cm.

**Literature.** Eqs. 2-3 are the standard two-carrier forms.

**Alternatives.** A factor of 100 in mobility units would not help: the sign stays negative because µe > µh with ne ≈ nh. Swapping the electron and hole labels fixes the sign only.

**Standard practice.** A fit must regenerate the curve from its parameters, with uncertainties (P-4, P-15). Checklist: P-4, P-12, P-15.

**Strongest reading.** No set of carrier parameters is established; only the measured ρxy(H) is.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 3, Fig. 4a
- **Would settle it:** Publish absolute ρxx(H) and ρxy(H) and refit both together; check the fitted curve against the quoted parameters.
- **Summary:** Put into Eq. 3 these values give a linear, negative ρxy about 28 times larger than measured.

### C-04: electron mobility ratio

**Claim (verbatim).** "It is noteworthy that the electron mobility is nearly one order of magnitude higher than the hole mobility (µe > µh )." (p. 7)

**Internal evidence.** With ne ≈ nh, µe ≫ µh makes RH negative, the opposite of the positive slope in Fig. 4a.

**Literature.** No outside support is offered.

**Alternatives.** Any mobility ordering is possible until the fit is redone.

**Standard practice.** See C-03. Checklist: P-15.

**Strongest reading.** Nothing about the mobility ratio is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Eq. 3, Fig. 4a
- **Would settle it:** The refit of C-03.
- **Summary:** Comes from a fit that does not reproduce the data; with it the Hall sign would be negative at 5 K.

### C-05: T dependence of fit parameters

**Claim (verbatim).** "both the electron and hole mobilities increase gradually with temperature up to the magnetic transition and subsequently decrease abruptly above the transition." (p. 7, Fig. 4c,d)

**Internal evidence.** Fig. 4c,d show a single-point peak at 14 K, below TN = 16.1 K, joined by splines that overshoot between points. No error bars.

**Literature.** The earlier study reports mobility rising on cooling below TN and density falling [C-001]. Here mobility rises on warming to 14 K, so the statement that this "alligns with the previous study [24]" (p. 7) is not borne out for the mobility.

**Alternatives.** Parameter covariance in a two-band fit can trade n against µ, as the mirrored curves suggest.

**Standard practice.** Uncertainties and a fit that regenerates the data. Checklist: P-3, P-4.

**Strongest reading.** Nothing beyond the raw curves.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 4c,d; C-001
- **Would settle it:** The refit of C-03 with uncertainties.
- **Summary:** Rests on the failed fit, has no uncertainties, and the peak is at 14 K.

### C-06: consistency with earlier study

**Claim (verbatim).** "The later observation is consistent with our previous study on GdGaSi [24]." (p. 7; also 'alligns with the previous study')

**Internal evidence.** "The later observation" is the negative Hall slope at high temperature (preceding sentence). This paper also finds positive, nonlinear ρxy below 35 K and n about 7.6e19 cm^-3.

**Literature.** The earlier study reports a linear negative Hall response, electrons as majority carrier, n of order 1e21 cm^-3, MR about 2 % and TN = 19 K [C-001, read as arXiv:2506.21938v1; published version not opened].

**Alternatives.** Polycrystal against single crystal could explain the low-temperature difference, which the paper does not mention.

**Standard practice.** Disagreements with earlier data on the same compound are stated and discussed. Checklist: P-11.

**Strongest reading.** The electron-type sign at high temperature agrees with the earlier work; a sign change was not reported there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p. 7
- **Would settle it:** State that the earlier sample showed electron-type Hall response at low temperature too, and discuss why.
- **Summary:** The high-temperature negative slope agrees; the earlier study's linear, electron-type response at low temperature disagrees and is not mentioned.

### C-07: comparison of densities

**Claim (verbatim).** "are comparable to those reported for other members of this family [32–34], while two order less than other topological semimetals [35, 36]." (p. 7)

**Internal evidence.** The value compared is that of C-03.

**Literature.** [32], [33], [35], [36] were not opened; [34] reports a low-density two-band semimetal [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Not determined.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: p. 7
- **Would settle it:** Refit first, then compare numbers with their sources.
- **Summary:** The density compared comes from a failed fit, and the comparison sources were not all opened.

### C-08: no sign change in relatives

**Claim (verbatim).** "unlike GdAlSi and other related compounds [23, 37, 38], where hole-like carriers dominate transport over the temperature range of 2–300 K without a sign reversal" (p. 7)

**Internal evidence.** Nothing in this paper bears on it.

**Literature.** GdAlSi: positive ρyx, hole carriers, reported by [C-002]. [37] and [38] were not opened.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Holds for GdAlSi.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Check [37] and [38].
- **Summary:** GdAlSi part checked; the CeGaSi and PrGaSi papers were not opened.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
