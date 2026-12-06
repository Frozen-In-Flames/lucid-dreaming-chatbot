# Lucid Dreaming Chatbot

A local Python chatbot that teaches lucid dreaming and deals you a random dream scenario to explore. No account, no cloud, no data leaves your machine.

This is a build of the design described in Astral Gateway edition 175, "The Dreamer's Awakening: How Consciousness Shapes Our Reality in a Simulated Universe" (May 30, 2023), a LinkedIn article by Aries Hilton: https://www.linkedin.com/pulse/dreamers-awakening-how-consciousness-shapes-our-reality-aries-hilton/

The article is a white paper plus a story plus code. The white paper argues that consciousness shapes reality in a simulated universe, that lucid dreaming is a simulation within a simulation, and that the subconscious may be the interface between consciousness and the simulation. The story, "The Dreamer's Journey: How DMT Reveals the Secrets of Space and Time", follows Alex, a 25-year-old student and practiced lucid dreamer, who finds DMT inside his own lucid dream, dreams from within his dream, meets his ego as a shadowy figure in a dark cave, hears his higher self, and wakes enlightened. The code at the end is the buildable part: two variants of a random dream-scenario generator and a lucid-dreaming chatbot, plus a dev Q and A extending the chatbot with the DreamViews, Google Search, and Wikipedia APIs and NLTK. This repo is a clean reimplementation of that chatbot and generator from the article's stated content, with the printed code's defects repaired rather than reproduced. The story text is summarized here, not republished; the full story is in the article.

## The unique value proposition

A local Python chatbot that teaches lucid dreaming from a fixed knowledge base and, on demand, deals you a fresh random dream scenario to explore, so one program both answers how to dream lucidly and gives you a dream to practice with, with nothing leaving your machine.

## Install

```sh
git clone https://github.com/Frozen-In-Flames/lucid-dreaming-chatbot.git
cd lucid-dreaming-chatbot
python3 -m venv .venv
.venv/bin/pip install -e .
```

Requires Python 3.10 or newer. The chatbot uses the standard library only, so there are no dependencies to install. Tests run with the standard library test runner, no extra install needed:

```sh
python3 -m unittest discover -s tests
```

## Use

```sh
python -m lucid_dreaming
```

or, after install:

```sh
lucid-dreaming-chatbot
```

The chatbot greets you, prints the non-medical disclaimer, asks your name, and explains the three things it does: answer questions about lucid dreaming, tell a first-person lucid dream story, and generate a random dream scenario. Ask a question, ask for a story, or ask for a dream scenario. Type `quit` or `bye` (any case) to end the conversation. Nothing is stored and nothing is sent anywhere.

Standalone modes, without entering the chat loop:

```sh
python -m lucid_dreaming --dream --name Alex --seed 42
python -m lucid_dreaming --nested --name Alex --seed 42
```

`--seed` reproduces the same scenario or nested pair exactly, so a scenario worth keeping can be shared and replayed.

To replay the bundled scripted demo conversation:

```sh
python demo/run_demo.py
```

The demo prints the full exchange: the article's five sample input/output pairs verbatim, one story, one plain scenario, one nested scenario, one unknown-question fallback, and the `quit` exit. To record it:

```sh
python -m lucid_dreaming --record-demo
```

The recorded transcript is checked into `demo/transcript.md`. It is one scripted run with a fixed seed, not a measured result.

## How it works

### Knowledge base

Five entries, quoted verbatim from the article: the three exact-match questions and answers from the printed code (what lucid dreaming is, its benefits, how to learn it: reality testing, dream journaling, wake back to bed, and MILD), plus the two further question-and-answer pairs printed in the article's claimed sample output (the flying-dream response and the learning-tips response). The printed code cannot produce those two pairs, since they match none of its three exact-match questions, so the build implements them as knowledge entries, which is the best faithful version of what the article says the chatbot does.

Matching is normalized (lowercase, strip punctuation, collapse whitespace) plus a small keyword fallback that maps common rewordings to the same five entries. This repairs the printed code's exact-string-equality matching, which fails on any rewording, different case, or extra punctuation.

### Story bank

The three first-person stories from `get_random_story()` in the printed code (flying over the city, talking to a dead grandmother, solving a life problem in a dream), kept verbatim in wording. The printed code never calls the function, so the stories are dead code as printed; this build wires it in, so the user can ask for a story and the chatbot returns one. Stories are dealt without repetition until all three have been told, then the bank reshuffles and dealing continues.

### Dream-scenario generator

The article's two generator variants merged into one table. Settings (shared by both variants): a forest, a city, a beach, a desert, a mountain range. Events (the union of both variants): meet a talking animal, fly, time travel, teleport, have a superpower, meet a stranger, find a treasure, solve a mystery, escape from danger. Output form follows the article: "You are dreaming that you are in {setting}. {event sentence}." with the dreamer's name used in the event sentence, which repairs the printed code's unused-name defect (both variants ask for the name and then never use it). The generator takes an optional `--seed` flag so any scenario can be reproduced exactly.

### Nested mode: dream within a dream

The generator's second level. On request, the program generates an outer scenario, then generates an inner scenario inside it and presents the pair as one nested dream, labeled outer and inner, matching the Alex story's device of dreaming from within a dream. The inner scenario uses the same tables, and the same seed reproduces the same nested pair.

### Honest failure

