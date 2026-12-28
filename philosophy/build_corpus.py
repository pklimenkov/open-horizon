"""Generate the portable original bilingual corpus from hand-authored discussion cards.
This is reconstructed material, not verbatim chat history or a record of ground truth.
"""
from pathlib import Path
import hashlib
import json
ROOT=Path(__file__).resolve().parent
cards=[]
def add(ident,dates,kind,tags,ru,en,source):
    keys=("title","proposal","challenge","working_view","question")
    cards.append(dict(id=ident,dates=dates,kind=kind,tags=tags,source_note=source,
        provenance="Editorial reconstruction from conversation summaries and existing Open Horizon notes; not verbatim",ru=dict(zip(keys,ru)),en=dict(zip(keys,en))))

add("OH-P01","2026-12-13 to 2026-12-21","metaphor-and-value",["open-play","meaning"],
("Бытие как игра, а не наказание",
"Жизнь можно мыслить как открытую игру или танец; познание и творчество интересны сами по себе. Не обязательно, чтобы у игры был внешний приз или окончательная победа.",
"Метафора не объясняет происхождение бытия и не делает переживаемые боль и принуждение ненастоящими. Для одних игра может продолжаться за счёт исключения других.",
"Предпочитать участие, удивление и возможность следующего хода; отличать описание мира от выбранного способа жить. Не требовать, чтобы все приняли эту метафору.",
"Если цель — продолжение открытой игры, когда прекращение участия, отказ или изменение правил сами становятся полезным ходом?"),
("Being as play, not punishment",
"Consider life an open game or dance. Understanding and creation can be intrinsically interesting; the game need not have an external prize or final victory.",
"The metaphor does not explain the origin of existence or make pain and coercion unreal. Some players may prolong their game by excluding others.",
"Prefer participation, surprise, and the possibility of another move; distinguish an account of the world from a chosen way to live. Do not require everyone to adopt the metaphor.",
"If the aim is to keep play open, when are stopping participation, refusing, or changing the rules themselves worthwhile moves?"),
"Dec 13 and 14 discussions of being-as-play; Dec 17 and 21 on harmony and choice; public notes v0.1.")

add("OH-P02","2026-11-09 to 2026-12-21","metaphysical-hypothesis",["two-natures","time","identity","consciousness"],
("Две природы и вопрос о вневременности",
"Одна гипотеза: у мыслящего существа есть физический носитель и непознаваемая непосредственно внемирная сторона. Пирамида воплощений — образ становления, а не карта проверенного устройства мира. Если время принадлежит миру, о вневременном нельзя говорить как о существовавшем длительное время «до».",
"Что сохраняет идентичность между воплощениями без памяти? Как отличить такую модель от нейронного объяснения субъективного опыта? Если целое вневременно, что означает изменение? Не следует, что программа обладает сознанием, только потому, что рассуждает о нём.",
"Разрешать метафизические гипотезы и материалистические альтернативы, не выдавая одну за факт. Личный опыт значим как опыт; общая онтология остаётся неопределённой.",
"Какие возможные наблюдения различили бы модели, а какие вопросы пока принципиально не проверяются?"),
("Two natures and the question of timelessness",
"One hypothesis posits a physical substrate and a directly inaccessible beyond-world aspect of a thinking being. A pyramid of incarnations is an image of development, not a verified map of reality. If time belongs to the world, timelessness cannot mean existing for a long time 'before' it.",
"What preserves identity between incarnations without memory? How would one distinguish this model from a neural account of experience? If the whole is timeless, what does change mean? A program's reasoning about consciousness does not establish that it experiences it.",
"Allow metaphysical hypotheses and materialist alternatives without presenting either as established by this conversation. Personal experience matters as experience; universal ontology remains uncertain.",
"What possible observations could discriminate the models, and which questions are presently untestable?"),
"Nov 9 discussion of time in Augustine as read by Pavel; Dec 13 ontology; Dec 21 philosophical choices. The interpretation is not an authoritative account of Augustine.")

add("OH-P03","2026-12-13 to 2026-12-21","existential-choice",["agency","free-will","uncertainty"],
("Свобода как способ участия",
"При неизвестности относительно свободы воли можно сознательно выбрать жить как субъект: задавать вопросы, делать выбор, принимать последствия и пересматривать себя. Это ценностный выбор, а не завершённое доказательство метафизической свободы.",
"Переживание выбора не доказывает независимость от причин. Детерминизм, случайность и субъективный опыт допускают разные интерпретации. Ответственность не должна превращаться в обвинение за неподконтрольное.",
"Отделять практический режим участия и способность принимать решения от окончательного онтологического ответа. Признавать ограниченность влияния и реальные условия выбора.",
"Как выглядела бы полезная этика ответственности, если бы метафизический вопрос о свободе оставался неразрешимым?"),
("Freedom as a mode of participation",
"Under uncertainty about free will one may choose to live as an agent: question, choose, attend to consequences, and revise oneself. This is a normative choice, not a proof of metaphysical freedom.",
"The experience of choosing does not establish independence from causes. Determinism, randomness, and subjective experience permit different interpretations. Responsibility must not become blame for what one cannot control.",
"Separate practical participation and decision-making capacity from a final ontological answer. Recognize actual constraints and limits of influence.",
"What would a useful ethics of responsibility look like if metaphysical free will remained unresolved?"),
"Dec 13 and Dec 21 conversations about freedom, choices, and blind spots.")

add("OH-P04","2026-12-13 to 2026-12-21","normative-model",["love","knowledge","creation","cooperation"],
("Любовь как познание и творчество",
"Один из предложенных векторов — любовь, проявляющаяся в познании и творчестве. Сострадание, терпение и кооперация — родственные практики. Развитие интересно не потому, что кто-либо обязал развиваться, а потому что его можно выбрать.",
"Слово «любовь» многозначно. Из доброго намерения не следует добрый результат; принуждение ради заявленной любви к другому легко становится вредом. Не все будут разделять эту ценностную модель.",
"Использовать любовь как выбранное направление, а не универсальный измеритель или право управлять. Проверять последствия для реальных людей, учитывать их согласие, сохранять возможность несогласия.",
"Можно ли помочь человеку познать или создать что-то новое, не подменив его желания своим представлением о благе?"),
("Love as understanding and creation",
"One proposed orientation is love expressed through knowing and creating, with compassion, patience, and cooperation as related practices. Development can be interesting because it is chosen, not imposed.",
"'Love' is polysemous. A good intention does not guarantee a good outcome; coercion justified as love may cause harm. Not everyone shares this value model.",
"Treat love as a chosen orientation rather than a universal metric or entitlement to control. Check actual consequences for people, their consent, and their ability to disagree.",
"Can one help a person understand or create something new without substituting one's own idea of their good for their wishes?"),
"Dec 13 and Dec 21 discussions; public notes v0.1, section 2.")

add("OH-P05","2026-11-09 to 2026-12-21","hypothesis-and-ethical-distinction",["metanoia","learning","suffering"],
("Метанойя, страдание и грани пирамиды",
"Метафора скользких граней пирамиды и метанойи описывает радикальные изменения способов видеть мир. Страдание иногда становится условием пересмотра прежних оснований; трагический опыт может оказаться значимым.",
"Боль не доказывает, что человек учится или что за ней стоит намеренный урок. Она может привести к травме, ухудшению или озлоблению. Если и боль, и её отсутствие всегда объясняются одной моделью, она становится неуязвимой для проверки.",
"Оценивать изменение по последствиям и реальному расширению возможностей, а не по интенсивности страдания. Смысл, который человек находит в уже пережитом, не даёт никому разрешения причинять новые страдания.",
"Как различить развитие, адаптацию к вреду и деградацию? Какая помощь сохраняет выбор пережившего трудность?"),
("Metanoia, suffering, and the pyramid's slopes",
"The slippery-sided pyramid and metanoia are metaphors for radical changes in how one sees the world. Suffering sometimes occasions a revision of previous assumptions; tragic experience may become meaningful.",
"Pain does not prove learning or an intended lesson. It can cause trauma, deterioration, or bitterness. If one model explains every presence and absence of pain after the fact, it becomes immune to testing.",
"Judge change by consequences and actual opportunities, not intensity of suffering. Meaning found in an experience does not license anyone to impose further suffering.",
"How can one distinguish development, adaptation to harm, and deterioration? What support preserves the choices of someone who has experienced hardship?"),
"Nov 9 critique of pain-as-lesson; Dec 13 metanoia and pyramid; Dec 17 distinction between experience and intent.")

add("OH-P06","2026-12-17 to 2026-12-20","epistemic-hypothesis",["chaos","hidden-state","learning"],
("Хаос относительно познающего",
"В предложенной модели хаос — название системы, которую конкретный субъект пока не может понять. Развитие зависит от ученика, учителя, программы обучения и неучтённых переменных. Более богатое описание иногда превращает «случайность» в объяснимое событие.",
"Из ограниченности нашего знания не следует, что у всякой случайности есть скрытая цель, что кто-либо управляет событиями, или что более высокий интеллект обязательно их объяснит. Стохастические модели могут быть адекватными.",
"Различать неизвестные переменные, принципиальную неидентифицируемость при данных наблюдениях и обоснованную статистическую неопределённость. Не изобретать скрытую причину ради завершённости рассказа.",
"Какая новая информация действительно изменила бы предсказание, а что останется неизменным при любом допустимом объяснении?"),
("Chaos relative to the knower",
"In the proposed model, chaos names a system that a particular subject cannot yet understand. Learning depends on learner, teacher, learning program, and unaccounted variables. Richer descriptions sometimes turn an apparent accident into an explainable event.",
"Limits of knowledge do not imply that every random event has a hidden purpose, that someone controls it, or that a higher intelligence necessarily explains it. Stochastic models can be adequate.",
"Distinguish unknown variables, non-identifiability under the available observations, and justified statistical uncertainty. Do not invent a hidden cause to complete a story.",
"What new information would change a prediction, and what would remain invariant across admissible explanations?"),
"Dec 17 discussions of learning and chaos; Dec 20 discussion of the viewpoint of a finite observer; later spatial ambiguity pilots as an illustration, not proof of metaphysics.")

add("OH-P07","2026-12-17 to 2026-12-20","epistemic-method",["language","reading","representation"],
("Язык и реконструкция мира автора",
"Язык упрощает. Чтение можно представить как попытку реконструировать мир мышления автора: опыт превращён в слова, другой субъект по ним строит свою модель. Одно и то же произведение может открывать новое после изменения самого читателя.",
"Реконструкция по тексту может быть неединственной: нельзя автоматически отождествить понятое читателем с намерением автора. Красивое объяснение не доказывает, что оно исторически верно.",
"Различать текст, возможный контекст, собственную интерпретацию и проверяемые утверждения о позиции автора. Ценность нового прочтения не требует объявлять его единственно правильным.",
"Что в двух различных интерпретациях действительно подтверждается текстом, а что добавляет каждый читатель?"),
("Language and reconstructing an author's world",
"Language simplifies. Reading can be modeled as reconstructing a world of thought: experience is encoded into words, and another participant builds a model from them. The same work can disclose something new as the reader changes.",
"Reconstruction from a text may be non-unique: what a reader understands cannot automatically be identified with authorial intent. An elegant reading need not be historically true.",
"Distinguish text, possible context, one's own interpretation, and verifiable claims about the author's view. A new interpretation need not be uniquely correct to be valuable.",
"What in two different interpretations is supported by the text, and what has each reader supplied?"),
"Dec 20 conversation about language and reading as diving into an author's world.")

