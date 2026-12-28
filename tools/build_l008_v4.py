"""Lição 8 · 21/12/2026 · Immigration: Opportunity or Threat? (PDF da professora, só imagens, 7 lâminas, B2–C1)
Gera data/v4/l008.json e atualiza data/v4/lessons.json. Rode: python3 tools/build_l008_v4.py

Novidades da v7.1 usadas aqui (pedido dele em 21/12):
- summary_pt (resumo da lâmina em português, só referência) e pt em cada pergunta (tradução de referência).
- Expressões com pt (significado em português) e example (frase de exemplo em inglês).
- Lâmina de leitura com text (parágrafos do texto dela) e text_hl (expressões destacadas por ela).
Exercícios dela: lâmina 3 (8 lacunas), lâmina 5 (A. associar, 7, como múltipla escolha), lâmina 6 (7 lacunas).
Um exercício por expressão em cada lâmina. Sem gabarito dela: respostas criadas aqui.
"""
import json, pathlib

def X(en, meaning, pt, example=None):
    d = {"en": en, "meaning": meaning, "pt": pt}
    if example: d["example"] = example
    return d

def G(*pairs):
    return [{"en": e, "pt": t} for e, t in pairs]

def Q(id, ex, question, pt, blocks, explain, hl, gloss):
    return {"id": id, "kind": "class", "ex": ex, "question": question, "pt": pt, "blocks": blocks, "explain": explain, "hl": hl, "gloss": gloss}

def W(id, question, pt, blocks, explain, hl, gloss):
    return {"id": id, "kind": "warm-up", "question": question, "pt": pt, "blocks": blocks, "explain": explain, "hl": hl, "gloss": gloss}

LIFE8 = [  # lâmina 2 (com exemplos dela) e lâmina 3 (mesmas expressões)
  ("be on top of each other", "live or work in a very small, crowded space.", "viver apertados, um em cima do outro",
   "There are five of us in this small apartment. We're practically on top of each other."),
  ("be on your own", "be alone, without help or company.", "estar sozinho, por conta própria",
   "When I first moved here, I was on my own."),
  ("be born and raised", "be born and grow up in the same place.", "nascido e criado",
   "She was born and raised in this city."),
  ("throw open your arms", "welcome someone warmly and with enthusiasm.", "receber de braços abertos",
   "The community threw open its arms to the new families."),
  ("be a target", "be the person or group that is attacked or criticized.", "ser alvo (de críticas, ataques)",
   "After the debate, immigrants became a target of public criticism."),
  ("scared to death", "extremely frightened or worried.", "morrendo de medo",
   "He was scared to death about starting a new life."),
  ("genuinely", "really and sincerely, not pretending.", "genuinamente, de verdade",
   "She genuinely wanted to help her friend."),
  ("work something out", "find a solution to a problem or a disagreement.", "resolver, chegar a um acordo",
   "They disagreed, but they tried to work something out."),
]

STORY8 = [  # lâmina 4 (destacadas no texto dela)
  ("short notice", "with very little time to prepare.", "em cima da hora, de última hora",
   "When Leila and her mother relocated to London at short notice, they had little time to prepare."),
  ("rough calculations", "approximate estimates or figures.", "cálculos aproximados, por alto",
   "According to Leila's rough calculations, their savings would barely cover the rent."),
  ("in installments", "through several smaller payments.", "em parcelas, parcelado",
   "Even basic household items had to be purchased in installments."),
  ("familiarity", "the comfortable feeling of knowing something well.", "familiaridade",
   "She tried to create a sense of familiarity by decorating the apartment with family photographs."),
  ("barge in", "enter a room or interrupt suddenly and rudely.", "entrar de repente, irromper",
   "Her mother suddenly barged in without knocking."),
  ("freshen up", "wash or change clothes to feel refreshed.", "se arrumar, dar uma refrescada",
   "After taking a moment to freshen up, Leila returned."),
  ("be full of questions", "be very curious and ask many questions.", "estar cheio de perguntas",
   "Her daughter had been full of questions since their arrival."),
  ("see someone grow old", "watch someone getting older over time.", "ver alguém envelhecer",
   "More than anything, she wanted to see her mother grow old surrounded by familiar faces."),
]

STORY_TEXT = [
  "When Leila and her mother relocated to London at short notice, they had little time to prepare for the emotional and practical consequences of leaving their home behind. What seemed like a temporary solution gradually became a permanent change, forcing them to reconsider almost every aspect of their lives.",
  "Their financial situation was far from comfortable. According to Leila's rough calculations, their savings would barely cover the rent and essential expenses. Even basic household items had to be purchased in installments, leaving them with little financial flexibility.",
  "While Leila concentrated on building a stable future, her mother struggled with a different challenge: feeling like a stranger in a place where nobody knew her history. She tried to create a sense of familiarity by decorating their apartment with family photographs and maintaining old routines.",
  "One afternoon, while Leila was preparing for an important meeting, her mother suddenly barged in without knocking. \"Have you seen my blue scarf?\" she asked. \"Not yet, Mum. I'm getting ready. I'll help you in a minute.\"",
  "After taking a moment to freshen up, Leila returned to find her mother studying an old photograph. \"Do you ever wonder whether we made the right decision?\" her mother asked quietly.",
  "Leila thought about her daughter, who had been full of questions since their arrival. Would they ever see their old neighbours again? How long would it take before this unfamiliar place started to feel like home?",
  "Leila wanted to give her daughter better opportunities, but she was beginning to realise that her mother was growing older, increasingly distant from the people and places that had shaped her identity. More than anything, she wanted to see her mother grow old surrounded by familiar faces and a sense of belonging.",
  "Perhaps migration was not simply about exchanging one country for another. Perhaps it was about negotiating between the future people hoped to build and the past they were not ready to leave behind.",
]

