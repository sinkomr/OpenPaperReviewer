# Phase 3: Group F, Significance and citations

### F-01: Highest Q for a discrete network

**Claim (verbatim).** "the highest Q reported, to our knowledge, for a macroscale discrete-element network" (Abstract)

**Literature.** The paper compares only with Q-enhanced LC filters (102-103, ref. [40]) and material resonators. A few web searches here found no higher measured value for a discrete-element network; this is not a survey. 

**Internal evidence.** The value compared is D-01, which the data constrain to order 1e5.

**Strongest reading.** To the authors' knowledge, no higher fitted driven-response Q has been reported for such a network; the comparison holds for a Q of order 1e5, not for the figure 3.2e5 as a measured value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 5c
- **Would settle it:** A tabulated survey of prior active-circuit Q values with their definitions.
- **Summary:** No higher value was found by a brief search, but no survey is given and the number itself is poorly constrained.

### F-02: Prior limit of Q-enhanced filters

**Check.** **Literature.** [C-001], abstract only (no open copy found): the paper presents "design techniques and performance bounds" for Q-enhanced LC filters, and its fourth-order 200 MHz CMOS prototype "operates at a selectivity Q of 100". Whether the bounds give a limit of 10² to 10³ cannot be told without the full text. A 1996 source also cannot by itself show what holds "so far".

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** Read the full text of [40]; cite recent measured Q values or a review.
- **Summary:** The one source, from 1996, was readable only as an abstract: one prototype at Q = 100, with performance bounds not stated there.

### F-03: Source of the dominant disorder

**Check.** **Literature.** [C-002] Sun and Eckardt, full text: Floquet heating of bosons in optical lattices, nothing on active circuit elements. [C-003], [C-004], abstracts: noise-assisted sensing and loss-noise effects in resonators; neither states that active elements dominate. The statement is plausible, but the citations do not carry it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Cite circuit-noise measurements, or measure the converters.
- **Summary:** [101] is about heating in shaken optical lattices; the abstracts of [99] and [100] do not say this.

### F-04: Universality and GHz route

**Claim (verbatim).** "The mechanism applies to electrical, acoustic, mechanical and photonic networks alike and offers a route towards integrated ultrahigh-Q resonators operating at GHz and higher frequencies." (Abstract)

**Internal evidence.** Eq. (9) holds for coupled-resonator models with this structure. No acoustic, mechanical or photonic calculation with their noise is given. The Outlook says the GHz extension "remains to be demonstrated", which limits that part.

**Alternatives.** In other platforms gain noise sits on many sites and reactive noise is large, the cases where the advantage is lost (B-04).

**Strongest reading.** The linear-model structure can be written for other platforms; performance there is conjecture.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.14, Outlook; S11.5
- **Would settle it:** A platform-specific model with measured noise sources, or a demonstration.
- **Summary:** The eigenvalue condition is generic; no other platform or GHz case is analysed quantitatively or shown.

### F-05: Design rather than material or environment

**Claim (verbatim).** "This makes ultrahigh-Q resonances a matter of network band structure design rather than material perfection or environmental control" (Abstract)

**Internal evidence.** The sharp line needs ferrite and magnet trimming, preselected parts, and a single setting: a 10 mV change in drive or 0.2 nF in κ returns Q to 1e3 (Fig. 5d,e). That is tight environmental and parameter control. The band-structure part depends on E-01, which is not established.

**Strongest reading (the part that stands).** Lossy components plus finely tuned gain gave a high driven-response Q without low-loss materials; the introduction (p.2) itself notes that gain can in principle raise Q without limit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Fig. 5d,e; Methods p.19; p.13
- **Would settle it:** Show the high Q held over temperature and time without retuning, against the control circuits.
- **Summary:** Lossy parts did give a sharp driven line, but the result needs nodes trimmed to 0.05% and settles in a window of order 10 mV in drive; band-structure causation is not shown.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
