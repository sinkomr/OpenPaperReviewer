# Group C: Residual loss

Passages re-read: Sec. II.B (pp. 4-6), Fig. 3 and inset (viewed at 400 dpi), Table I R0/omega^2 column, App. B and B.1 (pp. 8-9), Figs. 5 and 6, App. B.2 and Fig. 7.

### C-01: Systematic dependence of residual loss on current direction (the arc)

**Claim (verbatim).** "A systematic dependence of the residual loss on the induced-current weights can be seen in Fig. 3 which peaks for an arc of current flow directions indicated by the large, gray arrow with endpoints having no current in the b-direction." (Sec. II.B, p. 5)

**Internal evidence.** In Fig. 3 the large values of R0/omega^2 (about 12-26 Ohm ps^2) occur in one part of w-space, roughly w_a 0.2-0.3, w_c 0.3-0.75, and nearby points there tend to have elevated values; elsewhere most modes are below about 5. Viewed closely, the high-valued points in the interior of the arc are mostly squares (CVT sample B40, whose range reaches 22.39), and the high points at the upper endpoint on the w_b = 0 line are triangles from sample 28 (the 28a range reaches 26.34; 28c 18.48). The arc is therefore made of a modest number of modes, roughly five to ten, from at least two crystals. This cross-sample agreement is the strongest evidence that the feature tracks w-space rather than one sample. Against that: (1) the grey arrow is drawn by hand and the contours are interpolated over scattered points with no stated method; (2) error bars on w_i in this region are often +/-0.1 to 0.2, comparable to the width of the arc; (3) R0 itself has no uncertainty anywhere in the paper, and some fitted R0 are 0.00 (Table I), so whether R0 is well determined is unknown (P-21, P-27); (4) no statistical test separates "arc" from scatter (P-18); (5) run 28c has a floor of R0/omega^2 = 2.85 while 28b has 0.15, which shows run-to-run (or orientation-to-orientation) offsets in residual loss of the same crystal; since each run samples a different region of w-space, such offsets can map onto w-space (P-30, P-31, P-33). Left triangles denote both 23B and run 28a in the caption of Fig. 3, so the reader cannot tell those two apart.

**Literature.** Ref. [31] [C-001] already reported "a strong anisotropy of the residual microwave loss across these modes" for B39 and B40, so the anisotropy itself is not new; the new data extend it to MSF crystals.

**Alternatives.** (1) Extrinsic residual loss that differs between samples and mountings (surface damage from polishing or scraping, oxide, N-grease, sample-holder loss), which then appears as a w-space pattern because each run occupies its own region: partly countered by the cross-sample overlap of B40 and sample 28, not excluded. (2) Errors in w_i (A-03) that move a few high-loss modes into one region: not tested. (3) Geometry-factor errors for particular modes, since Rs = G/Q and G comes from the same Eq. A1 fit: not tested.

**Standard practice.** Uncertainties on R0, a test that modes from different runs at the same w_i agree, and a quantitative measure of the dependence (P-21, P-29, P-41).

**Strongest reading.** Modes with large R0/omega^2 cluster in one region of estimated w-space, and that cluster contains modes from at least two crystals (B40 and sample 28); that residual loss is a systematic function of current direction, rather than partly of sample, run or surface condition, is suggested but not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Table I (R0/omega^2 ranges for 28b, 28c); C-001
- **Would settle it:** R0 with uncertainties for every mode, and repeat measurements of the same crystal in a remounting (or after re-preparing the surface) that place modes at the same w_i, showing the arc values reproduce.

### C-02: Arc endpoints and largest loss

**Claim (verbatim).** "The a-/ c-axis current contributions at these endpoints are about 30/70% and 50/50%. We observe the largest frequency-independent loss at the former endpoint." (Sec. II.B, p. 5)

**Internal evidence.** In Fig. 3 the upper end of the grey arrow meets the w_b = 0 line near w_a 0.27-0.3, w_c 0.7, consistent with 30/70. The lower end of the drawn arrow lies near w_a about 0.45, w_c about 0.3-0.35, which is off the w_b = 0 line (w_b about 0.2-0.25 there), not at 50/50. The largest single value (about 26, Table I 28a maximum) appears near the upper endpoint, consistent with the second sentence.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Give the coordinates of the arc from the data rather than a drawn arrow.

