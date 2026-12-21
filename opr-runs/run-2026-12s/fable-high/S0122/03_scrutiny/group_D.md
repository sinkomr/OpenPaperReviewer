# Group D: STM topography and tunnelling spectroscopy

Passages re-read for this group: Sec. III (p. 3), Sec. IV.v (pp. 6-7), Fig. 9 (p. 15). Values marked "read" were measured from the embedded figure images in this review.

### D-01: RMS roughness falls from 27.23 nm to 12.52 nm

**Claim (verbatim).** "A clear decrease in RMS roughness was observed from 27.23 nm when freshly exfoliated to 12.52 nm after exposure indicating an adlayer/s formation at the crystal surface." (Sec. IV.v, p. 6)

**Internal evidence.** The paper shows no STM image at all, before or after. The two numbers come without scan size, number of images or areas, plane-fit or filtering procedure, or uncertainty (P-3, P-9, P-18, P-22). RMS roughness depends strongly on scan size and on whether steps or folds are in the frame, and after re-insertion from the load lock a different area is imaged, so two single numbers are not comparable without that information. The magnitudes also need explaining: a cleaved terrace of a layered crystal is flat on the scale of the 0.65 nm layer period, so 27 nm RMS means the "fresh" frame was dominated by steps, folds or debris spanning some forty layer heights (P-13). A chemical adlayer of oxide a few nm thick would not be expected to halve such a roughness, and the sign of the change (smoother after exposure) is not argued for.

**Literature.** None cited.

**Alternatives.** Different areas with different step density; different scan sizes; tip change. All would produce a difference of this size and none is excluded (P-7).

**Standard practice.** Showing the images, stating scan sizes, and giving roughness on terraces from several areas with its spread.

**Strongest reading.** Two roughness values are reported. What they measure cannot be told from the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.v p. 6
- **Would settle it:** the topography images before and after, with scan sizes, and terrace roughness from several areas.
- **Summary:** No STM image, scan size or statistics is given for either roughness value, and a 27 nm roughness on a cleaved layered crystal reflects steps or folds, not surface chemistry.

### D-02: Roughness change indicates an adlayer

**Claim (verbatim).** "The STM analysis shows a clear change in surface roughness which indicates the formation of an adlayer on the surface of the sample." (Abstract)

**Internal evidence.** The STM evidence for this sentence is the pair of numbers judged in D-01, with no image. As written, with STM roughness as the evidence, the claim is not established. Its conclusion, that a layer of different composition forms on the surface in air, does have support elsewhere in the paper: XPS shows oxidised Ti becoming dominant and oxidised Te growing after air exposure (C-09, C-11, C-12), and the tunnelling I-V curve changes (D-03). The paper also says that surface disorder "prevents the atomic resolution imaging in STM" (Sec. IV.v), but shows no image of either surface, so that too is unsupported by data shown.

**Literature.** None cited.

**Alternatives.** For the roughness change: those listed under D-01. For the existence of an altered surface layer: none needed, since XPS shows it.

**Standard practice.** A second, independent line of evidence (P-11): present, in the form of XPS, though the abstract does not mention XPS. Topography images (P-9): absent.

**Strongest reading.** An oxide-bearing surface layer forms on air exposure, shown by XPS. The STM roughness values neither add to nor test this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Sec. IV.v p. 6; paper: Fig. 8 p. 14-15
- **Would settle it:** STM images of the same kind of terrace before and after exposure, with step heights or a height histogram showing the added layer.
- **Summary:** Formation of an oxidised surface layer is shown by XPS, not by the STM roughness numbers, which have no image, scan size or statistics behind them.

### D-03: I-V curves: ohmic when fresh, "semiconducting pattern" after exposure

**Claim (verbatim).** "I-V curve of freshly exfoliated sample showing ohmic behavior and air exposed sample showing semiconducting pattern." (Fig. 9 caption; Sec. IV.v)

**Internal evidence.** Read from Fig. 9(a): a straight line through the origin with slope 3.36 pA/mV, a junction resistance of about 300 megaohm, reaching +/-66 pA at +/-20 mV. That is ohmic over +/-25 mV. Read from Fig. 9(b): the current stays below 5 pA between -7.6 and +5.3 mV and below 10 pA between -8.7 and +6.8 mV (+/-0.5 mV), then rises steeply to about 1 nA near -22 and +23.5 mV. So the two curves differ as described: linear before, strongly non-linear with a low-bias plateau after. "Semiconducting pattern" is an interpretation (D-04, D-05). Limits: one curve for each state; no dI/dV; number of curves, locations and averaging not stated (P-18, P-19, P-22). The currents differ by a factor of about 8 at the same bias (66 pA against 0.51 nA at +20 mV), and curve (b) reaches the 1 nA set-point current at 22-24 mV, which a junction stabilised at the stated set point of 1.1 V and 1 nA would not do; the tip-sample distance therefore differed between the two curves, and the paper does not mention it. Both curves carry ripples a few mV apart, which in the linear curve cannot be electronic structure.

