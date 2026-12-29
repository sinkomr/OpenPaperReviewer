# Phase 3: Group D

### D-01: anisotropy grows with thinning

**Claim (verbatim).** "Here, the transport anisotropy ratio between the armchair and zigzag axes changes with layer thickness" (Title; Discussion p. 7)

**Internal evidence.** Quoted values: 6.6 ± 2.2 (monolayer) against 5.5 ± 0.8 (bulk), difference 1.1 ± 2.4. The samples are fitted differently: bulk with line plus sinusoid to 103 ps, monolayer with a line to 53 ps. A straight line for both (through 1.5 ps) gives bulk 7.6, monolayer 6.5; up to 53 ps the monolayer free-intercept ratio is 9, and to 10 ps only 2.4. With a free intercept and all delays for both, the ratios are 8.8 (bulk) and 9.1 (monolayer), equal within errors. So the change depends on analysis choices. With matched windows from 1.5 ps and line fits, bulk/monolayer ratios are 3.1/1.7 (to 5 ps), 3.2/2.4 (10), 4.3/3.4 (22), 5.6/4.7 (34), 6.7/6.5 (53): the monolayer ratio is never the larger.

**Literature.** No outside bulk-to-monolayer comparison was found.

**Alternatives.** Different density, contrast mechanism, carrier type (carriers against excitons), substrate disorder and one flake each could produce any difference.

**Standard practice.** P-2, P-5, P-8 not met.

**Defence.** The bulk sinusoid is motivated by visible oscillations (Fig. S9), and p. 4 says only "moderately larger"; the quoted values still overlap, and the title and abstract state an increase.

**Strongest reading.** Both samples spread faster along one axis; no change of the ratio between them is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, S7-S9, S14, S15
- **Would settle it:** Same model and window on both samples, several flakes each, fluence series, with a ratio uncertainty.
- **Summary:** Difference is within error; with matched model and window the monolayer ratio is not larger.

### D-02: growth driven by armchair exciton D

**Claim (verbatim).** "driven by enhanced armchair exciton diﬀusivity (45.5 cm²/s) relative to bulk armchair charge carriers (16.5 cm²/s)" (Abstract)

**Internal evidence.** Quoted: armchair ratio 45.5/16.5 = 2.8, zigzag 6.9/3.0 = 2.3. Both rise; the armchair rise does not by itself change the ratio, and the ratio change is not significant (D-01).

**Literature.** Comparison is between excitons and ambipolar carriers.

**Alternatives.** Different densities and fit protocols.

**Standard practice.** P-6.

**Strongest reading.** The fitted monolayer armchair exciton value exceeds the bulk armchair carrier value; it does not explain a demonstrated growth.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1; Fig. 4C
- **Would settle it:** As D-01.
- **Summary:** Armchair is larger in monolayer, but zigzag rose almost as much.

### D-03: smaller than dispersion predicts

**Claim (verbatim).** "The monolayer anisotropy is smaller than the calculated exciton dispersion alone would suggest" (Abstract)

**Internal evidence.** The paper gives masses 4.16 and 0.53 m0, ratio 7.8, which with a common scattering time is the diffusivity anisotropy. The measured 6.6 ± 2.2 is 0.5 sigma below; free-intercept or other windows put it above or far below. No "dispersion alone" prediction is written down. The authors could say the linear armchair branch implies more than 7.8; the paper gives no such number.

**Literature.** Ref. 38 gives linear dispersion along armchair [C-005], for which the parabolic mass ratio is only an approximation.

**Alternatives.** Any density or disorder effect also moves the ratio.

**Standard practice.** P-2, P-12.

**Strongest reading.** Measured ratio and simple mass ratio are not distinguishable.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 1, p. 5; Fig. S15
- **Would settle it:** A stated dispersion-only prediction and a measured ratio with errors small enough to separate them.
- **Summary:** Mass ratio 7.8 lies within the measured 6.6 ± 2.2.

### D-04: attribution to phonon scattering

**Claim (verbatim).** "ﬁrst-principles calculations attribute to preferential exciton-phonon scattering to large momenta along the zigzag direction" (Abstract; Discussion p. 6)

**Internal evidence.** The BTE ratio <r_x>/<r_y> = 2.46 squares to 6.1, below 7.8, the authors' best reply. But it is a spread ratio after 100 fs from an 8 Å packet, not a fitted diffusivity ratio; ballistic thermal spreading alone would give about sqrt(7.8) = 2.8; no run removes the anisotropic scattering. The peak values (27 against at most 2.2) are not thermal averages and, at face value, give 12 or more.

