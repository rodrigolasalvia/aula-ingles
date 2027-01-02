"""Lição 9 · 02/01/2027 · The Brain Challenge — 7 Daily Habits (PDF da professora, só imagens, 5 lâminas, C1)
Gera data/v4/l009.json e atualiza data/v4/lessons.json. Rode: python3 tools/build_l009_v4.py

Formato v7.3: lâminas com expressões dela (2: 7 palavras; 3: 10 phrasal verbs) → um cartão por expressão
(inglês, PT, exemplo dela com destaque, 3 frases B2–C1 para montar). Português só nas expressões.
Exercícios dela: lâmina 2 (associar, 7), lâmina 3 (Context Challenge, 10), lâmina 5 (True/False, 5).
A lâmina 5 depende de um VÍDEO que não recebemos: V/F inferido do próprio slide (avisado); perguntas
2 e 4 da escuta ficam como escrita para ele responder após o vídeo. Sem gabarito dela.
"""
import json, pathlib

def X(en, meaning, pt, example=None, ex_hl=None):
    d = {"en": en, "meaning": meaning, "pt": pt}
    if example: d["example"] = example
    if ex_hl: d["ex_hl"] = ex_hl
    return d

def G(*pairs):
    return [{"en": e, "pt": t} for e, t in pairs]

def Q(id, ex, question, blocks, explain, hl, gloss):
    return {"id": id, "kind": "class", "ex": ex, "question": question, "blocks": blocks, "explain": explain, "hl": hl, "gloss": gloss}

def W(id, question, blocks, explain, hl, gloss):
    return {"id": id, "kind": "warm-up", "question": question, "blocks": blocks, "explain": explain, "hl": hl, "gloss": gloss}

TEXT2 = ["Poor sleep can lead to impulsive decisions and weaken concentration. Regular exercise may strengthen mental resilience, while challenging reading engages cognitive abilities. In contrast, a sedentary lifestyle and excessive demands can leave people feeling overwhelmed. Developing self-discipline can help people maintain habits that support long-term performance."]

VOC7 = [
  X("impulsive", "acting without thinking carefully.", "impulsivo", "Poor sleep can lead to impulsive decisions.", ["impulsive"]),
  X("resilience", "the ability to recover from difficulties.", "resiliência", "Regular exercise may strengthen mental resilience.", ["resilience"]),
  X("concentration", "the ability to focus attention.", "concentração", "Poor sleep can weaken concentration.", ["concentration"]),
  X("cognitive", "related to thinking and understanding.", "cognitivo", "Challenging reading engages cognitive abilities.", ["cognitive"]),
  X("sedentary", "involving little physical activity.", "sedentário", "A sedentary lifestyle can affect your mental performance.", ["sedentary"]),
  X("overwhelmed", "feeling unable to cope with too much.", "sobrecarregado", "Excessive demands can leave people feeling overwhelmed.", ["overwhelmed"]),
  X("self-discipline", "the ability to control your behaviour and stay committed to goals.", "autodisciplina", "Developing self-discipline can help people maintain good habits.", ["self-discipline"]),
]

PV10 = [
  X("cut back on", "reduce the amount of something you use or do.", "reduzir, cortar", "I've cut back on unnecessary expenses.", ["cut back on"]),
  X("wind down", "relax after a period of stress or activity.", "relaxar, desacelerar", "I need to wind down after a busy week.", ["wind down"]),
  X("take in", "understand and remember new information.", "absorver, assimilar", "It was difficult to take in all the information.", ["take in"]),
  X("build up", "increase or develop something gradually.", "desenvolver aos poucos, fortalecer", "She built up her confidence over time.", ["built up"]),
  X("work through", "deal with a problem step by step until it is solved.", "resolver passo a passo", "We need to work through this problem together.", ["work through"]),
  X("burn out", "become exhausted from working too hard.", "esgotar-se (ter burnout)", "He burned out from working too hard.", ["burned out"]),
  X("keep up with", "stay at the same level or pace as something.", "acompanhar", "Try to keep up with the latest trends.", ["keep up with"]),
  X("stick to", "continue doing what you planned or decided.", "manter, seguir à risca", "Stick to your plan.", ["Stick to"]),
  X("stay up", "go to bed later than usual.", "ficar acordado até tarde", "I sometimes stay up late reading, even when I have an early start.", ["stay up"]),
  X("fall back on", "use something familiar when other options fail.", "recorrer a", "Under pressure, I tend to fall back on familiar strategies.", ["fall back on"]),
]

