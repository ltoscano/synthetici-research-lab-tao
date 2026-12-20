# Contribuire / Contributing

## Italiano

Puoi proporre un lavoro in due modi.

1. Issue con il modulo «Proponi un lavoro»: titolo, link alla sorgente, tema e perché è importante in due righe.
2. Pull request con un nuovo file in `content/works/`, partendo da `content/works/_template.json`.

Regole di accettazione: lavoro reale e recente, sorgente verificabile, pertinenza a migrazione legacy, software factory agentiche o ingegneria del software con AI, descrizione originale senza copiare abstract o articoli, numeri con denominatore e condizioni, conflitti di interesse dichiarati se sei autore o venditore. Descrizione e «Perché è importante» servono in italiano e in inglese. Nei testi italiani niente em dash. I termini tecnici consolidati restano come sono, senza traduzioni banalizzanti: gate resta gate, PR resta PR, merge resta merge, vision paper resta vision paper e non diventa articolo di visione. «Controllo automatico» si usa solo dove descrive davvero un controllo, non come traduzione di gate. Niente segni di scrittura AI: costruzioni «non X ma Y», frasi drammatiche a effetto, triadi forzate, passivo senza soggetto, parole AI inflazionate, significato gonfiato, autorità vaga, ripetizioni di apertura e qualificatori accumulati. Frasi chiare con soggetto esplicito, target neolaureato, senza banalizzare cose note.

Data di aggiornamento nel footer: ogni modifica pubblicata aggiorna la data nel footer, anche una correzione a schede esistenti senza nuovi lotti. La build la imposta automaticamente alla data di pubblicazione (Europe/Rome), mai anteriore all'ultimo lotto aggiunto: chi pubblica rilancia sempre validate e build e verifica la data nel footer italiano e inglese prima di dichiarare la pubblicazione riuscita.

Termini da non tradurre nelle schede italiane, approvati da Lorenzo il 20 dicembre 2026. Se il termine è il nome consolidato di una pratica, un artefatto, un ruolo o una disciplina, resta in inglese: tradurlo crea un calco che suona male e si capisce meno. Alla prima occorrenza nella scheda si aggiunge una spiegazione breve solo per i termini che un neolaureato potrebbe non conoscere, come harness o ground truth.

- AI e agenti: foundation model, prompt, token, context window, embedding, fine-tuning, dataset, benchmark, ground truth, guardrail, harness, skill, tool calling, human-in-the-loop, human handoff, LLM judge, evaluation e observability quando nominano la disciplina, workflow quando nomina un processo definito, vibe coding, vision paper, position paper, preprint, paper, workshop. Le sigle come LLM, RAG, MCP, API e SDK restano sigle, senza scioglierle in italiano.
- Ingegneria del software: codebase, repository, branch, commit, PR, merge, code review, issue, bug, debugging, refactoring, legacy, framework, backend, frontend, full-stack, runtime, build, release, feature flag, pair programming, backlog, sprint, gate, software factory, product engineer, platform engineer, design pattern, unit test, smoke test, flaky test, mock, stub, fixture, witness (mai «testimone»: caso di prova registrato e rieseguibile, con spiegazione alla prima occorrenza).
- DevOps e platform: deployment, rollback, pipeline, CI/CD, container, infrastructure as code, golden path, platform engineering, SRE, on-call, postmortem, runbook, SLA, SLO, uptime, downtime, throughput, load balancer, cache, streaming, batch, canary release, blue-green, tracing, trace, span, log, alerting, dashboard, staging, DevOps.
- Security: red teaming, threat modeling, exploit, patch, zero trust, software supply chain, secrets management, sandbox, audit, policy (mai «politica»), penetration test, pentest, phishing, malware, ransomware, backdoor, jailbreak, prompt injection, compliance quando nomina il regime di regole.

Si traducono invece, perché l’italiano è naturale e più chiaro: addestramento, inferenza, allucinazione, allineamento, multi-agente, valutazione in senso generico, libreria, orchestrazione, ambiente, coda, latenza, debito tecnico, copertura dei test, vulnerabilità, autenticazione, autorizzazione, credenziali, isolamento, superficie di attacco, minimo privilegio, conformità in senso generico.

Appunti di stile di Lorenzo, 20 dicembre 2026. Niente gergo da paper tradotto male: su questo non transige. Esempio prima e dopo. Prima: «Studio osservazionale entro lo stesso ingegnere, con sette controlli di robustezza e falsificazione. L’effetto è stimato sotto un’assunzione esplicita di indipendenza condizionale. Nessuna randomizzazione e possibile confondimento non osservato dentro la settimana. Le pull request completate non misurano qualità, rilavorazioni, soddisfazione o valore.» Dopo: «Gli ingegneri non sono stati divisi a caso in due gruppi, con e senza Copilot. Ognuno lo ha usato quanto voleva. Una settimana più produttiva potrebbe quindi dipendere anche da fattori non registrati, per esempio compiti più semplici o scadenze diverse. Contare le PR completate dice quanto lavoro è stato chiuso. Non dice se era buono, perché non misura qualità, correzioni successive, soddisfazione o valore.» Altri esempi vietati: «agente lungo», «testimone» per witness, «significato COBOL formalizzato», «strumento industriale di dimensionamento». Regola per evitarlo: ogni sostantivo astratto o tecnico deve rispondere subito a tre domande, che cosa fa, su che cosa, per chi. Se una frase richiede di chiedere «cosa vuol dire», va riscritta con oggetto concreto e verbo: non «strumento di dimensionamento», ma «applicazione industriale VB6 per calcoli di processo». Test di Lorenzo: se leggendo devi fermarti a decodificare, la frase è sbagliata. I termini consolidati dei paper restano in inglese, witness incluso, con spiegazione breve alla prima occorrenza nella scheda. I concetti formali si spiegano con il meccanismo concreto: per esempio un modello formale del comportamento di un programma, rispetto a che cosa vale la dimostrazione e dove sta il limite se il modello differisce dal sistema reale. Prima della pubblicazione Dante fa sempre un double check e Rupert una ulteriore rilettura, in un solo giro di correzioni sostanziali, evitando cicli esagerati di affinamento. A ogni modifica pubblicata si aggiorna la data nel footer.

I controlli automatici verificano schema, date, duplicati, link e lingue. La revisione verifica la sorgente e il livello di prova.

## English

You can propose a work in two ways.

1. Issue using the “Propose a work” form: title, source link, theme and why it matters in two lines.
2. Pull request adding one file under `content/works/`, starting from `content/works/_template.json`.

Acceptance rules: real and recent work, verifiable source, relevance to legacy migration, agentic software factories or AI software engineering, original description without copying abstracts or articles, numbers with denominators and conditions, declared conflicts of interest if you are an author or vendor. Description and “Why it matters” are required in Italian and English.

Automated checks validate schema, dates, duplicates, links and languages. Review verifies the source and evidence level.
Search and filters run over the full collection. The most recently added cards come first and the latest batch carries a New badge, so every card in a batch shares the same `added` timestamp. Only works published within the last two years are loaded. Cards are never removed.
