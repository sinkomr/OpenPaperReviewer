# Group E: Fluctuation modes and activation energies

### E-02: Table III and the plotted fits

**Claim (verbatim).** "The dashed lines in Figs. 3(b) and (c) shows the best fits, and the derived physical parameters in Eqs. (6)–(11) are summarized in Figs. 4, 5, and Table III" (Sec. V)

**Internal evidence.** Evaluating Eqs. 8 and 9 with the upper rows of Table III reproduces the dashed curves of Fig. 3b to reading accuracy. Evaluating Eqs. 6, 7 and 10 with the lower rows (νm0 = 10¹² s⁻¹) does not reproduce Fig. 3c. The m = 0 ("E") term gives ν0 ≈ 10¹⁰ s⁻¹ at 100 K, deep in motional narrowing, and contributes below 0.001 MHz at all temperatures from 90 to 300 K. Totals at 100 and 150 K: 3.3M 0.000 and 0.002 (curve about 0.24 and 0.14); 33k 0.000 and 0.031 (about 0.27 and 0.42); 2k 0.000 and 0.026 (about 0.37 and 0.45); 0.45k 0.000 and 0.054 (about 0.38 and 0.62). Only the high-temperature peaks from m = 1, 2 are recovered. Leaving out the Ed term, changing its sign or averaging the Eq. 6 term over the Gaussian energy distribution does not recover the curves (`05_methods.md`, Topic 3).

**Literature.** Eqs. 6 and 7 follow C-002.

**Alternatives.** A typographical error in the table, a different prefactor for m = 0, or an unstated form in the fitting code. Any of these means the printed parameters are not those of the plotted fit. An m = 0 barrier near 0.12 eV with 10¹² s⁻¹ would put a peak near 100 K.

**Standard practice.** Parameters that regenerate the curves (P-19, P-2).

**Strongest reading.** The Λeff parameters match their curves; the νeff low-temperature parameters do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table III, Eqs. 6, 7, 10, Fig. 3c
- **Would settle it:** the fitting function as coded, with its parameters.
- **Summary:** The printed νeff parameters give almost no signal where the fitted curves and data have it.

### E-01: Broad E mode at all Mn

**Claim (verbatim).** "a broad fluctuation mode attributed to the elemental (E) process featuring a distribution of activation energies persists across all molecular weights" (Abstract)

**Internal evidence.** Fig. 3c shows nonzero νeff of 0.25–0.4 MHz near 100 K in all four samples. The quantitative assignment (E0 = 0.051–0.076 eV, Ed = 0.022–0.028 eV) rests on parameters that do not reproduce those data (E-02). E0 is about half of the 0.118 eV used to define the E process; under Eq. 10 the apparent energy E0 − Ed²/kT is lower still, not higher, so the stated correspondence to ĒE ≈ 0.12 eV does not follow. ν0 ≈ 10¹⁰ s⁻¹ lies above the 10⁵–10⁹ s⁻¹ window the introduction gives for Mu⁺.

**Literature.** C-001 reports single activation energies of 0.11–0.12 eV for the E process in high-cis PB, with prefactor about 3×10¹² s⁻¹.

**Alternatives.** Muon-site or methylene motion; other local modes; a fit artefact from the Ad loss (A-05).

**Standard practice.** A distribution width is normally shown to be required by the data (P-8).

**Strongest reading.** All four samples show a broad low-temperature contribution to νeff.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Table III, Eq. 10; C-001
- **Would settle it:** a fit that regenerates Fig. 3c, with uncertainties on E0 and Ed, against a fit without a distribution.
- **Summary:** The broad signal is seen; its parameters and E-process identity are not established.

### E-03: Short chains show more high-temperature response

**Claim (verbatim).** "cooperative Johari-Goldstein (JG) relaxation modes become strongly enhanced in short unentangled chains" (Sec. VI)

**Internal evidence.** Fig. 3c, 150–200 K: νeff is about 0.72 (0.45k, 175 and 198 K) and 1.06±0.38 (1.9k, 202 K) against about 0.4 or less for 32.5k and 3.3M. At 225–300 K the samples overlap within large errors. The 3.3M sample has its own features at 200–270 K with large errors.

**Literature.** None.

**Alternatives.** The poorly fitted Λeff tail and the Ad loss in the same range; νeff is hard to determine once Λeff is near zero.

**Standard practice.** Denser temperature points where the peak is drawn (no 1.9k νeff point between 150 and 202 K) (P-15).

**Strongest reading.** Between about 150 and 200 K the two short-chain samples have larger νeff than the two long ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** points at 160–220 K with a second run for each sample.
- **Summary:** Larger νeff in short chains is seen at 150–200 K; assignment to a predominant JG process is not.

### E-04: Multiple cooperative modes

**Claim (verbatim).** "highly cooperative multiple modes attributed to the Johari-Goldstein (JG) process emerges predominantly in the shorter-chain regime" (Abstract)

