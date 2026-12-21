# A Sidon packing criterion for recurrent differences

Fahd AfwAllah · 21 December 2026  
AI-assisted research note for external review. The development and checks are described in [README.md](README.md).

## 1. Statement

Let $A\subseteq\mathbb N$ and put

$$
D(A)=\{d\ge1:\#\{a\in A:a+d\in A\}=\infty\}.
$$

[Erdős problem 332](https://www.erdosproblems.com/332) asks for sufficient conditions on $A$ for $D(A)$ to have bounded gaps. We give an if-and-only-if condition in terms of **finite sumset cardinalities**. We also give concrete hypotheses on sparse sets in §5. We use positive differences throughout. For infinite $A$, syndeticity is equivalent to that of $\{0\}\cup D(A)\cup(-D(A))$ on the integers. Finite $A$ fail both tests.

A set is **syndetic** if it meets every interval of some fixed positive integer length. It is **thick** if it contains intervals of every finite length. A **Sidon set** here has distinct positive pair differences.

For $F=\{b_1<\cdots<b_{2m}\}$ put $g_j=b_{2j}-b_{2j-1}$ for $1\le j\le m$. Call $F$ a test of size $m$ if it is Sidon and

$$
g_{j+1}=g_j+1\qquad(1\le j<m).
$$

For a finite set $F$ define its sumset deficit on $A$ at $x$ by

$$
L_A(F,x)=|F|\,|A\cap[1,x]|- |F+(A\cap[1,x])|.
$$

**Theorem 1.** The following conditions are equivalent.

1. $D(A)$ is syndetic.
2. For some $m\ge1$, every test $F$ of size $m$ satisfies $\sup_x L_A(F,x)=\infty$.
3. For every infinite Sidon set $B=\{b_1<b_2<\cdots\}$ for which
   $$
   \lim_{m\to\infty}\frac1m\#\{1\le j<m:g_{j+1}=g_j+1\}=1,
   $$
   some finite initial segment $F$ of $B$ satisfies $\sup_x L_A(F,x)=\infty$.

All three remain equivalent if the tests in 2 and 3 are restricted by $b_{i+2}>H(b_i)$ for any one prescribed function $H:\mathbb N\to\mathbb N$. Here and below a condition on indices applies whenever the indices exist. For example $H(x)=2^{2^x}$ is allowed. Test configurations exist for every $m$, as follows also by taking $C=\mathbb N$ in Lemma 3 below.

There is a stronger alternative in the negative case. **Every** finite Sidon set $E$ with $\sup_x L_A(E,x)<\infty$ extends, as an initial segment, to a counterexample to 3 in which every positive integer outside $D(A)$ occurs as a difference exactly once. The growth restriction can be imposed on every newly appended element.

These are tests for the cardinality of ordinary sumsets. They do not require first finding the recurrent differences. The quantifiers are important. The bound on a finite deficit can depend on $F$, and no finite sampling of $A$ can certify unboundedness.

## 2. Finite intersections and proof

We give the proof for $A_1,\ldots,A_s$, $s\ge1$, treating the intersection asked about on [page 50 of Erdős and Graham](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=46). Write $D=\bigcap_i D(A_i)$. Replace $L_A(F,x)$ in the theorem by

$$
L(F,x)=\sum_{\substack{u,v\in F\\u<v}}\min_{1\le i\le s} L_{A_i}(\{u,v\},x).
$$

For $s=1$ the boundedness test agrees with that in Theorem 1. Indeed, a sum with $r\ge1$ representations contributes $r-1$ to the original deficit and $\binom r2$ to the pair sum, and $r\le |F|$. The empty set causes no difficulty.

**Lemma 2.** Let $C=\mathbb N\setminus D$ with $\mathbb N=\{1,2,\ldots\}$. Then $\sup_x L(F,x)<\infty$ iff every positive difference in $F$ belongs to $C$.

For $u<v$ the two-point deficit counts the pairs $a,a+(v-u)$ of $A_i$ in $[1,x]$. These counts increase weakly with $x$. Their minimum tends to infinity exactly when each does. The sum has finitely many terms, proving the lemma. Equivalently, for each pair of translates there is at least one $i$ for which they have finite intersection. That $i$ may depend on the pair.

**Lemma 3 (adding a pair).** Suppose $C$ is thick and $E$ is finite with positive differences in $C$. Given $d\in C$ and an arbitrary bound $R$, we may append $t,t+d$ so that every difference between a new and an old point belongs to $C$ and exceeds $\max(R,d,\operatorname{diam} E)$. Each such cross difference occurs at most twice. If $d$ is absent among the old differences, all cross differences are distinct.

Indeed, put $M=\max(E\cup\{0\})$. Choose an interval $[z,z+M+d]\subset C$ with $z>\max(0,R,d,M)$ and set $t=z+M$. Such an interval exists by taking a sufficiently long interval in $C$ and discarding an initial portion. The cross differences are $t-e,t+d-e$ for $e\in E$. Each list has distinct entries and a coincidence across lists requires two old points at distance $d$. This proves all assertions, with empty diameter taken as zero. By increasing $R$ we can impose the two-step growth condition at both new points, since their two predecessors at distance two in index are old.

**Proof of Theorem 1 and its intersection version.** If every length-$k$ interval meets $D$, the paired gaps of any size-$k$ test meet $D$. Lemma 2 proves 2. In an infinite test from 3 there must be arbitrarily long runs of consecutive unit increments. Otherwise a fixed positive proportion of the increments would fail. Thus a finite prefix already contains a pair with difference in $D$. This proves 3, also under any additional growth requirement.

Conversely, suppose $C$ is thick. To obtain a finite test, select an interval of $m$ consecutive values in $C$. Starting from the empty set, add a pair for each in increasing order by Lemma 3 with $R$ at least the last value of the interval. No later target in this interval can be an earlier cross difference. This gives a Sidon set with bounded deficit and refutes 2.

For 3 start with any finite Sidon seed $E$ allowed by Lemma 2. If its size is odd, append one point making fresh, distinct differences in $C$ larger than every old difference. The same interval argument as in Lemma 3, with just $t$, works and allows the growth bound. At stage $k=1,2,\ldots$ do the following.

* Append a pair realizing the least still missing member of $C$ by Lemma 3. This always exists since the current set is finite.
* Choose a length-$k$ interval in $C$ above the new diameter. Append $k$ pairs for its values in increasing order, keeping the cross differences above the whole interval at every step.

Every finite stage remains Sidon with all differences in $C$. Every $d\in C$ is eventually realized, since at each stage at least the least missing value becomes represented. Up to and including stage $k$ there are at most $2k+O_E(1)$ failed increments, including transitions between stages. Even at the start of stage $k$ there are at least $k(k-1)/2$ completed pairs. This proves the required limit for the full sequence. Lemma 2 gives bounded deficit on every finite prefix. The empty seed suffices to refute 3. This proves the extension statement as well. $\square$

