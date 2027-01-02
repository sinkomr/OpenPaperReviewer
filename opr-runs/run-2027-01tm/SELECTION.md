# How the list was made

545 papers: T0001-T0500 are the batch (first submitted 2025-07-28 to 2026-12-29) and T0501-T0545 are reserves (back to 2025-06-21).

- **Pool:** every arXiv paper listed or cross-listed in cond-mat and first submitted from 2025-06-21 to 2026-12-31, pulled from the arXiv API on 2027-01-02 (43,201 papers). Unlike `run-2026-12cm`, papers whose primary category is another field are allowed.
- **Left out:** papers reviewed or attempted before: the `reviews` branch, `batch/already_reviewed.txt`, and every row of `run-2026-12`, `12s`, `12sc` and `12cm` that was started. Rows of those runs that never started are allowed in.
- **First screen, by script:** a topological-materials term in the title or abstract, and scores for experimental and theoretical wording.
- **Second screen, by Claude:** titles and abstract excerpts, with longer excerpts for unclear papers. No full paper was read.
- **Order:** first submission date, newest first.

## Where the line was drawn

"Experimental only" follows the last two batches. The line around "topological material" is Claude's. Michael can change either.

Kept, when the paper appears to report new measurements:

- topological insulators and crystalline insulators, including growth or optics papers on established families (Bi2Se3, Bi2Te3, MnBi2Te4, SnTe, alpha-Sn, HgTe)
- Dirac, Weyl, nodal-line and multifold semimetals
- magnetic topological materials and topological kagome magnets
- quantum anomalous and spin Hall states, Chern and fractional Chern insulators, including moire and rhombohedral graphene and MoTe2/WSe2
- topological superconductor candidates and Majorana devices
- transport driven by Berry curvature or quantum geometry in such materials; topological magnons

Left out:

- theory or calculation only, reviews, comments and replies
- photonic, acoustic, mechanical, circuit and cold-atom lattices
- papers only about skyrmions or other spin or polar textures
- ordinary fractional quantum Hall work in GaAs or graphene, and graphene without a topology question
- altermagnets with only a passing Berry-curvature mention, Kitaev spin liquids, cuprate Fermi arcs

Abstracts that never use a topological term are missed, and borderline calls were made from abstracts, so this is not every experimental paper in the period. November and December 2026 are thin because `run-2026-12cm` already covered much of them.
