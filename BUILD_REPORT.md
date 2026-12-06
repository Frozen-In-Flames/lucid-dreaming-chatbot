# Build report: Lucid Dreaming Chatbot v1.0.0

Built and shipped Dec 6, 2026, exactly per the verified name sheet at
`~/workspace/research/name-sheet-lucid-dreaming-chatbot.md` (Edition 175,
"The Dreamer's Awakening: How Consciousness Shapes Our Reality in a
Simulated Universe", May 30, 2023, by Aries Hilton).

Repo: https://github.com/Frozen-In-Flames/lucid-dreaming-chatbot
Release: https://github.com/Frozen-In-Flames/lucid-dreaming-chatbot/releases/tag/v1.0.0
License: Apache-2.0. Python 3.10+, standard library only, no network,
no storage, no accounts, no trials, no spend.

## What was built

- Knowledge base of 5 entries, quoted verbatim from the article: the 3
  exact-match questions and answers from the printed code (what lucid
  dreaming is, its benefits, how to learn it: reality testing, dream
  journaling, wake back to bed, MILD) plus the 2 sample-output pairs
  printed in the article (the flying-dream response and the
  learning-tips response). Normalized matching plus a small keyword
  fallback for rewordings.
- Story bank: the article's 3 first-person stories verbatim, wired in
  so the user can ask for a story. Dealt without repetition until all
  three have been told, then reshuffled.
- Dream-scenario generator: the article's two variants merged into one
  table (5 settings, 9 events), output "You are dreaming that you are
  in {setting}. {event sentence}." with the dreamer's name used in the
  scenario. Optional `--seed` flag reproduces the same scenario.
- Nested "dream within a dream" mode: outer scenario plus inner
  scenario, labeled outer and inner, same seed reproduces the same pair.
- Conversation loop: greet, explain the three things it does, route
  each line to the knowledge base, story bank, or generator, repeat
  until the user types "quit" or "bye" (any case), then exit cleanly.
  Unknown questions print exactly "I don't know the answer to that
  question."
- Scripted demo runner replaying `demo/conversation.txt` (the article's
  five sample pairs verbatim as its first five exchanges) and recording
  the full output as `demo/transcript.md`.
- Non-medical disclaimer in the README and in the startup output. No
  instructions for obtaining or using DMT or any substance. The Alex
  story is summarized and linked, not republished in full.

## Printed-code defects repaired, not reproduced

- `requests.get` used without importing `requests` (only `random` was
  imported). v1 has no network code at all.
- `get_random_story()` defined but never called. v1 wires it in.
- The main loop had no exit command. v1 exits cleanly on `quit`/`bye`.
- Both generator variants asked for the name and never used it. v1 uses
  the name in the event sentence.
- Sample pairs 4 and 5 cannot be produced by the printed code. v1
  implements them as knowledge entries.
- API extensions (DreamViews, Google Search, Wikipedia, NLTK) are out
  of v1: the printed extension code cannot work as printed (missing
  key, wrong Wikipedia indexing, NLTK label-versus-text bug).

## Claim statuses and proofs

- Claim 1 (answers the core questions, matching rewordings): PROVEN.
  Tests feed all 5 questions in exact wording and in reworded,
  differently cased, and differently punctuated forms; the demo
  transcript shows all 5 answered.
- Claim 2 (fresh scenario every run, name used, seed reproduces):
  PROVEN. Seed determinism tests (seeds 0, 1, 42, -7, 20230530);
  distribution run of 500 unseeded generations: every setting and
  every event appears, max setting share under 0.4, max event share
  under 0.35; name-appearance test.
- Claim 3 (stories on request): PROVEN. Repeated requests return only
  the 3 article stories and all 3 appear; the demo shows a story
  request and reply.
- Claim 4 (nested dream within a dream): PROVEN. Fixed-seed pair
  reproduction, outer/inner labels, both parts well formed
  (setting plus event); the demo shows one nested scenario.
- Claim 5 (fails honestly): PROVEN. Gibberish, empty message, and
  unknown questions return exactly "I don't know the answer to that
  question."; the demo shows one unknown question and its fallback.
- Claim 6 (fully offline): PROVEN. Socket-disabled run of the demo and
  a full chat session; source scan finds no network import; no file
  created during a normal session (verified in a clean temp directory).
- Claim 7 (helps people explore their subconscious and develop
  creativity): UNPROVEN. No user study exists; the demo transcript is
  one scripted run, not a result.

## Measured results

- 47 unit tests, all passing, in the repo and in a fresh clone.
- Live CLI check: every answer matches the article text; every
  scenario is a setting plus an event with the dreamer's name; the
  nested scenario is labeled outer and inner; the unknown question
  gets the honest fallback; `quit`/`bye` exit cleanly with exit 0.
- Fresh-clone verification: clean clone to /tmp, fresh venv, `pip
  install -e .`, 47 tests green, demo run exit 0, `--dream --seed 42`
  reproduces "You are dreaming that you are in a forest. Alex meets a
  talking animal.", interactive CLI exit 0.
- Zero em dashes in any shipped file (verified with grep).
- No file is created during a normal session; nothing is stored or sent.

## Open questions carried forward

- Name-sheet open question 8 (DMT wording): v1 answers a DMT question
  with a short factual note that the program does not cover that topic,
  plus a pointer to the article. The wording is: "This program does
  not cover that topic. The article this chatbot is built from
  discusses DMT in its story section, 'The Dreamer's Journey':
  https://www.linkedin.com/pulse/dreamers-awakening-how-consciousness-shapes-our-reality-aries-hilton/"
  This choice was made for v1 so the build could ship; it is recorded
  here as open question 8 carried forward, and Aries's word can change
  it in a later version.
- Name-sheet open questions 1-7, 9, 10 (repo name, generator split,
  sample-pair inclusion, DreamViews API, extension reimplementation,
  seed/count flags, nested in v1, README framing, Claim 7 user study)
  remain open as recorded in the name sheet; none blocks v1.
- The book build's llama server on port 8080 was not touched during
  this build.
