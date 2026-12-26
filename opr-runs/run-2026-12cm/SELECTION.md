# How the list was made

- **Pool:** every arXiv paper with a cond-mat primary category first submitted from 2026-11-06 to 2026-12-26, pulled from the arXiv API on 2026-12-26. Papers whose primary category is another field and that are only cross-listed to cond-mat are not included.
- **Left out:** papers reviewed before (the `reviews` branch, `run-2026-12`, `run-2026-12s`) and every row of `run-2026-12sc`, reserves included.
- **First screen, by script:** counts of experimental and theoretical terms in the title and abstract. Papers with no experimental term and a theoretical one, and papers with one experimental term and two or more theoretical ones, were dropped unread.
- **Second screen, by Claude:** titles and part of the abstract, keeping papers that appear to report new measurements. Reviews, comments, theory, simulation and software papers were left out.
- **Order:** first submission date, newest first.

The first screen will have missed some experimental papers with sparse abstracts, so this is not every experimental paper in the period.
