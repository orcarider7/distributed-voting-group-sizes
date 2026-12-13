# How much is knowing group size worth in distributed voting?

**Yingbo Sun (orcarider7)** · Computational social choice · Research note and verification code

Two groups, one with one voter and the other with three, each nominate a candidate. If the final rule knows which group is smaller, it can draw that group's nominee with probability **5/8**. The worst-case expected cost is then **9/4** times optimal. If the rule must commit before learning which group is smaller, the best it can guarantee is **8/3**. Here both groups count equally when measuring cost. These are worst-case guarantees for the lotteries defined below, over elections of any geometry.

## Group information and the published bounds

Distributed voting shortens the messages sent to the final stage to one nomination per group. Under average-of-averages cost, an individual in a small group carries more weight than one in a large group. A uniform draw of nominees treats groups symmetrically, but the worst-case cost also depends on the probability that each individual supplies a nomination. This makes the sizes available to the final stage relevant even though the stage sees only one candidate name per group.

Section 7 of Abam et al. asks about the gap between two bounds in Table 2. For fully randomized voting and average-of-averages cost, the bounds meet at $3-2/n$ when only the number of voters $n$ is fixed, the second stage knows the sizes and selects a group's nominee, and the partitions and candidate counts may vary. The upper bound applies the 2011 Convex-weight Random Dictator rule to the group weights. The 2025 paper supplies the matching lower bound. The separate extension below concerns a rule that must choose its group lottery before learning which of several possible size vectors applies. [Abam et al., Table 2 and §7](https://proceedings.neurips.cc/paper_files/paper/2025/file/2c9fc7eb37ac4cb85f7a665c6dc2f319-Paper-Conference.pdf#page=10) · [Meir et al., Theorem 19](https://www.ifaamas.org/Proceedings/aamas2011/papers/C2_R47.pdf)

## What the 2025 paper reports

Abam, Kareshki, Nilipour, Paydar and Seddighin study voting in two stages. Each group draws a voter uniformly and nominates that voter's favorite. Theorem 4.4 bounds the expected distortion under a uniform draw of the winning group by $3-2/(k n_{\max})$, with $k$ groups and largest group size $n_{\max}$. Observation 2.6 averages over one nomination per group. We keep each slot with its originating group, including when two groups nominate the same candidate. [NeurIPS 2025 paper, §2 and Theorem 4.4](https://proceedings.neurips.cc/paper_files/paper/2025/file/2c9fc7eb37ac4cb85f7a665c6dc2f319-Paper-Conference.pdf#page=9)