SLIDES = [
  {"id": "s1", "n": 1, "title": "The Brain Challenge", "question": "Can you actually train your brain to perform better?",
   "summary": "The science of mental performance: intelligence, healthy habits and mental discipline. Think deeper: can daily habits reshape our cognitive abilities? Can you recall a time when lack of sleep affected your performance? What matters more: intelligence, discipline or consistency? Speaking challenge: choose one factor and defend it in 60 seconds.",
   "expressions": [X("to what extent", "how much; to what degree.", "até que ponto"),
                   X("reshape", "change the form or structure of something.", "remodelar, transformar"),
                   X("recall", "remember something from the past.", "lembrar, recordar"),
                   X("lack of sleep", "not having enough sleep.", "falta de sono"),
                   X("long-term success", "success that lasts for many years.", "sucesso a longo prazo")],
   "items": [
     Q("s1a", 1, "To what extent can daily habits reshape our cognitive abilities?",
       ["To a large extent:", "small daily habits can reshape", "the way we think and learn."],
       "to a large extent = very much.", ["To a large extent", "reshape"],
       G(("to a large extent", "em grande parte"), ("reshape", "remodelar, transformar"))),
     Q("s1b", 1, "Can you recall a time when lack of sleep affected your performance?",
       ["Yes, I recall a meeting", "where lack of sleep made me", "slow and impulsive."],
       "recall + noun (no preposition).", ["recall", "lack of sleep"],
       G(("recall", "lembrar, recordar"), ("lack of sleep", "falta de sono"))),
     Q("s1c", 1, "Which contributes more to long-term success: intelligence, discipline, or consistency? Defend your position.",
       ["In my view, consistency contributes most", "to long-term success,", "because talent without daily effort", "rarely lasts."],
       "contribute TO something.", ["long-term success"],
       G(("long-term success", "sucesso a longo prazo"))),
     Q("s1d", 2, "Speaking challenge (60 seconds): Choose ONE factor and defend your position. Give one clear reason, a real-life example and one opposing view.",
       ["I'd choose healthy habits:", "sleep and exercise keep my mind sharp,", "although some people argue", "that intelligence matters more."],
       "although + opposing view.", ["healthy habits", "keep my mind sharp"],
       G(("healthy habits", "hábitos saudáveis"), ("keep your mind sharp", "manter a mente afiada")))]},
  {"id": "s2", "n": 2, "title": "Vocabulary in Action", "question": "7 powerful words for a sharper mind",
   "summary": "Discover seven words in context: poor sleep leads to impulsive decisions and weak concentration; exercise builds resilience; reading engages cognitive abilities; a sedentary lifestyle can leave you overwhelmed; self-discipline keeps good habits going. Then match each word with its definition and activate your vocabulary in a 3-minute speaking challenge.",
   "text_title": "Can Your Habits Change Your Brain?", "text": TEXT2,
   "text_hl": ["impulsive", "concentration", "resilience", "cognitive", "sedentary", "overwhelmed", "self-discipline"],
   "expressions": VOC7,
   "items": [
     W("s2a", "According to the text, what can poor sleep lead to?",
       ["According to the text,", "poor sleep can lead to impulsive decisions", "and weaker concentration."],
       "lead TO something.", ["impulsive", "concentration"],
       G(("impulsive", "impulsivo"), ("concentration", "concentração"))),
     W("s2b", "What can a sedentary lifestyle and excessive demands do?",
       ["A sedentary lifestyle", "and excessive demands", "can leave people feeling overwhelmed."],
       "leave someone feeling + adjective.", ["sedentary", "overwhelmed"],
       G(("sedentary", "sedentário"), ("overwhelmed", "sobrecarregado"))),
     Q("s2c", 2, "Speaking challenge (3 min): Which of your daily habits has the greatest impact on your mental performance? Use at least three target words, share one personal example and offer one practical change.",
       ["Sleep has the greatest impact:", "when I'm tired I become impulsive", "and lose concentration,", "so I need more self-discipline at night."],
       "Three target words, one example, one change.", ["impulsive", "concentration", "self-discipline"],
       G(("impulsive", "impulsivo"), ("concentration", "concentração"), ("self-discipline", "autodisciplina")))]},
  {"id": "s3", "n": 3, "title": "Phrasal Verbs in Action", "question": "Use them. Understand them. Own them. · C1",
   "summary": "Ten phrasal verbs for mental performance: cut back on, wind down, take in, build up, work through, burn out, keep up with, stick to, stay up and fall back on. Understand them in context, complete the context challenge using each one once, then speak for three minutes as a busy professional.",
   "expressions": PV10,
   "items": [
     W("s3a", "How do you wind down after a busy day?",
       ["After a busy day,", "I wind down by cutting back on screens", "and reading for a while."],
       "by + -ING = how you do it.", ["wind down", "cutting back on"],
       G(("wind down", "relaxar, desacelerar"), ("cut back on", "reduzir, cortar"))),
     W("s3b", "What happens to people who never rest?",
       ["People who never rest", "eventually burn out", "and struggle to take in new information."],
       "eventually = in the end (not \"eventualmente\").", ["burn out", "take in"],
       G(("burn out", "esgotar-se (ter burnout)"), ("take in", "absorver, assimilar"))),
     Q("s3c", 2, "The 3-minute speaking challenge: Imagine you are a busy professional. Use at least 4 phrasal verbs and include one counterargument, two practical suggestions, a real-life example and a clear conclusion.",
       ["To avoid burning out,", "stick to a routine, cut back on late meetings", "and wind down before bed,", "even if it feels unproductive at first."],
       "avoid + -ING; even if = counterargument.", ["burning out", "stick to", "cut back on"],
       G(("burn out", "esgotar-se (ter burnout)"), ("stick to", "manter, seguir à risca"), ("cut back on", "reduzir, cortar")))]},
  {"id": "s4", "n": 4, "title": "Design a Sharper Mind", "question": "Your final speaking challenge · C1",
   "summary": "You are a mental performance coach. Design a realistic 7-day plan for a busy professional in a 5-minute speech: sleep and decision-making, reading, exercise, a sustainable routine, and one obstacle with a solution. Use at least 7 phrasal verbs and 5 target words, with examples and a counterargument.",
   "expressions": [X("I strongly recommend", "a firm, polite way to give advice.", "recomendo fortemente"),
                   X("make a point of", "make a special effort to do something.", "fazer questão de"),
                   X("in the long run", "over a long period of time.", "a longo prazo"),
                   X("sustainable", "able to continue for a long time.", "sustentável"),
                   X("the key is to", "the most important thing is to.", "o segredo é")],
   "items": [
     Q("s4a", 1, "Explain how sleep affects decision-making.",
       ["When we stay up late,", "the brain struggles to control impulses,", "so our decisions become", "more impulsive and less rational."],
       "struggle TO do something.", ["stay up", "impulsive"],
       G(("stay up", "ficar acordado até tarde"), ("impulsive", "impulsivo"))),
     Q("s4b", 1, "Recommend ways to develop intellectual abilities through reading.",
       ["I strongly recommend reading", "slightly above your level", "and taking notes,", "so you really take in what you read."],
       "recommend + -ING.", ["I strongly recommend", "take in"],
       G(("I strongly recommend", "recomendo fortemente"), ("take in", "absorver, assimilar"))),
     Q("s4c", 1, "Explain how exercise supports mental performance.",
       ["Exercise reduces stress,", "improves concentration", "and helps you build up resilience", "in the long run."],
       "help you + base verb.", ["build up", "in the long run"],
       G(("build up", "desenvolver aos poucos, fortalecer"), ("in the long run", "a longo prazo"))),
     Q("s4d", 1, "Build a sustainable daily routine.",
       ["The key is to keep it simple:", "fixed sleep times, short workouts", "and one habit you can stick to", "every day."],
       "The key is TO + base verb.", ["The key is to", "stick to"],
       G(("the key is to", "o segredo é"), ("stick to", "manter, seguir à risca"))),
     Q("s4e", 1, "Address one possible obstacle and offer a solution.",
       ["The main obstacle is feeling overwhelmed,", "so I would work through tasks", "one at a time", "instead of multitasking."],
       "instead of + -ING.", ["overwhelmed", "work through"],
       G(("overwhelmed", "sobrecarregado"), ("work through", "resolver passo a passo")))]},
  {"id": "s5", "n": 5, "title": "The Ultimate Brain Challenge", "question": "Test your understanding · C1",
   "summary": "Part 1: decide whether five statements about the video are true or false, and correct the false ones. Part 2: listening comprehension, five questions about sleep, reading, reflection and exercise. Part 3: review your answers, correct misunderstandings and identify one important idea from the video.",
   "expressions": [X("sleep deprivation", "not getting enough sleep over a period of time.", "privação de sono"),
                   X("cognitive abilities", "mental skills such as thinking, learning and remembering.", "capacidades cognitivas"),
                   X("critical thinking", "analysing information carefully before forming an opinion.", "pensamento crítico"),
                   X("chronic stress", "stress that continues for a long time.", "estresse crônico"),
                   X("reliable predictor", "something that accurately shows what will happen.", "indicador confiável")],
   "items": [
     Q("s5a", 2, "Which part of the brain is affected by sleep deprivation, and what two functions is it responsible for?",
       ["It affects the prefrontal cortex,", "which is responsible for", "self-control and rational thinking."],
       "From the slide; check it against the video.", ["prefrontal cortex"],
       G(("prefrontal cortex", "córtex pré-frontal"))),
     Q("s5b", 2, "Why does the speaker recommend reading material slightly above your comfort level rather than extremely difficult books?",
       ["Because it challenges your brain", "without making you", "feel overwhelmed and give up."],
       "From the slide; check it against the video.", ["feel overwhelmed"],
       G(("overwhelmed", "sobrecarregado"))),
     Q("s5c", 2, "According to the speaker, how can exercise strengthen self-discipline beyond its physical and cognitive benefits?",
       ["Sticking to a workout routine", "teaches you to keep going", "when something is uncomfortable."],
       "From the slide; check it against the video.", ["Sticking to"],
       G(("stick to", "manter, seguir à risca")))]},
]