MATCH7 = [  # lâmina 5 (como ela escreveu) com a definição dela
  ("Short notice", "with very little time to prepare."),
  ("Rough calculations", "approximate estimates or figures."),
  ("In installments", "through several smaller payments."),
  ("Barge in", "to enter a room or interrupt suddenly."),
  ("Freshen up", "to wash or change clothes to feel refreshed."),
  ("Be full of questions", "to be very curious and ask many questions."),
  ("See someone grow old", "to witness someone getting older over time."),
]
STORY_PT = {e.lower(): pt for e, _, pt, _ in STORY8}

SLIDES = [
  {"id": "s1", "n": 1, "title": "Immigration: Opportunity or Threat?", "question": "Warm-up discussion · Society, culture, identity",
   "summary": "Let's get into it: what comes to mind when you hear the word immigration? Do immigrants create difficulties, or are they unfairly blamed? Should countries welcome more immigrants or limit immigration? Should immigrants fully adapt or keep their identity? The big question: would you encourage immigration or aim for a self-sufficient society?",
   "summary_pt": "Aquecimento: o que vem à mente com a palavra imigração? Imigrantes criam dificuldades ou são culpados injustamente? Os países devem receber mais imigrantes ou limitar a imigração? Imigrantes devem se adaptar totalmente ou manter sua identidade? A grande pergunta: se você governasse um país, incentivaria a imigração ou buscaria uma sociedade autossuficiente? Por quê?",
   "expressions": [X("come to mind", "appear in your thoughts quickly.", "vir à mente", "The first word that comes to mind is opportunity."),
                   X("be blamed for", "be held responsible for something bad.", "ser culpado por", "Immigrants are sometimes blamed for problems they didn't create."),
                   X("prioritize", "treat something as more important than other things.", "priorizar", "The government should prioritize education and health."),
                   X("adapt to", "change in order to fit a new situation.", "adaptar-se a", "It took me months to adapt to the new culture."),
                   X("self-sufficient", "able to provide what you need without help.", "autossuficiente", "No country is completely self-sufficient.")],
   "items": [
     Q("s1a", 1, "First impressions: What comes to mind when you hear the word immigration? Do you see it as an opportunity or a problem?",
       "Primeiras impressões: o que vem à mente quando você ouve a palavra imigração? Você vê como oportunidade ou problema?",
       ["The first thing that comes to mind", "is people looking for a better life,", "so I mostly see it", "as an opportunity."],
       "comes to mind = third person, with -s.", ["comes to mind"], G(("come to mind", "vir à mente"))),
     Q("s1b", 1, "Society: Do you think immigrants create difficulties for local communities, or are they sometimes unfairly blamed for existing problems?",
       "Sociedade: você acha que imigrantes criam dificuldades para as comunidades locais, ou às vezes são culpados injustamente por problemas que já existiam?",
       ["There can be challenges,", "but immigrants are often blamed for problems", "that existed long before they arrived."],
       "be blamed FOR something (passive).", ["blamed for"], G(("be blamed for", "ser culpado por"))),
     Q("s1c", 1, "Government & policies: Should countries welcome more immigrants, or should they prioritize their own citizens and limit immigration?",
       "Governo e políticas: os países devem receber mais imigrantes ou priorizar os próprios cidadãos e limitar a imigração?",
       ["I think a country can", "prioritize its citizens", "and still welcome immigrants", "with clear and fair rules."],
       "prioritize + noun (no preposition).", ["prioritize"], G(("prioritize", "priorizar"))),
     Q("s1d", 1, "Identity & independence: Should immigrants fully adapt to their new country's culture, or should they maintain their own identity and lifestyle?",
       "Identidade e independência: imigrantes devem se adaptar totalmente à cultura do novo país ou manter sua própria identidade e estilo de vida?",
       ["They should adapt to", "the basic rules of the new country", "without losing", "their own identity."],
       "adapt TO; without + -ING.", ["adapt to"], G(("adapt to", "adaptar-se a"))),
     Q("s1e", 1, "The big question: If you were running a country, would you encourage immigration or aim for a more independent and self-sufficient society? Why?",
       "A grande pergunta: se você governasse um país, incentivaria a imigração ou buscaria uma sociedade mais independente e autossuficiente? Por quê?",
       ["If I were running a country,", "I would encourage immigration in areas", "where we lack workers,", "because no country is fully self-sufficient."],
       "Second conditional: If I were…, I would…", ["If I were running", "self-sufficient"],
       G(("If I were…, I would…", "se eu fosse/estivesse…, eu iria… (hipótese)"), ("self-sufficient", "autossuficiente")))]},
  {"id": "s2", "n": 2, "title": "Life Behind the Move", "question": "Vocabulary in context · 8 expressions, 8 real-life situations",
   "summary": "Eight expressions about starting a new life: living on top of each other, being on your own, born and raised, throwing open your arms, being a target, scared to death, genuinely, and working something out. Your challenge: guess the meanings from context before looking them up.",
   "summary_pt": "Oito expressões sobre começar uma vida nova em outro país, cada uma numa situação real. O desafio dela: adivinhar o significado pelo contexto antes de consultar, separar as que falam de emoções das que falam de situações de moradia e dizer com quais você se identifica.",
   "expressions": [X(*e) for e in LIFE8],
   "items": [
     Q("s2a", 1, "Can you guess the meaning of each bold expression from its context?",
       "Você consegue adivinhar o significado de cada expressão em negrito pelo contexto?",
       ["Yes: on top of each other", "means living in a crowded space,", "with very little privacy."],
       "Guessing from context is a key B2–C1 skill.", ["on top of each other"],
       G(("be on top of each other", "viver apertados, um em cima do outro"))),
     Q("s2b", 1, "Which expressions describe emotions, and which describe living situations?",
       "Quais expressões descrevem emoções e quais descrevem situações de moradia/vida?",
       ["Scared to death describes an emotion,", "while being on your own", "describes a living situation."],
       "while = contrast between two ideas.", ["Scared to death", "on your own"],
       G(("scared to death", "morrendo de medo"), ("be on your own", "estar sozinho, por conta própria"))),
     Q("s2c", 1, "Which situations can you relate to?",
       "Com quais situações você se identifica?",
       ["I can relate to being scared to death", "before starting", "something completely new."],
       "relate TO + -ING.", ["relate to", "scared to death"],
       G(("relate to", "identificar-se com"), ("scared to death", "morrendo de medo")))]},
  {"id": "s3", "n": 3, "title": "Put It Into Practice!", "question": "Vocabulary practice · Choose the right expression",
   "summary": "Use the word bank to complete eight sentences about moving to a new country. Change the form if necessary (was, were, threw). Bonus challenge: choose two expressions and create your own sentences about immigration or starting a new life abroad.",
   "summary_pt": "Complete as oito frases com as expressões do banco de palavras (ajuste a forma quando precisar: was, were, threw). Desafio bônus: escolha duas expressões e crie suas próprias frases sobre imigração ou começar a vida no exterior.",
   "expressions": [X(e, m, pt) for e, m, pt, _ in LIFE8],
   "items": [
     Q("s3a", 2, "Bonus challenge: Choose two expressions and create your own sentences about immigration or starting a new life abroad.",
       "Desafio bônus: escolha duas expressões e crie suas próprias frases sobre imigração ou começar uma vida nova no exterior.",
       ["When my cousin moved to Canada,", "he was on his own at first,", "but his neighbours threw open their arms."],
       "Past simple: threw (throw, threw, thrown).", ["on his own", "threw open their arms"],
       G(("be on your own", "estar sozinho, por conta própria"), ("throw open your arms", "receber de braços abertos"))),
     W("s3b", "Describe your first day in a new job.", "Descreva seu primeiro dia num emprego novo.",
       ["On my first day,", "I was scared to death,", "but my colleagues were genuinely kind."],
       "genuinely + adjective: genuinely kind.", ["scared to death", "genuinely"],
       G(("scared to death", "morrendo de medo"), ("genuinely", "genuinamente, de verdade"))),
     W("s3c", "Talk about solving a family disagreement.", "Fale sobre resolver uma discordância em família.",
       ["We had different opinions,", "but we sat down", "and worked something out."],
       "work something OUT = find a solution.", ["worked something out"],
       G(("work something out", "resolver, chegar a um acordo")))]},
  {"id": "s4", "n": 4, "title": "The Things We Leave Behind", "question": "Reading · A story about home, family and belonging",
   "summary": "Leila, her mother and her daughter move to London at short notice. Money is tight, so they buy things in installments. Her mother feels like a stranger and tries to create familiarity. Leila wants a better future for her daughter, but she also wants to see her mother grow old surrounded by familiar faces.",
   "summary_pt": "Leila se muda para Londres às pressas com a mãe (e a filha). O dinheiro é curto e compram tudo parcelado. A mãe se sente uma estranha e tenta criar familiaridade com fotos e rotinas antigas. Leila quer um futuro melhor para a filha, mas também quer ver a mãe envelhecer cercada de rostos conhecidos. Migrar é negociar entre o futuro e o passado.",
   "text_title": "The Things We Leave Behind",
   "text": STORY_TEXT,
   "text_hl": ["short notice", "rough calculations", "in installments", "familiarity", "barged in", "freshen up", "full of questions", "see her mother grow old"],
   "expressions": [X(*e) for e in STORY8],
   "items": [
     W("s4a", "Why did they have little time to prepare?", "Por que elas tiveram pouco tempo para se preparar?",
       ["They relocated to London", "at short notice,", "so they couldn't prepare properly."],
       "AT short notice.", ["at short notice"], G(("at short notice", "em cima da hora, de última hora"))),
     W("s4b", "How did they pay for basic household items?", "Como elas pagaram os itens básicos da casa?",
       ["They had to buy", "basic household items", "in installments."],
       "IN installments (British spelling: instalments).", ["in installments"], G(("in installments", "em parcelas, parcelado"))),
     W("s4c", "What did her mother do while Leila was getting ready?", "O que a mãe fez enquanto Leila se arrumava?",
       ["Her mother suddenly barged in", "without knocking", "and asked about her scarf."],
       "barge in → barged in (past).", ["barged in"], G(("barge in", "entrar de repente, irromper"))),
     W("s4d", "What did Leila want more than anything?", "O que Leila queria mais do que tudo?",
       ["More than anything,", "she wanted to see her mother grow old", "surrounded by familiar faces."],
       "see + person + base verb: see her grow old.", ["see her mother grow old"],
       G(("see someone grow old", "ver alguém envelhecer")))]},
  {"id": "s5", "n": 5, "title": "Vocabulary in Context", "question": "Match & understand · Read, think, discuss",
   "summary": "Part A: match each expression from the story with its definition. Part B: answer four comprehension questions about Leila's move, money, her mother's struggle and her priorities. Think deeper: can you keep your identity abroad, and are better opportunities always worth leaving family behind?",
   "summary_pt": "Parte A: associe cada expressão do texto à sua definição. Parte B: responda quatro perguntas de compreensão (a mudança, o dinheiro, a dificuldade da mãe, as prioridades de Leila). Para pensar: dá para construir uma vida em outro país sem perder parte da identidade? Melhores oportunidades sempre compensam deixar a família para trás?",
   "expressions": [X(e, d, STORY_PT[e.lower()]) for e, d in MATCH7],
   "items": [
     Q("s5a", 2, "Why did Leila and her mother relocate to London at short notice?",
       "Por que Leila e a mãe se mudaram para Londres às pressas?",
       ["The story doesn't give the exact reason;", "it only says they moved at short notice", "with little time to prepare."],
       "If the text doesn't say, say so: \"The story doesn't say…\"", ["at short notice"],
       G(("at short notice", "em cima da hora, de última hora"))),
     Q("s5b", 2, "What financial difficulties did they face after moving?",
       "Que dificuldades financeiras elas enfrentaram depois da mudança?",
       ["Their savings barely covered the rent,", "and they had to buy basic items", "in installments."],
       "barely = almost not.", ["barely", "in installments"],
       G(("barely", "mal, por pouco"), ("in installments", "em parcelas, parcelado"))),
     Q("s5c", 2, "Why did Leila's mother struggle to feel at home in London?",
       "Por que a mãe de Leila teve dificuldade de se sentir em casa em Londres?",
       ["She felt like a stranger", "in a place where", "nobody knew her history."],
       "feel like + noun: feel like a stranger.", ["felt like a stranger"],
       G(("feel like a stranger", "sentir-se um estranho"))),
     Q("s5d", 2, "What made Leila reconsider her priorities?",
       "O que fez Leila repensar suas prioridades?",
       ["She realised that her mother", "was growing older", "and was far from the people she loved."],
       "realise (UK) = realize (US).", ["growing older"],
       G(("grow older", "envelhecer"))),
     Q("s5e", 3, "Think deeper: Can someone build a new life in another country without losing part of their identity?",
       "Para pensar: é possível construir uma vida nova em outro país sem perder parte da identidade?",
       ["Yes, I think you can keep", "your identity", "if you stay connected to your roots."],
       "stay connected TO something.", ["stay connected to your roots"],
       G(("stay connected to your roots", "manter contato com suas raízes"))),
     Q("s5f", 3, "Is having better opportunities always worth leaving family and familiar surroundings behind?",
       "Ter melhores oportunidades sempre vale a pena a ponto de deixar a família e o que é familiar para trás?",
       ["Not always:", "it depends on the opportunity", "and on what you leave behind."],
       "be worth + -ING: worth leaving.", ["leave behind"],
       G(("leave something behind", "deixar algo para trás")))]},
  {"id": "s6", "n": 6, "title": "Put the Expressions to Work!", "question": "B2–C1 vocabulary practice",
   "summary": "Part 1: complete seven sentences with the expressions from the story. Change the form if necessary (barged in). Bonus challenge: write an 80–100-word paragraph about a challenging or unexpected experience of moving to another country, using two or three expressions and a personal reflection.",
   "summary_pt": "Parte 1: complete as sete frases com as expressões do texto (mude a forma se precisar, como barged in). Desafio bônus: escreva um parágrafo de 80 a 100 palavras sobre uma experiência difícil ou inesperada de mudar de país, com 2 ou 3 expressões e uma reflexão pessoal.",
   "expressions": [X(e, m, pt) for e, m, pt, _ in STORY8 if e != "familiarity"],
   "items": [
     W("s6a", "Talk about an unexpected trip.", "Fale sobre uma viagem inesperada.",
       ["Last year I had to travel", "at short notice", "for an important meeting."],
       "AT short notice.", ["at short notice"], G(("at short notice", "em cima da hora, de última hora"))),
     W("s6b", "Talk about a big purchase.", "Fale sobre uma compra grande.",
       ["We bought our new car", "in installments", "to avoid paying everything at once."],
       "at once = all at the same time.", ["in installments"], G(("in installments", "em parcelas, parcelado"))),
     W("s6c", "Talk about getting ready to go out.", "Fale sobre se arrumar para sair.",
       ["I need a few minutes", "to freshen up", "before we go out tonight."],
       "freshen up = quick wash or change of clothes.", ["freshen up"], G(("freshen up", "se arrumar, dar uma refrescada")))]},
  {"id": "s7", "n": 7, "title": "Would You Make the Move?", "question": "B2–C1 speaking challenge",
   "summary": "Put yourself in their shoes: would you leave your country for a better opportunity? Take a position on three statements, then handle an unexpected challenge: your family disagrees with your move. Vocabulary challenge: use at least three expressions from today's lesson, two from the first half and one from the second.",
   "summary_pt": "Coloque-se no lugar deles: você deixaria seu país por uma oportunidade melhor? Escolha uma posição entre três afirmações e defenda. Depois, um desafio inesperado: sua família discorda da mudança. Desafio de vocabulário: use pelo menos três expressões da aula (duas da primeira metade, lâminas 1–3, e uma da segunda, lâminas 4–6).",
   "expressions": [X("leave someone behind", "move away and not take someone with you.", "deixar alguém para trás", "It was hard to leave my friends behind."),
                   X("sense of belonging", "the feeling that you are part of a place or group.", "sentimento de pertencimento", "Joining a local club gave him a sense of belonging."),
                   X("start from scratch", "start again from the very beginning.", "começar do zero", "After the move, they had to start from scratch."),
                   X("strike a balance", "find the right middle point between two things.", "encontrar um equilíbrio", "It's important to strike a balance between work and family."),
                   X("acknowledge someone's concerns", "accept that someone's worries are real and valid.", "reconhecer as preocupações de alguém", "I acknowledge your concerns, but I've made my decision."),
                   X("go both ways", "be the responsibility of both sides.", "ser via de mão dupla", "Respect has to go both ways.")],
   "items": [
     Q("s7a", 1, "Would you leave your home country for a better career or educational opportunity? What would make the decision difficult?",
       "Você deixaria seu país por uma oportunidade melhor de carreira ou estudo? O que tornaria a decisão difícil?",
       ["I would consider it,", "but leaving people I love behind", "would make the decision", "really difficult."],
       "Gerund as subject: leaving… would make…", ["leaving people I love behind"],
       G(("leave someone behind", "deixar alguém para trás"))),
     Q("s7b", 1, "How might living in a completely different culture affect your identity and sense of belonging?",
       "Como viver numa cultura completamente diferente poderia afetar sua identidade e seu sentimento de pertencimento?",
       ["At first you might lose", "your sense of belonging,", "but over time you build", "a new identity."],
       "might = possibility.", ["sense of belonging"], G(("sense of belonging", "sentimento de pertencimento"))),
     Q("s7c", 1, "What would be harder for you: adapting to a new society or being separated from your family and friends?",
       "O que seria mais difícil para você: adaptar-se a uma nova sociedade ou ficar longe da família e dos amigos?",
       ["Being separated from the people I love", "would be much harder for me", "than adapting to a new society."],
       "harder THAN + -ING.", ["Being separated from"], G(("be separated from", "ficar longe de, separado de"))),
     Q("s7d", 1, "Do you think immigrants should adapt to their new country's culture, or should local communities also make an effort to welcome them?",
       "Você acha que imigrantes devem se adaptar à cultura do novo país, ou as comunidades locais também devem se esforçar para recebê-los?",
       ["It should go both ways:", "immigrants adapt,", "and local communities", "throw open their arms."],
       "make an effort TO do something.", ["go both ways", "throw open their arms"],
       G(("go both ways", "ser via de mão dupla"), ("throw open your arms", "receber de braços abertos"))),
     Q("s7e", 1, "If you had to start your life from scratch, what would you miss most about your home country?",
       "Se você tivesse que começar a vida do zero, do que mais sentiria falta do seu país?",
       ["If I had to start from scratch,", "I would miss the food,", "the language", "and my old friends."],
       "miss + noun = feel sad without it.", ["start from scratch"], G(("start from scratch", "começar do zero"))),
     Q("s7f", 2, "Take a position: A) A better future is worth almost any sacrifice. B) Family, identity and belonging matter more than financial opportunities. C) A successful migration experience requires a balance between the past and the future.",
       "Escolha uma posição: A) Um futuro melhor vale quase qualquer sacrifício. B) Família, identidade e pertencimento importam mais que oportunidades financeiras. C) Uma migração bem-sucedida exige equilíbrio entre o passado e o futuro.",
       ["I agree with C:", "you need to strike a balance", "between the life you leave behind", "and the future you want."],
       "Then respond to a different viewpoint: \"I understand option A, but…\"", ["strike a balance"],
       G(("strike a balance", "encontrar um equilíbrio"))),
     Q("s7g", 3, "The unexpected challenge: Your family disagrees with your decision to move abroad. How would you handle the situation?",
       "O desafio inesperado: sua família discorda da sua decisão de morar no exterior. Como você lidaria com a situação?",
       ["I would acknowledge their concerns", "and suggest a trial period", "of one year", "before making a final decision."],
       "Explain, acknowledge, suggest a solution.", ["acknowledge their concerns"],
       G(("acknowledge someone's concerns", "reconhecer as preocupações de alguém")))]},
]