We recover that upper bound below and give a two-candidate family approaching it for **every fixed partition**. As a separate reproduction, the verifier rebuilds Figure 8 from its edges and recomputes Table 6 by shortest paths. With $k$ singleton groups, each voter is one edge from the center and their own outer candidate, and three edges from each other outer candidate. Using the paper's tie order in favor of the voter's own candidate, the center has cost 1 and every nominee has cost $3-2/k$, as in Theorem 4.9. [Figure 8 and Table 6](https://proceedings.neurips.cc/paper_files/paper/2025/file/2c9fc7eb37ac4cb85f7a665c6dc2f319-Paper-Conference.pdf#page=31)

## A tight bound for any fixed group lottery

Let $n_g$ be the positive size of labelled group $g$. Assume at least two voters and two candidates. Voters rank candidates by distance in a common metric space, breaking ties arbitrarily. A candidate's social cost $C$ is the average of the group mean distances. A voter $i$ in group $g$ therefore has social weight $w_i=1/(k n_g)$. Before seeing preferences or nominations, fix a probability $h_g$ for drawing each group. The chance that $i$ supplies the winner is $p_i=h_g/n_g$.

Write $D(\mathbf n,h)$ for the supremum of the ratio of expected winning cost to minimum candidate cost, over metrics and rankings compatible with them at those group sizes. For positive optimal cost,

$$
D(\mathbf n,h)=1+2\max_g h_g\left(k-\frac{1}{n_g}\right).
$$

**Upper bound.** Let $o$ be a minimum-cost candidate and $t_i$ voter $i$'s favorite. That voter's own cost cannot rise on switching from $o$ to $t_i$. For every other voter the increase is at most $d(o,t_i)\le 2d(i,o)$, by the triangle inequality and $i$'s preference. Thus $C(t_i)-C(o)\le 2(1-w_i)d(i,o)$. Multiply by $p_i$, sum over voters, and divide by $C(o)=\sum_i w_i d(i,o)$. The excess ratio is at most $2\max_i p_i(1-w_i)/w_i$, which gives the displayed group formula. When $C(o)=0$, all favorites also have zero cost.

**Matching lower bound.** Choose one voter $i$ in a group attaining the maximum. Place candidates at 0 and 2, voter $i$ at $1+\epsilon$, and all other voters at 0. Only $i$ favors 2. As $\epsilon$ decreases to zero, $C(0)$ tends to $w_i$ and $C(2)-C(0)$ tends to $2(1-w_i)>0$. Thus 0 is optimal for sufficiently small $\epsilon>0$, while the expected ratio tends to $1+2p_i(1-w_i)/w_i$. All top choices in this sequence are strict. For distinct locations place the other voters at distinct $-j\epsilon^2$. Any required extra candidates can be placed at distinct integers starting at 10. Setting $h_g=1/k$ gives exactly the supremum in Theorem 4.4.

## If the second stage knows the sizes

Put $a_g=k-1/n_g$. If $t=\max_g a_g h_g$, then $1=\sum_g h_g\le t\sum_g 1/a_g$. Equality forces every term $a_g h_g$ to be equal. Thus the unique best preassigned group lottery and its worst-case ratio are

$$
h_g^*=\frac{1/a_g}{\sum_j 1/a_j},\qquad
D^*(\mathbf n)=1+\frac{2}{\sum_j 1/a_j}.
$$

This rule implements **Convex-weight Random Dictator**, published in 2011. Its individual probability is proportional to $w_i/(1-w_i)$. Substituting $w_i=1/(k n_g)$ gives equal probabilities within a group and total probability proportional to $n_g/(k n_g-1)$ for the group. The source also gives the bound $3-2/n$, where $n$ counts all voters. [Meir, Almagor, Michaely and Rosenschein, Theorem 19](https://www.ifaamas.org/Proceedings/aamas2011/papers/C2_R47.pdf) · [Meir, Procaccia and Rosenschein, Mechanism 6 and Theorem 4.8](https://procaccia.info/wp-content/uploads/2012/07/spc.pdf#page=15)

In the distributed model the same ceiling applies to **unequal** groups when sizes are known. Indeed $f(x)=x/(kx-1)$ is strictly convex on the relevant range. Jensen's inequality gives $\sum_g f(n_g)\ge kf(n/k)=n/(n-1)$. Equality holds exactly for equal sizes. At fixed integer $n,k$, transferring one voter from a larger group to a smaller one whenever their sizes differ by at least two reduces this sum. The largest optimized distortion therefore occurs at the most balanced integer partition. The paper's general lower-bound construction uses singleton groups. The calculation here does not supply a matching lower bound for every possible mechanism on a prescribed unequal partition.

For the Table 2 comparison, fix $n\ge2$ and let both the partition and the number of candidates vary. The size-aware lottery gives the upper bound on every such instance. The paper gives the second stage the representatives' rankings and all group sizes. Our rule assumes that each nomination retains its group label, so it can use the corresponding size. [Information available at stage two](https://proceedings.neurips.cc/paper_files/paper/2025/file/2c9fc7eb37ac4cb85f7a665c6dc2f319-Paper-Conference.pdf#page=6)

For the converse, consider any mechanism with **finite worst-case distortion** in the paper's model. By Observation 2.1, a singleton must nominate its favorite. Indeed, if the common local rule could miss that favorite with positive probability on some ranking, give all $n$ singletons that ranking. Independent nominations would omit their common favorite with positive probability. Put the voters arbitrarily close to that favorite and all other candidates at fixed positive distances in ranking order. The optimal cost tends to zero, while the expected cost stays bounded away from zero, since the second stage must select a nominee. [Observation 2.1](https://proceedings.neurips.cc/paper_files/paper/2025/file/2c9fc7eb37ac4cb85f7a665c6dc2f319-Paper-Conference.pdf#page=7)

Consequently, on Figure 8 with $k=n$ and $n+1$ candidates the center cannot be nominated. Every possible winner has ratio $3-2/n$. Mechanisms with infinite distortion already satisfy the lower bound on their supremum. Thus the infimum over mechanisms of the worst ratio across the stated instances is $3-2/n$. Fixing an unequal partition in advance changes the lower-bound question. [Table 2](https://proceedings.neurips.cc/paper_files/paper/2025/file/2c9fc7eb37ac4cb85f7a665c6dc2f319-Paper-Conference.pdf#page=4) · [Theorem 4.9 proof](https://proceedings.neurips.cc/paper_files/paper/2025/file/2c9fc7eb37ac4cb85f7a665c6dc2f319-Paper-Conference.pdf#page=31)

## If the second stage must commit before learning the sizes

Suppose the actual size vector is known to belong to a finite nonempty set $S$. The group labels are fixed and each group can sample its own members. The second stage must use **one report-independent lottery** for every size vector in $S$. The analysis takes group membership and the available size information as given, and assumes that each reported favorite agrees with its voter's metric ranking. This is a worst-case question, so it needs no probabilities on the scenarios.

Let $u_g=\max_{\mathbf n\in S}n_g$ and $b_g=k-1/u_g$. For any $h$,

$$
\max_{\mathbf n\in S} D(\mathbf n,h)
=1+2\max_g b_g h_g .
$$

The two finite maxima, over the scenario and over the group, can be taken in either order. One feasible scenario realizes the largest size of the group that witnesses the bound. Other groups may attain their maxima in different scenarios. Applying the preceding equalization proof gives the unique robust lottery $h_g=(1/b_g)/\sum_j(1/b_j)$ and value $1+2/\sum_j(1/b_j)$.

- **Which group is smaller?** For $S=\{(1,3),(3,1)\}$, both slots can contain the larger group. The robust lottery is $(1/2,1/2)$ with distortion $8/3$. Revealing the sizes allows $(5/8,3/8)$ for the first vector and its reversal for the second. Both give $9/4$. The difference is $5/12$ in worst-case cost ratio.
- **Different limits for each group.** For $S=\{(1,5),(4,1)\}$, the vector of maxima $(4,5)$ is infeasible. The robust lottery still follows from those maxima. It is $(36/71,35/71)$ with distortion $197/71$. A uniform draw gives $14/5$.

The unique optimum is within the class that samples uniformly inside each group and fixes the second-stage probabilities in advance of preferences. A single voter or a single candidate has distortion 1. Report-dependent lotteries require a separate analysis.

## Verification and prior work

Run `python verify.py` with Python 3.9 or later. The [verification script](verify.py) uses exact fractions and the standard library. It rebuilds 11 instances of Figure 8, computes strict two-candidate examples from the distances, compares 1,001 lotteries for each uncertainty example, and checks the balanced-partition result on 781 ordered partitions. The line grids approach a supremum, while the proof above establishes its value.

Literature check, 26 November 2026. We searched combinations of *distributed metric voting*, *average of averages*, *convex-weight random dictator*, *unknown group sizes*, *weighted facility location* and *distortion*, and followed the fixed-weight rule back to the 2011 and 2012 papers above. Kempe studies rules using reported top choices. Amanatidis, Anshelevich, Jerrett and Voudouris study incomplete group information for Max-of-Avg and Avg-of-Max. The sources checked did not state the finite-family formula above for an advance lottery and Avg-of-Avg. Its contribution here is a proved corollary with verifiable examples. Historical priority remains open. [Kempe, AAAI 2020](https://ojs.aaai.org/index.php/AAAI/article/view/5582) · [Metric distortion under group-fair objectives](https://link.springer.com/article/10.1007/s10458-026-09742-y)

This is an AI-assisted research note. Astra, Sol, Terra and Gemini reviewed the mathematical claims. Sol identified the earlier probability rule, Terra checked distances and lottery examples, and Gemini challenged the lower bound and then reviewed the explicit line construction. The note has not undergone journal or conference peer review. [Citation metadata](CITATION.cff) · [Research catalogue and reader guestbook](https://github.com/orcarider7/paper-replication-lab)