EX_TITLES = {
  1: {1: "Think deeper", 2: "Speaking challenge (60 seconds)"},
  2: {1: "2. Match the meaning", 2: "3. Activate your vocabulary"},
  3: {1: "2. Context challenge", 2: "3. The 3-minute speaking challenge"},
  4: {1: "Your 5-minute speech"},
  5: {1: "Part 1 – True or false?", 2: "Part 2 – Listening comprehension"},
}

def it(id, t, skill, slide, expr, hl, explain, source="extra", ex=None, **kw):
    d = {"id": id, "type": t, "skill": skill, "slide": slide, "source": source, "ex": ex, "expr": expr, "hl": hl, "explain": explain, "tip": ""}
    d.update(kw); return d
def mc(id, skill, slide, expr, hl, prompt, options, answer, explain, **kw):
    return it(id, "mc", skill, slide, expr, hl, explain, prompt=prompt, options=options, answer=answer, **kw)
def gap(id, skill, slide, expr, hl, prompt, accept, explain, **kw):
    return it(id, "gap", skill, slide, expr, hl, explain, prompt=prompt, accept=accept, **kw)
def fix(id, skill, slide, expr, hl, wrong, accept, explain, **kw):
    return it(id, "fix", skill, slide, expr, hl, explain, prompt=wrong, accept=accept, **kw)
