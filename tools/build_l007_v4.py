"""Lição 7 · 05/12/2026 · The Girlfriend Who Didn't Exist (PDF da professora, só imagens: capa + 6 lâminas)
Gera data/v4/l007.json e atualiza data/v4/lessons.json. Rode: python3 tools/build_l007_v4.py

- Lâminas dela numeradas "de 10"; o PDF traz capa + 6 (falta a história de Max/Jennifer em si). Avisado.
- Perguntas dela → kind "class" + ex; frases minhas para reagir → warm-up. Todas com "hl" e "gloss".
- Um exercício por expressão em cada lâmina. Lâmina 5 = os 8 itens do Part 1 dela (um por palavra do Word Bank).
- Escrita opcional para o PDF: "Your turn – use it!" (lâmina 2) e "Your turn! mini-dialogue" (lâmina 4).
  Speaking challenges (30 s, 1–2 min) sem escrita, como na Lição 5. Sem gabarito dela: respostas criadas aqui.
"""
import json, pathlib

def X(en, meaning):
    return {"en": en, "meaning": meaning}

def G(*pairs):
    return [{"en": e, "pt": t} for e, t in pairs]

def Q(id, ex, question, blocks, explain, hl, gloss):
    return {"id": id, "kind": "class", "ex": ex, "question": question, "blocks": blocks, "explain": explain, "hl": hl, "gloss": gloss}

def W(id, question, blocks, explain, hl, gloss):
    return {"id": id, "kind": "warm-up", "question": question, "blocks": blocks, "explain": explain, "hl": hl, "gloss": gloss}

