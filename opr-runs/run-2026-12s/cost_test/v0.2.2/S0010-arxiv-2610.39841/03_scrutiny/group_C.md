# Group C: FMR, damping and crystalline quality

### C-01: Linewidths at 10 GHz

**Check.** The three labels in Fig. 3a (6.50 ± 0.03, 1.04 ± 0.02, 19.9 ± 0.1 mT) match the text. The spectra are fitted well by the derivative-Lorentzian curves shown. The GGG(5)/Pt(1)/YIG(30) line is visibly asymmetric. The quoted uncertainties are fit errors only, not sample-to-sample scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a labels match the text.

### C-02: Gyromagnetic ratios agree with previous values

**Check.** The fitted |γ| = 27.81 ± 0.04, 28.13 ± 0.02 and 27.7 ± 0.2 MHz/mT correspond to g ≈ 1.98-2.01 (g = |γ|/13.996 MHz/mT: 1.987, 2.010, 1.979), i.e. within 1.2% of the free-electron value 28.02 MHz/mT (calculation; established fact for YIG). The two sample values 27.81 and 28.13 differ by 1.1%, about 7 quoted standard errors, so the quoted fit errors understate the real uncertainty (field calibration, model). The effect on α through α = slope × γ is about 1%. Of the cited references, [28] was opened (its abstract in Phases 1-6 and its full text in Phase 7, C-010) and [30] only as a record (C-021); the paper's comparison with "previously reported values" is therefore not checked, and the agreement with the free-electron value (28.02 MHz/mT, recalled, C-022) stands on established physics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-021; C-022
- **Summary:** γ lies within 1.2% of the free-electron value; quoted fit errors are too small, with no effect on conclusions.

### C-03: Gilbert damping of two films