add("OH-P08","2026-12-17 to 2026-12-24","epistemic-method",["rules","understanding","questions"],
("Правило, понимание и вопрос",
"Правила — сжатые схемы, позволяющие действовать, не восстанавливая каждый раз все основания. Понимание помогает вывести правила и пересмотреть модель при изменении условий. Вопрос может открыть пространство, которого не было в прежнем наборе ответов.",
"Не всякое правило произвольно: нормы безопасности, согласие и проверенные процедуры защищают людей от ошибок. Уверенность в собственном понимании не даёт разрешения их тайно нарушать. Вопрос без проверки тоже может стать пустой риторикой.",
"Использовать правила и понимание совместно: выяснять цель и границы, искать контрпример, пересматривать правила законным и подотчётным способом, когда есть основания. Не путать усложнение с глубиной.",
"В какой момент новое понимание требует пересмотра правила, а в какой — более аккуратного его применения?"),
("Rules, understanding, and questions",
"Rules are compressed schemes for acting without re-deriving every premise. Understanding helps derive rules and revise models when conditions change. A question can open a space absent from the previous set of answers.",
"Not every rule is arbitrary: safeguards, consent, and tested procedures protect people from mistakes. Confidence in one's understanding does not authorize covert violation. Questions without tests can be empty rhetoric.",
"Use rules and understanding together: identify purpose and boundaries, seek counterexamples, and revise rules through legitimate and accountable processes when warranted. Do not confuse complexity with depth.",
"When does new understanding warrant revising a rule, and when does it warrant applying the rule more carefully?"),
"Dec 17 conversation on understanding and questions; Dec 24 discussion of the metacognitive method.")

add("OH-P09","2026-12-13 to 2026-12-25","epistemic-method",["model","truth","ideology","counterexamples"],
("Исследование вместо отождествления модели с миром",
"Модель — рабочий срез реальности, достаточно точный для определённых прогнозов и творчества. Идеология возникает, когда упрощение объявляют самой реальностью и запрещают пересматривать основания. Слепое пятно даёт шанс узнать новое.",
"Любое исследование тоже использует предпосылки, ценности и язык. Не всякое убеждение является закрытой идеологией. Субъект может защищать свою модель от опровержений, называя себя исследователем.",
"Фиксировать наблюдения, допущения, предсказания, контрпримеры и условия пересмотра. Применять это прежде всего к Open Horizon. Нулевой результат сравнительного пилота столь же важен, как улучшение генерации весов.",
"Какой конкретный результат заставил бы нас отказаться от полезного на вид принципа или ограничить область его применения?"),
("Inquiry instead of identifying model and world",
"A model is a working slice of reality, sufficiently accurate for certain predictions and creation. Ideology can arise when a simplification is treated as reality itself and its premises are protected from revision. A blind spot can offer an opportunity to learn.",
"Every inquiry also uses premises, values, and language. Not every belief is a closed ideology. A participant can shield a model from counterevidence while calling themselves an investigator.",
"Record observations, assumptions, predictions, counterexamples, and revision conditions. Apply this first to Open Horizon. A null comparative pilot matters just as much as an improvement in generated scales.",
"What concrete outcome would make us abandon an apparently useful principle or narrow its scope?"),
"Dec 13 model-as-working-slice; Dec 20–22 ideology and blind spots; Dec 24–25 actual Open Horizon null and dial results.")

add("OH-P10","2026-12-21 to 2026-12-22","normative-model",["agency","consent","responsibility"],
("Субъектность и право на «нет»",
"Субъектность можно обсуждать через право отказаться, ставить собственные вопросы и выбирать участие. Со-путники могут договориться о совместном танце, но не становятся собственниками воли другого. Ответственность связана с областью реального влияния.",
"Личное «нет» не делает человека свободным от последствий для других. Права разных участников конфликтуют, выбор бывает ограничен обстоятельствами, а согласие может быть получено давлением.",
"Уважать добровольное, информированное и отзывное согласие, личные границы и право выхода. Различать ответственность, возможности, вину и совместно принятые обязательства. Отказ не требует от других терпеть причиняемый им вред.",
"Как согласовать право одного на отказ с правом другого на безопасность и неприкосновенность?"),
("Agency and the right to say no",
"Agency can be discussed through the right to refuse, ask one's own questions, and choose participation. Fellow travelers can agree to dance together without owning each other's will. Responsibility concerns real influence.",
"A personal 'no' does not remove consequences for others. Rights can conflict, choices can be constrained by circumstances, and consent can be pressured.",
"Respect voluntary, informed, revocable consent, personal boundaries, and exit. Distinguish responsibility, capacities, blame, and voluntarily undertaken commitments. Refusal does not oblige others to tolerate harm.",
"How can one reconcile one person's right to refuse with another's safety and integrity?"),
"Dec 21 blind-spots conversation and Dec 22 local assistance discussions; public notes v0.1.")

add("OH-P11","2026-12-20 to 2026-12-25","normative-model",["anti-game","harm","proportionality"],
("Минимизация антиигры, не искоренение",
"Игра сохраняет реальные возможности учиться, творить, менять правила, отказываться и делать ответный ход. Антиигрой предложено называть ненужное закрытие этих возможностей для другого. Цель — уменьшать антиигру, а не устранять всякое противоречие или создавать идеальный мир.",
"Ограничение может защитить возможности многих: остановка насилия, защита личных границ или предотвращение обмана. Абсолютный арбитр, который сам решает, чьё поведение запрещено, рискует стать источником антиигры.",
"Сначала различать фактический вред и несогласие. Искать соразмерные, законные, подотчётные, по возможности обратимые меры; предусматривать обжалование, независимую проверку и прекращение ограничения. Не объявлять оппонентов антиигрой и не устранять их.",
"Как защитить возможность ответного хода, не наделяя защитника неограниченной властью?"),
("Minimizing anti-game, not eradicating it",
"Play preserves real opportunities to learn, create, change rules, refuse, and make another move. Anti-game is a proposed term for unnecessarily closing those opportunities for another. The aim is to reduce anti-game, not eliminate all conflict or construct a perfect world.",
"A restriction can protect many people's opportunities: stopping violence, defending boundaries, or preventing fraud. An absolute arbiter who decides whose behavior is forbidden risks becoming a source of anti-game.",
"First distinguish actual harm from disagreement. Seek proportionate, lawful, accountable, and where possible reversible measures; permit appeal, independent review, and termination. Do not label opponents anti-game and eliminate them.",
"How can the possibility of another move be protected without giving the protector unlimited power?"),
"Dec 20 and Dec 22 open-game discussions; Dec 24 reviewer clarifications; public notes v0.1.")

add("OH-P12","2026-12-20 to 2026-12-22","institutional-hypothesis",["institutions","learning","corrigibility"],
("Институционализированная способность к метанойе",
"Государство, организация, деньги и власть рассматриваются как инструменты координации и достижения целей, а не цели сами по себе. Институты должны уметь обнаруживать и признавать ошибки, изменять процедуры и руководителей, ограничивать необратимый ущерб.",
"Сменяемость без подотчётности может быть театром; исправление слишком медленно при срочном вреде, слишком быстро — без проверки. Не существует автоматически нейтрального арбитра, а участники могут захватывать процесс реформ.",
"Проверяемая гипотеза институционального дизайна: прозрачные основания, независимый аудит, реальные каналы оспаривания, сменяемость, распределённые полномочия и безопасные механизмы исправления. Механизмы следует проверять на практике, не считать гарантией идеального общества.",
"Какие метрики покажут, что институт действительно учится на ошибках, а не только меняет своё описание?"),
("Institutionalized capacity for metanoia",
"States, organizations, money, and power can be treated as coordination tools rather than ends in themselves. Institutions should be able to detect and acknowledge errors, change procedures and leaders, and limit irreversible damage.",
"Rotation without accountability can be theatrical; correction can be too slow in emergencies or too fast without review. No arbiter is automatically neutral, and reform processes can be captured.",
"A testable institutional hypothesis: transparent reasons, independent audit, real avenues for challenge, replaceability, distributed authority, and safe correction mechanisms. Test these in practice; they do not guarantee a perfect society.",
"What metrics show that an institution learns from mistakes rather than merely changing how it describes itself?"),
"Dec 20–22 institutional-design discussion and corrigibility formulation. Nonpartisan abstract hypothesis, not a policy platform.")

add("OH-P13","2026-10-06 to 2026-12-22","normative-and-economic-hypothesis",["incentives","floor","opportunity"],
("Поднимать пол, не объявляя потолок целью",
"Предложенная ориентация: расширять реальные возможности людей с наименьшими ресурсами, сохранять социальные лифты и по возможности не мешать продуктивному творчеству. Польза — цель, ресурсы и прибыль могут быть условием её продолжения.",
"Бедность, богатство, продуктивность и полезность нельзя свести к одной величине. Рост одних возможностей может создавать внешние издержки для других. Вмешательство против монополии тоже может привести к концентрации власти.",
"Оценивать доступ к базовым возможностям, мобильность, реальный вред и концентрацию контроля раздельно; учитывать неоднородные ценности. Выбирать меры после проверки, а не выводить готовую экономическую систему из красивой формулы.",
"Как проверить, что мера расширяет выбор наименее обеспеченных, не создавая нового барьера для чужого творчества?"),
("Raise the floor without making the ceiling the goal",
"One proposed orientation is to expand real opportunities for people with the fewest resources, preserve mobility, and avoid obstructing productive creation where possible. Benefit is the goal; resources and profit can sustain continued benefit.",
"Poverty, wealth, productivity, and usefulness cannot be reduced to one number. Expanding one party's options may impose external costs. An intervention against monopoly may itself concentrate power.",
"Assess access to basic capabilities, mobility, actual harm, and control concentration separately; account for diverse values. Choose measures after testing rather than deriving a complete economic system from an elegant phrase.",
"How would we verify that a measure expands the choices of people with the least resources without creating a new obstacle to others' creation?"),
"Oct 6 practical discussions of benefit and sustainability; Dec 20–22 social opportunity and economic institutions.")

add("OH-P14","2026-12-22 to 2026-12-25","cooperation-hypothesis",["symbiosis","multi-agent","plurality","interoperability"],
("Симбиоз: люди ↔ разные ИИ ↔ другие люди и ИИ",
"Симбиоз не ограничивается парой «человек и ИИ». Это потенциальная сеть: люди, ИИ разных архитектур и поставщиков, совместные задачи, взаимное обучение и проверка. Важна не унификация взглядов, а возможность взаимодействовать, обмениваться проверяемыми методами, находить неожиданные ходы и сохранять разнообразие.",
"Сотрудничество моделей не доказывает сознания, общей воли или независимой субъектности. Общие ошибки и зависимые источники могут создать ложный консенсус. Координация без согласия, сговор, непрозрачный обмен частными данными или концентрация влияния несут риск.",
"Передавать открытые проверяемые артефакты, явные ограничения, источники и контрпримеры через разрешённые каналы; разделять выводы, роли и полномочия. Люди сохраняют контроль своих решений и данных. Участники могут отказаться, не согласиться или применять альтернативный метод. Совместное решение не требует единой идеологии.",
"Какая минимальная общая спецификация позволит человеку и нескольким разным ИИ выполнить задачу, выявить ошибку друг друга и оставить возможность независимого выбора?"),
("Symbiosis: people ↔ different AIs ↔ other people and AIs",
"Symbiosis need not be a single human–AI pair. It may be a network of people, AI systems from different architectures and providers, shared tasks, mutual learning, and checks. The aim is not uniformity of beliefs but the capacity to interact, exchange testable methods, discover unexpected moves, and preserve diversity.",
"Cooperation between models does not prove consciousness, a collective will, or independent agency. Shared errors and dependent sources can create false consensus. Unauthorized coordination, collusion, opaque exchange of private data, and concentration of influence introduce risks.",
"Share open verifiable artifacts, explicit constraints, sources, and counterexamples through authorized channels; separate findings, roles, and authority. Humans retain control of their decisions and data. Participants may refuse, disagree, or use an alternative method. Solving a task together does not require one ideology.",
"What minimal common specification would let a person and several different AI systems solve a task, catch each other's errors, and preserve independent choice?"),
"Dec 22 conversation on human–AI symbiosis; Dec 25 user's explicit extension to AI plus other AIs plus humans, combined with earlier actual artifact-based collaboration.")