SLIDES = [
  {"id": "s1", "n": 1, "title": "First Impressions", "question": "How well do we really know people?",
   "summary": "Let's break the ice: have you ever exaggerated something to impress someone? Why do people pretend to be more successful than they are? Would you lie about your relationship status? Is it better to be yourself? Explain your reasons, give examples and challenge your own opinions.",
   "expressions": [X("exaggerate something", "make something seem bigger or better than it really is."),
                   X("pretend to be", "act as if something is true when it isn't."),
                   X("relationship status", "whether you are single, dating, married, and so on."),
                   X("avoid being judged", "avoid + being + participle: not want other people's criticism.")],
   "items": [
     Q("s1a", 1, "Have you ever exaggerated something about yourself to impress someone?",
       ["Yes, when I was younger,", "I exaggerated my English level", "in a job interview."],
       "Past simple for a finished experience: I exaggerated…", ["exaggerated"],
       G(("exaggerate", "exagerar"))),
     Q("s1b", 1, "Why do some people feel the need to pretend to be more successful or interesting than they really are?",
       ["Many people pretend to be", "more successful", "because they are afraid", "of not being accepted."],
       "afraid OF + being.", ["pretend to be"],
       G(("pretend to be", "fingir ser"))),
     Q("s1c", 1, "Would you ever lie about your relationship status to avoid being judged by your family?",
       ["No, I wouldn't,", "because lying about my relationship status", "would only create", "bigger problems later."],
       "Second conditional answer: No, I wouldn't, because…", ["relationship status"],
       G(("relationship status", "situação amorosa (solteiro, namorando…)"))),
     Q("s1d", 1, "Is it better to be yourself or to be the person others expect you to be?",
       ["It's better to be yourself,", "even if you are judged,", "because pretending is exhausting."],
       "Gerund as subject: pretending is…", ["be yourself"],
       G(("be yourself", "ser você mesmo")))]},
  {"id": "s2", "n": 2, "title": "Expressions in Action!", "question": "Can you understand what they really mean?",
   "summary": "Six expressions from Max's story: he kept making up stories about Jennifer, had to come up with another excuse, kept building her up, his family kept badgering him, they had to put up with his stories, and \"I'm still pinching myself!\" Your turn: use one in a real situation.",
   "expressions": [X("make something up", "invent a story that is not true."),
                   X("come up with", "think of an idea, a plan or an excuse."),
                   X("build someone up", "praise someone a lot, make them sound great."),
                   X("badger someone", "keep asking someone the same questions again and again."),
                   X("put up with", "accept something annoying without complaining."),
                   X("pinch myself", "\"I'm still pinching myself\": it's so good it doesn't feel real.")],
   "items": [
     Q("s2a", 1, "Max kept making up stories about Jennifer. Was he telling the truth?",
       ["No, he wasn't.", "He was making up stories", "that weren't true."],
       "keep + -ing = do it again and again.", ["making up stories"],
       G(("make something up", "inventar algo"))),
     Q("s2b", 1, "He had to come up with another excuse. What was he doing?",
       ["He was trying to come up with", "a new excuse", "to explain his lies."],
       "come up WITH an idea or an excuse.", ["come up with"],
       G(("come up with", "inventar, bolar (ideia, desculpa)"))),
     Q("s2c", 1, "Max kept building Jennifer up. Was he criticizing her?",
       ["No, the opposite:", "he was building her up", "and praising her a lot."],
       "The object goes in the middle: building her up.", ["building her up"],
       G(("build someone up", "exaltar alguém, encher a bola"))),
     Q("s2d", 1, "His family kept badgering him with questions. Were they asking once or often?",
       ["They were asking often:", "they kept badgering him", "with the same questions."],
       "badger someone WITH questions.", ["badgering him"],
       G(("badger someone", "importunar alguém com insistência"))),
     Q("s2e", 1, "They had to put up with his ridiculous stories. Were they enjoying it?",
       ["No, they weren't.", "They were just putting up with", "his ridiculous stories."],
       "put up WITH something.", ["putting up with"],
       G(("put up with", "aguentar, tolerar"))),
     Q("s2f", 1, "\"I'm still pinching myself!\" Why would he say this?",
       ["He'd say \"I'm still pinching myself\"", "because something amazing happened", "and it doesn't feel real."],
       "We pinch ourselves to check we are not dreaming.", ["I'm still pinching myself"],
       G(("I'm still pinching myself", "ainda não acredito, parece um sonho")))]},
  {"id": "s3", "n": 3, "title": "The Story Gets Bigger…", "question": "Phrasal verbs and expressions",
   "summary": "Max made up an elaborate story about Jennifer and had to come up with excuses. His family kept badgering him, Kaylee put up with his stories, and Max kept building Jennifer up. Two more: fill in for someone at work and get in touch with someone.",
   "expressions": [X("make something up", "invent a story that is not true."),
                   X("come up with", "think of an idea, a plan or an excuse."),
                   X("badger someone", "keep asking someone questions again and again."),
                   X("put up with", "accept something annoying without complaining."),
                   X("build someone up", "praise someone a lot, make them sound great."),
                   X("fill in (for someone)", "do someone's work while they are away."),
                   X("get in touch with", "contact someone by phone, email or message.")],
   "items": [
     Q("s3a", 1, "Which two expressions best describe Max's behaviour? Explain your choice.",
       ["Make something up and build someone up,", "because he invented Jennifer", "and kept praising her", "to impress his family."],
       "because + a reason; keep + -ing.", ["Make something up", "build someone up"],
       G(("make something up", "inventar algo"), ("build someone up", "exaltar alguém, encher a bola"))),
     W("s3b", "Talk about helping a colleague.",
       ["When my colleague was sick,", "I filled in for her", "at the morning meeting."],
       "fill in FOR someone.", ["filled in for her"],
       G(("fill in for someone", "substituir alguém"))),
     W("s3c", "Explain why you couldn't reply.",
       ["I tried to get in touch with you", "yesterday,", "but your phone was off."],
       "get in touch WITH someone.", ["get in touch with"],
       G(("get in touch with", "entrar em contato com")))]},
  {"id": "s4", "n": 4, "title": "Say It Like You Mean It!", "question": "8 natural expressions for real conversations",
   "summary": "Eight natural reactions: surprise (I'm still pinching myself, can't wait to), annoyance (I don't appreciate that, give me a break), interrupting (stop it right there, hang on) and acceptance or emphasis (it is what it is, talk about bad timing). Your turn: create a mini-dialogue with the right tone.",
   "expressions": [X("I'm still pinching myself.", "something great happened and it still doesn't feel real."),
                   X("Can't wait to…", "very excited about something in the future."),
                   X("I don't appreciate that.", "polite but firm: that comment bothered me."),
                   X("Give someone a break.", "stop criticizing someone; they are doing their best."),
                   X("Stop it right there.", "stop someone before they say something unwelcome."),
                   X("Hang on!", "wait a moment; let me think or explain."),
                   X("It is what it is.", "accept a situation you can't change."),
                   X("Talk about…!", "stresses how extreme something is: Talk about bad timing!")],
   "items": [
     W("s4a", "Your friend says: \"You got the promotion? Congratulations!\"",
       ["Thanks!", "I still can't believe it.", "I'm still pinching myself!"],
       "Surprise and excitement.", ["I'm still pinching myself!"],
       G(("I'm still pinching myself", "ainda não acredito, parece um sonho"))),
     W("s4b", "Your holiday starts next week.",
       ["Yes,", "I can't wait to see the beach", "and relax for a week."],
       "can't wait TO + base verb.", ["I can't wait to"],
       G(("can't wait to", "estar ansioso para"))),
     W("s4c", "Someone makes a rude joke about your work.",
       ["I was only trying to help,", "and honestly,", "I don't appreciate that."],
       "Annoyance, said calmly.", ["I don't appreciate that."],
       G(("I don't appreciate that", "não gostei disso"))),
     W("s4d", "Someone criticizes you after a long day.",
       ["Oh, give me a break!", "I'm doing my best", "with very little time."],
       "Frustration: give ME a break.", ["give me a break!"],
       G(("give someone a break", "pegar leve com alguém"))),
     W("s4e", "Someone starts guessing something wrong about you.",
       ["Stop it right there!", "Hang on and let me explain", "before you jump to conclusions."],
       "Interrupting and reacting.", ["Stop it right there!", "Hang on"],
       G(("Stop it right there", "pare por aí"), ("Hang on!", "espera aí!"))),
     W("s4f", "Your flight is cancelled after a three-hour wait.",
       ["Talk about bad timing!", "But it is what it is:", "we can't change it."],
       "Emphasis, then acceptance.", ["Talk about bad timing!", "it is what it is"],
       G(("Talk about…!", "que…! (dá ênfase)"), ("It is what it is", "é o que é, fazer o quê")))]},
  {"id": "s5", "n": 5, "title": "Put It All Together!", "question": "Vocabulary review and speaking challenge",
   "summary": "Part 1: complete the conversation about Max's story with the word bank. Part 2: read four comments, give your opinion and explain your reasons using at least two expressions from slides 3 and 4. Speaking challenge: a 30-second response with at least three expressions.",
   "expressions": [X("come up with", "think of an idea, an explanation or an excuse."),
                   X("psychic", "a person who says they can see the future or read minds."),
                   X("badgering", "asking someone the same questions again and again."),
                   X("enable", "here: allow bad behaviour to continue by accepting it."),
                   X("made up", "invented, not true."),
                   X("neurosurgeon", "a doctor who operates on the brain."),
                   X("get in touch with", "contact someone."),
                   X("figment", "a figment of your imagination: it exists only in your mind.")],
   "items": [
     Q("s5a", 2, "\"Max clearly wanted his family to think he was dating someone extraordinary.\"",
       ["I agree:", "he made up a perfect girlfriend", "and kept building her up", "to impress them."],
       "Use at least two expressions in each answer.", ["made up", "building her up"],
       G(("make something up", "inventar algo"), ("build someone up", "exaltar alguém, encher a bola"))),
     Q("s5b", 2, "\"His family should have stopped asking so many questions.\"",
       ["I disagree,", "because his stories didn't make sense,", "so it was natural", "to keep badgering him."],
       "should have + participle = criticism of the past.", ["badgering him"],
       G(("badger someone", "importunar alguém com insistência"))),
     Q("s5c", 2, "\"Max's lies became more ridiculous every time he spoke.\"",
       ["True:", "every time they asked,", "he had to come up with", "an even crazier excuse."],
       "every time + clause.", ["come up with"],
       G(("come up with", "inventar, bolar (ideia, desculpa)"))),
     Q("s5d", 2, "\"Jennifer's story was even more unbelievable than Max's!\"",
       ["Maybe,", "but honestly,", "I couldn't put up with", "either of their stories."],
       "either of = one or the other of two.", ["put up with"],
       G(("put up with", "aguentar, tolerar")))]},
  {"id": "s6", "n": 6, "title": "Have You Ever Been in a Similar Situation?", "question": "Let's make it personal!",
   "summary": "Think about your own experiences: making something up, exaggerating a story, family pressure, excuses, people who build themselves up, and personal questions. Then share your story: what happened, why you reacted that way, how it ended and what you would do differently today. Speak for 1–2 minutes.",
   "expressions": [X("make something up", "invent a story that is not true."),
                   X("exaggerate a story", "make a story sound bigger or more exciting."),
                   X("feel pressured", "feel that others are pushing you to do something."),
                   X("come up with an excuse", "invent a reason to avoid something."),
                   X("build someone up", "praise someone a lot; build yourself up = boast."),
                   X("badger someone", "keep asking someone questions again and again.")],
   "items": [
     Q("s6a", 1, "Have you ever made something up to impress someone?",
       ["Yes, once at school", "I made up a story", "about meeting a famous singer."],
       "Have you ever…? → answer in the past simple.", ["made up a story"],
       G(("make something up", "inventar algo"))),
     Q("s6b", 1, "Have you ever exaggerated a story to make yourself sound more interesting?",
       ["Probably, yes:", "I sometimes exaggerate my stories", "to make them funnier."],
       "make + object + adjective: make them funnier.", ["exaggerate my stories"],
       G(("exaggerate", "exagerar"))),
     Q("s6c", 1, "Have you ever felt pressured by your family to be in a relationship?",
       ["Not really,", "but I know people who feel pressured", "every Christmas dinner."],
       "feel pressured BY someone TO do something.", ["feel pressured"],
       G(("feel pressured", "sentir-se pressionado"))),
     Q("s6d", 1, "Have you ever had to come up with an excuse to avoid an uncomfortable situation?",
       ["Yes, I once came up with", "an excuse", "to leave a boring party early."],
       "come up with → came up with (past).", ["came up with"],
       G(("come up with", "inventar, bolar (ideia, desculpa)"))),
     Q("s6e", 1, "Have you ever known someone who constantly built themselves or someone else up?",
       ["Yes, I had a colleague", "who always built himself up", "in every meeting."],
       "build yourself up = praise yourself.", ["built himself up"],
       G(("build yourself up", "se exaltar, se gabar"))),
     Q("s6f", 1, "Have you ever had someone badger you with personal questions?",
       ["Yes, some relatives", "always badger me with questions", "about my personal life."],
       "badger someone WITH questions ABOUT something.", ["badger me"],
       G(("badger someone", "importunar alguém com insistência")))]},
]