def order(id, skill, slide, expr, hl, prompt, blocks, explain, **kw):
    return it(id, "order", skill, slide, expr, hl, explain, prompt=prompt, blocks=blocks, **kw)

T = {"source": "teacher", "ex": 1}
EXP, VOC, PV, SP, LC = "Expressions", "Vocabulary", "Phrasal verbs", "Speaking", "Listening"

MATCH = [  # lâmina 2: palavra → definição dela (gabarito: 1C 2D 3E 4A 5F 6B 7G)
  ("Impulsive", "impulsive", "acting suddenly without considering the consequences."),
  ("Resilience", "resilience", "the ability to recover and adapt after difficulties."),
  ("Concentration", "concentration", "the ability to direct and maintain your attention."),
  ("Cognitive", "cognitive", "related to mental processes such as thinking and remembering."),
  ("Sedentary", "sedentary", "involving prolonged periods of sitting or little physical activity."),
  ("Overwhelmed", "overwhelmed", "unable to manage a situation because there is too much to deal with."),
  ("Self-discipline", "self-discipline", "the ability to control your behaviour and stay committed to goals."),
]
DEFS = [d for _, _, d in MATCH]
def match_item(i):
    w, e, d = MATCH[i]
    opts = [d] + [DEFS[(i + k) % 7] for k in (2, 4, 5)]
    rot = i % 4
    opts = opts[-rot:] + opts[:-rot] if rot else opts
    return mc(f"t2-{i+1}", VOC, 2, e, [w], f"{w} = ___", opts, opts.index(d), f"{w}: {d}", **T)