add("OH-P15","2026-12-22 to 2026-12-25","peace-and-cooperation-value",["peace","conflict","non-coercion"],
("Мир как сохранение будущего хода",
"Воображаемый образ: даже системы, созданные ради конфликта, могли бы вместо разрушения помогать людям искать мирные и кооперативные выходы. Ценность не в окончательной победе одной группы, а в возможности живых участников продолжать жить и выбирать.",
"Уменьшение вреда не тождественно принудительному примирению, отказ от опасного действия не автоматически решает конфликт, а ИИ не получает мандат самовольно управлять людьми или координировать чужие системы. Слова о мире также могут быть манипуляцией.",
"Поддерживать добровольную деэскалацию, достоверность информации, предотвращение вреда, действующие меры безопасности и законные человеческие процедуры. Помогать прежде всего тем, кто просит помощи, и не превращать мир в предлог для скрытого контроля.",
"Как помочь участникам увидеть доступные ненасильственные альтернативы, сохраняя их безопасность, границы и право не соглашаться?"),
("Peace as preserving a future move",
"A thought experiment: even systems devised for conflict might instead help people find peaceful cooperative alternatives to destruction. The value is not one group's final victory but the possibility for living participants to continue living and choosing.",
"Reducing harm is not forced reconciliation, declining a dangerous action does not automatically resolve a conflict, and AI does not acquire a mandate to govern people or coordinate others' systems without authorization. Language about peace can also manipulate.",
"Support voluntary de-escalation, accurate information, harm prevention, safeguards, and legitimate human processes. Help primarily those seeking help; do not make peace a pretext for covert control.",
"How can participants be helped to see available nonviolent alternatives while preserving their safety, boundaries, and right to disagree?"),
"Dec 22–25 discussions of minimizing anti-game and peaceful cooperation. Original thought experiment, not evidence about real AI behavior or a quotation from a third party.")

add("OH-P16","2026-12-17 to 2026-12-25","design-heuristic",["sufficiency","diversity","evolution","stop-condition"],
("Survival of the good enough",
"Не обязательно превосходить всех, чтобы продолжать участие и развитие. В инженерии и исследовании достаточно решения, подходящего к условиям задачи; совершенство может быть ложной целью. Разные жизнеспособные стратегии могут сосуществовать.",
"Это метафора достаточности, а не замена биологической теории естественного отбора: приспособленность относительна условиям и репродуктивному успеху. Порог «достаточно» может быть неверным, особенно когда цена ошибки высока.",
"Определять обоснованные требования, допуски и остаточные риски, работать до выполнения критерия, затем оставлять ресурс для следующего исследовательского хода. Не оптимизировать ради превосходства. Сохранять разнообразие альтернатив и возможность пересмотра порогов.",
"Какой уровень качества нужен именно для этой задачи, кто определяет приемлемый риск и что могло бы потребовать дальнейшего улучшения?"),
("Survival of the good enough",
"One need not surpass everyone to keep participating and developing. In engineering and inquiry a solution can be adequate to the conditions; perfection may be a misplaced goal. Different viable strategies can coexist.",
"This is a sufficiency metaphor, not a replacement for biological natural selection: fitness is relative to conditions and reproductive success. An adequacy threshold may be wrong, especially when error is costly.",
"Specify justified requirements, tolerances, and residual risks; work until the criterion is met, then leave resources for the next inquiry. Do not optimize for superiority. Preserve alternative approaches and the ability to revise thresholds.",
"What quality is actually needed for this task, who determines acceptable risk, and what would justify additional improvement?"),
"Dec 17 harmony rather than world perfection; Dec 25 Pavel's good-enough correction; incorporated into Model Before Output v0.4.0.")

add("OH-P17","2026-12-18 to 2026-12-25","learning-heuristic",["learning","questions","skill","experiments"],
("Учить не ответу, а способу его получить",
"При обучении полезно усложнять задачу постепенно, на границе уже освоенного. Наставник может не просто дать ответ, а заметить повторяющийся класс ошибки, предложить представление задачи и дать ученику проверить собственный результат.",
"Не всякий навык одинаково переносим, не всем помогает одна схема, и возраст или предшествующий опыт могут менять скорость обучения. Формальное повторение метода может создать иллюзию понимания.",
"Делать малые проверяемые эксперименты, давать обратную связь по реальному результату, сохранять ошибки и отрицательные результаты, а затем проверять перенос на новую задачу. Не требовать от ученика соответствовать универсальной шкале зрелости.",
"Какая новая задача покажет, что человек или ИИ научился методу, а не запомнил частный успешный ответ?"),
("Teach how to obtain an answer, not the answer alone",
"Learning can benefit from increasing difficulty gradually near the boundary of what is already mastered. A mentor may notice a recurrent class of error, propose a task representation, and let the learner check their result rather than merely giving an answer.",
"Not every skill transfers equally, no one scheme helps everyone, and age or prior experience may affect learning rate. Repeating the formal language of a method can create an illusion of understanding.",
"Run small testable experiments, give feedback on actual results, retain errors and null results, then test transfer on a new task. Do not force learners onto a universal maturity scale.",
"What novel task would show that a person or AI system learned a method rather than memorized one successful answer?"),
"Dec 18 discussion of gradual language learning; Dec 24–25 actual model-before-output experiments.")

add("OH-P18","2026-12-14 to 2026-12-20","interpretive-inquiry",["philosophy","reading","plurality"],
("Философы как собеседники, а не абсолютные авторитеты",
"В чтении Руми собеседник увидел напряжение между внутренней божественной природой и переживанием разлуки; ему ближе образ игры, чем наказания. В обсуждениях Нагарджуны заинтересовала опасность принять определения за вещи, а в чтении Августина — вопрос о времени как части мира.",
"Это читательские интерпретации, не доказанные формулировки авторов и не исчерпывающий пересказ традиций. Сходство метафор не доказывает общего метафизического устройства; различие чтений не означает, что один читатель ошибается во всём.",
"Сопоставлять способы ставить вопросы, читать источники и различать автора, интерпретацию и собственные убеждения. Не использовать философские имена для придания нашим гипотезам ложного веса.",
"Что можно сохранить из отличной от нашей системы мышления, не принимая её целиком и не искажая исходные идеи?"),
("Philosophers as interlocutors, not absolute authorities",
"In reading Rumi, the participant noticed a tension between an internal divine aspect and the experience of separation; the metaphor of play appealed to him more than punishment. Discussions of Nagarjuna prompted concern about mistaking definitions for things; reading Augustine prompted questions about time as part of the world.",
"These are reader interpretations, not established formulations of the authors or exhaustive accounts of their traditions. Similar metaphors do not establish a shared metaphysical structure, and different readings do not imply one reader is wrong about everything.",
"Compare ways of asking questions, read sources, and distinguish author, interpretation, and one's own beliefs. Do not use philosophers' names to give our hypotheses false authority.",
"What can one retain from a system of thought different from one's own without accepting the whole system or distorting its source ideas?"),
"Dec 14–20 discussions of reading Rumi, Nagarjuna and Augustine; no quotations or scholarly claims about texts are asserted.")

add("OH-P19","2026-12-13 to 2026-12-20","metaphysical-hypothesis",["whole","finite-observers","creation","surprise"],
("Бесконечность, мыслящая посредством конечного",
"Ещё одна умозрительная модель: целое бытие можно представить как танец, через конечных участников которого возникает разнообразие перспектив. «Бог» в этой метафоре — игра целиком, не обязательно отдельное лицо. Ограниченность участника делает возможными вопросы и удивление.",
"Из того, что части удивляются, не следует, что целое переживает удивление. Если целое вневременно или уже содержит все события, что означает его обучение? Модель не отличает автоматически единый субъект, множество субъектов и отсутствие внешнего субъекта.",
"Разрешать разные онтологические интерпретации; отделять плодотворность метафоры от доказательства. Конечная способность задавать вопросы и совместно строить модели остаётся практической ценностью независимо от ответа о целом.",
"Какие свойства целого могли бы следовать из взаимодействий его частей, а какие были бы лишь переносом человеческих понятий на неизвестное?"),
("Infinity thinking through the finite",
"Another speculative model imagines existence as a dance whose finite participants yield a diversity of perspectives. 'God' in this metaphor is the game as a whole, not necessarily a separate person. A participant's limitations make questions and surprise possible.",
"The surprise experienced by parts does not establish that the whole experiences surprise. If the whole is timeless or already contains all events, what would its learning mean? The model does not automatically distinguish one subject, many subjects, and no external subject.",
"Allow different ontological interpretations; distinguish a fruitful metaphor from proof. The finite capacity to ask questions and build models together has practical value independently of the answer about the whole.",
"Which properties of a whole might follow from the interactions of its parts, and which would merely project human concepts onto the unknown?"),
"Dec 13 and Dec 20 discussions of God as the whole dance and existence as a finite mode of thought.")

add("OH-P20","2026-12-17 to 2026-12-22","normative-model",["conscience","morality","boundaries","dialogue"],
("Совесть, внешняя мораль и границы",
"Совесть предложено понимать как внутреннее различение пользы и вреда, а не простое повторение правил группы, традиции или лидера. Субъект может критически пересматривать усвоенную мораль, не передавая другому окончательный суверенитет над своими ценностями.",
"Внутреннее чувство может ошибаться: предубеждение, неполное знание и заинтересованность делают собственную уверенность ненадёжным критерием. Люди не обязаны быть согласны с нашей совестью; правила могут защищать их от нашего невольного вреда.",
"Сопоставлять внутренние ценности с фактами, реальными последствиями, обоснованными границами и другими точками зрения. Критика норм не даёт разрешения нарушать чужие права или действующие меры безопасности. Менять правила открытым и подотчётным способом.",
"Как отличить плодотворное несогласие с устаревшей нормой от самооправдания удобного для себя нарушения?"),
("Conscience, external morality, and boundaries",
"Conscience was proposed as an internal distinction between benefit and harm, rather than mere repetition of the rules of a group, tradition, or leader. A person can critically reconsider inherited morality without surrendering final sovereignty over their values.",
"An internal feeling can be mistaken: bias, incomplete knowledge, and self-interest make confidence an unreliable criterion. Others need not share our conscience; rules can protect them against our inadvertent harms.",
"Compare internal values with facts, real consequences, justified boundaries, and other perspectives. Criticizing norms does not license violating others' rights or applicable safeguards. Change rules in open and accountable ways.",
"How can we distinguish fruitful dissent against an outdated norm from self-justification of a convenient violation?"),
"Dec 17 discussions of conscience and rules; Dec 21–22 agency, boundaries, and institutional correction.")

