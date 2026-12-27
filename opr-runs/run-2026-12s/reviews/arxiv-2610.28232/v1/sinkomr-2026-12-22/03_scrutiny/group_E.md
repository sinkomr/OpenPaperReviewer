# Group E: Down-selection

### E-01: ranking without arbitrary weights

**Claim (verbatim).** "Rather than applying arbitrary weighting factors, the ranking procedure quantified the deviation of each composition from the best-performing value for each property, enabling objective comparison across the compositional space" (p20)

**Internal evidence.** Table 2 adds raw differences in unlike units. Its caption calls this a simple sum "with equal weights" and says better weights could be built (p21); it does not say that the order depends on the units chosen, and the conclusions do not carry the caveat. Recomputing reproduces the columns: Cr/Ta difference (dimensionless), SAW drop in percentage points, diffusivity in 1e-5 m² s⁻¹, resistivity in 1e-5 Ω cm. The column ranges are about 0.46, 0.07, 0.14 and 0.99, so resistivity counts about fourteen times as much as the radiation response. The choice of units is the weighting. Re-ranking the same ten rows: with diffusivity in 1e-6 m² s⁻¹, or each difference taken relative to the best value, or each column scaled to its range, spot 19 comes first and spot 11 second.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Normalise each criterion, state weights, and report sensitivity, or give the Pareto set (P-4, P-11).

**Strongest reading.** A simple sum under one implicit weighting.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2
- **Would settle it:** a ranking with stated, dimensionless weights and a sensitivity scan.
- **Summary:** Summing unlike units is itself a weighting, and other reasonable scalings change the winner.

### E-02: Cr/Ta window for Cr2Ta

**Claim (verbatim).** "targeted compositions with Cr/Ta ratios approaching 2 ± 0.5, corresponding to the compositional regime favorable for Cr2 Ta precipitate formation." (p20)

**Internal evidence.** Stoichiometry of Cr2Ta. No diffraction or microscopy on these films. Fig. S2 gives about 7% C15 at equilibrium for one composition.

**Literature.** The group's preprint saw elongated Cr2Ta precipitates in an unirradiated Cu–5Cr–2.5Ta film, and their loss in the irradiated depth [C-001]. [34], on a Cr–Cr2Ta alloy by its title, was not opened.

**Alternatives.** Room-temperature sputtering can leave Cr and Ta in solution; at equilibrium an off-ratio film still forms Cr2Ta with the excess element elsewhere, so the width ±0.5 is a choice with no stated basis (P-28).

**Standard practice.** Phase identification across the window.

**Strongest reading.** Cr/Ta near 2 minimises excess Cr or Ta if equilibrium is reached. The paper words precipitation as favoured and "expected" (p13, p20), and [C-001] saw Cr2Ta in a film close to spot 11 in composition, so the named choice stands with a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p13, p20; C-001
- **Would settle it:** XRD or TEM at spots inside and outside the window, before and after irradiation.
- **Summary:** The stoichiometric motive is sound, but precipitates are not shown on these films and the window width is arbitrary.

### E-03: spot 11 as most promising

**Claim (verbatim).** "This integrated evaluation identified spot 11, corresponding to Cu-4.8 at.%Cr-2.2 at.%Ta, as the most promising candidate within the investigated alloy system." (p20)

**Internal evidence.** Table 2: cumulative 0.30 against 0.52 (spot 19) and 0.59 (spot 5). The rank depends on the scaling (E-01): first in the printed units, second under the three alternatives there. In a test with random weights on range-scaled criteria (200,000 weight sets drawn uniformly from the four weights summing to one), spot 19 wins 55%, spot 20 16%, spot 11 14% and spot 29 11%. Table 2 lists spot 19's diffusivity as 9.96e-6 where Fig. 3a prints 9.69e-6; this does not change the printed order. The filter itself depends on D-03 and E-02.

**Literature.** None needed.

**Alternatives.** The differences among the leading spots may be within measurement error, which is not reported (P-20).

**Standard practice.** Uncertainties and repeat measurements on the finalists.

**Strongest reading.** Spot 11 is one of the leading candidates among the positions passing the two filters, alongside spot 19.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-01
- **Basis:** paper: Table 2, Fig. 3
- **Would settle it:** replicate measurements of spots 11, 19, 5, 20 and 29 and a ranking with stated weights.
- **Summary:** Spot 11 is a leading candidate, but its first place depends on an implicit unit weighting and unquantified errors.

### E-04: optimal balance including radiation resistance

**Claim (verbatim).** "This composition exhibited an optimal balance between radiation damage resistance, thermal transport, electrical conductivity, and phase-selection criteria." (p20)

**Internal evidence.** In Table 2 spot 11 has the largest SAW drop of the ten (0.46%; spots 29 and 30 have 0.39%), so by the paper's metric it is the least radiation resistant of the shortlist. Its transport values are among the best. The 0.07% spread is comparable to the single-point scatter in Fig. S1 (0.04%).

**Literature.** None needed.

**Alternatives.** The radiation differences may be noise, in which case the criterion does not discriminate either way.

**Standard practice.** State the trade-off and its uncertainty (P-20).

**Strongest reading.** Good transport and Cr/Ta, with a radiation response not distinguishably different from the other finalists.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. S1
- **Would settle it:** an uncertainty on each finalist's SAW drop.
- **Summary:** Spot 11 has good transport values but the largest SAW drop on the shortlist.

### E-05: SAW drop as the key insight

**Claim (verbatim).** "Relying on instantaneous SAW speed drops during TGS was the key insight" (Highlights)

**Internal evidence.** Removing the SAW column from Table 2 leaves the leading order unchanged: spot 11 0.23, spot 19 0.50, spot 5 0.54, spot 20 0.64. The SAW drop is not used in either filter. It therefore did not affect the selection.

**Literature.** None needed.

**Alternatives.** Under range scaling the SAW term would matter; the paper did not use it.

**Standard practice.** Show what each criterion changes (P-11).

**Strongest reading.** The narrower statement that holds: instantaneous SAW drops are what give each position a radiation-response value within the short campaign (p7, Fig. 3b). They did not change which spot was selected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-03
- **Basis:** paper: p7, Fig. 3b, Table 2
- **Would settle it:** a case where including the SAW term, properly scaled and with errors, changes the choice.
- **Summary:** SAW drops made fast radiation screening possible, but spot 11 is selected with or without them.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