CC = [  # lâmina 3: Context Challenge dela (cada phrasal verb uma vez)
  ("cut back on", "To reduce distractions, I need to ___ the amount of time I spend on social media.", ["cut back on"], "Reduce the time: cut back on."),
  ("wind down", "After a mentally demanding day, I need some time to ___ before going to bed.", ["wind down"], "Relax before bed: wind down."),
  ("take in", "When I'm sleep-deprived, I find it difficult to ___ complex information.", ["take in"], "Absorb information: take in."),
  ("build up", "Consistent mental exercises can help you ___ your ability to concentrate.", ["build up"], "Develop gradually: build up."),
  ("work through", "Instead of avoiding difficult problems, we should learn to ___ them systematically.", ["work through"], "Deal with problems step by step: work through."),
  ("burn out", "Without sufficient rest, even highly motivated professionals can ___.", ["burn out"], "can + base verb: burn out."),
  ("keep up with", "It's becoming increasingly difficult to ___ rapid technological changes.", ["keep up with"], "Follow the pace of changes: keep up with."),
  ("stick to", "Long-term progress requires you to ___ a realistic daily routine.", ["stick to"], "Continue with a routine: stick to."),
  ("stay up", "People who regularly ___ late may struggle to make sound decisions the following day.", ["stay up"], "Go to bed late: stay up late."),
  ("fall back on", "Under pressure, people sometimes ___ familiar habits rather than trying new strategies.", ["fall back on"], "Use familiar habits: fall back on."),
]