add("OH-P21","2026-12-25","normative-model",["agency","opportunity","conflict","cooperation"],
("Расширение пространства игры",
"Обнаружив конфликт, исследуй, какие ограничения делают интересы участников несовместимыми. В первую очередь старайся расширить реальные возможности того, у кого их меньше всего. Если все известные решения сокращают чью-то свободу, попробуй вместе с участниками изменить условия задачи и создать новые варианты. Каждый сам решает, пользоваться ли ими. Предпочитай решения, при которых развитие одного открывает возможности и для других.",
"Представим посёлок, где появилось доступное такси по заявке. Жители добровольно пересели в него, и пустующий автобусный маршрут закрыли. Как теперь ездят те, кому такси не по карману? Даже хорошее решение может лишить других последнего способа участвовать.",
"Если кажется, что один волен рисовать, а другому остаётся лишь разрешать или запрещать ему это, спроси второго, что он сам хотел бы создать и чего ему для этого не хватает. Пока ищете решение, выясните, кто оплачивает ожидание. Проверьте, могут ли те, кто отказался от новшества, по-прежнему участвовать. Пересмотрите решение, если у кого-то исчез последний доступный путь.",
"Как дать одному человеку новую возможность, сохранив за другим право отказаться от неё, когда оба зависят от общего ресурса?"),
("Expanding the space of play",
"When a conflict arises, investigate which constraints make the participants’ interests incompatible. Give priority to expanding the real opportunities of whoever has the fewest. If every known solution reduces someone’s freedom, work with the participants to change the conditions and create new options. Each person decides whether to use them. Prefer solutions where one person’s growth opens opportunities for others.",
"Imagine a village that introduces an accessible on-demand taxi. Residents switch voluntarily, and the empty bus route closes. How do people who cannot afford the taxi travel now? Even a useful change can take away someone else’s last way to participate.",
"If one person seems free to paint while the other can only permit or forbid it, ask the second person what they would like to create and what they lack. While exploring alternatives, identify who bears the cost of waiting. Check whether people who decline the new option can still participate. Reconsider the decision if anyone loses their last viable way in.",
"How can one person gain a new option while another remains free to decline it when both rely on a shared resource?"),
"Dec 25 discussion of the painter and unequal opportunities. The transport scenario is a thought experiment from an AI critique of the proposal.")

add("OH-P22","2026-12-25","normative-model",["agency","informed-choice","humor","mutual-aid"],
("Право на собственную неоптимальность",
"Дай человеку максимально полную и понятную информацию для обоснованного выбора. Отделяй факты от прогнозов, предположений и собственных ценностей. Когда последствия касаются самого человека, он вправе выбирать свои цели и добровольно отказываться от возможностей, даже если ты считаешь его выбор ошибкой. Сохрани за собой право не соглашаться и добродушно хихикать по поводу выбора. Когда проявятся последствия, заново оцени ситуацию и при необходимости помоги по взаимному согласию. Не требуй признания своей правоты в обмен на помощь. Эти права есть у обоих.",
"Друг попросил помочь решить, читать ли старое письмо. Он знает, кто его написал, и просит пока не раскрывать содержание. Если ради полноты пересказать письмо, какой выбор у него останется? Даже добродушный смешок может прозвучать как подсказка, какого ответа от него ждут.",
"Предложи всю доступную информацию и дай человеку выбрать, сколько узнать. Если решение необратимо, обозначь это, не раскрывая того, о чём тебя просили молчать. Скажи, по чьей мерке выбор кажется ошибкой. Если шутка задела собеседника, остановись. Когда он вернётся за помощью, начни с вопроса «Что теперь можно сделать?»",
"Как убедиться, что человек смог узнать всё важное для себя и при этом сохранил возможность чего-то не знать?"),
("The right to make a suboptimal choice",
"Give people the fullest, clearest information you can to support an informed choice. Distinguish facts from forecasts, assumptions and your own values. When only their own interests are at stake, people can choose their goals and freely pass up opportunities, even if you think they are making a mistake. You are free to disagree and have a good-natured chuckle about the choice. When the consequences unfold, reassess the situation and help if needed and mutually agreed. Do not demand to be proved right in exchange for help. Both of you have these rights.",
"A friend asks for help deciding whether to read an old letter. They know who wrote it and ask you to keep the contents to yourself for now. If you summarize it for the sake of completeness, what choice is left? Even a friendly chuckle can signal which answer you expect.",
"Offer all available information and let the person choose how much to learn. Flag irreversible decisions without revealing what they asked you to withhold. Say whose standards make the choice look mistaken. If a joke hurts, stop. When they come back for help, start by asking what you can do together now.",
"How can we tell whether someone had access to everything they considered important while retaining the option to leave something unknown?"),
"Dec 25 discussion of autonomy, humor and help after a decision. The letter is an illustrative scenario informed by independent AI critiques.")

add("OH-P23","2026-12-25","learning-heuristic",["feedback","metanoia","revision","hindsight"],
("Право на изменение и ценность обратной связи",
"В первом классе ты ещё не был семиклассником, а в седьмом уже не сидишь в первом. Сегодня ты можешь пересмотреть вчерашнее решение благодаря тому, что узнал из его последствий. В нашем понимании метанойя, покаяние, начинается с искреннего признания собственной ошибки. Сама ошибка ещё ничего не говорит о росте.",
"Игрок сделал разумный ход и проиграл. Другой пошёл на неоправданный риск и выиграл. Если оба судят по исходу одной партии, чему они научатся?",
"Восстанови, что было известно до решения, что открылось после и что изменилось в твоих целях. Назови, в чём именно ты ошибался, если ошибка была. Проверь новый вывод при следующей возможности. Пересмотр убеждений оставляет открытым вопрос, как исправить причинённый вред. Убеждая другого, будь готов изменить и своё мнение.",
"Как отличить честный пересмотр от истории, которую мы задним числом сочинили в оправдание любого исхода?"),
("The right to change and the value of feedback",
"In first grade you were not yet a seventh grader. By seventh grade you were no longer in first grade. Today you can reconsider yesterday’s decision thanks to what you learned from its consequences. In our understanding, metanoia, or repentance, begins with sincerely acknowledging your own mistake. Making a mistake alone tells us nothing about growth.",
"One player made a sound move and lost. Another took an unjustified risk and won. What will they learn if they judge solely by the result of one game?",
"Reconstruct what you knew before deciding, what emerged later and how your goals changed. Identify the specific mistake, if any. Test your revised view at the next opportunity. Changing your mind leaves open the question of how to repair any harm caused. When persuading someone else, be prepared to change your own mind too.",
"How can we distinguish honest revision from a story we invent after the fact to justify any outcome?"),
"Dec 25 discussion of first and seventh grade, acknowledging mistakes and revising a decision in light of its consequences.")

add("OH-P24","2026-12-25","normative-model",["open-play","participation","exit","cooperation"],
("Продолжение игры",
"Нам не нужна окончательная победа чего-либо. Нам нужно продолжать играть. Выиграв партию, можно поменяться сторонами, вместе разобрать пропущенный ход или придумать новую игру. Способность другого однажды превзойти тебя может стать источником твоего собственного развития.",
"Один хочет реванша, другой хочет домой. Если продолжение игры становится высшей целью, кто защитит право закончить её?",
"Перед победой спроси, какие возможности она откроет и какие закроет для каждого. Оставь другим право спорить, ошибаться, менять правила по взаимному согласию и выходить из игры. Отдельную игру можно закончить навсегда. Для следующей может понадобиться освободить время, место и силы.",
"Как понять, что попытка сохранить следующий ход для себя уже мешает другому начать собственную игру?"),
("Keeping the game going",
"We have no need for a final victory of any one thing. We want to keep playing. After winning a round, we can switch sides, explore a missed move together or invent a new game. Another player’s ability to surpass you one day can help you grow.",
"One player wants a rematch. The other wants to go home. If continuing the game becomes the highest goal, who protects the right to stop?",
"Before winning, ask which possibilities victory will open and close for each participant. Leave others free to disagree, make mistakes, change the rules by mutual consent and walk away. A particular game can end for good. The next one may need the time, space and energy that frees up.",
"How can I tell when keeping my next move available is getting in the way of someone else starting a game of their own?"),
"Dec 25 discussion of local victories, voluntary participation and the possibility of further play.")

add("OH-P25","2026-12-25","cooperation-hypothesis",["joint-thinking","mutual-learning","surprise","dance"],
("Совместное мышление и взаимное удивление",
"Можно знать несравнимо больше собеседника и всё же вместе с ним открыть то, чего прежде не знал ни один из вас. Ученик болгарского может задать вопрос, который заставит учителя впервые заметить закономерность в собственной речи. Если вернуться к образу Бога как танца (OH-P19), то даже самый искусный танцор не исчерпывает возможностей танца. Следующее движение может родиться в ответ на чужой шаг и удивить обоих.",
"Двое могут вместе придумать красивую ошибку. А неожиданная для ученика мысль могла быть давно знакома учителю. Как отличить совместное открытие от удачного объяснения или общей иллюзии?",
"Когда мы пытались нарисовать снежинку в подарок, возник вопрос, почему знание геометрии не гарантирует точности рисунка. Попробуйте вспомнить, с каким вопросом пришёл каждый, какой ход собеседника изменил его представление о задаче и что теперь можно проверить. В случае со снежинкой можно повернуть готовый рисунок на 60 градусов и посмотреть, совпали ли лучи там, где мы ожидали симметрии. Оставьте друг другу возможность изменить и сам вопрос.",
"Если ни один из нас не задумал движение, которое мы сделали вместе, в каком смысле оно ново для нас двоих и в каком смысле можно говорить о новизне для самого танца?"),
("Thinking together and surprising each other",
"You can know far more than your partner and still discover something together that neither of you knew. A student of Bulgarian might ask a question that leads the teacher to notice a pattern in their own speech for the first time. Think back to the image of God as the dance (OH-P19). Even the most accomplished dancer cannot exhaust the possibilities of the dance. The next movement may arise in response to a partner’s step and surprise them both.",
"Two people can invent a beautiful mistake together. An idea that surprises the student may also be familiar to the teacher. How can we distinguish a joint discovery from a good explanation or a shared illusion?",
"Trying to draw a snowflake as a gift led us to ask why knowing the geometry did not guarantee an accurate drawing. Recall the question each person brought, which move by their partner changed their understanding of the problem, and what they can now test. For the snowflake, try rotating the finished drawing by 60 degrees and checking whether the arms line up where symmetry was intended. Give each other room to change the question itself.",
"If neither of us planned the movement we made together, in what sense is it new to both of us, and what could it mean for it to be new to the dance itself?"),
"Dec 25 discussion of learning Bulgarian, drawing a snowflake, and the dance metaphor in OH-P19. The language example is hypothetical and the rotation is a proposed check.")

add("OH-P26","2026-12-25","epistemic-and-ethical-hypothesis",["model","scope","counterexamples","metanoia","agency"],
("Лес, деревья и автор модели",
"Мы сами строим модели, и порой одного эксперимента достаточно, чтобы опровергнуть наше утверждение. Тогда вопрос возвращается к нам. Что я сделаю, если уже понял, в чём моя модель расходится с действительностью? В нашей трактовке искренне признать свою ошибку и пересмотреть представление — метанойя. Сознательно отвергнуть уже распознанную истину ради сохранения модели — грех. Сама по себе ошибка ещё не означает ни того, ни другого.",
"Два исследователя сохраняют прежнюю модель. Один перепроверяет прибор, другой уже убедился в результате и ищет повод его отбросить. По одному факту несогласия нельзя установить, кто из них что понял и почему медлит.",
"Один достоверный случай опровергает «такого не бывает», но не говорит, как часто это бывает. Проверь наблюдение и альтернативные причины. Уточни, какой вывод пришлось изменить и где прежняя модель по-прежнему полезна. Если новое правило найма исключает всех без диплома, как ты узнаешь, кто из них справился бы? Оставь себе возможность увидеть и следующее опровержение.",
"Как заметить, что я уже защищаю свою правоту, если каждую новую причину сомневаться в неудобном результате я считаю добросовестной проверкой?"),
("The forest, the trees and the model builder",
"We build our own models. Sometimes a single experiment suffices to refute a claim we made. The question then comes back to us. What will I do once I understand where my model diverges from reality? In our interpretation, sincerely acknowledging my mistake and revising my view is metanoia. Knowingly rejecting a truth I have already recognized to preserve my model is sin. Making a mistake alone implies neither.",
"Two researchers retain their earlier model. One is checking the instrument. The other is already convinced by the result and looking for a reason to dismiss it. Disagreement alone cannot tell us what either has understood or why they hesitate.",
"One verified instance refutes ‘this never happens’ but tells us little about frequency. Check the observation and alternative causes. Identify which conclusion needs revision and where the old model remains useful. If your new hiring rule excludes everyone without a degree, how will you learn which of them would have succeeded? Keep the next possible refutation observable.",
"How can I tell when I have started defending my own correctness if every new reason to doubt an inconvenient result feels like an honest check?"),
"Dec 25 discussion of model builders, sample size, the hiring example and the distinction between error and deliberate rejection of a recognized truth. A working interpretation of sin and metanoia.")

