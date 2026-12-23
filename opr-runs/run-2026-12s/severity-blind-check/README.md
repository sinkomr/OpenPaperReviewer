# Blind severity check

`blind_sheet.md` holds the 14 findings that both claude-sonnet-5-6 (medium) reviews rated Critical and claude-opus-5-5 (high) rated Major, for a physicist to score without seeing who rated what. Score 3 corresponds to Critical, 2 to Major, 1 to Minor. `key.tsv` maps the items to the reviews: do not open it, or `../opus55-high-sample10/critical_matches.tsv`, before scoring.

Limits: the scorer knows that the reviewers split on every item, which way they split, and that there are no control items. The objections are neutral summaries written by an AI that knew the ratings.
