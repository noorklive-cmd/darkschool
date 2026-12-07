# Skills reutilizáveis no Codex

As skills deste repositório ficam em [`../../.agents/skills/`](../../.agents/skills/) e são descobertas pelo Codex quando o projeto é aberto. O arquivo [`../../skills-lock.json`](../../skills-lock.json) registra as origens e versões instaladas para permitir restauração e atualização controladas.

## Catálogo

| Grupo | Skills | Uso principal | Origem |
|---|---|---|---|
| Busca | `find-skills` | Descobrir skills por tarefa e verificar a fonte antes de instalar. | [vercel-labs/skills](https://github.com/vercel-labs/skills) |
| Design de interface | `frontend-design` | Criar interfaces distintas com hierarquia visual, tipografia e conteúdo intencional. | [anthropics/skills](https://github.com/anthropics/skills) |
| Criação de skills | `skill-creator` | Criar, revisar e melhorar skills reutilizáveis. | [anthropics/skills](https://github.com/anthropics/skills) |
| Desenvolvimento | `brainstorming`, `diagnosing-superpowers`, `dispatching-parallel-agents`, `executing-plans`, `finishing-a-development-branch`, `receiving-code-review`, `requesting-code-review`, `subagent-driven-development`, `systematic-debugging`, `test-driven-development`, `using-git-worktrees`, `using-superpowers`, `verification-before-completion`, `writing-plans`, `writing-skills`. | Planejamento, implementação, revisão, depuração e validação. | [obra/superpowers](https://github.com/obra/superpowers) |
| Vídeo e motion | `remotion-best-practices`, `remotion-captions`, `remotion-create`, `remotion-docs`, `remotion-elements`, `remotion-interactivity`, `remotion-license`, `remotion-maps`, `remotion-markup`, `remotion-multimedia`, `remotion-render`, `remotion-saas`, `remotion-studio`, `remotion-upgrade`. | Criar, revisar, visualizar e renderizar projetos Remotion. | [remotion-dev/skills](https://github.com/remotion-dev/skills) |
| Dark School | `dark-school-sales-pages` | Criar páginas concisas de venda, separar fatos de propostas e aplicar o contexto confirmado da Dark School. | Skill própria; veja [contexto e evidências](../../.agents/skills/dark-school-sales-pages/references/dark-school-context.md). |

## Uso

- Peça diretamente: `Use @dark-school-sales-pages para revisar esta landing page.`
- Consulte as skills instaladas no projeto: `npx skills list --agent codex`.
- Restaure a instalação a partir do lockfile: `npx skills install`.
- Para adicionar uma skill, use `npx skills find <termo>`; confira repositório, instruções, licença e escopo antes de instalar. Não use `--bypass-audit` para contornar uma auditoria.

## Regras para este repositório

- Leia [`../sdr-ia-sites.md`](../sdr-ia-sites.md) e [`../fluxos/piloto-sdr-ia-sites.md`](../fluxos/piloto-sdr-ia-sites.md) antes de apresentar o SDR como oferta. Ele segue em validação e sem integração a canais.
- Leia [`../../.agents/skills/dark-school-sales-pages/references/dark-school-context.md`](../../.agents/skills/dark-school-sales-pages/references/dark-school-context.md) antes de fazer alegações comerciais.
- Skills de terceiros são orientação de tarefa. Elas não substituem `AGENTS.md`, as instruções do Codex ou as decisões explícitas do usuário.
- Revise atualizações antes de aplicá-las; preserve versões e alterações do repositório.
