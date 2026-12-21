# Room-booking pilot

This worked example uses fictional counts, observations, people and revisions. Jordan is the pilot owner. The alternate proof below is hypothetical.

## Owner report

<a id="report-r1"></a>
**R1 · Recommendation.** Hold at the current pilot size. The confirmation rate went up, and the import route let the same room be booked over an existing reservation. [Strategy](#seat-strategist) · [Architecture](#seat-architect).

<a id="report-r2"></a>
**R2 · Confirmations.** Confirmed requests divided by eligible booking requests in each period. [Operations](#seat-operator).

| Period | Confirmed requests | Eligible requests | Rate |
| --- | ---: | ---: | ---: |
| Baseline | 80 | 100 | 80% |
| Pilot | 92 | 100 | 92% |

The rate rose **12 percentage points**. These figures count confirmations and do not establish reservation integrity.

<a id="report-r3"></a>
**R3 · What happened.** On the test copy, Room A had a 10:00–11:00 booking. The web form rejected a 10:30–11:30 overlap, while the import accepted it. The web form allowed an 11:00–12:00 adjacent booking. Import adjacency was untested. Customer impact is unknown, and we do not know how often the defect occurs. [Support](#seat-support) · [Engineering](#seat-engineer).

<a id="report-r4"></a>
**R4 · Who checks next.** Engineering repairs the write rule and checks overlap, adjacency and competing writes on both routes. Architecture traces all writers and checks the fit of the shared rule. Support repeats the original import and verifies the original reservation is intact. Operations independently walks the guest booking and staff rejection and recovery experience. [Engineering](#seat-engineer) · [Architecture](#seat-architect) · [Support](#seat-support) · [Operations](#seat-operator).

<a id="report-r5"></a>
**R5 · When to decide.** Strategy brings expansion to Jordan when Engineering, Operations and Architecture supply evidence on the same candidate, including the Support repeat. Jordan decides whether to expand. [Strategy](#seat-strategist).

## Shared evidence record

**Decision B1.** Should we expand the pilot? Jordan owns the expansion decision. Strategy owns the analytics questions about comparable counts, reservation integrity and uncertainty. The test-copy authority covers reproduction and approved repairs there. It grants no expansion approval.

**Invariant.** Two active reservations for one room cannot overlap. One may begin when the other ends. Every writer must enforce the same rule. The comparison source is the fictional eligible-requests ledger `request-ledger-r1`. The behavior source is the fictional authorized test copy at `booking-pilot-r7`.

| Seat return | Performed by | Checked by | Source and revision | Report lines |
| --- | --- | --- | --- | --- |
| [S1 · Support](#seat-support) | Sam, reproduction | Riley independently confirmed the import overlap. Sam's post-fix repeat is pending. | Import and stored reservations · `booking-pilot-r7` | [R3](#report-r3), [R4](#report-r4) |
| [A1 · Architecture](#seat-architect) | Avery, assessment | Independent assessment checker unknown. Avery's candidate fit review is pending. | Support reproduction and Engineering route trace · `booking-pilot-r7` | [R1](#report-r1), [R4](#report-r4) |
| [E1 · Engineering](#seat-engineer) | Riley, route checks | Sam corroborated the import overlap only. Morgan's independent candidate QA is pending. | Web and import tests · `booking-pilot-r7` | [R3](#report-r3), [R4](#report-r4) |
| [O1 · Operations](#seat-operator) | Morgan, count review | Morgan checked the ledger counts. Independent ledger verification is unknown. Candidate walkthrough pending. | Eligible-request counts · `request-ledger-r1` | [R2](#report-r2), [R4](#report-r4) |
| [ST1 · Strategy](#seat-strategist) | Casey, recommendation | Team review of the candidate evidence is pending. Jordan holds decision authority. | S1, A1, E1, O1 · `booking-pilot-r7` and `request-ledger-r1` | [R1](#report-r1), [R5](#report-r5) |

<a id="seat-support"></a>
### S1 · Support

- **Finding and source.** A staff member reported that an import could create a second booking over an existing one. Sam reproduced it on the authorized test copy at `booking-pilot-r7`. Seed Room A 10:00–11:00. Submit 10:30–11:30 through import and look up the stored bookings. The second reservation appeared alongside the first. The report establishes a reproduction on this copy. Frequency and customer impact remain unknown.
- **Owner and recheck.** Sam sends the seed and expected rejection, actual stored result, route and revision to Engineering. After repair, Sam repeats the same import and checks the rejection and the unchanged original reservation. The post-fix check is pending. [Report observation](#report-r3) · [Report owners](#report-r4).

<a id="seat-architect"></a>
### A1 · Architecture

- **Finding and source.** Avery reviewed Support’s reproduction and Engineering’s route trace at `booking-pilot-r7`. The web and import writers can create the same kind of reservation but behaved differently against the overlap rule. Route-specific fixes would require each writer to maintain the same condition. Recommend one shared write rule as the simplest arrangement that protects the invariant. Trace any other path that writes reservations before calling coverage complete.
- **Owner and recheck.** Give Riley the shared rule and writer inventory. Avery reviews the actual repaired revision for fit, coverage and remaining exceptions after Engineering checks it. That review is pending. [Recommendation](#report-r1) · [Report owners](#report-r4).

<a id="seat-engineer"></a>
### E1 · Engineering

- **Finding and source.** Riley traced both writes and compared them on `booking-pilot-r7` using an isolated fixture per route. With Room A 10:00–11:00, web rejected 10:30–11:30 and import committed it. With a fresh original reservation, web allowed 11:00–12:00. Import adjacency and simultaneous competing writes are untested.
- **Owner and recheck.** Riley implements the shared write rule within scope. Repeat the overlapping and adjacent times on both routes. Send two competing valid attempts for one initially free slot and verify only one commits. Read back stored state and preserve the original. Hand Morgan the exact candidate revision, route receipts and user expectations for a free slot, a rejected import, recovery and the visible original. Candidate and independent checks are pending. [Report observation](#report-r3) · [Report owners](#report-r4).

<a id="seat-operator"></a>
### O1 · Operations

- **Finding and source.** Morgan checked the fictional `request-ledger-r1` counts. The baseline had 80 confirmations among 100 eligible requests. The pilot had 92 among 100. The definition is the same for both periods. Test-copy results and these totals do not establish real customer exposure to overlaps.
- **Owner and recheck.** Morgan independently walks the exact repaired revision Riley hands off. A guest can book a free slot. A staff member can see an overlap rejection, change the imported request to an available slot and retry. The original reservation remains visible throughout. Record the observed results with the revision and send failures to Support. The independent walkthrough is pending. [Report measure](#report-r2) · [Report owners](#report-r4).

<a id="seat-strategist"></a>
### ST1 · Strategy

- **Finding and source.** Casey asks whether more eligible requests became confirmations and whether the service protects reservations on all writers. [O1](#seat-operator) supports a 12-point improvement. [S1](#seat-support) and [E1](#seat-engineer) show an integrity failure. [A1](#seat-architect) supplies the shared-rule recommendation and fit check. Customer impact remains unknown.
- **Owner and recheck.** Casey recommends holding at the present pilot size. Casey will review Engineering’s exact candidate test evidence, Operations’ independent walkthrough and Architecture’s fit check together. The gate also includes Support’s repeat of the original case. Bring the expansion choice to Jordan when the evidence is in. Jordan owns approval. [Recommendation](#report-r1) · [Approval gate](#report-r5).

<a id="varied-input"></a>
## Varied input · Evidence closes the integrity gate

Change one deciding input. Assume the shared record now includes passing, attributed results on the same fictional candidate `booking-pilot-r8`. Engineering checks overlap, adjacency and competing writes across the traced writers. Support repeats the original import and confirms the first reservation remains intact. Operations independently checks free-slot booking and staff recovery and sees the intact reservation. Architecture confirms the shared rule covers each writer. These are hypothetical results only.

| Report line | Replace with |
| --- | --- |
| [R1](#report-r1) | Bring the expansion decision to Jordan. Confirmations improved and the required reservation-integrity checks passed on the candidate. Keep the pilot at its current size while the decision is pending. |
| [R3](#report-r3) | The earlier import accepted an overlap on the test copy. On the candidate the verified writers rejected overlaps, allowed adjacency and behaved consistently under competing writes. Customer impact remains unknown. |
| [R4](#report-r4) | Strategy reviews the linked Engineering, Support, Operations and Architecture results for the candidate and hands the expansion choice to Jordan. |
| [R5](#report-r5) | Approval pending. Jordan decides whether to expand. |

[R2](#report-r2) stays at 80/100 and 92/100 because the new test evidence supplies no additional analytics observations.