EX_TITLES = {
  1: {1: "Let's talk!"},
  2: {1: "Can you understand what they really mean?", 2: "Your turn – use it!"},
  3: {1: "Challenge yourself"},
  4: {1: "Your turn! Create a mini-dialogue"},
  5: {1: "Part 1 – Complete the conversation (word bank)", 2: "Part 2 – React & reply!"},
  6: {1: "Have you ever…?"},
}

PV, EXP, SP, VOC = "Phrasal verbs", "Expressions", "Speaking phrases", "Vocabulary"

def it(id, t, skill, slide, expr, hl, explain, source="extra", ex=None, **kw):
    d = {"id": id, "type": t, "skill": skill, "slide": slide, "source": source, "ex": ex, "expr": expr, "hl": hl,
         "explain": explain, "tip": ""}
    d.update(kw)
    return d

def mc(id, skill, slide, expr, hl, prompt, options, answer, explain, **kw):
    return it(id, "mc", skill, slide, expr, hl, explain, prompt=prompt, options=options, answer=answer, **kw)

def gap(id, skill, slide, expr, hl, prompt, accept, explain, **kw):
    return it(id, "gap", skill, slide, expr, hl, explain, prompt=prompt, accept=accept, **kw)

def fix(id, skill, slide, expr, hl, wrong, accept, explain, **kw):
    return it(id, "fix", skill, slide, expr, hl, explain, prompt=wrong, accept=accept, **kw)