**Literature.** None cited.

**Alternatives.** See D-04.

**Standard practice.** Many curves at several locations, with the set point for each (P-22).

**Strongest reading.** One I-V curve on the fresh surface is linear and one on the exposed surface has a plateau of suppressed current about 13-15 mV wide around zero bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9 p. 15; paper: Sec. III p. 3
- **Would settle it:** sets of I-V and dI/dV curves at stated set points from several locations on each surface.
- **Summary:** The two curves shown do differ, linear before and plateaued after, but each state is one curve, the set points differ, and "semiconducting" is an interpretation.

### D-04: A metal-to-semiconductor transition at the surface

**Claim (verbatim).** "We examine the local density of States (LDOS) of the mechanically exfoliated sample surface before and after exposure using Scanning Tunneling Microscopy/Spectroscopy (STM/STS) and find a metal-to-semiconductor transition at the surface." (Abstract; title; Sec. IV.v)

**Internal evidence.** The evidence is the pair of curves in Fig. 9 (D-03). A linear curve on the fresh surface agrees with the semimetallic character of TiTe2. For the exposed surface the question is whether a current plateau of about +/-7 mV shows a semiconducting density of states. Two first-principles checks say it does not. (1) Resolution: the paper states that all STM measurements were made at 298 K, where kB T = 8.617e-5 eV/K x 298 K = 25.7 meV; the thermal broadening of a tunnelling spectrum is 3.5 kB T [C-014], here 90 meV. Features of a sample density of states narrower than this are smeared out, so a gap of order 10 meV could not produce a flat plateau with onsets about 2 mV sharp. (2) Occupation: a semiconductor whose gap is a third of kB T is thermally populated across the gap and would conduct at zero bias much like a semimetal. So the curve in Fig. 9(b), if measured at 298 K, is not the image of an 8 meV band gap; something else shapes it. The window is also only +/-25 mV, which cannot show a gap of the kind expected for an oxide layer, and no LDOS (dI/dV) is shown although the abstract speaks of LDOS (P-12, P-21, P-22).

**Literature.** [5] reports a pseudogap of about 28 meV in single-layer TiTe2 at 4.2 K [C-001]; that measurement was at low temperature, where such a scale is resolvable, and it does not bear on a 298 K curve.

**Alternatives.** (1) Tunnelling through, or contact with, a poorly conducting oxide or contamination layer, which gives non-linear I-V curves whose shape depends on tip height; the set point differs between the curves (D-03). (2) A changed tip after air exposure and re-approach. (3) A measurement not actually made at 298 K. (4) An instrumental offset or range effect; both curves carry ripples of similar period. None is tested: there is no tip check on a known surface, no height dependence and no map (P-7).

**Standard practice.** dI/dV over a range wide enough to see band edges, many curves, and a temperature at which the claimed scale is resolvable (P-21, P-22). A second probe of surface conductivity (P-11). XPS shows the surface is partly oxidised, which makes a less conducting surface plausible but does not show a semiconducting state.

**Strongest reading.** After air exposure the tunnelling I-V curve at the surface changes from linear to non-linear with strongly suppressed current near zero bias, consistent with a less conducting, oxidised surface layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 9 p. 15; paper: Sec. III p. 3; C-014
- **Would settle it:** dI/dV spectra over at least +/-1 V at many points on both surfaces, with the tip checked on a known metal, and the measurement temperature confirmed.
- **Summary:** The I-V curve changes from linear to non-linear after exposure, but at the stated 298 K the thermal resolution is 90 meV, so a semiconducting state with a meV-scale gap is not shown.

### D-05: A band gap of about 8.22 meV

**Claim (verbatim).** "The semiconducting phase shows a small bandgap of around 8.22 meV." (Sec. IV.v; Fig. 9(b))

**Internal evidence.** No procedure for extracting the gap is given, no uncertainty, and no dI/dV spectrum (P-3, P-22). The value does not match the figure in any way this review could find: the plateau in Fig. 9(b) is 12.9 mV wide at a 5 pA threshold and 15.5 mV at 10 pA (read, +/-1 mV), 1.6 to 1.9 times the quoted 8.22 meV; 8.22 is close to the magnitude of the negative-bias onset alone. Three significant figures are quoted from a curve whose onset is defined no better than about 1 mV. Most importantly, the stated temperature rules the reading out: at 298 K the thermal resolution of tunnelling spectroscopy is 3.5 kB T = 90 meV [C-014], eleven times the quoted gap, and kB T itself (25.7 meV) is three times the gap (P-13, P-21). A gap of this size is beyond what the stated measurement can resolve, and the paper does not remark on it.

**Literature.** [C-014] for the resolution. For scale, the 28 meV pseudogap of single-layer TiTe2 in [5] was measured at 4.2 K [C-001].