EX_TITLES = {
  1: {1: "Let's get into it"},
  2: {1: "Your Challenge"},
  3: {1: "Complete the sentences (word bank)", 2: "Bonus challenge"},
  5: {1: "A. Match each expression with its definition", 2: "B. Reading comprehension", 3: "Think deeper"},
  6: {1: "Part 1 – Complete the sentences", 2: "Bonus challenge – Go beyond the sentence"},
  7: {1: "Part 1 – Put yourself in their shoes", 2: "Part 2 – Take a position", 3: "Part 3 – The unexpected challenge"},
}

def it(id, t, skill, slide, expr, hl, explain, source="extra", ex=None, **kw):
    d = {"id": id, "type": t, "skill": skill, "slide": slide, "source": source, "ex": ex, "expr": expr, "hl": hl, "explain": explain, "tip": ""}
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
EXP, VOC, RD, SP = "Expressions", "Vocabulary", "Reading vocabulary", "Speaking"

# Lâmina 5: associação dela → múltipla escolha (definições dela como opções)
DEFS = [d for _, d in MATCH7]
def match_item(i):
    e, d = MATCH7[i]
    others = [DEFS[(i + k) % 7] for k in (2, 4, 5)]
    opts = [d] + others
    rot = i % 4
    opts = opts[-rot:] + opts[:-rot] if rot else opts
    return mc(f"t5-{i+1}", RD, 5, e, [e], f"{e} = ___", opts, opts.index(d),
              f"{e} means: {d}", **T)