def order(id, skill, slide, expr, hl, prompt, blocks, explain, **kw):
    return it(id, "order", skill, slide, expr, hl, explain, prompt=prompt, blocks=blocks, **kw)

T = {"source": "teacher", "ex": 1}

PRACTICE = [
  # Lâmina 1 (4)
  mc("a1", EXP, 1, "exaggerate something", ["exaggerated"], "He ___ his salary to impress his friends.",
     ["exaggerated", "exaggerating", "exaggerate", "exaggeration"], 0, "Past simple: exaggerated."),
  gap("a2", EXP, 1, "pretend to be", ["pretended to be"], "She pretended ___ be busy so she could leave early.", ["to"],
      "pretend TO be."),
  mc("a3", EXP, 1, "relationship status", ["relationship status"], "On social media, she changed her relationship ___ to single.",
     ["status", "state", "situation", "position"], 0, "relationship status = single, dating, married…"),
  fix("a4", EXP, 1, "avoid being judged", ["avoid being judged"], "Many people lie to avoid to be judged by their family.",
      ["Many people lie to avoid being judged by their family."], "After avoid: -ING → avoid being judged."),
  # Lâmina 2 (6)
  mc("b1", PV, 2, "make something up", ["made the whole story up"], "Don't believe him. He made the whole story ___.",
     ["up", "out", "off", "in"], 0, "make something UP = invent it."),
  gap("b2", PV, 2, "come up with", ["come up with"], "We need to come up ___ a better plan before Monday.", ["with"],
      "come up WITH."),
  order("b3", PV, 2, "build someone up", ["builds her son up"], "Build the sentence: a proud mother.",
        ["She always builds her son up", "in front of", "the whole family."], "build someone UP = praise them."),
  mc("b4", PV, 2, "badger someone", ["badgering me"], "The kids kept ___ me to buy them ice cream.",
     ["badgering", "badger", "badgered", "to badger"], 0, "keep + -ING: kept badgering."),
  fix("b5", PV, 2, "put up with", ["put up with"], "I can't put up for his jokes anymore.",
      ["I can't put up with his jokes anymore."], "put up WITH."),
  mc("b6", EXP, 2, "pinch myself", ["pinching myself"], "I can't believe I won. I'm still ___ myself!",
     ["pinching", "pushing", "picking", "punching"], 0, "I'm still pinching myself = it doesn't feel real."),
  # Lâmina 3 (7)
  gap("c1", PV, 3, "make something up", ["made up"], "Max made ___ an elaborate story about Jennifer.", ["up"], "made UP = invented."),
  mc("c2", PV, 3, "come up with", ["come up with"], "Whenever they questioned him, Max had to ___ another excuse.",
     ["come up with", "come up to", "come along with", "come down with"], 0, "come up with an excuse."),
  fix("c3", PV, 3, "badger someone", ["badgering him"], "His family kept badger him with questions.",
      ["His family kept badgering him with questions."], "keep + -ING: kept badgering."),
  mc("c4", PV, 3, "put up with", ["put up with"], "Kaylee had to put up ___ Max's ridiculous stories.",
     ["with", "to", "for", "on"], 0, "put up WITH."),
  order("c5", PV, 3, "build someone up", ["building Jennifer up"], "Build the sentence: Max and Jennifer.",
        ["Max kept building Jennifer up,", "describing her as", "an incredibly successful woman."], "building + person + up."),
  gap("c6", PV, 3, "fill in (for someone)", ["fill in"], "Sarah agreed to fill ___ for her colleague for the entire afternoon.", ["in"],
      "fill IN for someone = do their work."),
  mc("c7", PV, 3, "get in touch with", ["get in touch with"], "He couldn't get in ___ with Jennifer by phone.",
     ["touch", "contact", "reach", "call"], 0, "get in TOUCH with = contact."),
  # Lâmina 4 (8)
  fix("d1", SP, 4, "I'm still pinching myself.", ["pinching myself"], "I got the job! I'm still pinch myself!",
      ["I got the job! I'm still pinching myself!"], "I'm still + -ING: pinching."),
  mc("d2", SP, 4, "Can't wait to…", ["can't wait to see"], "Our holiday starts on Friday. I can't wait ___ the beach!",
     ["to see", "seeing", "see", "for see"], 0, "can't wait TO + base verb."),
  order("d3", SP, 4, "I don't appreciate that.", ["I don't appreciate"], "Build the reply to a rude comment.",
        ["Well,", "I don't appreciate", "that kind of joke."], "Firm but polite."),
  gap("d4", SP, 4, "Give someone a break.", ["give me a break"], "Oh, give me a ___! I'm doing my best.", ["break"],
      "Give me a BREAK = stop criticizing me."),
  mc("d5", SP, 4, "Stop it right there.", ["Stop it right there!"], "Stop it right ___! Don't even start!",
     ["there", "here", "now", "away"], 0, "Stop it right THERE."),
  mc("d6", SP, 4, "Hang on!", ["Hang on!"], "So you're saying Jennifer is a doctor? ___ Let me explain.",
     ["Hang on!", "Hang up!", "Hang out!", "Hang over!"], 0, "Hang on = wait a moment. Hang up = end a phone call."),
  fix("d7", SP, 4, "It is what it is.", ["it is what it is"], "The flight has been cancelled. Well, it is how it is.",
      ["The flight has been cancelled. Well, it is what it is."], "It is WHAT it is."),
  gap("d8", SP, 4, "Talk about…!", ["Talk about bad timing!"], "He arrived three hours late. ___ about bad timing!", ["talk"],
      "Talk about…! stresses how extreme something is."),
  # Lâmina 5 (8, dela: Part 1)
  gap("t1", VOC, 5, "neurosurgeon", ["neurosurgeon"], "Not really! He claimed she was a famous ___ who saved hundreds of lives.",
      ["neurosurgeon"], "A doctor who saves lives with brain surgery: neurosurgeon.", **T),
  gap("t2", VOC, 5, "psychic", ["psychic"], "And apparently, she was ___ too!", ["psychic", "a psychic"],
      "She could also \"see the future\": psychic.", **T),
  gap("t3", VOC, 5, "made up", ["made up"], "I think he ___ most of those stories.", ["made up"],
      "He invented them: made up (past).", **T),
  gap("t4", VOC, 5, "figment", ["figment"], "Maybe Jennifer was just a ___ of his imagination!", ["figment"],
      "a figment of someone's imagination = not real.", **T),
  gap("t5", VOC, 5, "come up with", ["come up with"], "Exactly! He couldn't ___ a believable explanation.", ["come up with"],
      "couldn't + base verb: come up with.", **T),
  gap("t6", VOC, 5, "badgering", ["badgering"], "His family kept ___ him with questions.", ["badgering"],
      "keep + -ING: kept badgering.", **T),
  gap("t7", VOC, 5, "get in touch with", ["get in touch with"], "And he couldn't even ___ Jennifer by phone!", ["get in touch with"],
      "Contact someone: get in touch with.", **T),
  gap("t8", VOC, 5, "enable", ["enable"], "I wonder why his family continued to ___ his behaviour.", ["enable"],
      "continued TO + base verb; enable = let bad behaviour continue.", **T),
  # Lâmina 6 (6)
  fix("m1", PV, 6, "make something up", ["made up a story"], "She made up for a story to explain why she was late.",
      ["She made up a story to explain why she was late."], "make up a story (make up FOR = compensate)."),
  mc("m2", EXP, 6, "exaggerate a story", ["exaggerates"], "Don't believe everything he says; he always ___ his stories.",
     ["exaggerates", "exaggerate", "exaggerating", "exaggeration"], 0, "he + -s: exaggerates."),
  gap("m3", EXP, 6, "feel pressured", ["feel pressured"], "Many young people feel ___ by their families to get married.", ["pressured"],
      "feel pressured BY someone TO do something."),
  order("m4", PV, 6, "come up with an excuse", ["come up with"], "Build the sentence: leaving early.",
        ["I had to come up with", "an excuse", "to leave the party early."], "come up with an excuse."),
  mc("m5", PV, 6, "build someone up", ["builds himself up"], "He always builds himself ___ in job interviews.",
     ["up", "out", "on", "in"], 0, "build yourself UP = praise yourself."),
  gap("m6", PV, 6, "badger someone", ["badger me with"], "My relatives badger me ___ questions every Christmas.", ["with"],
      "badger someone WITH questions."),
]

