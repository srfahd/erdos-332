# Submission record

Erdős Problem a Day acknowledged receipt of the [problem 332](https://erdosproblemaday.com/problem/332) submission on 21 December 2026. Its reference is **qvnjdv**. The site placed it in the queue. The [prospective page](https://erdosproblemaday.com/submission/qvnjdv) may be unavailable until the site publishes a verdict.

The category selected was “I think this settles the problem as stated”. The submitting name was Fahd AfwAllah. Consent to publish was given. The contact email is omitted here.

## Links sent

* [Proof](https://github.com/srfahd/erdos-332/blob/e89eb7126e2b287cdd64a074e3b19d2059a765ac/proof.md)
* [Finite checks](https://github.com/srfahd/erdos-332/blob/e89eb7126e2b287cdd64a074e3b19d2059a765ac/check.py)
* [Repository](https://github.com/srfahd/erdos-332)

## Text sent

Proposed answer to the stated bounded-gaps question in Erdős #332, including the finite-intersection version on Erdős and Graham p. 50. For a set A of positive integers, D(A) consists of the positive distances occurring infinitely often between its elements. The question asks what conditions suffice for D(A) to have bounded gaps. It leaves the choice of hypotheses to mathematical judgment. I am asking you to assess this as an answer to that question, with no assertion of acceptance or priority.

The most direct sufficient hypotheses are in §§5–6 of the attached note.

Theorem 7. Suppose that for arbitrarily large N there is a subset B of [1,N] with at least δN points such that, with at most CN exceptions, every unordered pair in B admits some common nonnegative shift putting both elements in A. The shift may depend on the pair. Then D(A) has bounded gaps. The same holds for finite intersections when each input separately has the property. Positive upper Banach density suffices for this test, and examples with zero upper Banach density also pass. The linear order of the exception budget is sharp. For every h(N) tending to infinity, allowing Nh(N) exceptions permits D(A) empty even with B=[1,N].

The proof extracts a linear-sized independent set from the exception graph. For a fixed distance d outside D(A), the smaller endpoint of any pair of that distance in the independent set is bounded independently of N because its shift is forward. Counting unions bounds the size of any finite family of pairwise almost disjoint translates. Ramsey and maximality give the simultaneous conclusion. For sharpness put just one designated pair for each d at a height above all N with h(N)≤d and separate the pairs by growing gaps.

Theorem 5 gives a distinct, sharp sufficient condition via asymptotically full occupancy of translates of finite subset-sum patterns with w_(j+1) ≤ 2(w_1+...+w_j)+K. The common recurrent differences meet every K consecutive positive integers. A balanced ternary construction shows even a uniform fraction 1−ε can fail for every fixed ε>0.

Theorem 1 gives a necessary and sufficient finite sumset criterion. Its constructive direction extends every admissible finite Sidon seed to a packing with every permitted distance represented exactly once, control of the order of its paired gaps and arbitrary two-step growth. Theorem 4 treats prescribed multiplicities on thick supports.

Section 7 distinguishes the known packing argument, separated-pair realizations in your July report, recent results of Howe et al. on overlapping progressions, and earlier work on inverse difference problems. The elementary translation identity by itself is not claimed as new. The full mathematical arguments are in proof.md. Run python3 check.py to reproduce the additional finite checks in checks.txt. Neither the numerics nor the AI reviews constitute external verification.

## AI disclosure

OpenAI Codex (GPT-6) and research agents developed the proofs, searched for prior work, wrote the note and ran the Python checks. Two separate GPT-6 agents performed adversarial reviews. No human mathematical review or formal verification is claimed.

## Corrections after submission

Added on 22 December 2026, after an audit of the repository made with a different AI system. Nothing above this heading has been changed. The links, the text and the AI disclosure are recorded as they were sent.

* **Category.** The category selected overstates the result. The note does not settle Erdős problem 332. It contains a reformulation of the conclusion in Theorem 1, and sufficient conditions in Theorems 5 and 7 that overlap with earlier work.
* **Erratum in the text sent.** The summary of Theorem 5 omits the range of the weight condition. It must hold for all j ≥ 0, with the empty sum for j = 0, so that w_1 ≤ K, as in proof.md. Read with j ≥ 1 the summary is false. For w = 3, 7, 21, 63, ... and K = 1 let A consist of the numbers 1+s, where s is a sum of distinct weights. Then A contains full translates of every pattern arbitrarily far out, and D(A) consists of the positive integers congruent to 0, 3 or 4 modulo 7, so it misses 1.
* **Theorem 1.** The criterion is necessary and sufficient, but it is a reformulation of the conclusion and not a criterion on A. It holds with any set in place of D(A).
* **Theorem 7.** A set A passes the test for some parameters exactly when D(A) contains the recurrent differences of a set of positive upper Banach density. With B = [1,N] the test says that at most C positive integers are missing from D(A). The examples of zero upper Banach density that pass the test are sets whose D(A) is of this kind.
* **Theorem 5.** The two steps of its proof were known and, for a single set, it follows from the statement of an earlier criterion on finite blocks. For K ≥ 2 it nevertheless reaches some sets D(A) outside the scope of the density theorem and of Theorem 7. This is shown by an example in a remark added at the end of §5 of the current proof.md, which is not in the version sent.
* **Earlier work.** The text sent does not mention the condition of Leth (1988), which some sets of zero upper Banach density satisfy, the distant-pair construction recorded by Ruzsa (1974) and a note of December 2026 with the Sidon realization of thick sets, both of which bear on the constructive direction of Theorem 1, the theorem of Erdős, Sárközy and Sós (1994) that covers the first assertion of Theorem 4 for finite multiplicities, or several notes on this problem from 2026. They are now listed in §7 of proof.md.
* **Reviews.** The two adversarial reviews named in the AI disclosure were made by agents of the same system that wrote the note. They are not independent evidence.

The audit and these corrections were made with Anthropic's Claude (Claude Code, model Claude Fable 5.2). The corrected proof.md contains new remarks with their own arguments, written and checked with that system. No human mathematical review or formal verification is claimed.
