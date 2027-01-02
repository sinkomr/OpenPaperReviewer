# Group G: Runtime, significance and citations

### G-01: Both qubit types within one hour

**Claim (verbatim).** "we demonstrate the autonomous tune-up of both singlet–triplet and Loss–DiVincenzo spin qubits in one tile of QARPET within 1 hour." (Introduction, p. 3; Discussion, p. 10)

**Internal evidence.** Fig. 1d, described as the runtime for stages 1-8, ends at 70 min (segment boundaries 0, 6, 7, 22, 23, 25, 45, 50, 70). Stages 1-7 end at 50 min; stage 8 ('Rabi Driving / Optimisation', Fig. 1b) takes 50-70 min. p. 9 places the first Rabi drive at the conclusion of the Larmor stage and says the optimiser is launched manually 'after the otherwise fully autonomous spin qubit tune-up'. The optimiser's time scale, ∼20 minutes (p. 10), equals the length of the last segment.

**Literature.** Not needed.

**Alternatives.** The first Rabi traces could belong to the stage-8 segment, as Fig. 1b suggests; they would then have to take more than 10 minutes from 50 min to break the one-hour bound, which nothing in the paper indicates.

**Standard practice.** A runtime with a stated start and end event (P-6).

**Strongest reading.** The autonomous tune-up of both qubit types, excluding the manually launched optimiser, fits within one hour (about 50 min to Larmor detection). The Fig. 1d caption should say what the last segment contains.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; p. 9; p. 10
- **Would settle it:** Timestamps of the first Rabi trace and a statement of what the stage-8 segment contains.
- **Summary:** The autonomous part ends near 50 min; the 70 min total appears to include the manual optimiser.

### G-02: Tools toward high-throughput characterisation

**Claim (verbatim).** "In demonstrating this, we establish the machine learning tools toward high-throughput spin qubit characterisation, providing a route to the accelerated development of quantum computing platforms." (Abstract, p. 1)

**Internal evidence.** The wording is 'tools toward' and 'a route'. p. 10 says validation across many tiles is the next step. A working single-tile sequence supports that wording; it says nothing about yield or throughput across tiles.

**Literature.** Refs. [40] [C-002] and [41] [C-001] report repeated autonomous tuning, so a route of this kind is plausible.

**Alternatives.** Tile-to-tile variation could defeat the pipeline; this is disclosed as open.

**Standard practice.** Multi-tile success rate would be needed for a throughput claim.

**Strongest reading.** As worded.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Summary:** Hedged wording matched by a single-tile demonstration.

### G-03: Round-the-clock operation without supervision

**Claim (verbatim).** "it eliminates the need for human supervision, allowing tune-ups to be executed back-to-back and around the clock, facilitating faster characterisation." (Discussion, p. 10)

**Internal evidence.** One run on one tile is shown, with no repeat, success rate or second tile, and fallbacks untested (A-03). Back-to-back operation is not attempted. p. 10-11 name multi-tile validation as the next step.

**Literature.** Ref. [41] [C-001] reports 10 successes in 13 runs; Ref. [40] [C-002] a continuous run over many transitions. These are what such a statement rests on elsewhere.

**Alternatives.** The shown run may be a favourable one.

**Standard practice.** Repeated runs with success rate (P-9).

**Strongest reading.** One tune-up ran without supervision once started; that runs can follow one another around the clock is a prospect, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10-11; C-001
- **Would settle it:** Back-to-back runs over several tiles, reporting successes, failures and fallbacks.
- **Summary:** One unsupervised run is shown; repeated unattended operation is a prospect the paper has yet to test.

### G-04: One loop replaces manual coordination

**Check.** The shown run passes between stages without intervention; Ref. [41] had done this end to end in another device, which the paper cites elsewhere.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The integration is shown.

### G-05: QARPET gives statistical access

**Check.** Ref. [49] [C-003] reports 23 × 23 tiles of 1 µm footprint with statistics over 40 tiles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source supports it.

### G-06: Latin-hypercube PSB search

**Check.** The preprint of Ref. [40] [C-002] describes this search and finds blockade at 12 transitions; the printed DOI did not resolve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Preprint supports it.

### G-07: Module used in sweet-spot study

**Claim (verbatim).** "The use of this module has been central in systematically studying decoherence sweet spots as a function of magnetic field orientation [69]." (p. 10)

**Internal evidence.** Only the citation is offered.

**Literature.** The text of Ref. [69] v1 [C-004] studies sweet spots on a QARPET tile but does not mention a swarm optimiser, particles or ANITA; a search of its extracted text for these terms found nothing. Text inside figures was not searched.

**Alternatives.** The module may have been used without being reported there, or a later version may say so.

**Standard practice.** The cited work should report the use.

**Strongest reading.** Ref. [69] reports a related study on the same kind of device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A methods statement in Ref. [69].
- **Summary:** The cited preprint does not report using the module.

## Group G summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
