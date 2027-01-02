# Group D: Failure location

### D-01: component maps highlight the failure region

**Claim (verbatim).** "principal component maps extracted from high-temporal-resolution strain fields preceding this transition highlight localized deformation features associated with subsequent failure regions." (Abstract)

**Internal evidence.** Maximum of the displayed PC1 map against the failure maximum, recovered from Fig. 6 (±1 mm): 11.9/10.5, 19.0/17.6, 19.7/20.2, 69.8/69.3 mm. All within 1.5 mm over a region about 80 mm long. This is a notable result. It depends on taking the maximum. The sign of a singular vector is arbitrary [C-003]; under the other sign the box would sit at 14.7, 21.2, 6.5 and 53.4 mm, missing by 4.2, 3.6, 13.7 and 15.9 mm, so two of four fall outside ±5 mm. Every map is scaled to span -1 to 1, so magnitude does not choose. If the written pipeline was used (C-01), the sign decides whether red means the largest or the smallest average deviation. PC2 maxima lie 1-11 mm away. The maps also show several other strong features.

**Literature.** The cited earlier work reads failure from "maximum and minimum hotspots", chosen after comparison, on paper under creep [C-002]; it gives no sign rule to carry over.

**Alternatives.** Chance after choosing component and sign; a fixed speckle or surface feature where the specimen later necks. The paper states no rule fixed before the failure site was known (P-7, P-10).

**Standard practice.** A predeclared selection rule, a hit criterion, more specimens and a test on unseen ones (P-7).

**Possible reply.** Software may fix the sign reproducibly, and the paper calls its implementation retrospective (Sec. 4). The paper states no convention, and a numerical convention has no physical content.

**Strongest reading.** In these four specimens, retrospectively, the maximum of the PC1 map as signed in Fig. 6 lies within about 1.5 mm of final localization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-003
- **Would settle it:** a stated sign and selection rule applied blind to new specimens.
- **Summary:** True of the maps as displayed, but it depends on an unstated sign convention and n = 4.

### D-02: clearer than instantaneous maps

**Claim (verbatim).** "These features are more clearly distinguishable than competing strain concentrations in the corresponding instantaneous strain maps." (Abstract)

**Internal evidence.** Read from Fig. 6 on each map's own colour scale (-1 to 1), with the displayed sign, the best PC1 value more than 5 mm from the PC1 maximum is 0.69, 0.55 and 0.47 for the reference, 100 and 200 °C specimens. The raw Eyy maps at the peak have a nearly equal second hotspot (reference: 0.96 at 10.7 mm, 0.95 at 66 mm) or their maximum in the wrong place (100 and 200 °C). At 300 °C neither is clearly ahead (PC1 0.99 against 0.94; raw map two hotspots near 1.0). So the advantage as displayed holds in three of four.

**Literature.** Not applicable.

**Alternatives.** Averaging over 120 nearly identical frames may simply reduce noise; a time-averaged raw map would test that and is not shown (D-04).

**Standard practice.** A numeric peak-to-second-peak ratio for both kinds of map (P-5).

**Possible reply.** The paper says the 300 °C raw map already has a dominant hotspot (Sec. 3.3), and its conclusions say "generally" (Sec. 5). This answers the 300 °C exception. It does not remove the dependence on the chosen sign (D-01).

**Strongest reading.** With the displayed sign, the PC1 maximum stands out more than the raw-map maximum in three of four specimens.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 6
- **Would settle it:** a stated prominence measure and sign rule, applied to PC1, time-averaged and single raw maps of new specimens.
- **Summary:** Visible in three of four specimens with the displayed sign; it rests on the choice examined in D-01.

### D-03: PC2 less consistent

**Check.** PC2 maxima miss by 1.0, 4.2, 11.7 and 4.5 mm against 0.5-1.4 mm for PC1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows PC2 locating less well.

### D-04: variance of the evolving sequence

**Claim (verbatim).** "they represent spatial features contributing strongly to the dominant variance in the evolving strain-field sequence." (Sec. 4)

**Internal evidence.** The 120 maps span 2 s, about 0.044 % of crosshead strain in all, under 4 microstrain per frame (0.00044/120). Within-map standard deviation at the end of the window is 900-2500 microstrain. Frame-to-frame change is therefore very likely dominated by noise. Under the stated uncentred decomposition PC1 would instead be close to the average processed map, which describes no evolution. Which was done is unclear (C-01). If the written pipeline was used, the roughly symmetric spread of the PC1 map values is what frame-to-frame noise gives (C-01).

**Alternatives.** Correlation noise, lighting or rigid motion as the source of variance; none is excluded (P-9).

**Possible reply.** The components are by construction the leading modes of the processed sequence, and the conclusions (Sec. 5) claim only that the maps' features are associated with the failure regions, not what drives their variance. That is why this is Minor: the association is judged under D-01.

**Strongest reading.** The components summarize 120 nearly identical maps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3; paper: Figs. 5a, 6
- **Would settle it:** the singular values against those of a static series, and the time-mean map beside PC1.
- **Summary:** Nothing shows the 2 s variance is deformation rather than noise.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
