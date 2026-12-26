# Template: synthesis-outline

`06_synthesis.md` follows this outline. The header table and the headings "What the paper establishes" and "Citation verification" are checked by the validator, so keep their wording.

```markdown
# Review of "<paper title>"

| | |
|---|---|
| Paper | identifier and version |
| Notices on the paper | none found; or the correction or retraction, with its link; or "not checked" without web access |
| Review | standard or focused; date |
| Concerns given | the concerns verbatim, or "none (standard review)" |
| Method | OpenPaperReviewer <version> |
| Model | name (identifier); effort: <effort setting> |
| Tool | name and version |
| Citation verification | all, partial or none |
| Human check | what a person checked, or "none" |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

One paragraph: what the paper claims, what holds, what does not, and the single most important reason.

**In plain language.** Three or four sentences a non-specialist can follow.

## 2. What the paper establishes

The claims that stand, by id, and what they amount to. Include methods that were done well, described as what the paper shows, never as qualities of its authors such as honesty or care.

## 3. Main problems

### 3.1 Critical

#### I-1: Short title of the issue (B-02, B-05)

One subsection per issue, not per claim: claims that fail for the same reason go under one issue. Number the issues I-1, I-2, … across the whole section, and put the ids of every claim involved in the heading in parentheses. Each Critical or Major claim appears in exactly one issue heading; the validator checks this. An issue sits under the most severe of its claims. The body says what is wrong, the evidence (locations in the paper and verified sources), and what would resolve it.

A figure may go here when it shows the problem:

![What the image shows](figures/<name>.png)

*What to look at. From Fig. <number> of <first author> et al., <identifier>; <licence, if open>; <what was changed>.*

### 3.2 Major

#### I-2: Short title (C-04)

## 4. Minor and cosmetic points

A list.

## 5. Concerns raised at intake

Focused reviews only. Each concern verbatim, then what was found, including "nothing found".

## 6. References

What the deep-dives found: which references support their use, which do not, which could not be read.

## 7. Methods

The methods topics in brief, sound practice included.

## 8. What would settle the open questions

Experiments, analyses or disclosures, most decisive first. Mark the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: short text | established \| established in part \| not established \| contradicted |

A recommendation in a journal's terms (accept, revise, reject) appears here only if the user asked for one.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|

## Appendix C: Limits of this review

What could not be read, checked or accessed: missing supplementary material, references not reached (after which searches), references read only as a preprint where a finding rests on them, data not available, phases run without web access.
```
