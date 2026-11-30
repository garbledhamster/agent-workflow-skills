# <Subject> · Rebuild Framework

## Job and scope

- **Reader and core job** · <Who needs to accomplish what. Define one observable successful result.>
- **Subject and evidence** · <Version, environment, sources, and access limits.>
- **Boundaries** · <What must carry over, which decisions may change, and which important details remain unknown.>

## How to use this framework

Start at the entry point for the chosen job. Follow the worked case and component IDs through data changes and dependencies. Read the open choices before building. Build in the listed order and verify the resulting behavior under the stated conditions.

## Component inventory

Repeat the entry for each meaningful component. Link to the Visual Proof and Distribution and Operations items it touches.

### <Component ID> · <Name>

- **Responsibility and owner** · <Job, path or symbol, entry point, state or rule it owns.>
- **Contract** · <Inputs, outputs, invariants, permission or trust boundary where relevant.>
- **Relationships** · <Dependencies, storage and state changes, other components and operations IDs.>
- **Failure and recovery** · <Supported behavior and what remains unknown.>
- **Verification and evidence** · <Observable check, source IDs, evidence status and conditions.>

## Build order and checks

1. <Implement or configure a component. Give an observable check for this step.>
2. <Connect the next dependency and exercise the expected result.>
3. <Replay the core job and one relevant failure or exception.>

## Worked case

- **Trigger and starting state** · <User action, message, or command and prerequisites.>
- **Trace** · <Visual, component, and operational IDs in order with inputs and actual or expected effects.>
- **Result and verification** · <What a reader can observe and check, and under which conditions.>
- **Evidence and open choices** · <What is observed or inferred, what is unknown, and the evidence or design choice needed to proceed.>

## Evidence index and open decisions

| ID | Source or check | What it supports | Status and limits |
| --- | --- | --- | --- |
| <E-ID> | <Source location, version or observation> | <Claim> | <Observed, inferred, unknown or inapplicable> |

## Blank for the next use

**Subject and version** ___ · **Reader and core job** ___ · **Scope and access** ___

**Component and owner** ___ · **Entry point and contract** ___ · **Dependencies and state changes** ___ · **Failure or recovery** ___ · **Evidence ID and status** ___

**Build order** ___ · **Worked trigger and trace** ___ · **Observable result and check** ___ · **Open choices and next evidence** ___