PRACTICE = [
  # Lâmina 1 (5)
  mc("a1", EXP, 1, "come to mind", ["comes to mind"], "What comes to ___ when you think of London?", ["mind", "head", "brain", "thought"], 0,
     "come to MIND."),
  gap("a2", EXP, 1, "be blamed for", ["blamed for"], "Immigrants are often blamed ___ problems they didn't create.", ["for"], "be blamed FOR something."),
  fix("a3", EXP, 1, "prioritize", ["prioritize"], "The government should priority education.", ["The government should prioritize education."],
      "priority is a noun; the verb is prioritize."),
  mc("a4", EXP, 1, "adapt to", ["adapt to"], "It took her two years to adapt ___ the cold weather.", ["to", "with", "for", "at"], 0, "adapt TO."),
  order("a5", EXP, 1, "self-sufficient", ["self-sufficient"], "Build the sentence: a small farm.",
        ["The farm is almost", "self-sufficient:", "it produces its own food and energy."], "self-sufficient = needs no help from outside."),
  # Lâmina 2 (8, minhas)
  mc("b1", EXP, 2, "be on top of each other", ["on top of each other"], "Six people in two rooms? You must be ___!",
     ["on top of each other", "on your own", "born and raised", "a target"], 0, "A crowded home: on top of each other."),
  gap("b2", EXP, 2, "be on your own", ["on her own"], "After the divorce, she was on her ___ for the first time.", ["own"], "on + her/his/my + own."),
  fix("b3", EXP, 2, "be born and raised", ["born and raised"], "I was born and grown in a small town.", ["I was born and raised in a small town."],
      "born and RAISED (fixed expression)."),
  mc("b4", EXP, 2, "throw open your arms", ["threw open their arms"], "When we arrived, our neighbours threw open their ___ to us.",
     ["arms", "eyes", "hands", "legs"], 0, "throw open your ARMS = welcome warmly."),
  order("b5", EXP, 2, "be a target", ["became a target"], "Build the sentence: online criticism.",
        ["The new manager", "became a target", "of online criticism."], "a target OF criticism."),
  gap("b6", EXP, 2, "scared to death", ["scared to death"], "She was scared to ___ before her first day at work.", ["death"], "scared to DEATH = extremely scared."),
  mc("b7", EXP, 2, "genuinely", ["genuinely"], "He ___ wanted to help, not just to look good.", ["genuinely", "genuine", "genuineness", "genuinity"], 0,
     "Adverb before a verb: genuinely."),
  fix("b8", EXP, 2, "work something out", ["work it out"], "Don't worry, we'll work out it together.", ["Don't worry, we'll work it out together."],
      "With a pronoun, it goes in the middle: work it out."),
  # Lâmina 3 (8, dela)
  gap("t3-1", VOC, 3, "be born and raised", ["born and raised"], "She was ___ in London, but her parents came from another country.",
      ["born and raised"], "Born and grew up in London: born and raised.", **T),
  gap("t3-2", VOC, 3, "be on your own", ["on his own"], "When he arrived in a new country, he had no friends or family. He was ___.",
      ["on his own"], "He → on HIS own.", **T),
  gap("t3-3", VOC, 3, "be on top of each other", ["on top of each other"], "The family lived in a tiny apartment. They were practically ___.",
      ["on top of each other"], "Tiny apartment: on top of each other.", **T),
  gap("t3-4", VOC, 3, "throw open your arms", ["threw open its arms"], "The local community ___ to welcome the newcomers.",
      ["threw open its arms", "threw open their arms"], "Past: threw. Community → its (or their).", **T),
  gap("t3-5", VOC, 3, "genuinely", ["genuinely"], "She was ___ worried about leaving her family behind.", ["genuinely"],
      "Adverb before an adjective: genuinely worried.", **T),
  gap("t3-6", VOC, 3, "be a target", ["a target"], "After the controversial interview, the immigrant community became ___ of public criticism.",
      ["a target"], "became a target OF criticism.", **T),
  gap("t3-7", VOC, 3, "scared to death", ["scared to death"], "He was ___ before his first day at the new school.", ["scared to death"],
      "Extremely nervous: scared to death.", **T),
  gap("t3-8", VOC, 3, "work something out", ["work something out"], "They had different opinions, but they managed to ___.",
      ["work something out", "work things out", "work it out"], "managed TO + base verb: work something out.", **T),
  # Lâmina 4 (8, minhas, contexto da história)
  mc("c1", RD, 4, "short notice", ["short notice"], "We had to move at ___ notice, so we packed in one night.", ["short", "small", "little", "quick"], 0,
     "AT SHORT notice."),
  gap("c2", RD, 4, "rough calculations", ["rough calculations"], "My ___ calculations say the trip will cost about 5,000 euros.", ["rough"],
      "rough = approximate."),
  fix("c3", RD, 4, "in installments", ["in installments"], "We bought the sofa in installment of 100 dollars.",
      ["We bought the sofa in installments of 100 dollars.", "We bought the sofa in instalments of 100 dollars."], "Plural: in installments."),
  mc("c4", RD, 4, "barge in", ["barged in"], "My brother ___ while I was on a video call.", ["barged in", "barged on", "barged out", "barged up"], 0,
     "barge IN = enter suddenly."),
  gap("c5", RD, 4, "freshen up", ["freshen up"], "I'll just freshen ___ before dinner.", ["up"], "freshen UP."),
  order("c6", RD, 4, "be full of questions", ["full of questions"], "Build the sentence: a curious child.",
        ["Kids in a new country", "are always", "full of questions."], "full OF questions."),
  mc("c7", RD, 4, "see someone grow old", ["see her mother grow old"], "She wanted to see her mother ___ old in a familiar place.",
     ["grow", "grows", "to grow", "grew"], 0, "see + person + base verb: see her grow old."),
  mc("c8", RD, 4, "familiarity", ["familiarity"], "Old family photos gave her a sense of ___.", ["familiarity", "familiar", "familiarly", "family"], 0,
     "After \"a sense of\" we need a noun: familiarity."),
  # Lâmina 5 (7, dela: associação)
  *[match_item(i) for i in range(7)],
  # Lâmina 6 (7, dela)
  gap("t6-1", RD, 6, "short notice", ["short notice"], "The family had to relocate at ___, leaving them very little time to prepare.",
      ["short notice"], "at short notice = with very little time.", **T),
  gap("t6-2", RD, 6, "rough calculations", ["rough calculations"], "Although I haven't checked the exact figures, my ___ suggest that moving abroad will be quite expensive.",
      ["rough calculations"], "Not exact figures: rough calculations.", **T),
  gap("t6-3", RD, 6, "in installments", ["in installments"], "They couldn't afford to pay for the furniture all at once, so they agreed to pay ___.",
      ["in installments", "in instalments"], "Not all at once: in installments.", **T),
  gap("t6-4", RD, 6, "barge in", ["barged in"], "I was having a private conversation when my brother suddenly ___ without knocking.",
      ["barged in"], "Past: barged in.", **T),
  gap("t6-5", RD, 6, "freshen up", ["freshen up"], "I need a few minutes to ___ before we leave for the interview.", ["freshen up"],
      "to + base verb: to freshen up.", **T),
  gap("t6-6", RD, 6, "be full of questions", ["full of questions"], "Children who move to a new country are often ___ when they first arrive because everything around them is unfamiliar.",
      ["full of questions"], "\"are\" is already there: full of questions.", **T),
  gap("t6-7", RD, 6, "see someone grow old", ["see"], "She wanted to ___ her parents grow old in a place where they felt they belonged.",
      ["see"], "see + person + grow old.", **T),
  # Lâmina 7 (6, minhas)
  mc("m1", SP, 7, "leave someone behind", ["leave my friends behind"], "It was hard to leave my friends ___ when I moved.",
     ["behind", "back", "after", "away"], 0, "leave someone BEHIND."),
  gap("m2", SP, 7, "sense of belonging", ["sense of belonging"], "Joining a local club gave him a sense of ___.", ["belonging"], "a sense of BELONGING."),
  mc("m3", SP, 7, "start from scratch", ["from scratch"], "After losing everything, they had to start again from ___.",
     ["scratch", "scrap", "scrape", "scrub"], 0, "from SCRATCH = from the very beginning."),
  order("m4", SP, 7, "strike a balance", ["strike a balance"], "Build the sentence: work and life.",
        ["It's important to", "strike a balance", "between work and family."], "strike a balance BETWEEN two things."),
  fix("m5", SP, 7, "acknowledge someone's concerns", ["acknowledge your concerns"], "I acknowledge about your concerns, but I've made my decision.",
      ["I acknowledge your concerns, but I've made my decision."], "acknowledge + object (no preposition)."),
  gap("m6", SP, 7, "go both ways", ["go both ways"], "Respect has to go both ___ in any relationship.", ["ways"], "go both WAYS."),
]

