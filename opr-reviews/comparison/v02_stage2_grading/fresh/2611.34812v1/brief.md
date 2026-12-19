You are matching findings across three independent reviews of the same physics paper. The reviews were produced by the same claim-by-claim review method run three times under different conditions. They are labelled A, B and C; you are not told which condition is which, and you should not try to guess.

Input: /tmp/claude-0/s/800968566322/scratchpad/ab/fgrade/2611.34812v1/bundle.json — JSON with every claim each review extracted: id, quoted text, location, tier, headline flag, verdict, severity (Critical / Major / Minor / Cosmetic / null) and a one-line summary.
The paper itself (for checking a disagreement, if needed): /tmp/claude-0/s/800968566322/scratchpad/ab/s2/papers/2611.34812v1/paper.txt
Read only these two files. Do not read anything else on the machine, do not run git, and do not use the web.

Task. Build a list of the distinct ISSUES that at least one review rated Major or Critical. An issue is an underlying problem with the paper (for example "the VRH fit gives T0 far below the fit window, so VRH is not shown"), not a claim id. Several claims in one review can belong to one issue, and one issue can appear under differently worded claims in different reviews.

For every such issue, and for each of A, B and C, record:
- "claims": the ids in that review that raise this same problem (empty list if none),
- "severity": the highest severity that review gave those claims ("Critical", "Major", "Minor", "Cosmetic" or "none"),
- "verdict": the verdict of the most severe of those claims, or null,
- "status": one of
  - "raised" — the review raises the same problem at Major or Critical,
  - "raised_lower" — the review covers the same problem but rates it Minor/Cosmetic or none (for example it marks the claim Supported with a caveat),
  - "absent" — the review has no claim that raises this problem (it may have extracted the claim and found no problem, or not extracted it at all; say which in "note").
- "note": one short phrase when status is not "raised".

Also per issue: "issue" (one sentence, specific: name the quantity, figure or argument), "kind" (one of: overclaim/interpretation, missing-control/alternative, numerical-inconsistency, missing-data/SI, statistics/replication, citation/prior-work, method/measurement-practice, other), "match_confidence" ("high", "medium", "low") for how sure you are that the claims you grouped are really the same problem, and "disagreement" — if the reviews conflict on the substance (one says a figure shows X, another says it shows not-X; or one rates Critical and another Supported), one or two sentences saying which reading the paper text supports, after checking the paper; otherwise null.

Matching rules: match on the problem, not on wording. Do not merge two different problems just because they concern the same figure. Do not split one problem because two reviews phrase it differently. When unsure, keep them separate and set match_confidence "low".

Output: write ONLY a JSON file to /tmp/claude-0/s/800968566322/scratchpad/ab/fgrade/2611.34812v1/match.json:
{"paper": "...", "issues": [ {"issue_id": "I1", "issue": "...", "kind": "...", "match_confidence": "...", "A": {...}, "B": {...}, "C": {...}, "disagreement": null}, ... ], "notes": "anything that limits the matching"}
Then check the file parses (python3 -c "import json;json.load(open('/tmp/claude-0/s/800968566322/scratchpad/ab/fgrade/2611.34812v1/match.json'))") and report back in under 80 words: number of issues and how many each review raised.
Work folder for anything temporary: /tmp/claude-0/s/800968566322/scratchpad/ab/fgrade/2611.34812v1/work/ (never /tmp). Do not run ps, find or ls outside /tmp/claude-0/s/800968566322/scratchpad/ab/fgrade/2611.34812v1.
