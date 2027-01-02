# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-011 (11 sources). C-008 is abstract only (Crossref record fetched again in this phase). The others were checked against the arXiv versions downloaded for the review, not the published versions.

Record lookup: 8 match. C-002, C-005 and C-011 differ only in year, because the lookup returns the arXiv year and the reference gives the journal year; first author and title agree. The journal volume and page of those three were not looked up separately.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 | [1-(1-eta)x]^(k+1); 0.918 | same; 0.9183 | sum over j of C(j,k) eta^k (1-eta)^(j-k) (1-x) x^j, divided into (1-x) x^k eta^k | yes; limit 1 as x to 0 with loss only; 0 if p(k given j<k) > 0 |
| D-06 | P(16) = 0.0149 | 0.01489 | C(32,16)/4^16 x (64/66)^16 x sqrt(2/66) | yes |
| F-10 open triangles | 0.910, 0.823, 0.733 | 0.9099, 0.8231, 0.7326 | 0.91^k x (1 - pmisidentified, Table IV); markers checked on Fig. 7 | yes |
| F-10 like for like | 0.13 and 2.1 points | 0.13; 2.10 | 0.91^k x difference of Table I (EMG) and Table IV | yes; k = 3 not tabulated for Table I in the text read |
| F-10 TES | 4.7 / 1.5; 7.9 / 7.7 | same | 0.989-0.942; 1.61-0.10; 0.840-0.761; 0.99^16 x (0.1036-0.0127) | yes |
| B-02 | F1 about 0.974; Pexp(1,1) about 0.957 | 0.9741; 0.957 | 0.99 x 0.9839; 0.942/0.9839 | yes |
| F-01 | 0.773 to 0.938 | same | 0.984^16, 0.996^16 | yes, but it is the ceiling, not the measured curve (corrected) |
| F-06 | 0.75 %, 72.4 % | 0.75 %, 72.4 % | product of (1 - i/32), i < 16, times 0.98^16 | yes |
| E-02 | 0.984; 99.94 % | 0.98411; 0.999372 | 0.999^16; 0.99^(1/16) | yes |
| C-04 | above 95 % at 0.4 eV or better | 0.954 at n = 16 | Figs. 3b and 5 viewed at 300 dpi | yes |
| D-03 | finite tau from n+1 | partly | sign of the x^2 coefficient; the point of emptying depends on both neighbours | wording corrected |
| Source quotations | Schapeler Tables I, II, IV; Ding 87.4, 73.4, 40.5; Jodoi 99.0 +/- 0.60 % | same | read in the sources | yes |

## 3. Quotations

All 37 claim texts were matched against the paper text: 28 exact, 3 as words only (C-02, D-03, E-01), 6 not found by the script (A-03, D-05, F-03, F-11, F-12, F-13). The six were compared by eye with the extracted text and differ only by hyphenation, equation layout or symbols. The words-only three are not Critical or Major after this phase; D-03 was read on pp. 13-14.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks with build_claims.py; synthesis tables were edited to match. The script's rule check rejected an intermediate state (F-10 Contradicted but Major); the verdict was settled as Partially Supported (section 5).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Critical) | "Probability of correctly heralding a given photon number" means P(report k given k), which Eq. (7) defines openly; the arXiv listing abstract says "identifying" | now in the block | kept Critical: pp. 3, 9 and 13 use it as heralded-state quality | - |
| F-10 (Critical) | The open points are declared as calculated (p. 22); rejection does lower misidentification for both detectors (p. 21) | partly | verdict Contradicted to Partially Supported; severity Critical to Major | p. 21: 0.14 to 0.01 % (source), 1.61 to 0.10 % and 10.36 to 1.27 % (TES); the narrower claim survives |
| B-02 | p. 7 says Pexp includes small label errors | now in the block | none: 3 points is twice the resolution term | - |
| B-04 | Equality meant for an ideal source | yes | none | - |
| D-05 | C_n is defined as conditional on input n | yes | none: p. 13 calls it what an application receives | - |
| D-03 | The bound exists and the lower half of the region does vanish | no | answered in block; severity Major to Minor | p. 16: improvement bounded by an optimum tau*; only the stated reason is wrong |
| D-06 | No result uses Eq. (13) | no | severity Major to Minor | Fig. 5, p. 15, plots yield only; no rate is quoted |
| C-04 | The range dependence is plotted | partly | severity Major to Minor | Fig. 3b p. 11 and Fig. 6 p. 18 show it; the case for a reject option survives at poorer resolution |
| F-01 | Values come from the authors' analysis; eta does not enter the measured curve directly | partly | answered: eta sentence restricted to ceiling and open markers | - |
| F-06 | Even unlimited pixels at 98 % stay below the TES; 0.75 % is disclosed (p. 22) | now in the block | none: the Conclusion still names efficiency alone | - |
| F-08 | p. 20 says partial and not shown at high numbers | now in the block | none: the Conclusion drops "partial" and gives no yield | - |
| F-13 | MSPD leads at k = 1 and only the TES reaches k = 16 | yes | none | - |
| A-03 | The paper cites Morais et al. and calls itself a generalisation (p. 3) | now in the block | none | - |
| G-01 | The exact composition of Eq. (6) is new | yes | none: the priority wording still overlooks Humphreys et al. (model, loss weights, TES against time-multiplexed, post-selection confirmed in the text) | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Gaps are mostly a change of baseline" was false for the TES at high k | restated by detector and k; like-for-like gains and the source's eta uncertainty added | group_F, synthesis, methods | F-10 | yes: Partially Supported, Major |
| 2 | "Region vanishes because of n+1" overstated | restated: finiteness from n+1, position from both | group_D, synthesis | D-03 | severity only |
| 3 | eta uncertainty said to outweigh the measured resolution effect | restricted to the ceiling and open markers | group_F, synthesis | F-01 | no |
| 4 | Severity of D-06 and C-04 above the rubric test | lowered; issue I-7 dissolved; moved to minor list | group_C, group_D, synthesis | D-06, C-04 | severity only |
| 5 | Replies from the paper not addressed | added | group_A, B, F | A-03, B-02, B-03, F-06, F-08 | no |

Final sweep: no source was marked as an error, so none needed removing. The phase files were searched for the withdrawn statements.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 was read as abstract only; published versions of the arXiv-read sources were not opened.