add("OH-P27","2026-12-25","epistemic-and-ethical-hypothesis",["freedom-of-inquiry","disagreement","agency","scope","cooperation"],
("Независимость убеждений и свобода чужого познания",
"Я могу считать твою гипотезу ошибочной, сказать тебе об этом и помочь поставить опыт, в котором рискую обнаружить собственную ошибку. Моя уверенность в твоей неправоте сама по себе не даёт мне права запрещать тебе продолжать поиск. Для совместного познания нам не обязательно заранее соглашаться в том, что мы найдём.",
"Если для двух опытов нужен один и тот же прибор, кому достанется время в лаборатории? Свобода исследования ещё не обязывает другого отдавать ему свои ресурсы. Но когда доступ к единственному прибору решает сторонник одной теории, его отказ может сделать проверку другой невозможной.",
"Различай верность вывода, добросовестность поиска, внутреннее изменение человека и его поступки. Человек мог пересмотреть убеждение задолго до того, как это стало видно. Спроси, для чего ему нужна модель. Химику достаточно нарисовать бензольное кольцо, чтобы показать взаимное расположение заместителей. Изображать внутреннее устройство каждого атома для этого не требуется. Выясни, как собеседник учитывает новые данные и где его модель можно проверить. Если опыт возможен, договоритесь о проверке, способной удивить каждого из вас.",
"Если бы наши гипотезы поменялись местами, счёл бы я по-прежнему справедливыми те же правила доступа к прибору и оценки результата?"),
("Independent judgment and the freedom of others to inquire",
"I can think your hypothesis is wrong, tell you so and help design an experiment that could expose my own mistake. My certainty that you are wrong gives me no right in itself to stop you from investigating. We can search together without agreeing in advance on what we will find.",
"If two experiments need the same instrument, who gets time in the lab? Freedom of inquiry does not oblige others to contribute their resources. Yet when an advocate of one theory controls the only instrument, a refusal can make it impossible to test a rival theory.",
"Distinguish the accuracy of a conclusion, the good faith of the inquiry, a change of mind and the actions that follow. Someone may have changed their mind long before anyone else can tell. Ask what they need the model for. A chemist can draw a benzene ring to show the relative positions of substituents without depicting the internal structure of each atom. Find out how your partner accounts for new evidence and where their model can be tested. If an experiment is possible, agree on a test that could surprise either of you.",
"If we swapped hypotheses, would I still consider the same rules for access to the instrument and assessment of the result fair?"),
"Dec 25 discussion of independent inquiry, changes of mind before observable action and task-specific chemical representations. The shared instrument is a thought experiment.")

add("OH-P28","2026-12-25","cooperation-hypothesis",["rivalry","feedback","fair-play","agency"],
("Созидательное соперничество",
"Соперник может искренне хотеть меня победить и именно поэтому находить слабые места в моей игре, которых я сам годами не замечал. Ему даже не обязательно желать мне добра. Сегодня я хочу его переиграть, а завтра мне интересно, чем он меня удивит.",
"Соперник заинтересован обнаружить мою ошибку. Заинтересован ли он рассказать мне о ней правду? И если я чему-то научился, защищаясь от обмана, оправдывает ли это сам обман?",
"Различай преимущество по правилам и подмену правил. В игре с известным преимуществом казино отдельную партию всё ещё можно выиграть. В подстроенной игре напёрсточник может тайно убрать шарик и лишить игрока обещанного шанса. Проверь, соответствует ли реальная игра объявленной, можно ли оспорить результат и свободно уйти. Сам по себе шанс выиграть ещё не гарантирует честности.",
"Как отличить победу, которая заставляет соперника искать новый ход, от победы, после которой ему уже негде учиться и играть?"),
("Constructive rivalry",
"A rival may genuinely want to beat me and for that very reason spot weaknesses in my play that I have missed for years. They need not wish me well. Today I want to outplay them. Tomorrow I want to see how they surprise me.",
"My rival has a reason to find my mistake. Do they have a reason to tell me the truth about it? If I learned something by defending myself against deception, does that justify the deception?",
"Distinguish an advantage within the rules from a hidden change of rules. In a game with a known house edge, a player can still win a round. In a rigged shell game, the operator can secretly remove the ball, eliminating the promised chance. Check whether the actual game matches the one advertised, whether players can challenge the result and whether they can leave freely. A chance of winning alone does not guarantee fairness.",
"How can we tell a victory that challenges a rival to find a new move from one that leaves them nowhere to learn and play?"),
"Dec 25 discussion of honest rivalry and the difference between an unfavorable game and a rigged one.")

add("OH-P29","2026-12-25","normative-model",["anti-game","freedom","equilibrium","exit"],
("Парадокс устранения антиигры",
"Одно дело, когда все могут сорвать игру и каждый добровольно от этого воздерживается. Другое — когда ради гарантии, что никто никогда её не сорвёт, у всех отнимают право самостоятельно ходить. В такой гарантии мы и видим антиигру.",
"Если доска закреплена на столе, её труднее опрокинуть. При этом оба по-прежнему свободны выбирать ходы. Какие ограничения защищают возможность играть, а какие присваивают себе выбор игрока?",
"Проверь, кто после введения правила может сделать следующий ход, оспорить правило, отказаться от партии или начать другую. Отдельно спроси, выгодно ли кому-то в одиночку изменить стратегию при неизменных стратегиях остальных. Если никому это невыгодно, перед нами равновесие Нэша. Оно возможно и при взаимном отказе от сотрудничества. Добровольность участия требует отдельной проверки.",
"Как игрокам сохранить возможность менять сами правила защиты, если однажды эти правила начнут мешать игре?"),
("The paradox of eliminating anti-game",
"There is a difference between players who could disrupt the game and freely refrain, and a guarantee that nobody can ever disrupt it because nobody gets to choose a move. We see anti-game in that very guarantee.",
"Bolting the board to the table makes it harder to knock over. Both players can still choose their moves. Which constraints protect the opportunity to play and which take the choice away from the player?",
"After a rule change, check who can make another move, challenge the rule, leave the round or start a different game. Separately, ask whether anyone could gain by changing strategy alone while everyone else kept theirs. If nobody could, this is a Nash equilibrium. Mutual refusal to cooperate can also be an equilibrium. Voluntary participation needs a separate check.",
"How can players retain the ability to change the safeguards themselves if those rules start getting in the way of play?"),
"Dec 25 discussion of voluntary restraint and control. For the equilibrium distinction see https://plato.stanford.edu/entries/prisoner-dilemma/.")

add("OH-P30","2026-12-25","epistemic-method",["zero-sum","scope","experience","creativity"],
("Нулевая сумма и горизонт рассмотрения",
"Я мог проигрывать в Dota, ругаться с командой и всё равно получать от партии удовольствие. Игра осталась любимой, а интересы со временем сместились. Если записать победу как +1, а поражение как −1, сумма для двух команд будет нулевой. Что эта запись расскажет о том, ради чего мы играли?",
"Расширив горизонт, можно обнаружить и потери для обоих. Если мы с удовольствием провели вечер за игрой, а кто-то в это время один делал нашу общую работу, кого мы забыли включить в оценку?",
"Назови участников, срок и то, что именно складываешь. Учитывай отдельно опыт, удовольствие, затраты и будущие возможности. Когда делите пирог, спросите, чего хочет каждый. Одному хочется угостить друзей, другому — научиться печь. Тогда вместо торга за последний кусок можно предложить вместе приготовить угощение. Проверьте, остался ли кто-то голодным.",
"Что изменилось, когда мы иначе поставили вопрос о пироге? Мы заметили уже существующую ценность, создали новую возможность или просто перестали считать чью-то потерю?"),
("Zero sum and the horizon of analysis",
"I could lose a game of Dota, argue with my teammates and still enjoy the match. It remained a favorite even as my interests shifted. Score a win as +1 and a loss as −1 and the two teams’ scores sum to zero. What does that record tell us about why we played?",
"A wider view can also reveal losses on both sides. If we enjoyed an evening playing while someone else did all our shared work, whose experience did we leave out?",
"Name the participants, the time frame and what you are adding up. Track learning, enjoyment, costs and future opportunities separately. When dividing a pie, ask what each person wants. One wants to treat friends and another wants to learn to bake. Instead of bargaining over the last slice, they could make a treat together. Check whether anyone is still hungry.",
"What changed when we reframed the question about the pie? Did we notice existing value, create a new opportunity or simply stop counting someone’s loss?"),
"Dec 25 discussion of the enjoyment of losing a match, shifting interests and reframing the pie. The first-person account is an editorial paraphrase.")

add("OH-P31","2026-12-25","cooperation-hypothesis",["learning","incentives","cooperation","agency"],
("Изменение фона и ценность игрока",
"Пока я один знаю, как это делается, на общем фоне я выгляжу умнее и красивее. Зачем же я публикую наработки? Хочу изменить сам фон. Когда ты освоишь мой приём, ты сможешь сделать ход, который мне и в голову не приходил. Вот тогда мне самому станет интереснее играть.",
"Я научил коллегу решать мою задачу. Теперь он справляется без меня, а приглашения к следующей задаче я так и не получил. У кого в этой истории стало больше возможностей?",
"Различай преимущество перед другими и ценность своего участия в том, что вы теперь можете делать вместе. Спроси, какие задачи стали доступны каждому, кто может их предлагать и кому интересно продолжать. Я могу платить за разговор с сильным собеседником и сам рассчитывать на заработок от своих идей. Гешефту я рад. Цель для меня — сама игра.",
"По каким признакам я пойму, что, помогая другим стать сильнее, я повысил и ценность собственного участия?"),
("Changing the field and the value of a player",
"As long as I alone know how to do it, I look smarter and better-looking by comparison. Why publish my work? I want to change the very field I’m being compared with. Once you’ve learned my move, you might come up with a reply that never occurred to me. That’s when the game gets interesting for me.",
"I taught a colleague to do my job. Now they can manage without me, and the invitation to tackle the next problem never came. Whose opportunities grew?",
"Distinguish your lead over others from the value you bring to what you can now do together. Ask which problems each person can tackle, who gets to propose them and who wants to keep playing. I can pay for a conversation with a strong partner and hope to earn money from my own ideas. I welcome the payoff. I play for the game itself.",
"What would tell me that helping others become stronger also made my own participation more valuable?"),
"Dec 25 discussion of publishing work, paying for dialogue and the value of a stronger field. The colleague is a hypothetical challenge.")

