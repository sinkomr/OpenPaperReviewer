# Group E: reversal by expansion and simulation

Reviewer's two null tests used in E-01 and E-02 (05_methods.md, Topic 4). Statistic: fraction of newly positive area (dark red, not light red) lying in patches that touch previously positive area, measured on the digitized Fig. S7, interior only, first five field pairs. Null 1: the data's own new patches moved to random places. Null 2: Voronoi grains (60, 90, 150 nm) switching independently, imaged at d = 260 nm with noise, processed as Fig. S7 is (threshold of the difference image) with old and new area fractions matched to the data.

### E-01: reversal along edges of reversed regions

**Claim (verbatim).** "reversal happens predominantly along the edges of previously reversed domains, indicating a gradual expansion of the reversed regions. We see this behavior over the complete range of applied fields covering reversal from negative to positive magnetization." (p. 5)

**Internal evidence.** Reviewer's measurement of Fig. S7: the touching fraction is 0.67, 0.81, 0.80 for the first three field pairs and 0.96–1.00 afterwards. Random re-placement of the same patches gives 0.18, 0.34, 0.54, 0.71, 0.82 for the first five pairs, so adjacency exceeds chance. Between 19% and 33% of new area appears at isolated sites in the early steps. Fig. S7 omits the 159 and 200 mT images without saying why; threshold and smoothing are not stated.

**Alternatives.** Independent grain switching imaged at this height gives some adjacency (0.10–0.31, 0.27–0.49, 0.64–0.77, 0.74–0.93, 0.90–0.98 for the five pairs), well below the data in the first two steps and close to them later. Drift between scans could add rims around old patches; it cannot be assessed from the material.

**Standard practice.** P-7: a null of uncorrelated switching processed identically.

**Strongest reading.** Newly reversed area appears predominantly next to already reversed area, more often than chance in the early steps. At this resolution it does not show how single grains or walls move.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S7, p. 5; reviewer's null tests (05_methods.md, Topic 4)
- **Would settle it:** A stated null, uncertainties, all field pairs, and imaging at smaller stand-off.
- **Summary:** Predominant adjacency holds and exceeds chance; it does not by itself show how walls move.

### E-02: expansion rather than random nucleation

**Claim (verbatim).** "magnetic reversal is found to occur through domain expansion, typical of ferromagnets, rather than through nucleation at random sites." (Abstract)

**Internal evidence.** Rests on E-01. Newly reversed area is adjacent to old area far more often than random placement predicts (0.67 against 0.18, 0.81 against 0.34 in the first two steps), so reversal is not spatially random at this resolution. Fig. S7a–c also shows isolated new patches, so nucleation at new sites occurs.

**Literature.** Nucleation plus wall propagation is reported by MFM for Cr/V co-doped and V-doped films (refs. 13, 14) [C-013, C-014]; that makes expansion plausible here. Ref. 14 also shows how to separate new sites from growth.

**Alternatives.** The reviewer's independent-grain null does not reach the data in the first two steps, but switching fields correlated in space (thickness or composition variation) or drift between scans could also produce adjacency without exchange-driven wall motion. Neither is tested.

**Standard practice.** P-7, P-8, P-21.

**Strongest reading.** At 260 nm stand-off, reversed regions mostly grow or appear next to existing ones, more than chance or uncoupled grains predict in the early steps, alongside some isolated new patches. That reversal proceeds by wall motion rather than nucleation is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S7, p. 5; reviewer's null tests (05_methods.md, Topic 4)
- **Would settle it:** Imaging at smaller stand-off where single grains are resolved, and a test that separates wall motion from correlated independent switching.
- **Summary:** Reversal is neighbour-correlated, with some new sites; wall-motion expansion is not demonstrated.

### E-03: three simulated regimes

**Claim (verbatim).** "We consider various values of the intergrain magnetic exchange stiffness Aex,inter and find three distinct reversal regimes." (p. 5)

**Internal evidence.** S VII describes independent, cascading and system-spanning switching. Only one still image (Fig. S8) is available; the movie was not obtained. Anisotropy is printed as "250 J m⁻¹" (units should be J/m³). Read as J/m³, 2K/Ms = 211 mT, equal to the simulated switching near 212 mT, so K appears to set the coercive field; this is not stated.

**Alternatives.** None; a model result.

**Strongest reading.** As written, for this model and these parameters; the existence of the regimes is expected physics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Expected crossover with intergrain coupling; documentation is thin.

### E-04: simulation reproduces Fig. 4

**Claim (verbatim).** "In the intermediate regime with Aex,inter in the range 10−15 − 10−14 J m−1 , we reproduce the behavior found in Fig. 4, where cooperative grain switching leads to domains growing along their edges through reversal." (p. 5)

**Internal evidence.** Fig. S8 is a single full-resolution magnetization difference that shows contiguous growth. It is not passed through the instrument response or the Fig. 4 binarization, and no statistic is compared.

**Alternatives.** A weak-coupling run with spatially correlated switching fields, viewed at 260 nm, might also resemble Fig. 4; this is not tested.

**Strongest reading.** Intermediate coupling in the model produces contiguous growth that qualitatively resembles Fig. 4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, S VII, Fig. S8
- **Would settle it:** Forward-image both simulated regimes at 260 nm and compare adjacency and area statistics with Fig. S7.
- **Summary:** A qualitative resemblance, not compared after instrument response or by any statistic.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