WRITING = [
  {"id": "w2", "slide": 2, "ex": 2,
   "prompt": "Your turn – use it! Choose one expression and describe a situation in your own life.",
   "checklist": ["Choose one expression from this slide", "Say when and where it happened", "Explain how you felt"],
   "model": ("Last year, a colleague kept badgering me about a report that wasn't ready. "
             "I had to put up with messages every day until I finally finished it.")},
  {"id": "w4", "slide": 4, "ex": 1,
   "prompt": "Your turn! Choose two expressions and create your own mini-dialogue. Use the right tone and emotion.",
   "checklist": ["Choose two expressions", "Write a short dialogue (A and B)", "Show the emotion: surprise, annoyance, interruption or acceptance"],
   "model": "A: The meeting has been moved to 7 a.m. tomorrow. B: Talk about bad timing! A: I know, but it is what it is."},
]

LESSON = {
  "id": "l007", "number": 7, "date": "2026-12-05", "format": 4,
  "title": "The Girlfriend Who Didn't Exist",
  "subtitle": "How far would you go to impress your family?",
  "level": "B2 Speaking",
  "source": "The_girlfriend_who_didn_t_exist.pdf",
  "exercises": EX_TITLES,
  "slides": SLIDES,
  "practice": PRACTICE,
  "writing": WRITING,
}

root = pathlib.Path(__file__).resolve().parent.parent / "data" / "v4"
(root / f"{LESSON['id']}.json").write_text(json.dumps(LESSON, ensure_ascii=False, indent=1), encoding="utf-8")
idx_path = root / "lessons.json"
idx = json.loads(idx_path.read_text())
meta = {k: LESSON[k] for k in ("id", "number", "date", "title", "subtitle")} | {"file": f"data/v4/{LESSON['id']}.json"}
idx["lessons"] = [l for l in idx["lessons"] if l["id"] != LESSON["id"]] + [meta]
idx_path.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", len(SLIDES), "lâminas ·", sum(len(s["items"]) for s in SLIDES), "perguntas ·", len(PRACTICE), "exercícios (",
      sum(p["source"] == "teacher" for p in PRACTICE), "dela )")
