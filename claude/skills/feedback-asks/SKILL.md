---
name: feedback-asks
description: Choose who to ask for feedback on yourself and write the questions for each person, so the answers give specific examples of strengths and gaps for a performance review or a promotion case. Use when asked to prepare feedback requests, pick peers for 360 or annual review feedback, write "feedback on self" questions, or draft the message that goes before a feedback request.
---

# Feedback asks

Write one file the user can copy from: who to ask, why, the questions for each person, a short heads-up message, and a private map of which answer supports which strength. Never send anything. The user sends every message.

## 1. Set the frame

- **Period:** ask the user what period the feedback covers. Default to the review period.
- **Target level:** ask which level or role the user is working toward, and read its framework if one exists. Keep the level out of every question and message the reader sees.
- **Strengths to evidence:** take the dimensions the user rates strongest against the target level. These are the ones other people's words should support.
- **Open questions:** write 4–6 things the user can't answer about themselves. Each one is a question only other people can answer, e.g. "is it safe to disagree with me?"

## 2. Choose the people

- **Rank by touch-points.** Count shared threads, code reviews both ways, tickets, document comments and meetings in the period. Read private messages only when the user says to.
- **Cover different views.** Pick 5–7 people, including:
  - the closest peer
  - someone who disagreed with the user
  - a stakeholder outside the user's function
  - someone the user coached
  - a lead or senior person from another team
  - someone who gave critical feedback
- **Lower the priority** of anyone who gave feedback in the last cycle, unless the questions ask them for a different side.
- **Add 3–5 backups.** Give each one questions, but no heads-up message.
- **Write one "why them" line per person.** Name what they saw first-hand.

## 3. Gather each person's examples

- **List the top 5 strong examples** each person saw: what the user did, the number, what the person said or did about it, and the link. Map each example to one strength from step 1.
- **List the top 3 that went less well:** a pushback, a miss, a slip, or a request still open.
- **Verify every figure and link** against the source. Never infer impact from a title.
- **Check for open friction** in the last two weeks. Flag it, and suggest the user settles it before sending a request.
- **Save the raw lists** next to the asks file, one per person. Mark items found only in private messages.
- **Delegate** when there are more than three people: one background agent per one or two people, each told what is already known.

## 4. Write the request

Every request has five questions at most:

1. **Shared, positive:** "If anything I did since [month] made your work easier, what was it? Please name the piece of work, so I know what to keep doing."
2. **Shared, change:** "What is one thing I should change? Small things count. I would rather hear it now than next year."
3. **Per person, positive:** name one or two of their strong examples from step 3, then ask whether it made a difference. Allow "no".
4. **Per person, critical:** name the known criticism or miss first, then ask what to do differently.
5. **Shared, optional:** "Is there anything you would like my manager to know about working with me?"

Open every request with the same three or four sentences: what it is for, that the user can't always see how their work lands, "please be honest, good or bad", and "short answers are fine".

## 5. Word the questions

- **Ask from humility.** Write "if anything", "was any of it useful", "or did it add work", "it's fine if the answer is no". Never presume the work helped.
- **Name a concrete example** in every per-person question. A named piece of work gets a specific answer. A general question gets general praise.
- **Ask about the effect on others,** not the work itself: did it change how the team works, save time, help another team.
- **Ask for a fix, not a verdict.** Write "how should I keep you informed when work slips?", never "can you rely on me?". A verdict sits in the review where the manager reads it, and it lands hardest on the user's weakest area.
- **Name one known miss, not a list.** One miss with a request for advice reads as self-awareness. Two or more read as a case against the user.
- **Never ask someone junior to judge the user in a form the manager reads.** Ask what would make it easier for them instead.
- **Name criticism before they have to.** "You said the post felt like calling people out" makes the next answer easier to give.
- **Never name the level, promotion or the framework** in anything the reader sees.
- **Never quote a private message** in a form the manager can read. Refer to the topic instead.
- **Credit the person** where they built on the user's work. Write "you turned my themes into the rules", not "my themes became the rules".
- **Keep each question to two or three short sentences.** Use plain words and no jargon.

## 6. Write the heads-up message

- Write one chat message per main person, sent before the formal request, in the user's usual chat register.
- Say why them in one sentence, how many questions, and by when. Ask for honest answers, good or bad.
- Keep it to about six short sentences. Leave dates as `[date]`.

## 7. Map the answers to the strengths

- **Add a private table:** person, which strength their question 3 evidences, and the framework statement in short.
- **Add a "who answers what" table** from the open questions in step 1. Every open question needs at least two people.
- **End with a checklist:**
  - thank each person within a day, and name one thing you will change
  - put positive quotes next to their strength in the self-assessment
  - put critical quotes under feedback received, with what you changed
  - act on a point two or more people make, not on the sharpest single comment

## 8. Output

- **File:** one markdown file in the user's private notes. Order: what I want to learn, how to ask, the request, per person, backups, the answer map, the checklist.
- **Capitalisation:** standard capitalisation in the request text. Match the user's own register in chat messages.
- **Hand over:** list who is on the list and why, flag any open friction, and say that nothing was sent.

## Worked case

A per-person block for a close peer who reviews the user's code and disagreed with them recently:

> ### Alex
>
> **Why them:** we reviewed about 90 of each other's PRs, and they turned my review notes into the team's code rules.
>
> 3. Since spring we've reviewed about 90 of each other's PRs, and you turned my review notes into the team's rules. Has any of that changed how you or the team write code? Or has it made little difference?
> 4. When you've disagreed with me, on the controls design or more recently on the migration, did you feel I listened? On shared work, do I leave you enough room, or do I take too much myself?
>
> **Message:**
>
> > hi alex, i'm asking a few people for feedback for my review. you've seen more of my work than anyone this year, and you tell me when i'm wrong. i'll send a request with a few short questions. honest answers help most, good or bad. could you reply by [date]? thanks!

Its line in the answer map:

> | Alex | Quality standards, knowledge sharing | Improves the standards and helps others meet them |