A question the chatbot cannot answer returns exactly "I don't know the answer to that question.", the printed code's fallback, instead of a fabricated answer. If asked about DMT, the chatbot answers with a short factual note that the program does not cover that topic, plus a pointer to the article. The program gives no instructions for obtaining or using DMT or any other substance.

## Claims, implications, methods, proofs

The build is structured the way the patent office does it: Claims (what the design asserts, goal level), Implications (what follows if the claims hold, including the UVP), Methods (how it is implemented), Proofs (tests, recorded runs, measurements, negative controls, attached per claim). A claim without a proof is labeled unproven, never quietly dropped or quietly asserted.

1. A local Python chatbot can answer the core lucid-dreaming questions (what lucid dreaming is, its benefits, and how to learn it) from a fixed knowledge base, matching the user's question even when the wording varies. Status: PROVEN. Proof: unit tests feed each of the five questions in the article's exact wording and in reworded, differently cased, and differently punctuated forms and assert the right entry is returned in every case; the recorded demo run shows all five entries answered.
2. A random dream-scenario generator can produce a fresh, coherent scenario on every run by combining a setting with an event from fixed tables, and can use the dreamer's name in the scenario it returns. Status: PROVEN. Proof: unit tests generate scenarios with a fixed seed and assert the same seed returns the same scenario every time and different seeds return different scenarios; a distribution run of 500 unseeded generations shows every setting and every event appears and none dominates; a test asserts the dreamer's name appears in the returned scenario.
3. The chatbot can share first-person lucid-dream stories on request, drawn from a fixed story bank. Status: PROVEN. Proof: unit tests request stories repeatedly and assert every returned story is one of the three article stories and all three appear across repeated requests; the demo transcript shows a story request and reply.
4. The chatbot can produce a nested "dream within a dream" scenario: a scenario inside a scenario, matching the central device of the Alex story, where the dreamer dreams from within the dream. Status: PROVEN. Proof: unit tests generate nested scenarios with a fixed seed and assert the same seed returns the same outer-plus-inner pair, and that the outer and inner scenarios are both well formed (setting plus event) and labeled as outer and inner; the demo transcript shows one nested scenario.
5. The chatbot fails honestly: a question it cannot answer returns a clear "I don't know" instead of a fabricated answer. Status: PROVEN. Proof: unit tests feed unknown questions (including gibberish and an empty message) and assert the exact fallback text "I don't know the answer to that question." is returned with no fabricated content; the demo transcript shows one unknown question and its fallback.
6. The whole program runs fully offline with no account, no API key, no network call, and no data leaving the user's machine. Status: PROVEN. Proof: a test run with sockets disabled proves the program makes no network call; a source scan proves no network import exists; a "quit" exit test proves the loop ends cleanly; a test proves no file is created during a normal session.
7. Using the chatbot and the generator helps people explore their subconscious minds, learn about themselves, and develop their creativity. Status: UNPROVEN. No proof in v1. The demo transcript is one scripted run, not a result. A real user study is an open question, not a v1 deliverable.

No claim is made that the program detects consciousness, induces lucid dreams, treats any condition, or proves the simulation hypothesis. The DMT story content is framing in the article, not a feature, and the build asserts nothing about DMT.

## Non-medical disclaimer

This program is not a medical device. It does not diagnose, treat, or prevent any condition, and it does not induce lucid dreams. It is not a substitute for professional help. Its answers are educational text, not medical advice.

## Out of scope for v1

The API extensions from the article's dev Q and A (DreamViews, Google Search, Wikipedia, NLTK) are out of v1. They are optional later work, each behind its own flag with keys supplied by the user, and only after the live API docs are checked, because the printed extension code cannot work as printed: the Google call passes no API key and no search-engine ID, the Wikipedia call indexes results by title instead of page ID, and the NLTK step appends entity type labels instead of entity text. No network dependency exists in v1.

## Related repos

- [zara-emotional-support-chatbot](https://github.com/Frozen-In-Flames/zara-emotional-support-chatbot): a local Python chatbot that listens, ranks how the user feels, and answers with a matched positive affirmation. Boundary: that repo ranks feelings and supports the user emotionally; this repo teaches lucid dreaming and generates dream scenarios. Both are local Python CLI chatbots with a scripted demo runner, so the two repos share structure and test patterns, but no knowledge content and no purpose overlap.
- [ssvr-brainbot](https://github.com/Frozen-In-Flames/ssvr-brainbot): a local EEG and behavioral feature-analysis and classification workbench on recorded or synthetic data. Boundary: the nearest neighbor in theme (consciousness, sleep, brain data), but it analyzes recorded or synthetic signals and classifies them; it does not teach lucid dreaming, hold a conversation, or generate scenarios.
- [autonomous-persona-content-loop](https://github.com/Frozen-In-Flames/autonomous-persona-content-loop): the Zara Star persona creates poems, stories, raps, and essays into her own publishing queue. Boundary: that repo creates content for an audience; this repo answers one user's questions and deals them scenarios.

## License

Apache-2.0. See [LICENSE](LICENSE). Source article by Aries Hilton, (c) 2023, all rights reserved; the article carries the author's explicit permission to tweak and use its code, and this repo quotes only short passages (the knowledge-base answers and the three stories, which are the design's own text) and summarizes the white paper and the Alex story rather than republishing them.