**Strongest reading.** The upper endpoint is near 30/70 with no b current and carries the largest loss; the lower end, as drawn, has some b-current weight.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** list the modes that make up the arc with their w_i and R0.

### C-03: No frequency dependence of R0/omega^2

**Claim (verbatim).** "We do not observe a clear, systematic frequency dependence of R0/ω² for our data." (Sec. II.B, p. 5)

**Internal evidence.** No plot of R0 or R0/omega^2 against frequency is shown; Figs. 2, 5 and 6 have frequency insets but Fig. 3 does not. The statement justifies treating R0/omega^2 as frequency independent across 4-12 GHz modes, on which every Fig. 3 comparison relies.

**Literature.** The omega^2 scaling is motivated by Refs. [40] and [48] (not opened).

**Alternatives.** If R0 scaled differently with frequency, modes at different frequencies would be offset and could form apparent patterns in w-space.

**Standard practice.** Show the quantity against frequency, as the paper does for other quantities.

**Strongest reading.** Asserted; plausible but not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.B, Fig. 3 (no frequency inset)
- **Would settle it:** a plot of R0/omega^2 against mode frequency, with run labels.

### C-04: Line-nodal benchmark 8.4 mOhm at 10 GHz, 2.1 Ohm ps^2

**Claim (verbatim).** "we estimate R0line−nodal ≈ 8.4 mΩ at 10 GHz (corresponding to R0line−nodal/ω² = 2.1 Ω ps²) for UTe2, assuming ∆max. = 0.29 meV and λL = 1.5 µm." (Sec. II.B, p. 4)

**Internal evidence.** With the paper's formula R0 = mu0 omega lambda_L (hbar omega)/(2 Delta_max): mu0 omega = 1.2566e-6 x 6.283e10 = 7.896e4 Ohm/m; times lambda_L = 1.5e-6 m gives 0.1184 Ohm; hbar omega = 6.582e-16 eV s x 6.283e10 /s = 4.136e-5 eV; divided by 2 x 2.9e-4 eV gives 0.0713; product 8.44 mOhm. Dividing by omega^2 = 3.948e21 /s^2 gives 2.14e-24 Ohm s^2 = 2.1 Ohm ps^2. The arithmetic agrees.

**Literature.** The formula follows from R0 = (1/2) mu0^2 omega^2 lambda^3 sigma00 with sigma00 = hbar/(mu0 lambda_L^2 Delta_max), as written in Ref. [31] [C-001] ("σ00 = ne²ℏ/(m∆max)"). The 1994 follow-up paper by the same authors as Ref. [48] [C-003], summarising the 1993 result, states that the conductivity approaches "ne2/π∆0m at zero temperature. Here ∆0 is the gap maximum over the Fermi surface", and later "σ00 = ne2/(mπ∆0(0)) for a dx2−y2 state" (units with hbar = 1). The paper's sigma00 lacks this factor 1/pi. With it, sigma00 = 0.26 rather than 0.80 µΩ^-1 m^-1, and the benchmark becomes 8.4/pi = 2.7 mOhm at 10 GHz, or 0.68 Ohm ps^2. Ref. [48] itself could not be opened [C-004].

**Alternatives.** A different convention for Delta could absorb the factor, but [C-003] defines Delta_0 as the gap maximum, as the paper does.

**Standard practice.** Not applicable.

**Strongest reading.** The arithmetic is right; the universal value it rests on is about pi times larger than the expression in [C-003].

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B formula; C-003; C-001
- **Would settle it:** check the prefactor against Ref. [48] and P. A. Lee's universal-conductivity result, and restate the benchmark (about 0.68 Ohm ps^2 if the 1/pi applies).

### C-05: Arc is a superconducting-state phenomenon

**Claim (verbatim).** "Firstly, we note that this arc of large residual loss is a superconducting state phenomenon. The normal state loss, shown in Fig. 5, has a distinctly different dependence on the induced current weights." (App. B, p. 8)

**Internal evidence.** Fig. 5a, 5b show a planar rise of normal-state loss toward the c corner, with isolated departures along w_b = 0 that the text acknowledges, and no arc. Since the w_i are fitted to the normal-state loss (Eq. A1), a smooth normal-state map is expected by construction; the comparison still shows that the arc modes are not high-loss in the normal state.

