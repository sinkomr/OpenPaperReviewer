# Group A: Platform

### A-01: Platform for reliable automation and quantitative recording

**Claim (verbatim).** "we constructed a simple, easy-to-deploy automated experimentation platform that focuses not on full autonomy but on the reliable automation and quantitative recording of experimental processes." (Abstract; Sec. 5)

**Internal evidence.** Figs. 5, 8 and 9 show that the rig was built and made ZIF-8 with a set dispensing speed. Dispensed mass is the only logged quantity reported (B-01). No sensor trace, image log, run record, failure count, setup time or cost appears.

**Literature.** Comparable automated ZIF-8 work is cited [21]; it was not opened [C-006].

**Alternatives.** Successful completion of the reported syntheses is compatible with frequent operator intervention; nothing in the paper says either way.

**Standard practice.** A platform paper normally reports success rate and an example data record (P-1, P-17). Both are needed for "reliable" and "recording"; cost and build time are needed for "easy-to-deploy".

**Strongest reading.** A rig assembled from commercial instruments and printed fixtures dispensed two solutions at numerically chosen speed settings and weighed them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 2, 3; Figs. 1-5
- **Would settle it:** A published log of one complete run, a count of attempted and failed runs, and build time and cost.
- **Summary:** A working two-pipette mixing rig is shown; reliability, ease of deployment and the recording of process data are not measured or displayed.

### A-02: AI agent generates control code

**Claim (verbatim).** "it automatically generates device control code according to the experimental objective (Figure 1(a))." (Sec. 2.1, p. 3)

**Internal evidence.** Fig. 1 shows a request and four workflow blocks. It shows no generated device code, and the request is not the synthesis protocol.

**Literature.** LLM code generation for instruments is cited as background [23-26]; none shows this agent.

**Alternatives.** The synthesis runs could have used presets edited by hand; the text does not say how the code used for Figs. 8 and 9 was produced or reviewed beyond a general statement (p. 13).

**Standard practice.** Performance of a generator is shown by counting correct outputs (P-2). Needed for a claim of capability.

**Strongest reading.** An agent turns a natural-language request into a JSON workflow that a user can inspect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; Fig. 1
- **Would settle it:** Generation success and error rates over a set of requests, including the mixing protocol used.
- **Summary:** A screenshot shows a two-robot workflow from a sentence; no code, test set or error rate is shown.

### A-03: JSON constraint suppresses variability

**Claim (verbatim).** "Constraining the output of the LLM to a structured JSON format suppresses variability in generation and enables programmatic validation before execution [27]." (Sec. 2.1, p. 3)

**Internal evidence.** No test in the paper.

**Literature.** Willard and Louf describe guided generation that guarantees the structure of generated text [C-001, abstract]. That supports programmatic validation. It does not say that two generations give the same parameters.

**Alternatives.** A schema-valid workflow can still differ in order or values between calls.

**Standard practice.** Not a core experimental claim.

**Strongest reading.** A JSON schema lets software check the form of a workflow before it runs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; C-001
- **Would settle it:** Repeated generation from one request, with the fraction of differing workflows.
- **Summary:** The cited work guarantees output structure; its abstract does not report reduced run-to-run variability.

### A-04: Voice input

**Check.** Fig. 2 shows the microphone control and a "Transcribing..." state. Accuracy is not claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The interface with a transcription step is shown.

### A-05: Sensor data are logged

**Claim (verbatim).** "The environmental and motion data obtained from these sensors are recorded as time-series data with timestamps, which facilitates their association with each experimental operation and subsequent analysis." (Sec. 2.3, p. 4)

**Internal evidence.** Fig. 3a shows the module on an arm. No temperature, humidity, acceleration, gyro or magnetometer data are shown.

**Literature.** None needed.

**Alternatives.** Hardware may be fitted without being logged in the synthesis runs.

**Standard practice.** Show an example record (P-1, P-10).

**Strongest reading.** Sensors able to measure these quantities are mounted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Fig. 3a
- **Would settle it:** One time series aligned with the robot operations of a run.
- **Summary:** The sensor hardware is shown, but no recorded trace appears anywhere.

