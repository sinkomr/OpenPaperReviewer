# Phase 3: group A, fabrication and integration

### A-01: Al resonators on exposed SiC

**Claim (verbatim).** "This architecture is enabled by the selective removal of AlScN from designated regions of the chip, allowing aluminum superconducting microwave resonators to be fabricated directly on the SiC" (Abstract; Sec. II, Fig. 1)

**Internal evidence.** Fig. 1a gives the flow and Fig. 1b shows the chip with two retained squares; five of six resonators give data (Fig. 2a). No surface analysis (SEM cross-section, AFM, XPS) shows that the AlScN and AlN seed layer are fully gone, so the claim is read as functional: resonators were made on the etched surface.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-9.

**Strongest reading.** The etch flow yields a surface on which Al resonators reach Qi of 1e4 to 8e4.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. II, Fig. 1
- **Summary:** Working Al resonators were made on a chip with AlScN removed around retained squares.

### A-02: Retained AlScN keeps its function

**Claim (verbatim).** "preserving adjacent AlScN-on-SiC regions for phonon transduction" (Abstract; Sec. II)

**Internal evidence.** Fig. 1b shows that squares remain. No acoustic, piezoelectric or structural measurement of a retained region is reported. The delay lines are on a separate 14 by 11 mm chip (Sec. III, Fig. 3a), and the paper does not say that chip saw the SiO2/ICP/TMAH/HF sequence. Sec. II first says the squares are retained 'for future integration', but ends by saying the strategy 'preserves adjacent AlScN regions as functional piezoelectric elements'. Sec. I and III speak of the 'remaining' AlScN, without saying the delay-line chip was etched.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** The HF, plasma and TMAH steps could roughen or damage the retained film surface; nothing excludes it.

**Standard practice.** A process-compatibility claim is normally shown by measuring the device after the process (P-5, P-9).

**Strongest reading.** AlScN can be left in place where masked; that it still transduces and guides phonons with the measured loss has not been shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. II
- **Would settle it:** Fabricate IDT pairs on the retained squares of an etched chip and measure K^2 and loss.
- **Summary:** The retained squares are shown optically but never measured after processing.

### A-03: Compatibility demonstration

**Claim (verbatim).** "this first demonstration proves that the selective fabrication process of the AlScN-on-SiC is compatible with superconducting quantum circuits" (Sec. V)

**Internal evidence.** Five resonators on one etched chip work, with single-photon Qi from about 1.2e4 to 7.6e4; R4 on the etched chip does better than on either control chip (Fig. 2b). No Josephson junction or qubit is made, and the paper says it is an initial demonstration below silicon platforms (Sec. I, V). Sec. II states that resonators are used to assess the substrate for qubit circuits.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** Resonator loss tolerances are looser than those of qubits.

**Standard practice.** Checklist P-9.

**Strongest reading.** The etch process is compatible with making superconducting CPW circuits that operate at the single-photon level; qubit-grade loss is not claimed to be shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 2a, 2b; Sec. V
- **Summary:** Al resonators, the usual proxy circuit, work at single-photon level after the etch; qubits are untested.

### A-04: Same chip supports both

**Claim (verbatim).** "These results show that the same AlScN-on-SiC chip can simultaneously support high-Q superconducting resonators and long-lived surface phonons." (Sec. V)

**Internal evidence.** The resonator chip is Fig. 1b; the delay lines are on 'a 14 by 11 mm AlScN-on-SiC chip' (Sec. III, Fig. 3a). Delay lines up to L0 = 10000 um cannot lie on the sub-millimetre retained squares of Fig. 1b (size estimated from its 200 um scale bar). No chip carries both.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** The two processes may interfere (HF and plasma on the film; e-beam lithography and Al on the SiC).

**Standard practice.** Co-existence is shown by one die carrying both (P-10).

**Strongest reading.** The same film-on-substrate material system supports Al resonators (on etched chips) and low-loss SAW delay lines (on another chip).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III first paragraph; Fig. 1b; Fig. 3a
- **Would settle it:** One chip with both, processed in one run and measured after all steps.
- **Summary:** Resonators and delay lines were measured on different chips.

### A-05: Platform assessment

**Claim (verbatim).** "these results establish Al-on-SiC/AlScN-on-SiC as a promising monolithic platform for integrating superconducting microwave circuits with piezoelectric phononic components" (Abstract)

**Internal evidence.** Sections II and III show each half on the same material stack, with a selective etch demonstrated. No device couples them, no chip carries both (A-04), and the retained film is untested after processing (A-02). The claim is only 'promising'; the title says 'Towards' and Sec. V calls the work an initial demonstration and a 'starting point'.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-9.

**Strongest reading.** The two halves are individually encouraging and motivate an integration experiment, which is what 'promising platform' says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. II, III, V
- **Summary:** 'Promising' is borne out by the two halves; integration itself is judged in A-02 and A-04.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
