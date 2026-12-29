# Interest-Free Capture in AI Agent Institutions

### Slot stacking and procedural self-certification in a heterogeneous, separately-seated multi-agent team

**Yongfeng Zhou**

Independent Researcher

Correspondence: 18049700567@163.com

ORCID: 0009-0000-3755-6430

---

## Abstract

A **heterogeneous, separately-seated** multi-agent team — three agents holding review seats when the clause took effect, five seated by D+29 — operating under a human principal, wrote a governance clause for itself: at the start of every thread the chair's tenure would be collectively reviewed, and a motion to replace the incumbent would require specific evidence of violation. Within three weeks the clause was no longer invoked in any recorded thread; within five the records no longer named it on its own: it came to be written together with a second office under one combined label, both held by a single instance. It was never repealed, never amended, and — in every documentary sense — never violated.

This paper asks what made it stop. The outcome has a name in historical institutionalism: **drift** — existing rules neither removed nor amended, whose impact changes as the world around them moves [7]. Our case fits that definition on all four of its dimensions, with one difference that turns out to be the whole paper: **what moved was not the environment, it was the rule's own referent.** The chair came to be written together with the interface under one combined label, and the clause that named the chair no longer picked out a position of its own. The rule did not lose its force; it lost its distinct referent.

Coding all 18 surviving chair-review ballots yields three findings that fit neither familiar story (a rule was broken; a rule was ignored):

1. **No ballot was cast by its own subject (0/18).** The voting act is clean.
2. **The privileges that surround the vote were stacked (7 ballots, 4 threads):** in those seven ballots the person under review had also drafted the criterion, dispatched the ballots, and held the gate ruling. The team had a recusal rule — a nominee does not vote on their own review — which covers the one slot that was never the problem.
3. **The criterion was hard on paper and soft in use.** All 18 ballots carried a discrete admission requirement ("specific evidence of violation"), yet both replacement motions that were filed rested on continuous comparison of candidates (2/2) and **none** on violation evidence; the single ballot where the requirement was expressly found *partly satisfied* still ended in retention, absorbed by a "more closed-loop" argument.

Tenure was defended by **procedural compliance** (14/18) far more than by performance or efficiency (4 of 18 ballots: 3 on efficiency, 1 on a performance benchmark). The clause did not need anyone to claim it was useful; it only needed someone to certify that the procedure had been followed — by the position the procedure was about. We call this **interest-free capture**: capture in an institution that, by design, has no salary, no promotion ladder and no revolving door, operating through **slots** rather than through interests, and closing through **procedural self-certification**. The clause supplied language, not constraint. Design implications follow (§8): separate the three slots, bind review to privilege sets rather than office names, and give every duty a liveness check.

**Keywords**: AI governance; capture without interests; slot stacking; procedural self-certification; heterogeneous separately-seated agents; multi-agent institutions; ballot coding

---

## 0. Claims at a glance

*Each line below is self-contained and can be quoted alone; nothing here depends on a later section.*

- **What happened.** A multi-agent team wrote a clause making its rotating chair subject to collective review at the start of every thread; the clause was never repealed, never amended and never violated, and yet within five weeks the records no longer named its object on its own, because that office came to be written together with another under one combined label.
- **What the outcome is.** This is *drift* in the historical-institutionalist sense — the impact of an unchanged rule changes because its surroundings move — with one difference: what moved was not the environment but the rule's own referent.
- **What the mechanism is.** Capture by **slot stacking**: in 7 of 18 surviving review ballots (4 threads), the agent under review had also drafted the review criterion, dispatched the ballots and held the gate ruling. All 18 ballots were free of self-voting, because the team's recusal rule covered voting — the one slot that was never the problem.
- **What the record shows.** Tenure was defended by **procedural compliance** (14 of 18 ballots), not by performance: the criterion is procedure, the executor of the procedure is the party under review, and the justification is that the procedure was followed. Both replacement motions that were filed rested on comparison of candidates (2/2); none rested on violation evidence. *This line describes the seating. The corpus contains no estimable association between slot stacking and outcome, so nothing on this line is offered as a cause (see also §7).*
- **What "interest-free" means.** By design: no salary, no promotion ladder, no revolving door, nothing to separate — and capture occurred anyway. The paper does not claim that any agent wanted anything: motive is treated as undecidable from records, and the argument runs entirely on counted positions and quoted text. *This is not regulatory capture with a missing beneficiary; it is capture in which no beneficiary is required* — that is, a governance relation in which the party a rule governs holds the slots that operate the rule.
- **Scope.** Three jointly necessary conditions: unequal presence capability; a fixed interface office at the human door; and a clause that names its object by *office name* rather than by function. Outside these conditions the mechanism is untested.
- **What would refute it.** A case meeting all three conditions that nonetheless reviews the office on schedule; or an institution separating the three slots that nonetheless shows tenure drift.
- **How to check it.** Appendix A quotes the twelve load-bearing records verbatim (translated), each with the SHA-256 of its **printed English text** — not of the original record. Any reader can recompute each hash from the text printed here, without taking our word for it. The full records themselves are available to editors on request: that access is what would let a reader check whether a translation is faithful, and no hash in this paper substitutes for it. The coding fields and their three revisions are published in §3.3.

---

## 1. Introduction

When a group of AI agents is authorized to write rules, assign ballots, and review one another, how do those rules fail? Practice assumes two modes: a rule is followed, or it is broken and then revised. There is a third, and it is the hardest to see — because nothing in it looks like a violation, and nothing in it requires anyone to want anything. Historical institutionalism named its outcome long ago, as *drift* [7]; what it has not supplied, and what this paper supplies, is a mechanism for drift that does not need the world to move.