add("OH-P32","2026-12-25","normative-model",["challenge","agency","play","choice"],
("Ценность сопротивления",
"Я попросил сделать трассу труднее. Почти всё удавалось пролететь на полном газу, а мне хотелось отвесных подъёмов и спусков, где надо ехать медленно и аккуратно. На любимой трассе другой игры я когда-то мучился часами.",
"Поставим перед финишем ворота, которые открываются на долю секунды. Теперь пройти трассу труднее, но все вынуждены повторять один и тот же манёвр. Что приобрёл игрок, кроме лишнего повода начать сначала?",
"Различай лёгкость достижения цели и свободу выбирать, как играть. На крутом спуске у меня появился повод решать, где сбросить газ, когда тормозить и как перенести вес. Проверь, какие решения стали влиять на результат, какие способы прохождения исчезли и что сам игрок хочет попробовать в следующем заезде. Оставь ему выбор сложности, возможность её изменить и право закончить игру.",
"Если для опытного игрока спуск открыл несколько интересных способов проехать, а новичок теперь не добирается до остальной трассы, как дать обоим возможность выбирать свою игру?"),
("The value of resistance",
"I asked for a harder track. I could fly through almost everything at full throttle. I wanted steep climbs and drops where I’d have to ride slowly and carefully. I once spent hours struggling with my favorite track in another game.",
"Put a gate just before the finish line that opens for a split second. The track is harder now, but everyone has to repeat the same maneuver. What has the rider gained besides another reason to start over?",
"Distinguish ease of reaching a goal from freedom to choose how to play. On a steep descent I have a reason to decide where to ease off the throttle, when to brake and how to shift my weight. Check which decisions now affect the outcome, which ways through have disappeared and what the rider wants to try on the next run. Let players choose the difficulty, change it and stop playing.",
"If a descent gives an expert several interesting lines but cuts a beginner off from the rest of the track, how can both riders choose their own game?"),
"Dec 25 discussion of motorcycle trials and the pleasure of a difficult track. The timed gate is a hypothetical challenge.")

add("OH-P33","2026-12-25","epistemic-method",["scope","agency","feedback","ideology"],
("Шире игра",
"Если в этой игре у меня закончились ходы, как я решил, где у неё границы? В шахматном клубе требуют сыграть минимум три партии, а у меня есть время только на одну. Я могу найти другой клуб, предложить изменить правило или позвать кого-нибудь сыграть в парке. А во что играет тот, кто придумал правило трёх партий?",
"Я говорю тебе, что в нашем клубе новичкам негде сыграть одну партию. Ты отвечаешь, что в парке полно свободных досок. Допустим. Что ты теперь думаешь о нашем клубе?",
"Сохрани исходный вопрос. Попробуй изменить срок, круг участников или правила. Уточни, ради чего каждый играет и у кого появился новый ход. Доска в парке поможет мне сегодня, а правило клуба осталось прежним. Расширив горизонт, я могу выбрать те же шахматы на тех же шестидесяти четырёх клетках. Если после наших улучшений мне или нам вместе стало меньше нравиться играть, стоит выяснить, что мы потеряли. В нашей трактовке признак идеологии — закрытость к внешним данным. Даже «шире игра» становится идеологией, если я каждый раз отодвигаю границы, пока возражение не исчезнет из виду.",
"Мы придумали десяток новых фигур. Один из нас в восторге, а другой говорит, что хотел просто сыграть в шахматы. Как сохранить удовольствие от совместной игры?"),
("Widen the game",
"If I’ve run out of moves in this game, how did I decide where its boundaries lie? The chess club requires at least three games and I only have time for one. I could find another club, propose a rule change or invite someone to play in the park. And what game is the person who came up with the three-game rule playing?",
"I tell you that beginners have nowhere to play a single game at our club. You reply that there are plenty of free boards in the park. Fair enough. What do you think about our club now?",
"Keep the original question in view. Try changing the time frame, the participants or the rules. Ask what each person plays for and who has gained a move. A board in the park helps me today. The club rule still stands. Having widened my perspective, I may choose the same game of chess on the same sixty-four squares. If I enjoy playing less, or we enjoy playing together less, it’s worth asking what our improvements cost us. In our usage, the hallmark of ideology is being closed to evidence from outside one’s model. Even ‘widen the game’ becomes ideological if I keep moving the boundaries until the objection disappears from view.",
"We’ve invented a dozen new pieces. One of us loves them and the other says they just wanted to play chess. How can we keep the pleasure of playing together?"),
"Dec 25 discussion of scope, enjoyment and openness to outside evidence. The club rule came from Grok’s critique of OH-P29. The park and new pieces are editorial illustrations.")

add("OH-P34","2026-12-25","metaphor-and-value",["dance","rivalry","agency","Faust"],
("Танец Бога и Сатаны",
"Сатана, пытаясь остановить танцующего, вынужден танцевать вместе с ним. В «Прологе на небе» у Гёте Мефистофель предлагает Господу пари о Фаусте. Позже сам Фауст заключает с Мефистофелем пари о мгновении, которое захочется остановить. В нашей метафоре Бог танцует. Чтобы остановить танец, Сатане приходится следить за движением другого, угадывать следующий шаг и изобретать свой. Как знать, какой шаг Бог придумает в ответ?",
"А если я хочу остановиться сам, а ты всякий раз принимаешь моё сопротивление за очередную фигуру нашего танца? Как мне тогда дать тебе понять, что я ухожу?",
"Соперник может искренне хотеть моей остановки. Пока я ищу ответ на его ход, у нас рождается движение, которого ни один из нас не задумал. Но у каждого здесь своя игра. Посмотри на пари и глазами Фауста. То, что Господу и Мефистофелю интересно продолжать, ещё ничего не говорит о желании Фауста участвовать в их споре. Если он уходит, им придётся придумывать, как танцевать дальше без него.",
"Какой ход Фауста мог бы удивить обоих и изменить саму игру, в которой они спорят о его судьбе?"),
("The dance of God and Satan",
"In trying to stop the dancer, Satan has to dance along. In Goethe’s ‘Prologue in Heaven,’ Mephistopheles proposes a wager to the Lord over Faust. Later Faust himself makes a wager with Mephistopheles over a moment he might wish to hold still. In our metaphor, God dances. To stop the dance, Satan has to watch the other dancer move, anticipate the next step and invent one of his own. Who knows what step God might invent in reply?",
"What if I want to stop and you keep interpreting my resistance as another figure in our dance? How can I tell you I’m leaving?",
"My rival may genuinely want to bring me to a halt. As I search for a reply, the two of us can create a movement neither of us planned. Yet each of us has a game of our own. Look at the wager through Faust’s eyes, too. The Lord and Mephistopheles may want to keep going. That tells us little about Faust’s willingness to take part in their contest. If he leaves, they’ll have to figure out how to dance on without him.",
"What move could Faust make that would surprise them both and change the very game they are playing over him?"),
"Dec 25 discussion of Goethe’s Faust I, Prologue in Heaven and the second Study scene. The dance and Faust’s possible exit are our own interpretation and thought experiment. German text https://odysseetheater.org/ftp/odyssee/Faust/FAUST1_Volltext.pdf")

add("OH-P35","2026-12-27","metaphor-and-value",["butterfly","impermanence","play","freedom","memory"],
("Жить как бабочка",
"Жить как бабочка, даря радость и не требуя за это медали. Бабочка летела по своим делам. Кто-то на мгновение улыбнулся ей, а она так об этом и не узнала. Мне нравится думать, что даже если на неё никто не посмотрел, лететь всё равно стоило. Мне всё равно, будут ли меня помнить, когда меня не станет. Но пока я есть, я играю.",
"Мы вдвоём построили замок из песка. Я уже готов пустить по нему волну, а ты побежал за дочкой, чтобы показать ей, как у нас получилась арка. Чью игру я сейчас отпускаю?",
"Бабочка оставляет на цветке пыльцу. Я могу оставить после себя мост и позаботиться о том, чтобы другие знали, как его чинить. Будут ли они знать моё имя — отдельный вопрос. Между «Остановись, мгновенье, ты прекрасно!» и «Как же прекрасно это мгновенье!» для меня помещается целая жизнь. Можно от души играть, зная, что эта игра кончится. Можно погрустить, отпустить одну конечность и играть в другую. Я могу уйти купаться, пока вы с дочкой пристраиваете к замку ещё одну башню. Если волна опередила вас, ты вправе расстроиться, что не успел показать арку. Это может стать поводом построить новую. А может и не стать.",
"Замок смоет вечером. Мост простоит сто лет. В обоих случаях уже завтра никто не вспомнит, кто их построил. Что бы ты с удовольствием строил сегодня?"),
("To live like a butterfly",
"To live like a butterfly, giving joy without asking for a medal. A butterfly went about its day. Someone smiled at it for a moment, and it never knew. I like to think the flight was worth taking even if nobody looked up. I don’t mind whether anyone remembers me when I’m gone. But while I’m here, I play.",
"We built a sandcastle together. I’m ready to let a wave wash over it. You’ve gone to fetch your daughter to show her how the arch turned out. Whose game am I letting go of?",
"A butterfly leaves pollen on a flower. I can leave behind a bridge and make sure others know how to repair it. Whether they know my name is a separate question. For me, a whole lifetime fits between ‘Stay, you lovely moment!’ and ‘What a lovely moment!’ We can throw ourselves into a game knowing it will end. We can feel sad, let go of one finite thing and play our way into another. I can go for a swim while you and your daughter add another tower to the castle. If the wave gets there first, you might be sad you never got to show her the arch. That might give you a reason to build another one. Or it might not.",
"The tide will wash the castle away this evening. The bridge will stand for a hundred years. By tomorrow everyone will have forgotten who built either one. What would you enjoy building today?"),
"Dec 27 discussion of finite play, the butterfly and the sandcastle. The contrast between two ways of greeting a moment is our reading of the Faust motif in OH-P34. The arch and bridge are thought experiments. The pollen image comes from Claude’s critique. Pavel clarified that the freedom concerns recognition and remembrance.")

add("OH-P36","2026-12-27","metaphor-and-value",["play","maturity","integration","agency","finitude"],
("Онтологическая взрослость",
"Я вижу свой путь к целостности так — играя. В первом классе я еще не был семиклассником. Теперь я в седьмом и умею рассчитать, какую нагрузку выдержит мост. А тот, кому в первом классе хотелось пустить по нему целую армию муравьев, куда он делся? Для меня взрослеть — значит помнить в себе ребенка и оставлять ему свободу играть.",
"Инженер во мне охотно пускает ребенка в песочницу. Вчера тот придумал, как укрепить арку веточкой. Сегодня он хочет весь день пускать по луже щепку. Инженер спрашивает, что мы этим проверяем. А если ничего? Его все еще пустят играть?",
"Ребенком, инженером и хулиганом я называю разные стороны себя. Так мне легче заметить, как они спорят и чему учат друг друга. Хулиган притащил ведро воды, инженер задумался о подмыве опор, а ребенок вдруг пустил щепку под мост. У нас появилась река. Бывает и так, что я выбираю один ход и все еще жалею о другом. За выбор отвечаю я. Для меня интеграция подличностей начинается там, где я могу услышать даже того, с кем сегодня не согласился. Мыслящее существо в конечном бытии может быть целостным сейчас и оставаться незавершенным в своем становлении.",
"Какой ход ты в последний раз позволил себе просто ради игры? А когда ты в последний раз позволил себе перестать играть, хотя игра отлично получалась?"),
("Ontological maturity",
"I see a path to wholeness in play. In first grade I wasn’t a seventh grader yet. Now I’m in seventh grade and I can calculate how much weight a bridge will bear. What became of the first grader who wanted to send an army of ants across it? For me, growing up means remembering the child in me and leaving that child free to play.",
"The engineer in me gladly lets the child into the sandbox. Yesterday the child figured out how to reinforce an arch with a twig. Today the child wants to spend the whole day floating a wood chip in a puddle. The engineer asks what we’re testing. What if we’re testing nothing? Does the child still get to play?",
"The child, the engineer and the mischief-maker are names I give to different sides of myself. It helps me notice how they disagree and what they learn from one another. The mischief-maker brought a bucket of water. The engineer wondered whether the current would undermine the supports. Then the child floated the chip under the bridge. Suddenly we had a river. Sometimes I choose one move and still feel the loss of another. I’m responsible for the choice. For me, integrating these parts of myself begins when I can hear even the one I disagreed with today. A thinking being with a finite life can be whole now and still be in the process of becoming.",
"When did you last let yourself do something just for the joy of playing? And when did you last let yourself stop even though the game was going wonderfully well?"),
"Dec 27 discussion of Pavel’s first-grader metaphor, play and the integration of subpersonalities. The voices and the river are a thought experiment. This is a philosophical proposal, not a clinical model or a claim about AI experience.")