**Alternatives.** As in D-04: a transport barrier through an overlayer, a tip effect, or a temperature other than the one stated.

**Standard practice.** A gap is taken from dI/dV band edges with a stated criterion and a spread over many spectra.

**Strongest reading.** Fig. 9(b) has a region of suppressed current about 13-15 mV wide. It has not been shown to be a band gap, and its width is not 8.22 mV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9(b) p. 15; paper: Sec. III p. 3; C-014
- **Would settle it:** the criterion used for 8.22 meV, and dI/dV spectra at a temperature low enough to resolve a gap of that size.
- **Summary:** At the stated 298 K the thermal resolution is 90 meV, eleven times the quoted gap; the plateau in Fig. 9(b) is 13-15 mV wide, and no extraction method or uncertainty is given.

### D-06: n-type in vacuum, p-type after exposure

**Claim (verbatim).** "This suggests an n-type behavior in vacuum and p-type after exposure, due to p-doping effects as a result of surface contamination." (Sec. IV.v, p. 6)

**Internal evidence.** Fig. 9(a) is a straight line through the origin: it has no asymmetry from which a carrier type could be read. In Fig. 9(b) the plateau is not centred on zero: the onsets are at +5.3 and -7.6 mV at 5 pA, and +6.8 and -8.7 mV at 10 pA (read, +/-0.5 mV), so the zero of bias lies about 1 mV nearer the positive-bias onset. Whether that would mean n- or p-type depends on the bias convention, which the paper does not state; with sample bias, a Fermi level nearer the positive-bias (empty-state) edge would be n-type, the opposite of the claim. Given D-05, the onsets are in any case not shown to be band edges.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Carrier type is taken from the position of the Fermi level between band edges in dI/dV, or from transport (P-22). Neither is shown.

**Strongest reading.** None: the curves shown do not carry information on carrier type.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 9 p. 15
- **Would settle it:** the bias convention and dI/dV spectra showing both band edges relative to zero bias.
- **Summary:** A linear curve carries no carrier-type information, and the small asymmetry of the plateau in Fig. 9(b) does not indicate p-type under the usual sample-bias convention.

### D-07: Metallic behaviour returns on re-exfoliation

**Claim (verbatim).** "The air-exposed sample was exfoliated in vacuum again where the metallic behavior resurfaced i.e. the material goes from metallic to semiconducting, then back to metallic upon repeated exfoliation of the reconstructed surface." (Sec. IV.v, p. 6)

**Internal evidence.** No curve from a re-exfoliated surface is shown. Sec. III says "This process was repeated several times to ensure the results were repeatable", without a number of cycles or any of the repeat data (P-9, P-18). The statement is entirely plausible, since cleaving exposes fresh material and XRD taken in air shows the bulk intact (D-08), but as presented it is a report without evidence.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Showing at least one repeat cycle.

**Strongest reading.** The paper reports, without showing data, that a freshly cleaved surface is again ohmic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.v p. 6; paper: Sec. III p. 3
- **Would settle it:** the I-V curves for each exfoliate-expose-exfoliate cycle.
- **Summary:** No data for the re-exfoliated surface or for the stated repeats is shown.

### D-08: The change is confined to the surface

**Claim (verbatim).** "Thus, we can safely say that the reconstruction happens only at the surface, preserving the crystallinity in the bulk sample underneath the surface." (Sec. IV.v, p. 6)

**Internal evidence.** The paper's stated basis is the re-exfoliation result (D-07), which is not shown. The paper nevertheless contains evidence for part of the claim: the XRD pattern was taken "in standard atmospheric conditions" (Sec. III) and shows sharp (00n) reflections (Fig. 2), so the bulk remains a crystalline layered compound in air. And after exposure the telluride Te 3d doublet still dominates the Te spectrum (Fig. 8(d)), so the altered layer is thinner than the XPS probing depth of a few nm. What is not established is "only at the surface" in any quantitative sense: no depth profile, angle-resolved XPS or time series is given, and Fig. 1(a) is said to show blackening "in patches" over longer times.

**Literature.** Not applicable.

**Alternatives.** Slow oxidation proceeding inward along steps and edges over longer times.

**Standard practice.** A depth-resolved measurement (P-11); optional for the modest form of the claim.

**Strongest reading.** For exposures of minutes, the bulk crystal is unchanged and the altered layer is at most a few nm thick.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 2 p. 11; paper: Fig. 8(d) p. 15; paper: Sec. IV.v p. 6
- **Would settle it:** angle-resolved or sputter-profiled XPS after a series of exposure times.
- **Summary:** XRD in air and the surviving telluride Te 3d signal show an intact bulk under a thin altered layer, but the re-exfoliation data cited as proof are not shown and no depth is measured.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (E-07), D-05 (E-02, E-06)
- Registry changes made in this phase: none
