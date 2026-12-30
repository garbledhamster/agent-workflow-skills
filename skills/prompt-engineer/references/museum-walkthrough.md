## Approved museum walkthrough

This walkthrough adapts the original interaction for reuse. The museum questionnaire is a simulated reply. Readiness notes show the inputs needed for later execution. Each copyable prompt can run with or without a preferred name.

## A v1 · What Prompt Engineer shows you


**Opening alignment.** We’re drafting the kickoff for Builder’s Domain Expert in chat. It should open every run with a mini questionnaire, keep the three existing presets, and let you review the expert setup before work begins.

**Confirmed brief.** The questionnaire should recommend what you’ll get, show what it will contain, and explain why it fits. The replay uses a one-room museum exhibit children can explore without a staff guide. The age range is open.

**Copyable prompt**

```text
PURPOSE
Draft the Builder’s Domain Expert kickoff so the user can review the
recommended expert setup and eventual deliverable before work starts.

INPUTS
[USER-NAME] = optional preferred name for the current user
[IDEA] = A small, one-room museum exhibit children can explore on
  their own, with no staff guide.
[PRESETS] = Entrepreneurship, Web Development, Psychology.
[REVIEW CHANNEL] = this chat.

DEFAULTS
Use [USER-NAME] only to address the current user when supplied.
If absent or blank, use “you” and continue without asking for a name.
Use what the brief already establishes. Recommend a different specialty
when it fits the idea. Keep the three presets as maintained examples.

RETURN
1. A reusable five-question mini questionnaire for the start of every
   run. Cover job, domain, hands-on experience, proof, and output.
   For each field, ask an open question and recommend an answer with
   a short reason tied to the idea.
2. One filled museum example. In Output, name a specific deliverable,
   say what it will contain and why it fits, and show a short sample
   of what the user would receive. In Proof, name what the user could
   observe to judge whether the recommendation worked.
3. Invite the user to approve or change the setup before the expert starts.

CHECK
Can the user name the deliverable, picture what will be in it, understand
why it fits the idea, and tell what they can approve or change?
IF a missing detail would change the recommendation or its check →
  show the open detail and explain what depends on it.

STOP
Return the chat draft and wait for explicit confirmation.
Keep expert work, skill and workspace edits, installation, and
publishing outside this run.
```

## B v2 · What the downstream agent returns


**Museum example:** A one-room exhibit children can explore without a guide. Pick an option for each question or answer in your own words. Entrepreneurship, Web Development, and Psychology remain available as presets.

| Question | Choices | Recommendation and why |
|---|---|---|
| **1. Job. What should the expert help you do first?** | **A.** Prototype one self-guided activity (Needs an exhibit concept from the owner). **B.** Map the visitor’s route through the room (Needs the room layout from the owner). | **A.** One station lets you see whether children can get started on their own before you lay out the rest of the room. |
| **2. Domain. Which specialty should lead?** | **A.** Children’s exhibit design (Available now as a proposed specialty). **B.** Museum visitor experience and wayfinding (Available now as a proposed specialty). | **A.** The first decision is how a child uses the activity. B fits if finding the route through the room is the main challenge. |
| **3. Experience. What should the expert have done before?** | **A.** Built and tested self-guided stations in small museums (Available now as a proposed qualification). **B.** Adapted staff-led museum activities for independent use (Available now as a proposed qualification). | **A.** You’re starting with a self-guided exhibit. B fits if you already have a guided activity you want to adapt. |
| **4. Proof. How should we check that it works?** | **A.** Observe first-time visitors trying a rough station prototype (Needs a prototype and visitor access from the owner). **B.** Observe visitors during a short pilot in the actual room (Needs the room and visitor access from the owner). | **A.** A rough prototype lets you see where children hesitate before you commit to the layout. Watch whether they find, start, and finish it without an adult prompt. |
| **5. Output. What should you get back?** | **A.** A one-page prototype plan (Needs an exhibit concept from the owner). **B.** An annotated sketch from a child’s point of view (Needs the exhibit concept and room layout from the owner). | **A.** The plan gives you enough to try the activity: station location, what children see first, draft instructions, and an observation checklist. B fits if your main question is what children notice first. |

**A concrete sample from the recommended plan**

> **What children see first:** One picture card is already matched to its object. A row of open spaces shows where the remaining cards go.
> **What you record:** Did the child notice the first match and place another card without help?

**Before the expert starts:** What age range should the station serve? That affects the wording, how high the materials can sit, and what counts as independent use. If you change the job, the expert will revisit the recommendations that depend on it before asking you to approve.

## Copyable museum prompt with the B v2 return requirement

This version applies the B v2 choices in the receiving agent’s `RETURN` instructions. The A v1 interaction appears above with the same optional name input.

```text
PURPOSE
Draft the Builder’s Domain Expert kickoff so the user can review the
recommended expert setup and eventual deliverable before work starts.

INPUTS
[USER-NAME] = optional preferred name for the current user
[IDEA] = A small, one-room museum exhibit children can explore on
  their own, with no staff guide.
[PRESETS] = Entrepreneurship, Web Development, Psychology.
[REVIEW CHANNEL] = this chat.

DEFAULTS
Use [USER-NAME] only to address the current user when supplied.
If absent or blank, use “you” and continue without asking for a name.
Use what the brief already establishes. Recommend a different specialty
when it fits the idea. Keep the three presets as maintained examples.

RETURN
1. A reusable five-question mini questionnaire for the start of every
   run. Cover job, domain, hands-on experience, proof, and output.
   For each field, ask an open question and recommend an answer with
   a short reason tied to the idea.
   For each field, offer distinct, viable choices and a free-text answer.
   Label each choice Available now or Needs with the specific missing
   input or capability and who can supply it. Recommend one choice
   and explain why it fits. Revisit dependent
   recommendations when the user changes an earlier choice.
2. One filled museum example. In Output, name a specific deliverable,
   say what it will contain and why it fits, and show a short sample
   of what the user would receive. In Proof, name what the user could
   observe to judge whether the recommendation worked.
3. Invite the user to approve or change the setup before the expert starts.

CHECK
Can the user name the deliverable, picture what will be in it, understand
why it fits the idea, and tell what they can approve or change?
IF a missing detail would change the recommendation or its check →
  show the open detail and explain what depends on it.

STOP
Return the chat draft and wait for explicit confirmation.
Keep expert work, skill and workspace edits, installation, and
publishing outside this run.
```
