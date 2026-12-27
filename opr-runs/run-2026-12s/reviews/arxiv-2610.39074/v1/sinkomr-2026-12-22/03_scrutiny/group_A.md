# Group A: System and trial design

### A-01: Corpus contents

**Check.** Methods give the contents and size of the corpus. The corpus itself sits in the deposit, which was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods, Corpus
- **Summary:** The corpus is described in concrete terms (29 recipes, 24 examples, 13 papers, tools).

### A-02: Freeze date

**Claim (verbatim).** "The corpus, the templates for the brief and device card, and the agent prompts were frozen under a git tag on 19 August 2026, before the first trial session." (Methods, Blinded trial protocol)

**Internal evidence.** Methods say the tag was made on 19 August, before the first trial session. Table S2 gives 18 August as the start of the device 1 trial session (21 August for device 2). Table S1 says the device 1 session ran on commit d8e1337, "the corpus frozen for the trial".

**Literature.** None needed; this is a comparison of two dates in the paper.

**Alternatives.** A mistyped date in either place; a time-zone convention; or a commit fixed before the session and tagged afterwards. The paper excludes none of these.

**Standard practice.** A pre-specification claim should have dates that agree (P-14).

**Strongest reading.** The corpus commit used on device 1 is recorded and is described as the frozen one, so the content was probably fixed at session start. The dates as printed cannot both be right if 'before' is meant strictly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 12; Table S2 p. 22
- **Would settle it:** The tag's commit and timestamp, and the device 1 session's first transcript timestamp.
- **Summary:** Table S2 dates the device 1 trial session 18 August, one day before the stated freeze tag.

### A-03: Sealing of the expert's conclusions

**Claim (verbatim).** "the expert’s conclusion was sealed before each session and withheld from both HERA and its operator" (Sec. III; Methods)

**Internal evidence.** The expert sent hashes of the conclusion and Raman record before each session; the operator committed them; the conclusion was opened only after the agent's conclusion was committed. Briefs and cards were searched for words revealing a benchmark.

**Literature.** No outside source bears on this.

**Alternatives.** Leakage through the device card (the expert supplied the facts it was built from) or through prior knowledge that both flakes started rhombohedral and tend to relax. The paper does not say what the card said about flake history.

**Standard practice.** Sealed hashes with published documents are good practice (P-7). The hashes and sealed files were not checked here.

**Strongest reading.** The conclusions were sealed and withheld, as described.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods, Blinded trial protocol
- **Summary:** The hashing and commit procedure is described step by step and supports the blinding as stated.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