**Literature.** Einstein relation with the paper's masses and 25 fs: D = kT tau/M = 2.1 (AC) and 0.27 (ZZ) cm2/s, ratio 7.8 [calculation].

**Alternatives.** The reduction relative to dispersion is itself not established (D-03).

**Standard practice.** P-12 not met.

**Strongest reading.** The calculation shows momentum-anisotropic scattering (D-06), not that it lowers the diffusive anisotropy.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 5-6; Fig. 5
- **Would settle it:** Thermally averaged, momentum-resolved D tensor with and without the anisotropic scattering.
- **Summary:** No calculation isolates a scattering-induced reduction of the diffusivity anisotropy.

### D-05: exciton masses

**Check.** The values are stated outputs of the GW-BSE calculation and agree qualitatively with ref. 38 [C-005]; the fit range is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Computed values consistent with prior anisotropy.

### D-06: scattering reaches larger Q along zigzag

**Check.** A heavier mass along zigzag puts more momentum within phonon energies; the small inset shows this qualitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Shown by the inset of Fig. 5B.

### D-07: armchair order-of-magnitude agreement

**Claim (verbatim).** "this estimate achieves reasonable order-of-magnitude agreement of tens of cm2/s along the armchair axis" (Results, p. 6; Fig. 5D)

**Internal evidence.** 27 cm2/s is the largest value of D(Q) in Fig. 5D, at finite momentum (about 0.2 1/Å), not an average over the thermal population; plotted values near Γ are much smaller; computed zigzag 0.01-2.2 is 3 to several hundred times below 6.9.

**Literature.** With D = kT tau/M, 25 fs and 0.53 m0: 2.1 cm2/s, about 20 times below 45.5; matching 45.5 needs tau about 0.5 ps.

**Alternatives.** The comparison is worded as order of magnitude, and 27 against 45.5 meets that literally; a peak is not what the experiment measures.

**Standard practice.** P-12.

**Strongest reading.** Some momentum states have D of tens of cm2/s.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 5D
- **Would settle it:** Thermal average of D(Q) over the exciton population.
- **Summary:** A peak over momentum is compared; a thermal estimate is about 2 cm2/s.

### D-08: scattering sufficient

**Check.** The text itself says the simulation is "not a full description of diffusion". With computed values off by large factors and no thermal average, sufficiency is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** As D-07.
- **Summary:** Magnitudes and ratio are not reproduced.

### D-09: 25 fs relaxation time

**Check.** The text says lifetimes differ strongly between states but gives one value without saying how it was formed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Show lifetimes against Q and the averaging.
- **Summary:** The state-resolved lifetimes and averaging are not shown.

### D-10: bulk strategy validated

**Check.** The bulk analysis differs (sinusoid, large-mask limit) and no bulk calculation exists; agreement in the monolayer is itself weak (D-07).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6-7
- **Would settle it:** Injection-recovery test of the bulk pipeline.
- **Summary:** Monolayer theory cannot validate the bulk analysis.

### D-11: layer-dependence argument

**Check.** The preprint of ref. 38 treats monolayer black phosphorus and gives no few-layer or bulk series [C-005]; the published version could not be read. The paper shows no calculation of it, yet uses it to support the monolayer armchair enhancement. A range of momenta is also not tied quantitatively to D. The paper offers this as "intuition" and says bulk calculations are prohibitive (p. 7), and no abstract claim rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-005
- **Would settle it:** Exciton or carrier dispersion for several layer numbers.
- **Summary:** No layer dependence is shown here or found in the cited preprint.

### D-12: literature diffusivity range

**Check.** He et al. give 1300 and 80 cm2/s [C-001]; Liao et al. give about 1.3e4 and 870 cm2/s for hot holes [C-002]. The quoted 80-800 zigzag range pairs with armchair up to 1.3e4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Correct the range.
- **Summary:** Liao reports 1.3e4 cm2/s armchair, not about 1300.

### D-13: TEM and hole transport, refs 50 51

**Check.** Refs 50 and 51 are Qiao et al. (theory) [C-011] and Liu et al. (FET transport) [C-012]. The electron-microscopy study cited elsewhere (ref 9) used scanning ultrafast electron microscopy, not TEM [C-002]; He et al. report ambipolar, not hole, diffusion [C-001].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011; C-012; C-002; C-001
- **Would settle it:** Cite refs 8, 9 and correct the technique.
- **Summary:** Refs 50, 51 are a calculation and a transistor study; imaging was SEM and ambipolar.

### D-14: values lower than previous

**Check.** 16.5 and 5.5 (or up to 9 on refit) are below the 1300 and 16 of He [C-001] and 1.3e4 and 15 of Liao [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cited studies report much larger values and ratios of 15-16.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 7 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
