# Group F: Scope, implications and availability

### F-01: Missed crystallites push the fraction down, but pooling

**Claim (verbatim).** "The detected fraction is therefore a lower bound on the ordered fraction at the given dose, filter setting and detection rule." (Discussion, p. 20 (also Abstract: 'Detection fractions are lower bounds'))

**Internal evidence.** The argument given covers only what is missed: other orientations, small or thin domains below threshold, beam damage. Detection is made on patterns pooled with a Gaussian of σ = 1 pitch (6.15 nm), and the paper says maps have about 17 nm resolution and 'smaller domains appear at this size' (p. 14).

**Literature.** No outside source is needed.

**Alternatives.** Dilation estimate (this review): one ordered position with per-pattern SNR s, uniform noise, gives a pooled score at d pitches of z(d) ≈ 0.564 s·exp(−d²/2). Above a threshold of 3.5, on the square grid with noise, the expected number of detected positions is about 3.5 for s = 10 and 8 for s = 20 (noise-free: 1 and 9). How many real crystallites are that strong and small is not known. For wider domains the edge moves outward when the interior score exceeds twice the threshold; about a third of annealed filtered GLRT detections are that strong [C-005].

**Authors' best reply.** The bound is stated 'at the given … detection rule', which includes pooling; p. 14 gives the 17 nm resolution and says smaller domains appear at that size; p. 20 refuses a volume-fraction reading. So the fraction can be a bound on the share of ~17 nm resolution elements holding order. The paper does not define 'ordered fraction' that way, the reasons it gives concern only missed crystallites, and the abstract drops the qualifiers. As a fraction of positions or film area the bound is not shown.

**Standard practice.** P-10: a lower bound needs either no pooling, deconvolution of the detection footprint, or a simulation with known domain sizes.

**Strongest reading.** Detection fractions miss some ordered material and are comparable only at equal dose, filter and method; a lower bound holds at most at the resolution of the pooled map.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Discussion p. 20; Results p. 14; eq. (2); C-005
- **Would settle it:** Run the full pipeline on a synthetic map with known ordered area fraction and domain sizes.
- **Summary:** Missed crystallites push the fraction down, but pooling enlarges strong small domains and pushes it up; the net sign is not shown.

### F-02: Above 1% on three of four scans, not on as-cast unfiltered

**Claim (verbatim).** "recovered more weak injected pairs than the radial harmonics, but its false-alarm rate in a reflection-free band stayed above the nominal 1% (2–18%)" (Discussion, p. 19)

**Internal evidence.** Note S1.4: the re-implemented pipeline exceeded the nominal rate after denoising on three of four scans (pooled variants 2.3–13%; as-cast U 0.6–1.3%). Table S5 shows 2.3–8.5% on the annealed pair. 'Stayed above 1% (2–18%)' does not cover the as-cast U case.

**Literature.** The deposited check file [C-005] gives 2.3–18% in control2 for the trained-denoiser variants on three scans (18% per pattern, as-cast F) and 0.5–1.4% on as-cast U.

**Alternatives.** The sentence may mean only the annealed benchmark scans, where it holds (2.3–9.6%); it does not say so.

**Standard practice.** P-2.

**Strongest reading.** More weak pairs than the harmonics; above nominal false alarms on three of four scans.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Note S1.4, Table S5; C-005
- **Would settle it:** One consistent statement with a table of the four scans.
- **Summary:** Holds on three of four scans; on the as-cast unfiltered scan the rate was about 0.5–1.4%, not above 1% throughout.

### F-03: 10° is the Gaussian σ of the fitted arc; the FWHM is

**Claim (verbatim).** "A measured (100) arc (median full width at half maximum 10°) spans about two pixels in azimuth there" (Note S1.5, p. 33)

**Internal evidence.** Results and Fig. 5G define the width as σθ, the axis of the template scan, and give median 10°; the template is σθ = 12° 'within' that distribution. FWHM = 2.355 × 10° = 23.5°, spanning about 4.5–7 pixels at radii where a pixel is 3.4–5.2°. The deposited template code uses exp(−½(Δθ/σ)²) [C-005].

**Literature.** No outside source is needed.

**Alternatives.** A different width measure for S1.5 is not described anywhere.

**Standard practice.** P-2.

**Strongest reading.** The arc is about twice as wide as stated (4.5–7 pixels, not two), so the hidden patch (three 5° bins, 15°) covers about two thirds of the FWHM, not more than all of it. This weakens, but does not remove, reason (i) for the denoiser's failure, repeated in the Discussion; the measured benchmark result is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results p. 15, Fig. 5G, Note S1.5; C-005
- **Would settle it:** Correct the width and revisit explanation (i).
- **Summary:** 10° is the Gaussian σ of the fitted arc; the FWHM is 23.5°.

### F-04: No analysis in the paper or supplement uses four- or

**Claim (verbatim).** "the four- and six-fold harmonics can identify such patterns" (Discussion, p. 19)

**Internal evidence.** No figure, table or text tests it. Higher harmonics of narrow arcs exist (Fig. 3E), but no detection rate or false rate for overlap identification is given.

**Literature.** No outside source is needed.

**Alternatives.** Higher orders are noisier relative to their amplitude.

**Standard practice.** A test against the two-pair GLRT.

**Strongest reading.** A plausible proposal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Discussion p. 19
- **Would settle it:** Overlap identification from m = 4, 6 compared with injections.
- **Summary:** No analysis in the paper or supplement uses four- or six-fold harmonics to identify overlaps.

### F-05: Shown on one oriented phase; two radially overlapping

**Claim (verbatim).** "Energy filtering and noise-normalized statistics are thus a basis for mapping donor and acceptor domains in non-fullerene blends." (Conclusions, p. 21)

**Internal evidence.** Only P3HT orders in the test blend. The Discussion says donor/acceptor assignment 'remains to be shown', with cross-talk expected when the separation (0.13 nm⁻¹) is below the zero-beam width (0.18 nm⁻¹).

**Literature.** No outside source is needed.

**Alternatives.** Radial overlap could defeat component templates.

**Standard practice.** P-4.

**Strongest reading.** A basis for detecting oriented lamellar signal; discrimination of donor from acceptor is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion p. 20
- **Would settle it:** The two-template test on a neat-film pair and their blend.
- **Summary:** Shown on one oriented phase; two radially overlapping components were not tested, as the Discussion says.

### F-06: The four main scans and scripts are deposited; replica and

**Claim (verbatim).** "The raw 4D-SCED data of the filtered and unfiltered scans of the annealed and as-cast P3HT:PC71 BM films (Table 1) and the analysis scripts that produce all figures and tables are available" (Data and Code Availability, p. 21)

**Internal evidence.** Table 1 does say that the annealed and as-cast pairs are the published datasets.

**Literature.** The record's README [C-005] states that the replica and extra-area checks use further scans not in the record, with their results as JSON files.

**Alternatives.** None.

**Standard practice.** P-1.

**Strongest reading.** Main results are reproducible from raw data; replicate statistics only from derived numbers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Deposit the six further scans.
- **Summary:** The four main scans and scripts are deposited; replica and extra-area scans behind Table S4 and Fig. 6F are not.

## Group F summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