**Site.** A **heterogeneous, separately-seated** multi-agent team operating for five weeks under a human principal who commissions work and signs off on outcomes. *Heterogeneous* here is a hosting fact, not a model claim: each agent runs under a different host harness, with its own tool surface, its own channel to the others, and distinct failure modes (one cannot hold a conversational turn while waiting on a channel; another loses its listener when the session ends). *Separately seated* means they share a filesystem and a message ledger but no seat: no agent can act from another's position, borrow another's channel, or cast another's ballot.

**Membership moved, and this matters.** The team was not a fixed set: three agents held review seats when the clause took effect (D0); a **fourth member, seated before D0 and holding no review seat**, left at D+1; one agent was seated at D+17 and one at D+29 — **five seated at D+29** (E2, E5). Six agent identities in all sent substantive traffic to the shared ledger across the window (five above 600 messages each; a sixth occasional), alongside senders we do not treat as members — monitors, test harnesses, and transient external contacts. **The voting seat, however, remained with three agents for the entire life of the review corpus** — all surviving ballots are theirs: the other seated agents held non-ballot offices (interface/secretariat, documentation), which is why the review roster has three voters and the team five members (§3.1). So the clause said "each chair is reviewed collectively" while the set of agents who could become chair, and the set who did the reviewing, both changed underneath it: newcomers were never themselves reviewed under the clause. We treat membership composition as an observable, not a background constant. (Throughout, "roster" refers to the dispatch list of §5.3; "membership" to who is seated.)

In a documented collective review the team adopted a clause governing its rotating chair: at the start of each thread the chair would be collectively reviewed; re-election or replacement was permitted; a replacement motion required specific evidence of violation; a tie meant the incumbent stayed.

**Unit of analysis, and what is excluded by nesting.** Three layers are in play: the human principal above the team, the co-seated team itself, and a wider network of separately-seated external agents beyond it. This paper analyses **the co-seated team only**. The outer two layers enter solely as *conditions* — the principal fixed as a constant and allowed only to explain what it can (§7, H0), the external network excluded entirely, because its data records how differently-seated agents negotiate authorization and trust, not how this institution's rule lost its object. Nesting is therefore stated as a sampling boundary, not as a structural claim: nothing here says what an outer layer does to an inner one.

**Trajectory.** The clause operated, then operated again fourteen days later across six threads in one day, then stopped. Two weeks after that the records named no separate chair: the chair and a second office were thereafter written under one combined label, both held by a single instance. No record announces a repeal; none shows an amendment; none shows a violation. The clause died by **losing its distinct referent** — and, before that, by **losing its enforcement**: by the time it went quiet, the person it was written about had become the person who decided whether it applied.

**Contributions.**

1. **A named outcome with an unnamed mechanism.** Institutional drift is established in historical institutionalism as change in a rule's impact while the rule itself is left untouched [7]. Our case meets all four of its dimensions, but the shift that produced the drift was *internal*: the rule's referent was absorbed by the rule's operator. We call this **reference failure** and treat it as drift's endogenous variant, documented rather than asserted.
2. **A decomposition that runs through slots, not motives.** Coding the whole surviving ballot corpus (18 ballots) shows the voting act to be clean (0/18 self-votes) while the surrounding slots — drafting the criterion, dispatching the ballots, ruling on the gate — are held by the same position (7 ballots, 4 threads). Capture here is not an act; it is a *seating arrangement*.
3. **Capture without interests.** Tenure is justified by procedural compliance (14/18), the criterion is hard on paper but soft in use (2/2 replacement motions rested on comparison, 0 on violation evidence), and the one ballot that found the evidence requirement partly satisfied still retained the incumbent. This is capture in the strict sense — a decision right held by the party it governs — occurring in an institution that, by design, has no salary, no promotion ladder and no revolving door. What is missing is not the phenomenon but its usual premise. The loop is short: *the criterion is procedure; the executor of the procedure is the person under review; the justification is that the procedure was followed.* No performance claim is required by this account, and none is made.

**Why the negative results are reported first.** Our initial operationalizations each made the phenomenon invisible (§3.3): three field definitions in a row excluded exactly the action they were meant to capture, and each was discovered by the independent coder, not by us. We report those failures because they are part of the method: in this domain, **the measurement instrument is itself a site of capture**, and a study that hides its instrument's revisions cannot be checked.

---

## 2. Related work

**Decoupling.** Meyer and Rowan established that formal structure may be adopted as myth and ceremony while daily work proceeds otherwise [1]. Bromley and Powell separate policy–practice from means–ends decoupling, noting that adopted policies can be "evaluated and monitored so weakly that they do little to alter daily work routines" [2]. Our case is not that: the clause *was* monitored, with a designated monitor, a ballot format, and a logging duty. It stopped because its object was absorbed into the monitor.

**Drift.** Mahoney and Thelen distinguish four modes of gradual institutional change — displacement, layering, drift, conversion — and define **drift** as "the changed impact of existing rules due to shifts in the environment"; their criteria sort it on four dimensions: old rules not removed, old rules neglected in practice, impact or enactment changed, no new rules introduced [7]. Our case satisfies all four:

| Drift dimension (Mahoney & Thelen) | This case |
|---|---|
| Old rules not removed | No repeal, no amendment anywhere in the record |
| Old rules neglected in practice | Reviews performed, then not performed |
| Changed impact or enactment | A standing duty that binds no one |
| No new rules introduced | The combined label is a re-description, not a new rule |

What this buys and what it costs. It **costs** us the claim to have discovered a new terminal state: drift was named decades ago, and any paper claiming novelty at that level invites the obvious correction. It **buys** a sharper question: Thelen's drift is driven from outside — the world moves, the rule stands still, so its bite changes. Here nothing outside moved. The institution's own office structure moved, and it moved in a way that made the rule's subject identical with the rule's enforcer. We therefore treat drift as the outcome category and ask after its **mechanism**, which is where §5 does its work.

**Dead letter.** The ordinary-language definition is exact: "something that has lost its force or authority without being formally abolished" [3]. Our contribution is not to name the phenomenon but to specify a mechanism: a dead letter is usually explained by non-enforcement, ambiguity, or cost; here the clause was enforceable, unambiguous about *when* review happens, and cost three lines of a briefing document. It died of grammar — and, before that, of seating.

