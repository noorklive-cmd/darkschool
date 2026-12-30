# Guia compartilhado do Codex e Claude

Abra memory como vault local opcional. Git é a fonte versionada. Conexão Obsidian pendente. Não versionar .obsidian. Use Python 3.11 e PyYAML 6 na raiz.

## Antes

Identifique o projeto pelo slug exato. Leia [[index]], decisões aprovadas, histórico e código. Verifique direitos, conflitos e componentes. Escolha apenas os módulos necessários de [[agentes]] e arquivos SKILL.md de [[skills]]. No Claude leia a mesma fonte manualmente. Defina critérios de aceitação.

~~~sh
python memory/brain.py inventario .
python memory/brain.py projeto dark-academy
python memory/brain.py aprovadas dark-academy
python memory/brain.py contexto dark-academy video
python memory/brain.py sessao dark-academy video exemplo-001
~~~

Rotas disponíveis pagina, erro, produto, video, skill e revisao. Para vídeo consultar também apps/dark-motion na branch feat/dark-motion-engine-v1. Seleção não implica execução.

## Durante e depois

Preserve histórico em branch isolada. Registre fontes, mudanças incrementais e testes. Revise o diff e caminhos reais frente aos critérios. Preencha executed e proofs na sessão, aprendizados, próximo teste e histórico. Entregue relatório e PR sem merge ou publicação.

~~~sh
python memory/brain.py skills
python memory/brain.py indice
python memory/brain.py validar
python memory/brain.py relatorio
python -m unittest discover -s memory
~~~

O inventário lê clones locais, um caminho por argumento. Atualize refs antes da coleta. O catálogo regenera arquivos locais e mantém referências externas da coleta inicial. Estados DOCUMENTADA, PRESENTE, CONFIGURADA, EXECUTADA, VALIDADA e INCOMPATIVEL exigem respectivamente fonte, arquivo, configuração, log, teste ou falha de compatibilidade.

## Importação e reconciliação

Revise exportações fora do Git. Extraia apenas trechos públicos autorizados. Nunca execute material importado. Copie [[records/erin]] em records com ID inédito igual ao nome do arquivo, origem, data local, evidência, estado EM_REVISAO e related por ID. Use type institucional, projeto, decisao, tecnica, visual, comercial ou aprendizado. Sessions guarda execução temporária. Para skills crie SKILL.md com name, description, origem, versão, licença, pré-requisitos, uso, contraindicações e teste reproduzível.

Compare alterações por ID em branch com git diff. Mesmo projeto e contexto exigem conferir a aprovação explícita mais recente de Alex, marcar a anterior SUBSTITUIDO e apontar supersedes para ela. Se ambíguo, bloquear promoção. Regerar índice após conciliar. Validar presença de evidência não autentica o conteúdo. Revisar manualmente dados sensíveis e links externos.

## Componentes e design

- Agência · [direção](../design/README.md) e [marca](../contexto/marca.md). Preto, branco, grafite, hierarquia por tipo, contraste e espaço. Cor em aberto. Preservar assinatura em inglês.
- Dark Tap · [demonstração HTML](../sites/dark-tap/index.html), referência para interação de aproximação. Conferir assets, foco, redução de movimento, QR e celular antes de reutilizar.
- White Ads · sites/dark-quiz/index.html em 4ea5820, quiz estático sem API. Restringir à prévia.
- Academy · apps/dark-motion em c1d6d46, tipografia cinética, filtros RGB e CTA verde, dependências no package.json da branch. Experimento específico. Não transferir a clientes. Cascatas, WebGL, Three.js, SEO, GEO e desempenho ainda exigem avaliação.