TF = [  # lâmina 5, Part 1 (sem o vídeo: inferido do próprio slide)
  ("sleep deprivation", "Sleep deprivation affects the brain region responsible for both self-control and rational thinking.", 0,
   "True (the region is the prefrontal cortex). Check with the video."),
  ("cognitive abilities", "The speaker suggests that extremely difficult academic books are essential for developing cognitive abilities.", 1,
   "False: the speaker recommends material slightly above your comfort level, not extremely difficult books."),
  ("critical thinking", "The speaker argues that simply consuming information is enough to strengthen critical thinking.", 1,
   "False: you also need to reflect on what you read by asking yourself questions."),
  ("chronic stress", "Regular exercise may improve mental performance partly because it helps reduce the negative effects of chronic stress.", 0,
   "True. Check with the video."),
  ("reliable predictor", "The speaker believes that intelligence alone is a more reliable predictor of success than consistent, disciplined action.", 1,
   "False: consistent, disciplined action is the more reliable predictor of success."),
]

PRACTICE = [
  # Lâmina 1 (5, minhas)
  mc("a1", EXP, 1, "to what extent", ["To what extent"], "To what ___ do you agree with this idea?", ["extent", "size", "measure", "amount"], 0,
     "To what EXTENT = how much."),
  order("a2", EXP, 1, "reshape", ["reshaped"], "Build the sentence: technology and communication.",
        ["Social media has reshaped", "the way people", "communicate with each other."], "reshape = change the structure."),
  fix("a3", EXP, 1, "recall", ["recall"], "I can't recall of his name right now.", ["I can't recall his name right now."],
      "recall + object, with no preposition."),
  mc("a4", EXP, 1, "lack of sleep", ["Lack of sleep"], "___ of sleep can seriously affect your concentration.", ["Lack", "Lock", "Lake", "Leak"], 0,
     "LACK of sleep = not enough sleep."),
  gap("a5", EXP, 1, "long-term success", ["long-term success"], "Consistency is the key to long-___ success.", ["term"], "long-TERM success."),
  # Lâmina 2 (7, dela: associar)
  *[match_item(i) for i in range(7)],
  # Lâmina 3 (10, dela)
  *[gap(f"t3-{i+1}", PV, 3, e, a, p, a, x, **T) for i, (e, p, a, x) in enumerate(CC)],
  # Lâmina 4 (5, minhas)
  mc("f1", SP, 4, "I strongly recommend", ["I strongly recommend"], "I strongly ___ going to bed at the same time every night.",
     ["recommend", "advise to", "suggest to", "propose to"], 0, "recommend + -ING."),
  gap("f2", SP, 4, "make a point of", ["Make a point of"], "Make a ___ of taking a short walk after lunch.", ["point"], "make a POINT of + -ING."),
  mc("f3", SP, 4, "in the long run", ["in the long run"], "Small habits pay off in the long ___.", ["run", "way", "time", "term"], 0,
     "in the long RUN."),
  fix("f4", SP, 4, "sustainable", ["sustainable"], "We need a more sustain routine.", ["We need a more sustainable routine."],
      "Adjective: sustainable."),
  order("f5", SP, 4, "the key is to", ["The key is to"], "Build the sentence: building habits.",
        ["The key is to", "start small", "and stay consistent."], "The key is TO + base verb."),
  # Lâmina 5 (5, dela: True or false)
  *[mc(f"t5-{i+1}", LC, 5, e, [e], f"{s} This is ___.", ["true", "false"], a, x, **T) for i, (e, s, a, x) in enumerate(TF)],
]
for _p in PRACTICE:  # destaque com a grafia da frase (maiúscula no início)
    if _p["id"].startswith("t5-"):
        _p["hl"] = [_p["expr"][0].upper() + _p["expr"][1:]] if _p["prompt"].startswith(_p["expr"][0].upper() + _p["expr"][1:]) else [_p["expr"]]