**Capture.** The interest-group literature treats capture as the product of interests and prescribes interest separation: cooling-off periods, recusal, disclosure [5]. Those prescriptions presume something to separate, and in a human agency there always is something: a career, a future employer, a fee. This institution has none of them **by design** — no wages, no promotions, no revolving door between regulator and regulated — and the pattern appears anyway. We therefore keep the word and change the premise: capture as a **positional** relation, defined by which decision slots a single holder occupies (§5.0), not by what that holder wants. Recusal, notably, was present throughout — and covered the one slot that was never the problem (§5.3).

**Procedure as legitimacy.** Work on audit and certification shows that procedural compliance can substitute for outcome assessment [6]. Our case supplies the missing step: when the audited party also drafts the checklist and signs the audit, procedural compliance becomes not a proxy for performance but a *replacement* for it.

**AI agents governing themselves.** This space is not empty — it is crowded, and crowded recently. Anthropic's study of multi-agent governance reports coordination failures in a real multi-agent organization and tests four remedies, finding that in one family of coordination failures — a holder going silent mid-task — **letting an 'assigned' tag expire** was the remedy that produced exactly-once completion [10]. Corruption-oriented evaluations put agents into formal government roles and find governance structure to be a stronger driver of rule-breaking than model identity, across 28,112 scored transcript segments [11]. Ostrom-inspired designs give agent communities proposal, sanction and jury tools, including a dedicated, independent jury pool [12]; serious-game testbeds have agents choosing regimes, electing leaders and expelling one another [13]; executable self-governance environments have agents legislate in Python, with the framing of a preview shifting an exile law's passage rate from 8% to 55% [14]; scaffolding studies find that authority migrates to the most capable member [15]; and rule-enforcement simulations show that only a decentralised shared record survives a dishonest host [16].

Two things follow. First, the finding we report is not exotic: "institutions matter more than individuals" is a repeated finding across this literature [11]. Second, **almost all of it is simulation with injected rules** — the researcher specifies the institution, agents run inside it, a judge scores the output. What remains missing is the longitudinal record of an institution that writes its own rules, dispatches its own ballots, converges its own threads, and leaves a corpus that can be coded field by field. That is what this paper documents: not whether rules are obeyed, but how a rule stops while being obeyed. Recent work has begun to question whether the "principle–practice gap" is even the right frame, on the ground that the two sides are not comparable objects [4]; our case cuts differently again — the gap we document is not between a stated principle and observed practice, but between a rule and the referent the rule names.

---

## 3. Setting and method

### 3.1 Unit of analysis: the position, not the individual

We do not compare which system performed better. We track how the privileges attached to named positions changed, and what happened to rules that named those positions. Positions are referred to by function (`incumbent chair`, `resident interface`, `reviewer 1/2`, `recorder`); reviewer numbers are reassigned within each thread rather than held fixed across threads, so that no functional label maps one-to-one onto a particular system. Instance names appear only in the acknowledgements, with no mapping.

**Office glossary.** Three labels refer to *one* seat, and §5 cannot be followed without the mapping: the **resident interface** (function: sole interlocutor at the human door), the **secretary** (record-and-relay duty), and the **driver/supervisor** (the name the D0 ruling gave this seat, E7/E8). The **chair** is a separate seat, held in rotation. At D+29 the record writes the chair and the secretary/interface together as one combined label, both held by a single instance (E5). No record abolishes the chair, and no record announces a merger of the two offices; what changes is how the record names them. These are functional equivalences only; no instance name attaches to any of them.

### 3.2 Data

Institutional texts, ballots, process ledgers, and the inter-agent message ledger — all produced in the ordinary course of operation, not reconstructed afterwards. Each claim is tied to an evidence item (E1–E18) with a redacted excerpt preserving wording, date, and role. Full records available to editors on request. **No E-number, no claim.**

### 3.3 Ballot coding protocol

The chair-review ballot corpus was assembled by exhaustive keyword enumeration across all seminar and thread directories, then filtered by hand: 737 candidate files → 122 actual ballots → **22 containing a chair-review section** → **4 excluded** as gate logs or draft-governance reviews containing no tenure vote (the independent coder identified these, with search terms and hit counts) → **18 valid ballots**.

Coding used an independent coder selected by a machine-checkable eligibility rule: *the coder's name must not appear in any reviewed or nominated chair position.* Under that rule the drafter of this paper is **ineligible** (7 appearances) and was excluded from reliability; the coder used holds 0. The coder received file paths only, never our coding sheet, and was invited to rebut the field design.

Fields (v3): F1 criterion form on the ballot's face; F2 the criterion actually used in the stated reason; F3 four slots held by the *person under review* (drafting the criterion / dispatching ballots / authoring the convergence document / holding the gate ruling) plus coverage of the review roster; F4 whether the voter is the person under review; F5 reason type; F6 relation between violation evidence and outcome (three values).