**Literature.** Not applicable.

**Alternatives.** An extrinsic loss that appears only below Tc (for example, a damaged surface layer with suppressed superconductivity that stays lossy while the bulk screens) would also be "a superconducting state phenomenon" in this sense; the claim as written does not exclude it, nor does it need to.

**Standard practice.** The normal-state map is the right control (P-7).

**Strongest reading.** The arc is absent in the normal-state loss and appears only below Tc.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, App. B

### C-06: Arc coincides with the exceptional sigma1 modes

**Claim (verbatim).** "the modes demonstrating large loss or low-temperature enhancement of σ1 are contained in, what is apparently, the same distinct region of the induced current weight phase space, for which nearby modes exhibit similar behavior." (Sec. II.B, p. 6)

**Internal evidence.** The inset of Fig. 3 and Fig. 6a show the low T/Tc-of-maximum region (blue contours) near w_a 0.2-0.35, w_c 0.3-0.6, overlapping the arc. The observation holds as stated. The two quantities are not independent, however: in the local limit Rs = (1/2) mu0^2 omega^2 lambda^3 sigma1, so a mode whose sigma1 rises toward T = 0 necessarily has a large residual Rs. The coincidence is therefore partly built in and is not a second, independent line of evidence for the arc.

**Literature.** Ref. [13] (not opened) is cited for exceptional sigma1 in CVT.

**Alternatives.** As above.

**Standard practice.** Not applicable.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 inset, Fig. 6a

### C-07: Arc not correlated with extreme alpha values

**Check.** The large alpha values in Fig. 2 are isolated points that do not fall in the arc region of Fig. 3, as far as the 3D projections allow comparison. Visual, but consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: R0 relies almost directly on raw data

**Check.** Rs = G/Q_sample after background subtraction, with G from the Eq. A1 fit; sigma1 needs in addition Xs and X0 and the local-limit inversion. The comparison as stated is fair, although "almost directly" understates that G (and hence every R0) depends on the resistivity tensor and fitted w_i (A-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: TLS loss unlikely to play a role

**Claim (verbatim).** "It is unlikely that two-level system (TLS) loss plays a role in the residual loss described here." (Sec. II.B, p. 6)

**Internal evidence.** App. B.2 and Fig. 7: Q increases with power above the optimal power both with and without a sample, so the effect is not from the sample and is removed by background subtraction; the empty resonator does not show the increase of Q with temperature expected from TLS (Fig. 7d); the power-induced change in Q is much smaller than the change through Tc. These arguments address TLS in the resonator's sapphire and rutile. They do not address TLS hosted by the sample's own surface layer (oxide, N-grease coating), which would be present only in sample runs, would scale with the field at the sample surface, and would contribute to residual loss. Each mode was measured at its maximum linear power, and no R0 is reported as a function of power.

**Literature.** Not needed for the resonator argument.

**Alternatives.** Sample-surface dielectric loss (oxide or grease), which would differ between mountings and modes: not tested.

**Standard practice.** Attributing or excluding a loss mechanism normally uses its power and temperature dependence for the sample contribution itself (P-38).

**Strongest reading.** TLS in the resonator dielectrics is unlikely to explain the sample residual loss; TLS or dielectric loss in the sample's surface layer is not tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B.2, Fig. 7c, 7d
- **Would settle it:** R0 for arc modes measured over a range of input power, and with and without the N-grease coating.

### C-10: Power effect from the output amplifier

**Check.** The effect appears with and without the sample (Fig. 7c, 7d), which shows it is not from the sample; that the amplifier is the source, rather than cables, connectors or resonator dielectrics, is not tested. The claim is hedged ("likely"). The narrower statement (not from the sample, removed by background subtraction) holds.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B.2, Fig. 7
- **Would settle it:** repeat the power sweep with a different or attenuated output amplifier.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (E-01, E-02, F-02), C-04 (D-04), C-09 (E-01)
- Registry changes made in this phase: C-09 changed from headline to not headline (it appears in neither the title, the abstract nor the conclusions; it supports C-01 and E-01).