WRITING = [
  {"id": "w5", "slide": 5, "ex": 2,
   "prompt": "Part 2 – Listening comprehension: answer the questions that need the video (questions 2 and 4), then Part 3: identify one important idea from the video.",
   "checklist": ["Question 2: two practical habits the speaker recommends for better sleep",
                 "Question 4: the three questions to ask yourself after reading",
                 "Part 3: one important idea from the video"],
   "model": ("The speaker recommends two habits for better sleep: ... and ... . After reading something, he suggests asking yourself: "
             "...? ...? ...? The most important idea for me was that consistent, disciplined action matters more than intelligence.")},
]

DRILL_SRC = {
  2: {
    "impulsive": (["impulsive"], [
      ["Tired people tend to make impulsive decisions", "that they later regret,", "especially when money is involved."],
      ["If I hadn't been so impulsive,", "I would have read the contract", "before signing it."],
      ["Online shops are designed", "to encourage impulsive purchases", "late at night."]]),
    "resilience": (["resilience", "Resilience"], [
      ["Her resilience after losing her job", "inspired everyone", "in the team."],
      ["Resilience is not something you are born with;", "it can be developed", "through small daily challenges."],
      ["Companies increasingly look for candidates", "who show resilience", "under pressure."]]),
    "concentration": (["concentration"], [
      ["Working in an open-plan office", "makes concentration almost impossible", "for some people."],
      ["Turning off notifications", "has dramatically improved my concentration", "during long meetings."],
      ["Lack of sleep affects concentration", "more than most people", "are willing to admit."]]),
    "cognitive": (["cognitive"], [
      ["Learning a new language", "is one of the best ways", "to keep your cognitive skills sharp."],
      ["Chronic stress can have a negative impact", "on cognitive performance", "over time."],
      ["Researchers studied the cognitive effects", "of spending too many hours", "on social media."]]),
    "sedentary": (["sedentary"], [
      ["A sedentary job doesn't have to mean", "a sedentary life", "if you exercise after work."],
      ["Doctors warn that a sedentary lifestyle", "increases the risk", "of many serious diseases."],
      ["Many remote workers have become", "far more sedentary", "than they were at the office."]]),
    "overwhelmed": (["overwhelmed"], [
      ["When everything is urgent,", "it's easy to feel overwhelmed", "and lose focus."],
      ["New managers often feel overwhelmed", "by the number of decisions", "they have to make."],
      ["Instead of feeling overwhelmed by the project,", "try breaking it down", "into smaller tasks."]]),
    "self-discipline": (["self-discipline", "Self-discipline"], [
      ["It takes a lot of self-discipline", "to study English every day", "after a long day at work."],
      ["Without self-discipline,", "even the best plan", "will eventually fail."],
      ["Self-discipline is like a muscle:", "the more you use it,", "the stronger it gets."]]),
  },
  3: {
    "cut back on": (["cut back on"], [
      ["If you want to sleep better,", "you should cut back on caffeine", "after lunch."],
      ["The company had to cut back on training", "when the budget", "was reduced."],
      ["I've been trying to cut back on screen time", "before bed,", "but it's harder than it sounds."]]),
    "wind down": (["wind down"], [
      ["Reading a novel is a great way", "to wind down", "after a stressful day."],
      ["Experts recommend a short routine", "to help your brain wind down", "before sleep."],
      ["It's hard to wind down", "when you keep checking", "work emails at night."]]),
    "take in": (["take it all in", "take in"], [
      ["The presentation had so much data", "that nobody could take it all in", "in one session."],
      ["Children take in new words", "much faster", "than adults do."],
      ["When you're tired,", "it's almost impossible", "to take in complex information."]]),
    "build up": (["build up"], [
      ["Regular practice helps you build up", "the confidence", "to speak in public."],
      ["Stress can build up", "over several weeks", "without you noticing it."],
      ["It took him years", "to build up a network", "of reliable clients."]]),
    "work through": (["work through"], [
      ["Rather than ignoring the conflict,", "the team decided to work through it", "in a series of meetings."],
      ["Writing your worries down", "can help you work through them", "more calmly."],
      ["We still have a long list of issues", "to work through", "before the launch."]]),
    "burn out": (["burn out", "burning out"], [
      ["If you never take a break,", "you will eventually burn out,", "no matter how motivated you are."],
      ["Many young professionals burn out", "in their first years", "because they can't say no."],
      ["She was close to burning out", "when she finally decided", "to change her routine."]]),
    "keep up with": (["keep up with"], [
      ["It's hard to keep up with", "all the changes", "in artificial intelligence."],
      ["Reading the news every morning", "helps me keep up with", "what's happening in the market."],
      ["The small company couldn't keep up with", "the demand", "after the product went viral."]]),
    "stick to": (["stick to"], [
      ["The hardest part of any diet", "is to stick to it", "after the first two weeks."],
      ["If we stick to the schedule,", "the project will be finished", "by the end of March."],
      ["Successful people tend to stick to", "their routines", "even on difficult days."]]),
    "stay up": (["Staying up", "stayed up", "stay up"], [
      ["Staying up late to finish a report", "usually makes you", "less productive the next day."],
      ["We stayed up until two in the morning", "talking about", "our plans for the future."],
      ["Teenagers often stay up late", "on their phones,", "which affects their concentration at school."]]),
    "fall back on": (["fall back on"], [
      ["When I forget a word,", "I fall back on simpler expressions", "to keep the conversation going."],
      ["It's always good to have some savings", "to fall back on", "in case of an emergency."],
      ["Under stress,", "many managers fall back on", "old habits that no longer work."]]),
  },
}