**Check.** Fig. 3c gives α = (2.4 ± 0.7)e-3 (ΔH0 = 5.8 ± 0.3 mT) for GGG(5)/Pt(1)/YIG(30) and (2.0 ± 0.2)e-3 (ΔH0 = 0.53 ± 0.07 mT) for YIG(30). Recomputation from the plotted fit lines: slope for the first film ≈ (7.2 − 5.9) mT / 14 GHz = 0.093 mT/GHz, giving α = 0.093e-3 mT/MHz × 27.81 MHz/mT ≈ 2.6e-3; for YIG(30) slope ≈ (1.6 − 0.6)/14 = 0.071 mT/GHz → α ≈ 2.0e-3. Agrees (reading ±10%; the verifier's own reading of the 300 dpi panel gives 5.94 → 7.17 mT, slope 0.088 mT/GHz, α ≈ 2.4e-3, and 0.63 → 1.66 mT, slope 0.074 mT/GHz, α ≈ 2.1e-3). The first data set scatters by about ±0.5 mT around the line, with the 2 GHz point (≈ 7.1 mT) above the 3-5 GHz points (≈ 5.7-6.1 mT); this is why the error is 29%. As a point of reference, the abstracts of [23] and [28] (opened) report α ≈ 2.2e-4 and 6e-5 for YIG films, so α = 2e-3 in the control film is already about 9× the 2.2e-4 of [23] and about 30× the 6e-5 of [28]; "low damping" is relative. The claim (values and fits) holds as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-008; C-010
- **Summary:** Reported α values reproduce from the plotted fits; the first has 29% fit uncertainty and noisy low-frequency points.

### C-04: Damping reduced 22.5-fold relative to NiO

**Claim (verbatim).** "The YIG film epitaxially grown on the GGG/Pt-nanoparticles spacer exhibits a magnetic damping reduced by a factor of approximately 22.5 compared with that of YIG grown on NiO" (p. 9)

**Internal evidence.** 5.4e-2 / 2.4e-3 = 22.5 (arithmetic agrees). Propagating the quoted fit errors: δ(ratio)/ratio = sqrt((0.7/2.4)² + (0.4/5.4)²) = 0.30, so the ratio is 22.5 ± 6.8 (a factor of 15-30), not "22.5". Fig. 3d shows the NiO linewidth data curving above the straight fit (39 mT at 16 GHz against about 34 mT; 9.5 mT at 2 GHz against about 7 mT), so the quoted α error (±0.4e-2) probably understates the real one; ΔH0 there is 3.2 ± 1.5 mT.

**Alternatives.** The NiO film is a different single film (NiO(8)/YIG(30)); α in YIG next to an antiferromagnetic oxide can be raised by spin pumping into the NiO and by interdiffusion at 800 °C, independent of YIG crystal quality. Nothing in the paper separates these contributions.

**Strongest reading.** The annealed NiO(8)/YIG(30) film has a Gilbert damping roughly 15-30 times that of the annealed GGG(5)/Pt(1)/YIG(30) film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, d
- **Would settle it:** Linewidth fits with propagated uncertainty and a check for spin-pumping enhancement (varying the NiO thickness).
- **Summary:** The ratio is 22.5 ± 7 by the paper's own errors, from a poorly linear NiO fit; the direction and order of magnitude hold.

### C-05: Damping comparable to YIG grown directly on GGG

**Claim (verbatim).** "while maintaining a damping level comparable to that of YIG epitaxially grown on GGG substrate directly." (p. 9)

**Internal evidence.** α = (2.4 ± 0.7)e-3 against (2.0 ± 0.2)e-3: difference 0.4e-3 ± 0.73e-3 (0.5σ); comparable by this test. The two films are on the same GGG substrate and were annealed together under the same conditions as stated. The control films lack the 40 nm bottom YIG layer present in the junction, so this is the damping of a 30 nm YIG film on a GGG(5)/Pt(1) layer on a GGG substrate. The claim is about exactly that film.

**Literature.** Aldosary et al. [24] (abstract, opened) report a similar result for YIG over Pt on GGG: linewidth 7.5 Oe at 9.32 GHz "similar to YIG epitaxially grown on GGG" [C-009].

**Alternatives.** Large error bars (29%) and one sample mean "comparable" covers up to a factor of about 1.5.

**Standard practice.** Repeat samples; one sample per condition is reported.

**Strongest reading.** The Gilbert damping of the YIG(30) film on GGG(5)/Pt(1) is the same as that of YIG(30) on GGG within errors of about 30% and 10%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-009
- **Summary:** α agrees within 0.5σ; one film per condition and not the junction's own T-YIG.

### C-06: The spacer preserves "good crystalline quality"

**Claim (verbatim).** "This result confirms that the GGG/Pt-nanoparticles spacer effectively preserves the good crystalline quality and low damping characteristics of epitaxial T-YIG films." (p. 9)

**Internal evidence.** (i) Low damping preserved: yes (C-05). (ii) Inhomogeneous broadening: Fig. 3c gives ΔH0 = 5.8 ± 0.3 mT for GGG(5)/Pt(1)/YIG(30) against 0.53 ± 0.07 mT for YIG(30), a factor 10.9 (about ±1.5); the paper defines ΔH0 as broadening "arising from film nonuniformity" (p. 8) but never mentions these values in the text. (iii) Effective magnetization: reading the 10 GHz resonance fields in Fig. 3a (295.4 ± 1 mT for YIG(30); 316.4 ± 2 mT for the spacer film) and using the quoted γ, Eq. (1) gives Ms − Ha ≈ 132 ± 5 mT and 92 ± 6 mT: [(10000/28.13)²/295.4 − 295.4 = 132.5; (10000/27.81)²/316.4 − 316.4 = 92.2]. The verifier's own reading of the 300 dpi panel (ticks at 10.77 px/mT) is 295.5 mT for YIG(30) and 315.8 ± 1 mT for the spacer film, which gives 132.4 and 93.6 mT (a ±1 mT reading error changes Ms − Ha by about ±2.5 mT). The spacer film's effective magnetization is about 30% lower; bulk μ0Ms of YIG is about 175 mT. The paper does not report Ms − Ha. (iv) The same film has Hc ≈ 3.3 mT at 300 K (Fig. S4d) against ≈ 0.01 mT for plain YIG (Fig. S4c), a factor of about 300, which the paper elsewhere ascribes to "induced pinning centers" (p. 11). Of these, ΔH0 (which the paper itself defines as arising from film nonuniformity, p. 8) and Hc (which the paper itself ascribes to pinning centers, p. 11) are conventional signs of a less uniform film; a lower Ms − Ha is not by itself a sign of disorder, since it can also come from strain-induced anisotropy or from a lower Ms (Fe loss into the spacer, A-04). Together they show a film that differs from plain YIG(30) in ways the paper does not discuss. The NiO film has a smaller ΔH0 (3.2 ± 1.5 mT) than the spacer film.

**Literature.** For comparison, [23] and [28] (abstracts opened) report α of 2.2e-4 and 6e-5 with small linewidths; the paper's best α is about 9 times larger than the first and about 30 times larger than the second.

**Alternatives.** Gilbert damping is the quantity relevant to magnon loss, and a large ΔH0 can come from thickness or strain variation without affecting magnon relaxation, and a lower Ms − Ha from strain or composition; this is an ordinary reply, and it supports "low damping" but not "good crystalline quality", for which the paper's own definition of ΔH0 as film nonuniformity (p. 8) points the other way.

**Strongest reading.** Gilbert damping of the spacer-grown YIG film remains close to that of plain annealed YIG(30); crystal quality is epitaxial (A-03) but the film shows larger inhomogeneous broadening and a much higher coercivity than the plain film, and a different effective magnetization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3a, c; Fig. S4c, d; p. 8-9; C-008; C-010
- **Would settle it:** XRD rocking curves and Ms − Ha for the spacer-grown film and the plain control, reported with the FMR data.
- **Summary:** Low damping is preserved, but ΔH0 is 11× larger, Ms − Ha about 30% lower and Hc 300× higher than the plain film.

### C-07: Top YIG has superior crystalline quality and much lower damping than in NiO-based magnon junctions

**Claim (verbatim).** "Compared with nickel oxide-based magnon junctions, the coercivity-tuned top YIG layer in our structure exhibits superior crystalline quality and much lower magnetic damping." (Abstract)

**Internal evidence.** The comparison is between two single films on GGG (GGG(5)/Pt(1)/YIG(30) and NiO(8)/YIG(30)); neither is a junction, and neither is the actual top YIG of a measured device (no FMR on the stack). Damping: α = 2.4e-3 against 5.4e-2 (C-04, ratio 22.5 ± 7). Crystalline quality: no structural comparison with a NiO-based stack (no TEM, XRD) is given; the inhomogeneous broadening is larger in the spacer film (5.8 ± 0.3 mT) than in the NiO film (3.2 ± 1.5 mT), so by that measure "superior" is not shown (C-06). The statement about "NiO-based magnon junctions" in the literature is not tested: the NiO junctions of [8] had different NiO thicknesses (4-60 nm), and in [8] both YIG layers were "single-crystalline but with different orientations" [C-002] (opened), which does not match the description of degraded crystalline quality.

**Literature.** [8] (preprint of the PRB paper, opened) is the NiO reference; it reports no damping values for the top YIG that I found in the text I read (grep for "damping" and "FMR" returned no hits).

**Alternatives.** The 22-fold α difference may reflect spin pumping into NiO or interdiffusion in the specific NiO(8)/YIG(30) film annealed at 800 °C, not crystalline quality of earlier junctions.

**Standard practice.** To support the claim, FMR on the top YIG of actual junctions with NiO and with the new spacer, or at least a stack-matched control.

**Strongest reading.** A 30 nm YIG film on GGG(5)/Pt(1) shows about 15-30 times lower Gilbert damping than an annealed 30 nm YIG film on 8 nm NiO; no comparison of crystalline quality or of actual junctions is made.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3c, d; p. 9; C-002
- **Would settle it:** FMR (and XRD rocking curves) on the T-YIG of a NiO-spacer junction and of the GGG/Pt-NP junction, grown and annealed identically.
- **Summary:** Only a damping ratio of 15-30 between two single films is shown; "superior crystalline quality" and "NiO-based junctions" are not measured.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-06
- Registry changes made in this phase: none
