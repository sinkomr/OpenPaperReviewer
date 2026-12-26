# Phase 3: Group D, model and mechanism

### D-01: Kinetic model as written

**Claim (verbatim).** "we fit the trion dynamics using a model that considers the superposition of negative PA and positive PB signals, each described by an exponential rise followed by a bi-exponential decay" (Results, p. 10; Eq. 1, 2)

**Internal evidence.** Eq. 2 multiplies the decay by (1 + exp(-t/τR)), which starts at 2 and falls to 1: it describes an extra fast decay, not a rise. Eq. 1 subtracts f_PA while Fig. 3d reports negative PA amplitudes, so as written the PA term would come out positive. The plotted curves (Fig. 2g-i) do rise and have negative PA, so the code presumably used 1 - exp(-t/τR) and one sign only.

**Literature.** Not a citation claim.

**Alternatives.** A typographical error is the likely explanation; the paper does not allow this to be confirmed.

**Standard practice.** The fitted τR values, IRF, fit range and constraints are not reported (P-6).

**Strongest reading.** A rise plus bi-exponential decay model for each sign was fitted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Eq. 2, Fig. 3d
- **Would settle it:** The corrected equations and the fitting code.
- **Summary:** The printed formula has no rise and, with the plotted amplitudes, the wrong sign for the PA term.

### D-02: Two opposite-sign contributions coexist and set the net signal

**Claim (verbatim).** "Our results indicate that both mechanisms occur simultaneously, with the overall trion signal appearing as negative PA or positive PB depending on which mechanism dominates at a given doping level." (Results, p. 10; Abstract; Conclusion)

**Internal evidence.** The 1 V and 2 V WSe2 traces and the WS2 series are explained by adding a prompt positive, gate-dependent signal to the induced absorption. The WS2 difference traces (C-04) support this without fitting: what the gate adds is positive and prompt, so a late net rise comes from partial cancellation.

**Literature.** The paper's ref. 18 concerns trion signals in transient absorption of 2D semiconductors [C-010, unverified]; it was not read and the verdict does not rest on it.

**Alternatives.** The positive part may be a blue shift of the resident-trion line rather than bleaching alone; the paper allows "bleach/shift". A genuinely slow formation component is not excluded (E-05).

**Standard practice.** A two-dimensional decomposition of bleach, shift and broadening over energy would test the separation (P-11).

**Strongest reading.** A prompt gate-induced positive signal and a photoinduced absorption overlap at the trion energy, and their balance changes with doping.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g-i, Fig. 3c
- **Summary:** Model-free differences show the gate adds a prompt positive signal over the induced absorption.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
