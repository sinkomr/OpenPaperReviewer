# Phase 3: Group A

### A-01: characterization bottleneck

**Check.** Cited to four works. The abstract of [7] (C-008) frames the gap as computational screening versus experimental realization, and [9] (C-017) reports a self-driving synthesis and optimization loop; neither abstract compares synthesis and characterization rates. [8] and [10] were not read for this. [7] also carries an author correction (C-009) about compound identification and novelty. The sentence gives no rate, material class or comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; §1; C-008; C-017
- **Would settle it:** a cited measurement of synthesis and characterization throughput in named self-driving laboratories
- **Summary:** no synthesis-versus-characterization rate is shown or located in a source

### A-02: one manufacturer per implementation

**Check.** Read in context (agentic platforms) the point about per-framework protection is plausible. As a statement about each implementation it is too broad: Instamatic, which the paper cites as providing instrument abstraction [13,14], lists bindings for both JEOL and FEI microscopes (C-001). The strongest reading: the recent agentic platforms named are built around one vendor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: §1, p.2
- **Would settle it:** restrict the sentence to the agentic platforms compared
- **Summary:** cross-vendor control libraries exist, including one the paper cites

### A-03: open models trail by a few months

**Check.** [29] (C-002) says open-weight models lag closed ones by less than, or approximately, one year. [28] (C-013) was unreachable. 'Open-weight' is what the source measures, not 'open-source'. Nothing else in the paper depends on the number.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** state the figure and source it is taken from
- **Summary:** one cited source gives about a year, not a few months

### A-04: post-hoc converters need ELN input

**Check.** The pynxtools-em package description says an ELN file may be needed to supply missing values for validation (C-003). That supports the narrow point; how often, and for which vendor formats, is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** converter documentation says ELN values may be needed

### A-05: description of ADAM

**Check.** The preprint abstract (C-006) reports a multi-agent framework with a validated instrument tool registry and human oversight. The MCP server and the hallucination-limiting role are not in the abstract; the full text was not reachable. Attribution: the text says 'Borch et al.', the record lists Spurgeon first, Borch second.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** the full text of reference 25
- **Summary:** abstract supports the multi-agent design only; full text not read

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
