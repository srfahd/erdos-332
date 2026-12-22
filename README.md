# Recurrent differences and bounded gaps

Fahd AfwAllah · 21 December 2026 · revised 22 December 2026

[Research note and proofs](proof.md) · [Reproducible checks](check.py) · [Research log in Spanish](RESEARCH.md)

[Erdős problem 332](https://erdosproblemaday.com/problem/332) asks when the positive differences appearing infinitely often in a set of integers have bounded gaps. **This note does not settle the problem.** It records elementary observations on the problem. An audit of 21–22 December 2026, made with a different AI system, found no error in the proofs of the audited version, but concluded that the results do not amount to a resolution and have no claim to priority. This revision incorporates its corrections. The note was submitted to Erdős Problem a Day on 21 December 2026 under a category that overstates it. The record and the corrections are in [SUBMISSION.md](SUBMISSION.md). The [original page 50](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=46) also asks about finite intersections, treated throughout the note.

### What the note proves

Below, D(A) is the set of recurrent differences of a set A.

* **Theorem 1** restates the conclusion through the loss in cardinality of finite sumsets. The equivalence is only a reformulation. It holds for any set in place of D(A), and evaluating a test on A amounts to deciding whether one of its differences is recurrent. If D(A) is not syndetic, every admissible finite Sidon seed extends to an infinite set realizing each distance outside D(A) exactly once.
* **Theorem 5** is a sufficient condition that applies to some sets of zero upper Banach density. It asks for asymptotically full occupancy of translates of finite subset-sum patterns whose weights satisfy w_(j+1) ≤ 2(w_1+...+w_j)+K for all j ≥ 0. Equivalently, the set contains arbitrarily distant full copies of every pattern. The two steps of its proof were known, and for a single set it follows from the statement of an earlier criterion on finite blocks. A counterexample using ternary digits shows that occupancy 1−ε is not enough. For K ≥ 2 the theorem reaches some sets D(A) outside the scope of Theorem 7 and of the classical theorem, by an example added in this revision.
* **Theorem 7** allows a dense finite model in which each pair can be shifted forward separately into the given set, with a linear number of exceptional pairs. Every superlinear allowance can fail even to give one recurrent difference. The test is passed for some parameters exactly when D(A) contains the recurrent differences of a set of positive upper Banach density. So its conclusion already follows from the classical theorem for sets of positive density, and the same holds for Corollary 6.
* **Theorem 4** concerns prescribed multiplicities on thick sets. For finite multiplicities its first assertion is a special case of a 1994 theorem of Erdős, Sárközy and Sós, apart from the control of the order of the gaps and of the growth.

Earlier work and the scope of the claims are discussed in §7 of the note.

### Reproduce the finite tests

Use Python 3.10 or later with the standard library from the repository root.

```sh
python3 check.py > actual.txt
diff -u checks.txt actual.txt
```

The script checks the counting identities of §2 on all subsets of two small intervals, finite stages of the Sidon seed extension for one thick set, both constructions of Theorem 4 with a schedule that uses only the distances 1, 2 and 3, the gap bound for signed subset sums, one instance of the ternary counterexample, and the count of exceptions in the sharpness example of §6. The growth restriction is checked by an assertion with a nonmonotone function, but it is never binding for the thick set chosen. The script does not exercise the equivalence of Theorem 1, the intersection version, the occupancy step of Theorem 5, Corollary 6, the sharpness examples in the weights, Theorem 7, or the remarks added in the revision of 22 December. These computations are additional error checks. The proofs do not rely on their output.

### Review and disclosure

The user requested publication under the name above. OpenAI Codex (GPT-6) and its research and review agents developed the arguments, wrote the note and code, searched the literature and ran the checks. Two separate GPT-6 agents reviewed the mathematical arguments. Reviews by the system that produced the note are not independent evidence. On 21–22 December 2026 the repository was audited with a different AI system, Anthropic's Claude (Claude Code, model Claude Fable 5.2), using several auditing agents working separately and a second adversarial pass, all of them agents of that system. The audit found no error in the proofs of the audited version. It found one misstatement in the submitted summary of Theorem 5, recorded in [SUBMISSION.md](SUBMISSION.md), and the overstatements and omissions of earlier work corrected here. That system also prepared this revision. The remarks added to proof.md contain new arguments, which were written by that system and have not been checked outside it. The audit report is not part of this repository. No human review, formal verification, priority determination or community acceptance is claimed.