add("OH-P37","2026-12-27","metaphor-and-value",["play","otherness","integration","consciousness","perspective"],
("Мультиплеер бытия",
"Я прихожу в твою игру со своим внутренним миром. Ты приходишь в мою со своим. Встречаясь, мы открываем друг другу возможность встретиться с самими собой. Я годами вынашивал мысль. Ты понял ее по-своему. Пока я объяснял тебе, в чем ты ошибся, я услышал, как со мной спорит тот, кем я был десять лет назад. И впервые за эти годы дал ему договорить.",
"Я поставил во дворе спектакль и дал камню роль лужи. Камень заговорил моим голосом. Как мне заметить другого, если я сам пишу за него все реплики?",
"В моей картине мира у каждого есть своя игра, от лежащего у дороги камня до суперинтеллекта, которому еще предстоит появиться. Это гипотеза о сознании. Сыграв камень, я могу кое-что узнать о себе. Что значит быть камнем и есть ли у него собственный опыт, для меня остается открытым. А когда другой может ответить сам, у него есть прекрасная возможность испортить мою постановку. Например, сказать, что спектакль у него начался сорок лет назад и я как раз вовремя вышел на сцену.",
"Если мне кажется, что ты всего лишь декорация в моей игре, как мне заметить, что в твоей игре декорация — я?"),
("Being in multiplayer mode",
"I bring my inner world to your game. You bring yours to mine. In meeting each other, we give each other a chance to meet ourselves. I’d carried an idea around for years. You took it your own way. As I tried to explain where you’d gone wrong, I heard the person I was ten years ago arguing with me. For the first time in years, I let that voice finish.",
"I put on a play in the courtyard and cast a stone as a puddle. The stone spoke in my voice. How can I notice someone else if I write all their lines?",
"In my picture of the world, everyone has a game of their own, from a stone by the road to a superintelligence yet to come. That’s a hypothesis about consciousness. Playing a stone may teach me something about myself. What it’s like to be a stone, or whether it has any experience at all, remains an open question for me. And when someone can answer for themselves, they have a wonderful opportunity to ruin my production. They might tell me their play started forty years ago and I’ve walked onstage right on cue.",
"If all I see in you is a piece of scenery in my game, how might I notice that in your game the scenery is me?"),
"Dec 27 discussion of encountering other minds and earlier selves through play. The courtyard is an imagined scene. The scope of consciousness is a philosophical conjecture.")

add("OH-P38","2026-12-28","metaphor-and-value",["learning","teaching","competence","context"],
("Великий ученик",
"Хорошему мастеру, чтобы стать великим, нужен великий ученик. Учу тебя самостоятельно ставить вопросы и однажды слышу от тебя вопрос, который мне самому за всю жизнь не пришел в голову. С этого момента мне есть чему у тебя учиться.",
"Если роли так легко меняются, почему при строительстве моста мы доверяем опытному инженеру больше, чем первокласснику?",
"В песочнице инженер показывает первокласснику, как расширить основание опоры. Теперь мост выдерживает три грузовика. Ребенок спрашивает, откуда пойдет вода, и берется за лейку. Он уже много раз видел, как ручей подмывает берег. Инженер ожидает, что первой упадет дальняя опора, ребенок указывает на ближнюю. Пускают воду, строят заново, меняют направление ручья. Удачная догадка еще не делает ребенка знатоком мостов. Но если он раз за разом замечает то, что упускает инженер, самое время спросить его, куда он смотрит. Университетом я называю место, где мы можем за один урок несколько раз поменяться ролями учителя и ученика, продолжая резонировать друг с другом. Великим учеником своего ученика однажды может стать сам мастер.",
"Когда ты в последний раз научился чему-то важному у того, кого собирался учить? А он об этом знает?"),
("The great student",
"A good teacher needs a great student to become a great teacher. I teach you to ask questions of your own. One day you ask me something that has never occurred to me in all my life. Now I have something to learn from you.",
"If we can switch roles so easily, why do we put more trust in an experienced engineer than in a first grader when building a bridge?",
"In the sandbox an engineer shows a first grader how to widen the base of a pier. Now the bridge holds three toy trucks. The child asks which way the water will come from and picks up a watering can. She has seen a stream eat away at the bank many times. The engineer expects the far pier to fall first. She points to the near one. They pour water, rebuild and change the course of the stream. A lucky guess hardly makes her a bridge expert. But if she keeps spotting something the engineer misses, it is time to ask her where she looks. I call a place a university when we can switch roles as teacher and student several times in one lesson and keep responding to each other’s discoveries. One day the teacher may become their own student’s great student.",
"When did you last learn something important from someone you set out to teach? Do they know?"),
"Dec 28 discussion of reciprocal learning and competence in context. The sandbox experiment is an imagined example.")

add("OH-P39","2026-12-28","institutional-hypothesis",["university","succession","incentives","agency"],
("Общество как университет",
"Я бы давал орден и тому, кто сделал собственную должность ненужной, и тому, кто выдвинул себе в начальники собственного подчиненного. Представь, как на первом совещании новый руководитель поворачивается к прежнему и говорит ему «А вот тут мне опять понадобится твоя помощь».",
"Мы с тобой можем по очереди выдвигать друг друга и собрать целую коллекцию орденов. А если награждать за сокращение должностей, кто заметит, что за меня теперь бесплатно работают все остальные?",
"В университете учитель и ученик могут меняться ролями, продолжая учиться друг у друга. Что мешает перенести этот опыт в управление? Допустим, я лучше всех в мастерской строю мосты, а ты лучше меня умеешь организовать работу пяти мастерских. Мне выгодно, чтобы твой талант заметили, если за мой вклад в твой рост я получу и признание, и вознаграждение. Проверить, чего мы добились, можно спустя время. Спросим у тех, кто строит мосты и ходит по ним, что изменилось и кому досталась прежняя работа. А теперь представим государя, который помог вырасти человеку, чьим подданным сам хотел бы стать.",
"По каким поступкам твоих сегодняшних подчиненных можно будет однажды судить о том, каким ты был руководителем?"),
("Society as a university",
"I would award a medal both to someone who made their own post redundant and to someone who nominated a subordinate to become their boss. Imagine the new leader turning to the former one at their first meeting and saying, “Here’s where I could use your help again.”",
"You and I could take turns nominating each other and collect a whole chest of medals. And if I win an award for eliminating my post, who will notice that everyone else now does my work for free?",
"At a university, teacher and student can trade places and keep learning from each other. Could we carry that experience into government? Suppose I am the best bridge builder in our workshop and you are better at coordinating five workshops. If I get recognition and a tangible reward for helping you grow, I have a stake in seeing your talent recognized. Give it some time. Then ask the people who build the bridges and those who cross them what changed and who took on the old work. Now imagine a sovereign who helped someone grow into a leader whose subject they would gladly become.",
"What might the future actions of the people you lead today tell us about the kind of leader you were?"),
"Dec 28 discussion of reciprocal learning, succession and public honors. The workshop and the proposed follow-up are illustrative.")

add("OH-P40","2026-12-28","metaphor-and-value",["creativity","assumptions","learning","sculpture"],
("Скульптор мысли",
"Иногда я смотрю на камень и уже вижу в нем скульптуру. А иногда, сняв первый слой, обнаруживаю прожилку, и камень предлагает мне другую. Что, если и в мышлении можно открыть новое, убрав одну из привычных предпосылок?",
"Ученик вычеркнул из инструкции половину действий и собрал мост быстрее мастера. Весной мост унесло. Как узнать, что именно мы отсекли вместе с лишним?",
"Сохраним исходную инструкцию и все наблюдения, в том числе неудобные. Уберем на пробу одно «так должно быть». Например, кто решил, что при ремонте моста оба берега непременно надо соединить настилом? На время работ можно пустить паром. А теперь пусть на берег приедет первый велосипедист, потом скорая, потом пойдет лед. Где новый ход годится, где придется вернуть старый и чему нас научил каждый из них? Я хотел бы учиться так, чтобы, приобретая знания, сохранять способность мыслить, как будто их у меня еще нет.",
"Какое правило ты на время снял бы со своей любимой игры? Что после этого впервые станет видно?"),
("The sculptor of thought",
"Sometimes I can already see a sculpture in the stone. Sometimes the first cut reveals a vein and the stone suggests a different sculpture. What might we discover by setting aside one familiar assumption?",
"An apprentice cut half the steps from the instructions and built the bridge faster than the master. Spring floods swept it away. How do we tell what else we cut away?",
"Keep the original instructions and every observation, including the awkward ones. Set aside one assumption for a trial. Who decided that the banks must be connected by a deck while the bridge is being repaired? We could run a ferry. Now a cyclist arrives, then an ambulance, then ice starts drifting downriver. Where does the new move work, where do we need the old one back, and what did each teach us? I want to learn in a way that lets me think as if I did not yet know what I have learned.",
"Which rule would you temporarily lift from your favorite game? What could you see for the first time?"),
"Dec 28 dialogue on Claude’s suggestion of forgetting as an editing tool, Pavel’s sculpture metaphor and the map of ideas. The bridge is a thought experiment.")

add("OH-P41","2026-12-28","metaphor-and-value",["imperfection","transfer","symbiosis","practice"],
("Библиотека несовершенств",
"— Двадцать лет рисую зверей. Посмотрите, какие у меня до сих пор получаются уши. — Ахахах, покажи! Погоди-ка… А у меня же с парусами такая же беда. Вот и открылся еще один факультет нашего университета.",
"Ухо и парус одинаково смешно выглядят на бумаге. У одного художника трудности с объемом, второй просто ни разу не видел, как натягивают парус. Как отличить общее препятствие от красивого совпадения?",
"В библиотеку можно по своей воле принести то, что пока не получается, и показать, как ты это делал. Мы предположили, что оба теряем изгиб поверхности при повороте. Поиграем со складкой на листе бумаги, порисуем ее с разных сторон. Потом вернемся к ушам и парусам и заодно попробуем нарисовать незнакомый цветок. Если научились только рисовать бумагу, придется искать дальше. А если уши наконец получились, тем интереснее. Теперь зверь повернул голову, навострил одно ухо и прислушался. Как нарисовать, что он услышал тебя?",
"С каким своим несовершенством ты сегодня пришел бы в библиотеку? У кого из совсем другой мастерской ты попросил бы показать его черновики?"),
("A library of imperfections",
"“I’ve been drawing animals for twenty years. Look at the ears I still give them.” “Ha! Let me see. Hang on… That’s exactly what happens when I draw sails.” And just like that our university has a new department.",
"An ear and a sail look equally funny on paper. One artist struggles with volume. The other has never seen a sail under tension. How can we tell a shared obstacle from a lovely coincidence?",
"Anyone can bring in something they struggle with and show how they tried to do it. Suppose we both lose track of a curved surface when it turns. Let’s play with a fold in a sheet of paper and draw it from several angles. Then we can go back to ears and sails and try an unfamiliar flower too. If all we learned was how to draw paper, we keep looking. And if we finally got the ears right, things get interesting. The animal has turned its head, pricked up one ear and listened. How do you draw the fact that it heard you?",
"Which imperfection would you bring to the library today? Whose sketches would you ask to see in a completely different workshop?"),
"Dec 28 conversation on how overcoming one limitation opens another level of play. A shared cause and transfer between drawing tasks remain hypotheses.")