**Internal evidence.** Table III: the longest chain has two higher modes (Λp = 0.32(17), 0.51(13) MHz), as has the shortest (0.44±0.55, 0.44±0.39, each consistent with zero on its own); 1.9k and 32.5k have one each. A count of modes therefore does not favour short chains. The paper's own reading (Sec. V) rests on prominence: the 1.9k term is large (Λp = 1.42) and the higher-mode amplitudes sum to more in the two short samples (2.30 against 0.95 MHz). That supports a stronger higher-energy response (E-03), not multiplicity or cooperativity. No measurement bears on cooperativity. The 0.45k double peak and the 1.9k peak height in Fig. 3c are set by the model between uncertain or missing points.

**Literature.** C-003 (abstract) attributes the β relaxation in 1,4-PB to mainly intrachain motion, without support for "highly cooperative".

**Alternatives.** One broad distribution instead of discrete modes; fit artefacts.

**Standard practice.** A test of one against two modes (P-8, P-9).

**Strongest reading.** As the narrower statement: in the paper's fits, the higher-activation (JG-labelled) terms have a larger summed amplitude in the two short-chain samples than in the two long ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III, Sec. V p.5, Fig. 3c
- **Would settle it:** a model comparison showing how many modes each data set needs, and a probe of cooperativity.
- **Summary:** Higher-energy amplitude is larger in short-chain fits; multiplicity specific to them and cooperativity are not shown.

### E-05: JG weight approaches unity in short chains

**Claim (verbatim).** "in short oligomers (2k,0.5k), sharp peak structures (m = 1,2) with higher activation energies (EJG ≈ 0.20–0.26 eV) dominate the entire relaxation spectrum (ΦJG → 0.99)" (Sec. V)

**Internal evidence.** Table III gives ΦJG = 0.961 and 0.9985, with no uncertainties. The energy range quoted here (0.20–0.26) differs from p.5 (0.22–0.32), and Table III runs 0.217–0.317. Refitting Eq. 8 to the Fig. 3b points (digitized) with the E energy held at 0.10–0.135 eV: for 1.9k, ΦE = 0.25–0.75 fit equally well (χ² 30, 27, 27); for 0.45k, ΦE = 0–0.5 are indistinguishable (χ² 106). The weights are not determined (`05_methods.md`, Topic 3).

**Literature.** None.

**Alternatives.** Any split between two Arrhenius terms.

**Standard practice.** Parameter uncertainties and correlations (P-3, P-8).

**Strongest reading.** A fit with ΦJG near 1 is one of many of similar quality.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III, Fig. 3b
- **Would settle it:** the covariance of the Λeff fit, or data dense enough to separate two processes.
- **Summary:** The data do not constrain the process weights.

### E-06: E process dominates in the long chain

**Claim (verbatim).** "In long entangled chains (3.3M), local E process fluctuations dominate the relaxation spectrum (as inferred from ΦE ≈ 0.42)" (Sec. V)

**Internal evidence.** ΦE = 0.424 and ΦJG = 0.576 in Table III and Fig. 4d: JG has the larger weight. The νeff fit gives Λp 0.487 (E) against 0.32 and 0.51 (higher modes), which does not show dominance either.

**Literature.** None.

**Alternatives.** A slip for the 32.5k sample (ΦE = 0.919).

**Standard practice.** P-11.

**Strongest reading.** E holds a large minority share in 3.3M.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III, Fig. 4d
- **Would settle it:** correction of the sentence.
- **Summary:** A weight of 0.42 against 0.58 is not dominance.

### E-07: E process intrinsic and chain-length independent

**Claim (verbatim).** "This confirms that the E process represents an intrinsic, intra-chain sub-segmental motion (e.g., rotational and/or crankshaft motions of individual C–C bonds) that is insensitive to overall chain length" (Sec. V)

**Internal evidence.** Rests on E0 and Ed being similar (0.051–0.076, 0.022–0.028 eV) from a fit that does not regenerate the data (E-02). The amplitude changes: Λp0 is 0.49–1.68 MHz and ΦE 0.0015–0.92.

**Literature.** C-001 supports an intrachain single-bond assignment for the E process in high-cis PB from radical data, not from these parameters.

**Alternatives.** Similar numbers from similar starting values or constraints.

**Standard practice.** Uncertainties (P-3).

**Strongest reading.** Low-temperature νeff looks broadly similar across samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III; C-001
- **Would settle it:** the E-02 refit with uncertainties.
- **Summary:** Chain-length independence and mechanism rest on unreliable parameters.

### E-08: Distribution due to amorphous structure

**Claim (verbatim).** "the broad distribution of EE can be attributed to the amorphous nature of the low-cis PB which is common to all samples. This is in sharp contrast to the case of high-cis PB where no such distribution has been observed [6]" (Sec. V)

**Internal evidence.** No high-cis sample is analysed here with the same model.

**Literature.** Ref. [6] (C-001) fits two radical components of high-cis PB with single Arrhenius energies plus a power-law term. It uses a different probe state and analysis, and no test for an energy distribution was found in its main text.

**Alternatives.** The difference comes from the analysis (distribution fitted here, not there).

**Standard practice.** Same analysis on PBH-P as a control (P-5).

**Strongest reading.** Ref. [6] described its data without a distribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Sec. V
- **Would settle it:** PBH-P diamagnetic data analysed with Eqs. 6, 10 and 11.
- **Summary:** The contrast compares two different analyses.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: the JG statements were split into E-03 (enhanced response in short chains, Sec. VI wording) and E-04 (the abstract's multiple cooperative modes).
