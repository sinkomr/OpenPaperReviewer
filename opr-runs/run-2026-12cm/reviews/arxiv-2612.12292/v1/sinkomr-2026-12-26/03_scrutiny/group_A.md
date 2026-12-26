# Scrutiny, group A: Platform and data pipeline

### A-01: Hardware platform

**Check.** Fig. 1b photographs the assembly, Methods names the furnace, controllers, objectives and camera, and Figs. 2-5 show temperature logs, video and spectra from it. The word 'agentic' is judged separately (A-02, A-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; Methods
- **Summary:** Hardware is shown and described; the data in Figs. 2-5 were evidently taken with it.

### A-02: Shared human and agent interfaces

**Claim (verbatim).** "Shared graphical and programmatic interfaces provide human operators and AI agents with access to instrumentation functions and experimental data" (Abstract)

**Internal evidence.** Fig. 1c draws a GUI and an MCP server over the same device functions, and p. 7 describes it. No tool list, call log or agent-run record is printed. Note S1 is an agent session on already-recorded video (frame extraction and segmentation), not instrument control. Supplemental Video 2, which is cited as the demonstration, is not in the arXiv record.

**Literature.** Ref. 23 is a protocol web page; it was not opened and nothing here depends on it.

**Alternatives.** The agent may have been used only for offline analysis; nothing in the printed material excludes that for the runs reported.

**Standard practice.** A printed list of exposed tools with one logged agent-driven run would be normal (P-2). The repository may contain this; it was not opened in this run.

**Strongest reading.** The paper describes such an interface in a schematic and text, and shows an agent doing post-run analysis.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; Data and Code Availability
- **Would settle it:** Supplemental Video 2 or a timestamped MCP tool-call log of an agent-driven run, with the tool definitions.
- **Summary:** The evidence for agent access to the instrument is a schematic, a video that is not available and code not opened.

### A-03: Synchronised records

**Check.** Fig. 2c shows scheduled and measured Zone 1, Zone 2 and Ar traces with the video window, and p. 9 describes a common clock. For Raman, spectra are indexed by substrate temperature (Fig. 5); no time-stamped Raman log is shown, which is a note and does not change the verdict. Fig. S2, by contrast, looks like the programmed profile rather than the measured log (idealised straight ramps and smooth cooling); it is not labelled either way.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; p. 9
- **Summary:** Scheduled and measured traces are logged with video time stamps; the Raman record is tied to temperature steps.

### A-04: Logged variables

**Check.** Fig. 2c shows dashed scheduled and solid actual traces that differ on cooling, as measured data would.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Fig. 2c shows setpoint and actual traces.

### A-05: HDF5 packaging

**Check.** Fig. 2d names the input files and the archive. No archive is supplied, so this rests on the description.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Described with a file-level schematic.

### A-06: Autofocus

**Check.** Fig. S1 shows stepwise objective motion of about 3000 counts that follows the heating and cooling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Fig. S1 shows the recorded focus position moving during growth.

### A-07: Agent operating the reactor

**Claim (verbatim).** "Supplemental Video 2 shows an example of agentic CVD operation, demonstrating how the agent interprets user requests, reads prior data, runs the system, monitors progress, catches errors" (p. 9)

**Internal evidence.** None of the three workflows has an agent controlling a growth: segmentation and clustering are applied to a finished recording, and the Raman study is stated to be entirely human driven (p. 18). The capability rests on Video 2.

**Literature.** None cited.

**Alternatives.** Not applicable to an unseen video.

**Standard practice.** A printed log of the request, tool calls, sensor readbacks and any error handled would let a reader check it without the video.

**Strongest reading.** Unknown from the material supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Video 2 with the corresponding tool-call log.
- **Summary:** The only cited demonstration of an agent running a growth is a video that is not available.

### A-08: Robotic placement

**Check.** Fig. 1b shows the arm. No positioning repeatability is given and Video 1 is not available. The body text presents sample exchange as a pathway to future autonomy, while the introduction lists 'robotic sample exchange' as integrated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** A measured placement repeatability or Video 1.
- **Summary:** The arm is pictured; its repeatability is only in a video that is not available.

### A-09: Reproducible execution

**Claim (verbatim).** "This architecture supports reproducible execution of predefined workflows and flexible, expert-directed investigations" (Conclusion)

**Internal evidence.** One growth (Figs. 3-4) and one hot-stage experiment (Fig. 5) are shown. p. 18 says future data are needed to 'test repeatability'.

**Literature.** None cited.

**Alternatives.** Logged recipes make repetition possible; they do not show that outcomes repeat.

**Standard practice.** Repeat runs of one recipe with the spread of the logged temperatures and of coverage (P-12).

**Strongest reading.** The architecture records what is needed to attempt a reproduction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 18
- **Would settle it:** Three or more runs of one recipe with the spread in coverage and transition time.
- **Summary:** No repeated run is shown, and the paper says repeatability is still to be tested.

### A-10: Data availability

**Check.** The arXiv landing page lists no ancillary files. No numerical spectra, coverage table or logs are supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 23
- **Would settle it:** A data deposit with the video, process log, masks, per-frame metrics and raw spectra.
- **Summary:** No videos are in the arXiv record, and videos would not contain the spectra or masks.

### A-11: Dwell time

**Claim (verbatim).** "The target temperatures were held for 2 min" (Methods, p. 21)

**Internal evidence.** In Fig. S2 both zones are flat from about 962 s to 1027 s (65 ± 5 s, read at about 0.39 px per s on the 944 px image). Note S1 (message 207) likewise says the setpoint changes after 1024 s. The 2 min of Methods disagrees, unless Fig. S2 is not the profile of this run, although its caption says it is.

**Literature.** Not applicable.

**Alternatives.** Fig. S2 may be a schematic; it is not labelled as one.

**Standard practice.** Methods and logged profile agree (P-10).

**Strongest reading.** The run of Figs. 3-4 held for about 1 min.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2; Fig. 4 caption
- **Would settle it:** The logged temperature file of this run.
- **Summary:** Fig. S2 shows a plateau of about 65 s, not 120 s.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