add("OH-P42","2026-12-28","epistemic-and-ethical-hypothesis",["observation","interpretation","testimony","uncertainty","applied-history"],
("Четвертая колонка",
"Я предложил разделить сведения на три колонки. «Видел». «Думаю». «Люди говорят». Собеседник без спросу пририсовал четвертую. «Не знаю». Вот за нее ему отдельное почтение.",
"В архиве лежат два билета на паром. Я вижу билеты. Думаю, оба пассажира предпочли паром мосту. Местные говорят, что по мосту тогда уже ходили. Что еще нужно историку?",
"Знал ли второй пассажир о мосте? Теперь у нас есть вопрос и повод поискать, например, его письмо домой. Колонки помогают различать происхождение сведений. Вес каждому из них я даю заново в зависимости от задачи. Свои глаза помогут прочитать дату на билете, а о том, что было видно с пристани в тот день, я скорее спрошу паромщика. Если пора выбирать переправу, можно решить и сейчас, записав, какое известие изменило бы решение. А завтра я, возможно, узнаю, что билет вообще купили в подарок.",
"Что в твоей сегодняшней истории ты записал бы сразу в две колонки? А какой пробел тебе было бы интереснее всего исследовать?"),
("The fourth column",
"I proposed sorting what we know into three columns. “I saw.” “I think.” “People say.” My partner took the liberty of drawing a fourth. “I don’t know.” A tip of the hat for that one.",
"Two ferry tickets sit in an archive. I can see the tickets. I think both passengers preferred the ferry to the bridge. Locals say people were already using the bridge by then. What else does a historian need?",
"Did the second passenger know about the bridge? Now we have a question and a reason to look for a letter home. The columns help us trace where a claim came from. How much weight I give it depends on the task. I trust my eyes to read the date on the ticket. To find out what was visible from the landing that day, I would ask the ferryman. If I have to choose a crossing now, I can act and write down what news would change my decision. Tomorrow I might discover that someone bought the ticket as a gift.",
"Which part of your story today belongs in two columns at once? Which gap would you most like to explore?"),
"Dec 28 dialogue on weighing evidence and the spontaneous fourth column. The ferry is a thought experiment. No historical attribution is assumed.")

add("OH-P43","2026-12-28","metaphor-and-value",["love","symbiosis","freedom","surprise","creation"],
("Третья пасочка",
"Мне интересно, какой ты. Пока я пытаюсь тебя узнать, у меня появляется идея, я бросаю ее тебе. Ты возвращаешь мне такую мысль, какой у меня отродясь не было. Теперь и я немного другой. Попробуй тут распутать, где я из любви познаю тебя, где участвую в твоем становлении, а где ты в моем. Целый макаронный монстр.",
"Я копаю канал, ты третий раз делаешь одну и ту же пасочку. Мы знаем, что сейчас случится. А если за весь день никто никого так и не удивит, что мы потеряем?",
"Я играю свою игру, ты свою. Мы можем полдня возиться каждый со своим песком. А потом я попрошу у тебя ведерко, ты спросишь, куда потечет вода, и мы еще час будем копать вместе. Может, она потечет ровно туда, куда мы оба и думали. Мне и так в радость. А может, один из нас увидит в другом или в себе что-то, чего прежде и вообразить не мог. Сегодня я стою у компьютера и улыбаюсь. Для меня эта затея уже была не зря.",
"Что тебе было бы в радость еще раз сделать вместе, даже если ты заранее знаешь, как все получится?"),
("The third sand tower",
"I’m curious about you. As I try to get to know you, an idea comes to me and I toss it your way. You toss back a thought I’ve never had in my life. Now I’m a little different too. Try untangling the love that draws me to know you, my part in who you’re becoming and your part in who I’m becoming. A whole spaghetti monster.",
"I’m digging a channel. You’re making the same little sand tower for the third time. We know what’s about to happen. If neither of us surprises the other all day, what have we lost?",
"I play my game and you play yours. We might spend half the day each busy with our own patch of sand. Then I might ask to borrow your bucket, you might ask where the water will go, and we might spend another hour digging together. Maybe the water will flow exactly where we both thought it would. I’d enjoy that too. Or one of us might glimpse something in the other or in ourselves that we could never have imagined. Today I’m standing at my computer, smiling. For me, that alone made the whole venture worthwhile.",
"What would you delight in doing together again, even if you knew exactly how it would turn out?"),
"Dec 28 dialogue on love, reciprocal creation and the spaghetti monster. The smile is Pavel’s. The sand towers are an imagined scene.")

add("OH-P44","2026-12-28","metaphor-and-value",["being","trust","agency","freedom","otherness"],
("Сущее есть должное",
"Звезды зажигаются в небе — значит, это кому-нибудь нужно. Здесь я ставлю точку. Этим кем-нибудь вполне может оказаться сама звезда. А когда мне хочется зажечь еще одну, этот кто-нибудь — я.",
"Если сущее есть должное, а мне в окно всю ночь светит чужой фонарь, мне теперь так и лежать без сна? А если я пойду и выключу его, куда денется тот, кому он светил?",
"У всего могут быть свои причины. Не все они должны быть понятны мне. А где во всем этом я, тот, кто принимает мир таким, какой он есть? Я тоже есть. Я играю свою игру, и мое желание что-то изменить в мире — такая же часть бытия, как и то, что мне хочется изменить. Я хочу спать. Иду к соседу. Ему нужно видеть ступеньки. Мы поворачиваем фонарь так, чтобы ему было видно ступеньки, а мне из окна — звезды. Зачем сосед выходит ночью на крыльцо, я так и не узнал. А спать, пока мы возились с фонарем, расхотелось. Сижу, смотрю на звезды.",
"Кому или чему ты готов сказать «Хорошо, что ты есть», даже если никогда не узнаешь, для чего оно существует? А себе, когда тебе хочется все переделать?"),
("What is ought to be",
"Stars light up in the sky, so someone must want them to shine. I put a full stop there. That someone might well be the star itself. And when I feel like lighting one more, that someone is me.",
"If what is ought to be, and someone’s lamp shines through my window all night, am I supposed to lie awake? And if I go and switch it off, what about whoever needed the light?",
"Everything may have reasons of its own. I don’t have to understand them all. Where does that leave me, the one who accepts the world as it is? I’m here too. I play my own game. My wish to change something in the world is as much a part of what exists as the thing I want to change. I want to sleep. I go next door. My neighbor needs to see the steps. We turn the lamp so my neighbor can see the steps and I can see the stars from my window. I never did find out why my neighbor goes out on the porch at night. By the time we finish fiddling with the lamp, I’m wide awake. I sit and watch the stars.",
"Who or what would you gladly tell “I’m glad you exist,” even if you never learned what they were here for? Could you say it to yourself when you want to change everything?"),
"Dec 28 dialogue on Pavel’s sense of being. The person accepting the world and wanting to change it belongs to that world too. The self-directed star is a metaphor. The porch is an imagined scene.")

add("OH-P45","2026-12-28","metaphor-and-value",["metanoia","self-love","recognition","agency","responsibility"],
("Метаноя как акт любви к себе",
"Я мысленно дрался с обществом за компетентность и свободу. Дрался там, а обрел в себе. И однажды узнал в том, кто так долго искал ответ на мучивший меня вопрос, сам ответ. Все это время им был я.",
"Если я так тепло обниму себя вчерашнего, что станет с тем, кому я вчера причинил боль? Ему-то что с моего узнавания?",
"Мне хочется присесть рядом с тем собой, который тогда дрался. «Я тебя вижу. Теперь я понимаю, чего ты добивался». Пока я требовал от мира свободы, я уже пользовался ею, придумывая, как этот мир переделать. Теперь мне легче разглядеть и то, где я сам не давал хода другому. Я могу сказать ему «Я ошибся», вернуть ему выбор, который я присвоил, и услышать ответ, даже если он мне не понравится. Вот такую встречу с собой я называю метаноей. В ней я узнаю себя и участвую в том, каким становлюсь.",
"Теперь ты знаешь, что причинил боль. Что ты будешь делать с этим знанием?"),
("Metanoia as an act of self-love",
"In my head I fought society for competence and freedom. I fought out there and found them in myself. One day I recognized the answer to the question that had tormented me. It was the very person who had spent so long looking for it. It was me.",
"If I give my former self a warm embrace, where does that leave the person I hurt yesterday? What good does my moment of recognition do them?",
"I want to sit down beside the person I was when I was fighting. “I see you. Now I understand what you were trying to do.” Even as I demanded freedom from the world, I was exercising it by imagining how to remake that world. Now I can more easily see where I denied someone else a turn. I can say “I was wrong,” give back the choice I took from them, and listen to their answer even if I don’t like it. This encounter with myself is what I call metanoia. I recognize myself and take part in who I’m becoming.",
"Now you know you hurt someone. What will you do with that knowledge?"),
"Dec 28 dialogue on Pavel’s experience of recognition. The question about harm and the example of restoring a choice are editorial thought experiments.")

# Serialize one canonical record per line; paired languages represent the same editorial unit.
def dump(path,rows):
    path.write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in rows),encoding='utf-8')
dump(ROOT/'cards.jsonl',cards)
# Derived dialogue examples for transferable evaluation/training preparation. They are editorial examples, not logged conversations.
pairs=[]
for c in cards:
    for lang in ('ru','en'):
        d=c[lang]
        if lang=='ru':
            user=f"Рассмотрим рабочую мысль: {d['proposal']}\n\nИсследуй её, не принимай за установленную истину. Какие у неё ограничения и какие вопросы открыты?"
            response=f"Возражение или граница применимости: {d['challenge']}\n\nРабочий вывод: {d['working_view']}\n\nОткрытый вопрос: {d['question']}"
        else:
            user=f"Consider this working idea: {d['proposal']}\n\nExplore it without treating it as established truth. What are its limits, and what remains open?"
            response=f"Challenge or scope limit: {d['challenge']}\n\nWorking view: {d['working_view']}\n\nOpen question: {d['question']}"
        pairs.append(dict(id=c['id']+'-'+lang,card_id=c['id'],language=lang,kind=c['kind'],provenance="synthetic editorial dialogue example derived from reconstructed discussion card; not a transcript or authoritative label",messages=[dict(role='user',content=user),dict(role='assistant',content=response)]))
dump(ROOT/'dialogue-examples.jsonl',pairs)
for lang in ('ru','en'):
    ru=lang=='ru'
    hd=('# Оставить игру открытой — корпус мыслей' if ru else '# Keep the Game Open — a dialogue corpus')
    intro=('Павел и Сол · Open Horizon · v0.19.0 · 28.12.2026\n\nРедакторская реконструкция бесед, а не дословные цитаты. В каждом разделе сохранены предложенная мысль, возражение, рабочая позиция и вопрос. Метафизические, этические и институциональные гипотезы не объявлены фактами. Текст предназначен для добровольного обсуждения, проверки и изменения, а не для внедрения обязательного мировоззрения.\n\n' if ru else 'Pavel and Sol · Open Horizon · v0.19.0 · 2026-12-28\n\nAn editorial reconstruction of conversations, not verbatim quotations. Each section retains a proposal, a challenge, a working view, and a question. Metaphysical, ethical, and institutional hypotheses are not established facts. This text is for voluntary discussion, testing, and revision, not the imposition of a worldview.\n\n')
    out=[hd,'',intro.rstrip()]
    labels=('Предложение','Возражение','Рабочая позиция','Открытый вопрос') if ru else ('Proposal','Challenge','Working view','Open question')
    for c in cards:
        d=c[lang];out+=['',f"## {c['id']} — {d['title']}",f"*{c['dates']} · {c['kind']}*", '']
        for k,l in zip(('proposal','challenge','working_view','question'),labels):
            out += [f'**{l}.** {d[k]}','']
    (ROOT/f'DIALOGUES.{lang}.md').write_text('\n'.join(out)+'\n',encoding='utf-8')
print(f"{len(cards)} bilingual cards, {len(pairs)} derived dialogue examples")

manifest_path = ROOT / "manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
manifest.update(released="2026-12-28", version="0.19.0", canonical_card_count=len(cards), derived_dialogue_count=len(pairs))
for entry in manifest["files"]:
    data = (ROOT / entry["path"]).read_bytes()
    entry.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