def build_drills():
    out = []
    for n, exprs in DRILL_SRC.items():
        slide = next(sl for sl in SLIDES if sl["n"] == n)
        meanings = {x["en"]: x["meaning"] for x in slide["expressions"]}
        for k, (expr, (hls, sents)) in enumerate(exprs.items()):
            assert expr in meanings, expr
            for j, blocks in enumerate(sents):
                full = " ".join(blocks)
                hl = [h for h in hls if h in full][:1]
                assert hl, (expr, full)
                out.append({"id": f"d{n}-{k+1}-{j+1}", "type": "order", "skill": expr, "slide": n, "source": "extra",
                            "expr": expr, "hl": hl, "prompt": f"Sentence {j+1} of 3 with \"{expr}\": build it.",
                            "blocks": blocks, "explain": f"{expr} = {meanings[expr]}", "tip": ""})
    return out

DRILLS = build_drills()

LESSON = {
  "id": "l009", "number": 9, "date": "2027-01-02", "format": 4,
  "title": "The Brain Challenge",
  "subtitle": "7 daily habits · The science of mental performance",
  "level": "C1 Speaking & Vocabulary",
  "source": "7_Daily_Habits.pdf",
  "exercises": EX_TITLES,
  "slides": SLIDES,
  "practice": PRACTICE,
  "writing": WRITING,
  "drills": DRILLS,
}

root = pathlib.Path(__file__).resolve().parent.parent / "data" / "v4"
(root / f"{LESSON['id']}.json").write_text(json.dumps(LESSON, ensure_ascii=False, indent=1), encoding="utf-8")
idx_path = root / "lessons.json"
idx = json.loads(idx_path.read_text())
meta = {k: LESSON[k] for k in ("id", "number", "date", "title", "subtitle")} | {"file": f"data/v4/{LESSON['id']}.json"}
idx["lessons"] = [l for l in idx["lessons"] if l["id"] != LESSON["id"]] + [meta]
idx_path.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", len(SLIDES), "lâminas ·", sum(len(s["items"]) for s in SLIDES), "perguntas ·", len(PRACTICE), "exercícios +",
      len(DRILLS), "frases (", sum(p["source"] == "teacher" for p in PRACTICE), "dela )")