WRITING = [
  {"id": "w6", "slide": 6, "ex": 2,
   "prompt": "Bonus challenge – Go beyond the sentence! Write an 80–100-word paragraph about a challenging or unexpected experience of moving to another country.",
   "checklist": ["Include 2–3 expressions from the word bank naturally", "Explain the situation and its consequences",
                 "Include at least one personal reflection or opinion"],
   "model": ("A few years ago, a friend of mine had to move to Portugal at short notice because of a job offer. "
             "At first, she was on her own and full of questions about everything: the bank, the doctor, even the supermarket. "
             "Her rough calculations were wrong, so she had to buy furniture in installments. Little by little, her neighbours "
             "threw open their arms and she started to feel at home. In my opinion, moving abroad is never easy, but it teaches you "
             "to adapt and to value the people around you.")},
]


# 3 frases B2–C1 por expressão (pedido de 28/12: a professora pede 2–3 frases para cada expressão).
# Ele monta cada uma em blocos (não recebe pronta). Ficam fora do banco do Mixed review e do PDF dela.
DRILL_SRC = {
  2: {
    "be on top of each other": (["on top of each other"], [
      ["Living in a studio with three flatmates,", "we were constantly on top of each other", "and had no privacy at all."],
      ["If we don't find a bigger place soon,", "we'll be on top of each other", "for the rest of the year."],
      ["Open-plan offices can feel crowded", "when everyone is on top of each other", "all day long."]]),
    "be on your own": (["on her own", "on your own", "on his own"], [
      ["Having moved abroad without any contacts,", "she was completely on her own", "for the first few months."],
      ["It takes courage to start a business", "when you're on your own", "and nobody is there to advise you."],
      ["He had never been on his own before,", "so the silence of the new flat", "was hard to get used to."]]),
    "be born and raised": (["born and raised"], [
      ["Although she was born and raised in Paris,", "she has always felt more at home", "in the countryside."],
      ["People who were born and raised in big cities", "often find small towns", "surprisingly quiet."],
      ["Our neighbour, who was born and raised in Italy,", "still cooks every dish", "exactly as his mother did."]]),
    "throw open your arms": (["threw open its arms", "throw open their arms", "threw open their arms"], [
      ["The small town threw open its arms", "to the refugees", "and helped them find work."],
      ["Few companies would throw open their arms", "to a candidate", "with no experience at all."],
      ["When we finally arrived,", "our hosts threw open their arms", "as if we were family."]]),
    "be a target": (["a target"], [
      ["After the scandal,", "the minister became a target", "of constant criticism online."],
      ["Newcomers are often a target", "for scams", "because they don't know the local rules."],
      ["Being outspoken can make you a target,", "especially in a conservative", "working environment."]]),
    "scared to death": (["scared to death"], [
      ["She was scared to death", "of speaking in public,", "but she accepted the challenge anyway."],
      ["I would have been scared to death", "if I had moved abroad", "at the age of eighteen."],
      ["Most people are scared to death", "of starting from scratch", "in a country where they know nobody."]]),
    "genuinely": (["genuinely cared", "genuinely surprised", "genuinely believes"], [
      ["What impressed me most", "was that they genuinely cared", "about our wellbeing."],
      ["She seemed genuinely surprised", "when she heard", "that she had got the job."],
      ["It's hard to tell whether a politician", "genuinely believes in a cause", "or just wants votes."]]),
    "work something out": (["work something out"], [
      ["Instead of arguing in front of the children,", "they decided to work something out", "in private."],
      ["We're still far apart on the price,", "but I'm confident we can work something out", "by Friday."],
      ["If the two departments don't work something out,", "the project will be delayed", "once again."]]),
  },
  4: {
    "short notice": (["at short notice", "at such short notice"], [
      ["The meeting was cancelled at short notice,", "so half the team", "had already travelled for nothing."],
      ["Thank you for coming at such short notice;", "I know your schedule", "is very tight."],
      ["Most hotels won't offer a discount", "if you book a room", "at short notice."]]),
    "rough calculations": (["rough calculations", "Rough calculations"], [
      ["According to my rough calculations,", "the renovation will cost", "twice as much as we expected."],
      ["Rough calculations are fine for a first meeting,", "but the client will expect", "exact figures next week."],
      ["Based on some rough calculations,", "we would need at least three more people", "to finish on time."]]),
    "in installments": (["in installments"], [
      ["Many families buy appliances in installments", "because they can't afford", "to pay everything upfront."],
      ["If we pay in installments,", "the total price", "will be slightly higher."],
      ["The course can be paid in installments,", "which makes it accessible", "to more students."]]),
    "familiarity": (["familiarity", "Familiarity"], [
      ["Cooking her mother's recipes", "gave her a sense of familiarity", "in a foreign country."],
      ["Familiarity with the local culture", "makes it much easier", "to build trust with clients."],
      ["There is a certain comfort", "in the familiarity", "of your old routines."]]),
    "barge in": (["barge in", "barged into"], [
      ["You can't just barge in", "while I'm on a call", "with a client!"],
      ["He barged into the meeting", "without apologizing", "and started complaining about the budget."],
      ["Sorry to barge in,", "but there's an urgent call", "for you at reception."]]),
    "freshen up": (["freshen up"], [
      ["After a twelve-hour flight,", "all I wanted was", "to freshen up and sleep."],
      ["There's a bathroom upstairs", "if you'd like to freshen up", "before dinner."],
      ["She had just enough time", "to freshen up", "before the interview started."]]),
    "be full of questions": (["full of questions"], [
      ["The new interns were full of questions", "about how decisions", "are made in the company."],
      ["Children who change schools", "are usually full of questions", "during the first weeks."],
      ["After the presentation,", "the audience was so full of questions", "that we ran out of time."]]),
    "see someone grow old": (["see your parents grow old", "see her parents grow old", "see someone you love grow old"], [
      ["Living abroad means you may not see your parents grow old,", "which is the hardest part", "for many immigrants."],
      ["She moved back home", "because she wanted to see her parents grow old", "close to her."],
      ["Few things are as painful", "as not being able to", "see someone you love grow old."]]),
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

# Destaque da expressão dentro da frase de exemplo (cartão da expressão)
EX_HL = {
  "be on top of each other": ["on top of each other"], "be on your own": ["on my own"], "be born and raised": ["born and raised"],
  "throw open your arms": ["threw open its arms"], "be a target": ["a target"], "scared to death": ["scared to death"],
  "genuinely": ["genuinely"], "work something out": ["work something out"],
  "short notice": ["at short notice"], "rough calculations": ["rough calculations"], "in installments": ["in installments"],
  "familiarity": ["familiarity"], "barge in": ["barged in"], "freshen up": ["freshen up"],
  "be full of questions": ["full of questions"], "see someone grow old": ["see her mother grow old"],
}
for _s in SLIDES:
    for _x in _s["expressions"]:
        if _x.get("example") and _x["en"] in EX_HL:
            _x["ex_hl"] = [h for h in EX_HL[_x["en"]] if h in _x["example"]]
            assert _x["ex_hl"], _x

# Ajuste de 21/12 (pedido dele): português só nas expressões/phrasal verbs (pt + gloss).
# Resumo da lâmina e perguntas ficam só em inglês; as traduções acima são descartadas aqui.
for _s in SLIDES:
    _s.pop("summary_pt", None)
    for _i in _s["items"]:
        _i.pop("pt", None)

LESSON = {
  "id": "l008", "number": 8, "date": "2026-12-21", "format": 4,
  "title": "Immigration: Opportunity or Threat?",
  "subtitle": "Society, culture, identity · Reading: The Things We Leave Behind",
  "level": "B2–C1 Speaking & Reading",
  "source": "Immigration_Sonja.pdf",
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
print("ok", len(SLIDES), "lâminas ·", sum(len(s["items"]) for s in SLIDES), "perguntas ·", len(PRACTICE), "exercícios + ", len(DRILLS), "frases (3 por expressão) (",
      sum(p["source"] == "teacher" for p in PRACTICE), "dela )")