### A-06: YOLOv8 detection recorded

**Claim (verbatim).** "the robot arms and electric pipettes are detected by YOLOv8 [28] fine-tuned on images of these devices, and the state of the experiment is recorded as image data (Figure 3(b))." (Sec. 2.3)

**Internal evidence.** Fig. 3b shows one box, "rbtarm1 0.98". No pipette is labelled; no training set size or precision is given.

**Literature.** [28] is a review of the YOLO family, not a test of this model.

**Alternatives.** A single confident frame may not represent occluded poses.

**Standard practice.** Report training and test sizes and accuracy (P-9).

**Strongest reading.** A fine-tuned detector can find an arm in the camera view.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Detection metrics on held-out frames and a pipette detection example.
- **Summary:** One frame shows one arm detected; pipette detection and accuracy are not shown.

### A-07: Hot plates to 400 degrees C

**Claim (verbatim).** "The temperature of the hot-plate stirrers can be set from room temperature to 400 ◦ C." (Sec. 2.5, p. 6)

**Internal evidence.** Asserted. The synthesis used 40 °C, so no result depends on it.

**Literature.** A web search returned IKA RET control-visc datasheet listings giving a maximum of 340 °C. None of the pages could be opened, so this stays unverified [C-008].

**Alternatives.** A different hot-plate variant than the one named.

**Standard practice.** Specifications should match the datasheet (P-16).

**Strongest reading.** The hot plates cover the 40 °C used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** The IKA datasheet for RET control-visc; correct the number if it reads 340 °C.
- **Summary:** Search results for the maker datasheet give 340 C for this model, but no datasheet was opened.

### A-08: Dedicated pipettes prevent cross-contamination

**Claim (verbatim).** "One robot arm and one electric pipette are assigned to each of solutions 1 and 2, which prevents cross-contamination between the solutions." (Sec. 2.5, p. 6)

**Internal evidence.** Fig. 7: solution 1 goes into the container first, then solution 2 into the same container. Tip 2 is reused. Splash or contact could carry Zn-containing liquid back to the ligand flask. Tip height is not stated.

**Literature.** None needed.

**Alternatives.** Carry-over into flask 2 would seed or deplete it progressively; run order 1 to 9 in Fig. 8 shows no evident monotonic drift.

**Standard practice.** State tip height and test carry-over (P-8). Optional for the present results.

**Strongest reading.** The two stock solutions never share a pipette; contamination through the receiving vial is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. 2.5, 3.1; Fig. 7
- **Would settle it:** Tip height during the second dispense, or a blank check of flask 2 after many cycles.
- **Summary:** Separate pipettes remove direct sharing, but tip 2 delivers into a vial already holding solution 1.

### A-09: Lower barriers for users

**Claim (verbatim).** "The platform lowers the programming barrier through the automatic generation of control code by an AI agent, and the CAD-design barrier by sharing a design bank" (Sec. 1, p. 2)

**Internal evidence.** Asserted. No user study. The design bank is said to be in the repository, which was not opened.

**Literature.** [19] discusses the programming barrier; not opened.

**Alternatives.** Printed parts and generated code may still need expert adjustment.

**Standard practice.** User or replication evidence.

**Strongest reading.** Three printed holders are illustrated (Fig. 4).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Secs. 1, 2.4
- **Would settle it:** A second laboratory building the rig from the repository, with time and skill recorded.
- **Summary:** Depends on repository contents and user experience, neither of which was available.

### A-10: Code and CAD are public

**Claim (verbatim).** "All control code, CAD models, and documentation are made publicly available" (Abstract; Data and code availability)

**Internal evidence.** A repository address is printed (p. 13). Attaching it was not permitted in this run, so its contents were not seen. This is a limit of the review, not a finding against the paper.

**Literature.** None needed.

**Alternatives.** None assessed.

**Standard practice.** Data as well as code should be deposited (P-1, P-2); the statement lists no raw data.

**Strongest reading.** The paper gives a specific repository address.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 13
- **Would settle it:** Open the repository and check for control code, CAD files and documentation.
- **Summary:** The repository named in the paper was not opened in this run.

## Group A summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05
- Registry changes made in this phase: none