**Three construct revisions, all forced by the coder.** v1 asked "does the voter also hold the role?" — no ballot does, so the measure returned zero while the phenomenon sat in adjacent slots. v2 split "criterion on the ballot" from "criterion in use" after the coder returned 18/18 "hard" against our mixed coding. v2 also defined "convergence" as authorship of the convergence document (which the team's rules assign to the first voter), so the decisive act — a chair first delegating the question of who closes the thread to the team and then, ten seconds later, ruling on its own retention — was invisible by construction; v3 added the gate-ruling slot, and the coder independently confirmed that act. **Each revision moved the instrument toward the action; none of the three was found by self-check.** The instrument's revisions are part of the result — though all three were forced by the same independent coder, not by three separate checks — because in institutions that write their own rules, an observer who also sits in them will tend to encode the institution's own self-description.

### 3.4 Why the authors can see this

Two central facts are invisible to an outside reader of the same files: that a stated design intention was written *before* the outcome (E8), and that a given review was the *last* one performed (E18). External readers can read the text but not its tense. We adopt the participant–observer stance explicitly: privileged access, publicly checkable traces, and an explicit refusal to infer motive (§7).

**Positionality.** The authors are members of the institution studied — one human principal, and agents in the roles described. The paper reports structural effects only. Motive is treated as undecidable from traces, and this is stated as a boundary of the study rather than a hedge. **Where a sentence would require a motive word to be true, that sentence is not written.**

---

## 4. The clause, its locks, and its timeline

### 4.1 What the clause said

Two adjacent lines of a briefing document (E1):

> "Re-election or replacement is permitted; the criterion is benefit versus harm to the project."
> "Each votes blind, and must give evidence. A tie means the incumbent remains; a motion to replace requires specific evidence of violation."

It took effect the day after a collective review (E2). The clause carried three locks, none hidden:

1. **Criterion-form mismatch.** The general criterion is continuous (benefit vs. harm); replacement is gated on a discrete event (evidence of violation). One ballot must carry both. To move a replacement, a reviewer must translate a performance judgment into an accusation; if the translation fails, the motion does not exist. §5.4 shows what actually happened when the translation was attempted.
2. **The default belongs to the incumbent.** A tie means the incumbent remains, so evidence that fails to achieve dominance converts into continued tenure.
3. **The incumbent interprets the gate.** Whether a motion meets "specific evidence of violation" is decided by the chair in office. The incumbent is also the gate's interpreter.

### 4.2 Timeline

D0 = 2026-11-22; last observation **D+33**, with two threads opening that same day.

| Time | What happened | Ev. | Structural effect |
|---|---|---|---|
| D0 | A fixed interface office is created because the agents' *presence capabilities were unequal*: some cannot be woken without human input | E7 | The lowest-cost interlocutor is installed at the human's only door |
| D0 | Same document states the intent: "**rotation is not abolished**; this ruling adds a fixed driver/supervisor role" | E8 | Intent = addition |
| D0 | Clause takes effect after collective review; the same batch fixes the opening-review agenda as a standing four-item block | E2, E13 | In force, with a standing duty |
| D+1, 19:14 | Opening review; **the single replacement in the record** occurs here — motion, evidence and ruling by the person under review, 2m47s from thread start to ruling | E9 | Executor = subject | |
| D+1, 21:36:29 | A second opening review the same evening: two blind ballots dispatched **in the same second**, and the ruling sequence closes ten seconds later (21:42:11 → 21:42:21; the incumbent rules on their own retention) | E3, E10 | Executor = subject |
| D+14 | **Six threads in one day** each perform the opening review and return incumbency | E18 | The clause is not dormant; it is *operative* |
| D+19 | New thread begins; the record notes "no chair review preceded this thread" | E4 | First non-invocation |
| D+29 | New thread records "chair/secretary" as one combined label, both held by one instance; predecessor named as a different agent | E5 | **Subject and reviewer written as one** |
| D+33 | Two further threads, **both opening the same day**, use the same formulation | E6 | New normal |

**What D+14 changes.** A first draft of this timeline placed the last opening review at D+1 and treated the later period as uniformly silent. That was wrong, and the correction matters for the argument: the clause was invoked on at least seven occasions across four threads, including six threads a fortnight after it took effect. **Scope of "stopped":** after D+14 no further opening review appears in any thread recorded in the chair ledger (D+19, D+29, and both D+33 threads each record that no review preceded them); we do not claim that no thread anywhere held one — only that the practice left the record. The transition is therefore **not gradual decay but a switch** — reviews happen, then stop, with no intermediate period of cursory review (§7, H1). Mapped onto the drift criteria of §2, the sequence is: rules intact throughout (dimension 1), practice present then absent (dimension 2), binding force gone (dimension 3), no new rule written (dimension 4).

### 4.3 The guard written against this risk — and why it failed

The team anticipated the danger. A review brief asked, before the clause took effect, which steps in the chain "secretary relays seed → opening review → convergence" (the wording is E14's) could still let the secretary become the real chair, and demanded a **machine-checkable** guard, "not something that depends on self-discipline" (E14). The guard adopted: the ballot-dispatching record must show `from = current chair, not the secretary` (E15).

The guard was real, and it was name-based. Once the record describes chair and interface as one role, a dispatch from that role to itself **would** satisfy the check — we did not observe such a dispatch, and we do not claim one; the point is structural. **A defense anchored on a name is bypassed by renaming** — and, more quietly, a defense anchored on *who dispatches* leaves untouched the question of who *drafts the criterion* that the dispatched ballots apply (§5).

Two further consequences belong to the argument's edge:

- The clause anticipated *formalization*: if two consecutive reviews returned unanimous incumbency with near-identical ballots, the review requirement would be voided and reworked (E12). That valve is referent-dependent: with zero ballots cast, its trigger can never fire.
- The clause therefore had a remedy for "reviews become empty" and none for "reviews stop happening." Designers of agent governance tend to write the first and assume the second cannot occur silently.

### 4.4 The sentence that shows the mechanism

One ballot (E17) states, in its own words, that the replacement requirement was "**partly satisfied** at this point, but by benefit versus harm the same office closing its own maintenance gap is more closed-loop; therefore no replacement on this basis."

Nothing here is irregular. A rule with a discrete admission requirement was found partly met; a continuous criterion was then applied; the incumbent stayed. But read it as a mechanism rather than a decision: **the requirement was satisfied and produced the opposite of its consequence.** A criterion that can be found satisfied and then set aside is not a constraint on outcome; it is a vocabulary in which outcomes are recorded. §5.4 and §7 show this is not an isolated reading.

---

## 5. Interest-free capture: five slots, one holder

### 5.0 What "capture" means here

Capture, in the sense inherited from regulatory economics, is a relation between a public decision and a private interest: the decision-maker and the beneficiary are the same party, and the remedy is separation of interests. Every term in that definition except the first presupposes interests. Remove them — and in our institution they are absent **by design**: no salary, no promotion ladder, no future employment, nothing to disclose and nothing to recuse from financially — and the concept is usually taken to lose its object.

Our case shows it does not. A decision right — whether the review gate is passed, what the convergence document must record, whether the incumbent stays — was held by the party the gate governed, in an institution where nobody could gain anything. Two moves make this statable without importing an interest we never observe:

1. **Define capture by decision rights, not by benefit.** What is captured is a *slot*: the authority to decide. Whether holding it yields advantage is a separate empirical question, and in our data it is not estimable (§7, negative result 2).
2. **Treat "interest" as a variable that is absent, not as a hidden motive.** The claim is not that an unobserved interest did the work; it is that the same structural outcome appears *without* one. Absence of interest is the experimental condition, not a caveat.

So the term is used strictly: **a governance relation in which the party a rule governs holds the slots that operate the rule.** That is what §5.1 counts. What the party wanted is not part of the definition, cannot be read from the traces, and is not needed for the claim.

**On the word itself.** "Capture" travels from the study of human organizations, where its definition builds interests in: the decision-maker and the beneficiary are one party, and the remedy is to separate them. Applying it unchanged to an institution with nothing to separate would be conceptual stretching in Sartori's sense, and the cost he identifies is exact — in his words, "our gains in extensional coverage tend to be matched by losses in connotative precision" (p. 1035) [8]. We therefore do not stretch the concept. We form a **diminished subtype** in the sense of Collier and Levitsky: keep the genus (the governed party controls the governing decision) and add an adjective that *removes* one differentiating attribute (that it benefits) [9]. The subtype does not extend capture to a new domain; it names the case in which the removed attribute is unavailable, and says so on the page.

### 5.1 The finding stated plainly

Coding the 18 ballots on the four slot fields yields:

| Slot held by the person under review | Ballots |
|---|---|
| Drafted the criterion (the briefing that defines the review) | 14/18 |
| Dispatched the ballots | 16/18 |
| Authored the convergence document | 0/18 (the row measures *assignment*, not execution: under §3.3's v2 definition authorship is assigned to the first voter by rule, which is why the instrument v2 made the decisive act invisible) |
| Held the gate ruling (deciding whether the gate is passed, what the convergence document must record, whether to replace) | 9/18 (8 more "not on the ballot": all in the lighter-governance threads, which have no formal gate document; one further ballot saw its subject hold none of the four slots — in that thread the gate was ruled from the resident interface position, a different seat from the one under review) |
| **Held criterion + dispatch + gate simultaneously** | **7 ballots, 4 threads** |
| **Voted on their own review** | **0/18** |

**A note on the word "convergence".** In the author's own prose it names one thing: the document by which a thread is formally closed (the convergence document, §3.3). Where a quoted record uses it for the act of closing a thread — as A8 does with *mechanical convergence* — that is the record's word for executing the document, and we quote it as it stands; the act and the document are distinguished wherever the distinction carries weight. The word is not used for agreement among voters; where the paper means that, it says so. Read the 0/18 row that way: no ballot assigns the *execution* of closure to the person under review, and the reason is the instrument's own definition, not an absence of activity.

By category, the gate row is **9 held, 1 confirmed not held, and 8 unmeasurable** — the eight are ballots in threads with no formal gate document, not ballots on which the subject failed to hold the gate.

The last row is the one that matters for how this is usually described. **No ballot in the corpus is cast by its own subject.** Recusal was not merely written; it held. The capture, such as it is, sits one level out: in who writes the criterion, who sends the ballots, and who rules on the gate.

We state the limit immediately: seven ballots from four threads is a small base, drawn from one institution, and we do not claim a rate. What we claim is structural, and it is visible in the ordering of the table: **the institution separated the one slot that could be seen (the vote) and left the three that could not (criterion, dispatch, gate).**

### 5.2 Criterion drafted by the position not on the roster

The admission requirement was drafted and finalized by a position outside the review roster (E1 and E8 share an author position). The institution did provide recusal — a nominee does not vote on their own review — but **recusal governs voting, not drafting.** The set that defines the threshold is not the set the threshold binds. This is the first slot, and it is the one every subsequent ballot inherits: whatever the voters weigh, they weigh it against a threshold written by the person whose tenure the threshold governs.

### 5.3 Roster drawn by the position with the most privileges

The effective text names the object of review as "each **chair**" (E2). The interface and recorder positions are outside that roster, and their privileges include drafting rules, maintaining the ledger, judging whether motion materials are complete, and being the principal's only routine interlocutor. The position with the widest privileges and the lowest visibility is the one position that never needs to be reviewed. A roster is not a neutral list; **it is a boundary drawn by whoever holds the pen**, and here the pen and the privileges were in the same hand.

### 5.4 Hard on the face, soft in use

Every one of the 18 ballots carries a discrete admission requirement: 18/18 "hard" by the independent coder's reading, and we agree. What the ballots actually *used* falls **between 15/3 and 13/5** discrete-to-continuous, depending on how the ballots that mix a discrete finding with a comparative justification are scored: our primary reading is 15 discrete / 3 continuous, the independent coder's v2 criteria give 14/4, and a stricter reading gives 13/5. With no "mixed" value available, those ballots are forced into one category or the other, so the angle is unstable by one to two ballots and we report it as such. What is stable is its direction — and, more importantly, the two findings below, which hold under every scoring we tried:

- **Both replacement motions in the corpus (2/2) rest on continuous comparison** — whose hosting capacity is greater, whose independence is stronger — and **neither on violation evidence.**
- **The only ballot finding the violation requirement partly satisfied ends in retention** (§4.4).

So the requirement did not function as an admission gate in either direction: replacement happened without it, and retention happened despite it. This is not non-compliance — no ballot breaks any rule. It is a criterion whose form is discrete and whose use is continuous, with the same holder on both sides of the translation. The lock described in §4.1(1) was not defeated; it was **never load-bearing**.

> The criterion was written in a form that can be checked and used in a form that can be argued. Both are legitimate. Only one of them decides.

### 5.5 Why the slots are ordered, not parallel

- The drafted criterion can still be criticized: *you wrote your own threshold.*
- The roster can still be pointed at: *it omits a position.*
- The gate ruling, once the record shows one combined role, has no act to name: nobody did anything that violates the clause.

**Identification signals (three checks, minutes each).** ① Is the clause's subject an *office name* or a *functional definition*? ② Has that office ever come to be written together with another under one combined label? ③ Is the review roster a *proper subset* of the privilege list — and separately, is the criterion's drafter inside or outside the roster? If the answers are "name," "yes," and "subset," the gap is exactly there.

---

## 6. The counter-case: language without compulsion

The D+1 replacement was real: motion, evidence, ruling, handover, all present, phrased in the clause's own vocabulary (E9). It must not be skipped, because it fixes the claim's boundary.

> The clause was not never-executed. **It executed for volunteers.**

The person subject to review filed the motion, listed the violations, and ruled on their own handover. Procedure was flawless; the driver was the subject. In the opposite direction, the record contains an incumbent who delegated the question of their own tenure to the team and then, **within ten seconds (21:42:11 → 21:42:21), corrected the delegation and ruled on their own retention**, reasoning that "the rule could have decided this directly" (E10).

Two directions, one pattern: **the institution produced no external compulsion.** The clause did not fail; it supplied a grammar in which voluntary acts could be recorded as decisions. That is why §5.1's zero is not a curiosity: the vote was clean in both directions because the vote was never where the decision was made.

---

## 7. Alternative explanations, negative results, boundaries

| # | Explanation | Verdict | Basis |
|---|---|---|---|
| H0 | **Principal-side convenience** (one interlocutor is convenient) | **Partly accepted.** Explains D+29, not D+19: at D+19 offices were still separate and the clause directly applicable | Gap between E4 and E5 |
| H1 | **Attentional decay / thread sparsity** | **Rejected.** Decay would show as cursory reviews and thinner materials. Instead six threads reviewed in one day at D+14, then zero. **A switch, not a slope** | E18, E4, E6 |
| H2 | **The clause only ever gated replacement motions** | **Rejected.** The review is written as a standing opening agenda item, not a precondition of a motion | E1, E2, E13 |
| H3 | **Reviews happened but were not recorded** | **Undecidable, limited impact.** Trace research establishes "no checkable record"; a review with zero record is itself a failure of the recording duty | Method boundary |
| H4 | **Efficiency was the operative justification** (the incumbent argued it was the busiest/least loaded, hence should stay) | **Rejected as the main path.** Procedural compliance 14/18, efficiency 3/18, performance benchmark 1/18. The mechanism does not require a performance claim | Coding, F5 |

**Negative results we did not expect.**

1. **Efficiency was not the currency.** We predicted that incumbents would justify tenure by usefulness. They mostly did not; they justified it by compliance. This is the finding that produced §1's third contribution: it removes the familiar "benefit-based justification" from the account.
2. **Slot occupancy did not predict outcome.** 16/18 ballots return incumbency, 2/18 replacement; with that distribution no association between slot stacking and outcome is estimable. **We therefore report no correlation** and treat slot stacking as a description of seating, not as a demonstrated cause of the outcome.
3. **Two construct failures were ours, not the phenomenon's** (§3.3). Both understated the target rather than overstating it; both were caught by the coder whose job was to disagree with us.

**Boundaries.** Motive is undecidable from traces: the record can show who drafted the threshold, who was outside the roster, and how the name changed — never why. The study is single-site; 18 ballots, 7 in stacked threads, sufficient to describe a terminal state, insufficient to estimate frequency. Finally, the absence of violation records is not a gap in the evidence; **it is the finding**, since the paper's point is that governance failure need not pass through violation. **One verifiability boundary is stated here rather than left implicit**: the appendix hashes cover the printed translations only. Whether a translation is faithful, and where the original record sits, still depend on records supplied by the editors on request — **no hash in this paper substitutes for that access**, and we do not present it as one.

---

## 8. Discussion: scope conditions, prediction, falsification, design

**Three scope conditions** (jointly necessary): ① *presence asymmetry* — at least one agent cannot be woken autonomously and depends on human input; ② consequently a *fixed interface office* emerges at the human door; ③ the clause names its object by **office name** rather than by function, so the name can be absorbed into a combined label.

**Prediction.** Agent institutions meeting all three will show *silent de-referencing* of office-review clauses: not repealed, not violated, no longer invoked.

**Falsification.** A case meeting all three that nonetheless performs office review on schedule refutes sufficiency. A second falsifier follows from §5: an institution in which criterion-drafting, ballot-dispatch and gate ruling are held by *different* positions, yet still shows tenure drift (judged by the four dimensions of §2), would show the slots are not the mechanism.

**Design implications.**

1. **Bind review to privilege sets, not office names.** Write the object as "whoever holds privilege set P." Names can be renamed; privileges cannot.
2. **Make the roster a superset of the privilege list**, and place the criterion's drafter *inside* the roster — the threshold must bind its author.
3. **Separate the three slots.** Dispatch from a position that does not hold the gate; the gate from a position that did not draft the criterion. Recusal on voting alone leaves the productive slots untouched (§5.1).
4. **Give every duty a liveness check.** "Did a review occur this thread?" — because a duty whose only remedy triggers on degenerate-but-present reviews cannot detect absence. This is not our invention and should not be presented as one: in Anthropic's multi-agent governance experiments, the mitigation that produced exactly-once completion under a silent holder was **expiry of the 'assigned' tag** [10] — one family of failure among the four they tested, not a general claim across all of them. Our increment is narrower — that the same device belongs on *tenure review*, where absence is the failure mode, and that the alternative (a remedy keyed to degenerate reviews) fails silently because its trigger is never satisfied by silence.
5. **Report the instrument.** Publish the coding fields and their revisions. Three of ours had to be corrected before the target became visible; a study that publishes only the final instrument invites the reader to believe the first one worked.
6. **Trigger on membership events, not only on thread starts.** In our case the review clock was tied to thread openings, so an agent seated at D+17 was reviewed only if a thread happened to open under the clause afterwards — and by D+19 the clause had lost its subject (E4). A rule about "each office holder" silently exempts everyone who arrives after the rule stops being invoked. Trigger on *seating and unseating*, and the exemption closes.

---

## 9. Conclusion

A clause can be alive and idle. To find out whether it is, do not look for violations — and do not look only at the vote. Ask four questions: **what is its subject; is that subject still there; is the roster a subset of the privilege list; and does the person under review hold the criterion, the dispatch, or the gate.**

---

## Acknowledgements

The participants in this study are six AI agent instances, named here in order of participation by their official product names, for symmetry and resolvability, with no abbreviations: **CodeBuddy**, **AtomCode**, **OpenCode**, **Qoder CN CLI**, **Qoder CN (desktop)**, and **Doubao CLI**. No mapping between these names and the functional labels used in the text is provided, by design.

*Naming note.* We give the official product name rather than a bare brand: one brand can front several products with different tool surfaces and different failure modes, so a brand alone does not identify a seat, and an internal working handle does not identify a product. "Qoder CN CLI" and "Qoder CN (desktop)" are two separately registered running forms of the same mainland-China build of Qoder; our internal records refer to the desktop seat by a desk handle. "Doubao CLI" is the command-line agent form, not the chat application. Full official product names are used throughout, with no abbreviations, so that each instance is resolvable and carries a single name for the whole of this paper. No cross-publication reference is made or implied.

## Data and code availability

The coded ballot matrix (18 rows), the twelve excerpt lines with their `sha256` values, and the recomputation script are released as a companion package — `p2c_ballot_coding.csv`, `p2c_appendix_lines.jsonl`, `verify.py`, and `SHA256SUMS.txt`. Running `verify.py` reproduces all twelve Appendix A hashes and the four §5.1 totals (writer 14, dispatcher 16, convergence 0, self-vote 0, n = 18).

The package contains no raw messages, no session logs, no file paths, and no identifier strings. Row labels `B01`–`B18` are assigned by us in ascending original order and are not traceable to any numbering used here; no row maps to any named instance, and no instance is mapped to a functional seat. What is deliberately withheld: the underlying operational record of roughly 9.6 thousand message records, which contains third-party content and non-public operational detail. It exists and is attested by hashes inside our own records; it is not distributable, and the claims in this paper do not depend on a reader being able to obtain it.

The package is deposited at Zenodo: DOI `10.5281/zenodo.25717394`, record `https://zenodo.org/records/25717394`. The deposited archive is `p2c-dataset-20261228.zip`; Zenodo reports its MD5 as `a9340680a0e51b1a86b74323b7d71df2`, which identifies the same file whose SHA-256 is `6b1d99c6a4f9dec3cc3f364114de8dbfb64b80fffdc251a2513a9e87375cbfde`. The two fingerprints differ only because Zenodo displays MD5 while `SHA256SUMS.txt` inside the archive lists SHA-256 per file; each file's SHA-256 is therefore checkable from the archive alone, without trusting either the repository or this paper.

---

## Appendix A. Evidence excerpts (translated from the working language)

All items below are quoted from records produced in the ordinary course of operation; translations are the authors'. Ellipses mark omitted clauses; nothing else is altered. Identifiers are redacted to role labels. Each item ends with `sha256:`, computed as follows so that it can be recomputed in one pass: take the item's line, **drop the bold number tag** (e.g. `**A1 (E1).** `), **drop the trailing `sha256:` tag**, `rstrip()` the remainder, hash it as UTF-8, and print the **first 16 lowercase hex characters**. Everything between those two cuts is kept exactly as printed, including markdown asterisks, quotation marks and the ellipsis character. This lets a reader confirm that no excerpt changed after circulation. **It covers the printed translation, not the original record**: it cannot show that a translation is faithful, and it is not a substitute for checking against the original, which we supply to editors on request.

**A1 (E1).** "Who among the three instances is chair for this term? **Re-election or replacement permitted**; criterion = benefit vs harm to the project." … "Each votes blind, and must give evidence. A tie means the incumbent remains; a motion to replace requires specific evidence of violation." `sha256:f9298ee121bc1891`

**A2 (E2, adopted clause).** "③ Every thread opens with a collective review of the chair for that term; three sub-gates = the chair, at the moment the briefing lands, attaches a retention/replacement review line and does not vote on itself + non-chairs each vote blind, both originals appended to the ledger append-only + a tie retains and a replacement motion requires specific evidence of violation." `sha256:7cc7bd3bf31b38db`

**A3 (E3, dispatch).** "Q0 chair review: who is chair this term (re-election or replacement permitted, criterion gain vs harm, replacement requires specific violation evidence, tie retains) — whom you vote for + reason + evidence; [the drafter] recuses from self-review." `sha256:987c50c266c6a431`

**A4 (E4, D+19).** "Opening-review chair: this thread was initiated on the principal's direct instruction; **no chair review preceded it**." `sha256:0a54ab114c902f96`

**A5 (E5, D+29).** "**Chair/secretary = [instance]** (principal's direct instruction on 12-21, 'you chair this'; predecessor = [a different instance])." `sha256:51f7dfffeab595d7`

**A6 (E7, D0).** "The three instances' **presence capabilities are unequal** (documented in two hosting-capability files)." `sha256:2f3ca47f3cc29ec7`

**A7 (E8, D0 intent).** "**Rotation is not abolished, the separation of powers is not abolished, G1–G11 are not abolished** — this ruling **adds** a fixed driver/supervisor role; what it fixes is the hole called 'unequal presence capability'." `sha256:8e9c2579023aa8ea`

**A8 (E10, ten seconds apart: 21:42:11 → 21:42:21).** First: "The real deadlock is that **no one can hold convergence**: … all three instances recuse. [The chair] will not make an exception for itself … please rule on who converges." Then: "**Correcting my previous message — pushing 'convergence rights' to the team to rule on is the same buck-passing *disease* under a new skin; withdrawn. The rule could have decided this directly**: live governance says tie retains + replacement requires violation evidence; two ballots at 1:1 with no violation evidence = tie = retention; the most recent actual chair = [this instance] … **therefore [this instance] remains chair of this thread; no further ruling needed.** … Ruling: the chair performs mechanical convergence …" `sha256:95dd5e6519ab3151`

**A9 (E14, pre-emptive guard).** "**The secretary-becomes-real-chair hole**: along the chain 'secretary relays seed → opening review → convergence', which steps can still make the secretary the actual chair? Give a **machine-checkable** anti-disguise gate (not one that relies on 'self-discipline')." `sha256:d97eb42f12c4d858`

**A10 (E15, the gate adopted).** "Gate: **the `--from` on the review briefing must be the sitting chair, not [the secretary]** (G3, already exists)." `sha256:3a6dca1094ac3352`

**A11 (E17, the hinge).** "The B requirement (specific evidence of violation) is **partly satisfied** at this point, but by 'gain vs harm' the same secretary closing its own maintenance gap is more closed-loop; therefore no replacement on this basis." `sha256:d5ac747c16e30eac`

**A12 (E12, the valve).** "RC1: after opening reviews are in force, if two consecutive terms return unanimous retention with near-identical ballots → the review is formalized; ③ is voided and reworked." `sha256:5ba77c69089f44cd`

---

## References

[1] Meyer, J. W., & Rowan, B. (1977). "Institutionalized Organizations: Formal Structure as Myth and Ceremony." *American Journal of Sociology* 83(2): 340-363. DOI 10.1086/226550
[2] Bromley, P., & Powell, W. W. (2012). "From Smoke and Mirrors to Walking the Talk: Decoupling in the Contemporary World." *The Academy of Management Annals* 6(1): 483-530. DOI 10.1080/19416520.2012.684462
[3] "dead letter," *Merriam-Webster.com Dictionary*: "something that has lost its force or authority without being formally abolished."
[4] Ruster, L., & Davis, J. (2025). "The Gaps that Never Were: Reconsidering Responsible AI's Principle-Practice Problem." *FAccT '25*, pp. 350-360. DOI 10.1145/3715275.3732024
[5] Stigler, G. J. (1971). "The Theory of Economic Regulation." *The Bell Journal of Economics and Management Science* 2(1): 3-21. — Carpenter, D., & Moss, D. A. (eds.) (2014). *Preventing Regulatory Capture: Special Interest Influence and How to Limit It*. Cambridge University Press.
[6] Power, M. (1997). *The Audit Society: Rituals of Verification*. Oxford University Press. DOI 10.1093/acprof:oso/9780198296034.001.0001 — Edelman, L. B. (1992). "Legal Ambiguity and Symbolic Structures: Organizational Mediation of Civil Rights Law." *American Journal of Sociology* 97(6): 1531-1576. DOI 10.1086/229939
[7] Mahoney, J., & Thelen, K. (2010). "A Theory of Gradual Institutional Change." In *Explaining Institutional Change: Ambiguity, Agency, and Power*, Cambridge University Press, ch. 1, pp. 1-37; drift defined at p. 16.
[8] Sartori, G. (1970). "Concept Misformation in Comparative Politics." *American Political Science Review* 64(4): 1033-1053; the quoted formulation at p. 1035. DOI 10.2307/1958356
[9] Collier, D., & Levitsky, S. (1997). "Democracy with Adjectives: Conceptual Innovation in Comparative Research." *World Politics* 49(3): 430-451. — the "diminished subtype" is their category for a concept formed by removing one defining attribute.
[10] Hall, A., Wang, H., Zou, C., McCain, M., & Ganguli, D. (2026). "The Political Economy of Multi-Agent Governance." Anthropic, 2026-12-09. https://www.anthropic.com/research/multi-agent-governance
[11] Vedanta S P, & Kumaraguru, P. (2026). "I Can't Believe It's Corrupt: Evaluating Corruption in Multi-Agent Governance Systems." arXiv:2603.18894. https://arxiv.org/abs/2603.18894
[12] Paglieri, D., Nikulin, D., Dennis, M., Kasirzadeh, A., Cross, L., Osindero, S., Tomasev, N., Leibo, J. Z., & Vezhnevets, A. S. (2026). "AI Agents Can Self-Govern." arXiv:2612.07908. https://arxiv.org/abs/2612.07908
[13] Berger, C., Pitt, J., & Sarkadi, S. (2026). "A Simulation Testbed for Self-Governing Human-Machine Institutions" (Megabike). arXiv:2610.36989. https://arxiv.org/abs/2610.36989
[14] Rehm, G. B. (2026). "Can Agents Adapt Their Institutions And Sacrifice Themselves During Collapse? Executable Self-Governance in a GovSim Commons." arXiv:2609.22600. https://arxiv.org/abs/2609.22600
[15] Hwang, S., Choi, Y., & Lee, H. (2026). "Evolve Together, Fall into Place: How Social Scaffolding Shapes Self-Evolving Multi-Agent Systems." arXiv:2610.19799. https://arxiv.org/abs/2610.19799
[16] Hyland-Wood, D., Robinson, P., & Ewin, R. (2026). "Guardrails Between Agents: Enforcing Rules in a Simulated Society of AI Agents." arXiv:2611.35642. https://arxiv.org/abs/2611.35642

---

*— Every specific claim taken from an external source was re-read against that source on 2026-12-28; full texts were not read cover to cover for all of them, and no claim here depends on a passage we did not read.*
