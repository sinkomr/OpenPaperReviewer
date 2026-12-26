# Phase 3: Group A: Framing and design principle

### A-01: Origin of dissipation in conventional computers

**Check.** Background statement about charging and discharging losses in conventional logic; nothing in the paper depends on its exact scope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** Standard textbook statement, used as motivation only.

### A-02: Overhead of conventional reversible design

**Check.** Bennett clocking runs the circuit backwards and garbage-less conservative logic appends an inverse network, so both cost time or hardware by construction. The cited works were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Summary:** Restoring garbage needs extra time or hardware by construction.

### A-03: Scale of AQFP dissipation at 1 GHz

**Check.** 2 x IcPhi0 (1.03e-19 J) x 2 x 0.2 ps x 1 GHz = 8.3e-23 J = 1.4 kBT at 4.2 K, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1
- **Summary:** Recomputed: 8.3e-23 J, 1.4 kBT at 4.2 K.

### A-04: Erasure costs less than nonadiabatic switching

**Check.** kBT ln2 is the quasi-static erasure cost; the cited 2017 simulations show nonadiabatic events in AQFP gates costing far more than this [C-001], and the 2024 abstract reports the erased data set the minimum [C-003]. At finite frequency the erasure cost has an added alpha*fop term, which the paper states on p. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; C-001; C-003
- **Summary:** Consistent with Landauer and with the cited AQFP simulations.

### A-05: Erase rather than restore garbage at GHz frequencies

**Claim (verbatim).** "it is beneficial to (i) avoid nonadiabatic switching using reversible logic gates and (ii) erase garbage data immediately, rather than restoring them with additional processing" (p. 3)

**Internal evidence.** Fig. 3b and p. 5: at 1 GHz the quasi-reversible adder dissipates 9.21e-20 J, of which the 16 erasures at kBT ln2 are 6.4e-22 J (0.7%). Restoring the 16 bits would need further AQFP stages, each dissipating of order kBT per cycle at 1 GHz (p. 6 gives 1.8 kBT per junction), so the saving from not erasing could not pay for them.

**Literature.** A 2026 preprint analyses the same erase-or-uncompute trade and finds erasure can be energy-optimal depending on the ratio of operation costs [C-009]. A 2025 preprint proposes reversible AQFP building blocks whose unwanted outputs are thermalized [C-002], the same principle.

**Alternatives.** At much lower frequency the switching cost falls and restoring could win; the paper restricts the statement to finite, especially GHz, frequencies.

**Standard practice.** No garbage-restoring version of the adder is simulated (P-3); this is optional here because the margin between the two terms is about two orders of magnitude.

**Strongest reading.** As written, for AQFP circuits of this kind near 1 GHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 3b; C-009
- **Summary:** The paper's own numbers make erasure negligible beside switching at 1 GHz.

### A-06: Balance of energy efficiency and hardware complexity

**Claim (verbatim).** "Here we report quasi-reversible circuit design as a practical approach to balancing energy efficiency and hardware complexity." (Abstract; p. 3)

**Internal evidence.** The only junction count for an adder is 896 for the quasi-reversible one (p. 6). No count, depth or latency is given for the irreversible adder or for any garbage-restoring adder. Whether the design uses more or less hardware than the irreversible baseline cannot be read from the paper.

**Literature.** The paper cites earlier reports [29-31] for quasi-reversible design; they were not read [C-011, C-012, C-013]. The idea of reversible blocks with unneeded outputs erased also appears in a 2025 preprint [C-002], which the paper cites only for data erasure.

**Alternatives.** The quasi-reversible adder may be considerably larger than the conventional one, in which case the energy gain is bought with hardware; nothing in the paper excludes this.

**Standard practice.** A comparison of a design approach on 'balance' normally tabulates both sides for each alternative (P-3, P-11).

**Defence (Phase 7).** The paper presents the design as a compromise between two alternatives: less energy than irreversible logic (Fig. 3b, simulated) and less hardware than full reversibility, which restores garbage at nearly double the hardware and energy cost (p. 2, Results, 'Quasi-reversible circuit design') or nearly half the throughput (p. 2). The claim asserts no hardware figure and not that the design is smaller than irreversible logic. The missing junction counts are a note, not a reason to lower the verdict.

**Strongest reading.** As written: a compromise, with the hardware saving relative to restoring garbage following from construction; its cost relative to irreversible logic is not quantified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2 (cost of restoring garbage), Fig. 3b; C-002
- **Summary:** Energy gain over irreversible logic is simulated; hardware saving over full reversibility follows from construction.

## Group A summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
