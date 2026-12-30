"""Manutenção local da memória. Execute da raiz do repositório."""
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

M = Path(__file__).resolve().parent
ROOT = M.parent
STATES = 'APROVADO EM_REVISAO PENDENTE PROPOSTO DESCARTADO SUBSTITUIDO'.split()
FIELDS = 'id title type project created_at updated_at status version source evidence approved_by supersedes tags related next_action visibility'.split()
ROUTES = {
    'pagina': 'dark-school-sales-pages frontend-design verification-before-completion',
    'erro': 'systematic-debugging test-driven-development verification-before-completion',
    'produto': 'brainstorming writing-plans executing-plans',
    'video': 'remotion-best-practices remotion-render',
    'skill': 'find-skills skill-creator writing-skills',
    'revisao': 'requesting-code-review receiving-code-review verification-before-completion'
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def save(path, text):
    if not path.exists() or path.read_text() != text:
        path.write_text(text)


def validate(rows):
    ids = {}
    active = {}
    seen = set()
    for r in rows:
        key = r['id']
        check(set(FIELDS) <= r.keys() and all(r[k] for k in FIELDS
              if k not in ('approved_by','supersedes','related','evidence')), key)
        check(re.fullmatch('[a-z0-9-]+', key) and key not in ids, key)
        check(r['visibility']=='public' and r['status'] in STATES, key)
        check(dt.date.fromisoformat(str(r['created_at'])) <=
              dt.date.fromisoformat(str(r['updated_at'])), key)
        sig = (r['project'],r['title'].casefold(),r['version'])
        check(sig not in seen, 'Duplicação '+key)
        seen.add(sig)
        ids[key] = r
        if r['type']=='decisao':
            check(all(r.get(k) for k in ['context','author','reason','use']),key)
        if r['status']=='APROVADO':
            check(r['approved_by']=='Alex Santos' and isinstance(r['evidence'],str) and r['evidence'].strip(), key)
            topic = (r['project'],r.get('context',key))
            check(topic not in active,'Conflito '+key)
            active[topic] = r
    for r in rows:
        for target in r['related']:
            check(target in ids, 'Referência '+target)
        old = r['supersedes']
        if old:
            prev = ids[old]
            check(prev['project']==r['project'] and prev.get('context')==r.get('context')
                  and prev['status']=='SUBSTITUIDO' and
                  str(prev['created_at']) < str(r['created_at']), old)
    return ids


def load():
    rows = []
    for path in sorted(M.rglob('*.md')):
        text = path.read_text()
        check(not re.search(r'github_pat_|gh[pousr]_[\w]{20,}|BEGIN .*PRIVATE KEY|(?:senha|password|api_key)\s*[:=]\s*\S+',text,re.I),path)
        if path.parent.name in ('records','sessions') or text.startswith('---\n'):
            start, meta, body = text.split('---\n',2)
            r = yaml.safe_load(meta)
            check(not start and path.stem==r['id'],path)
            rows.append(dict(r,path=path.relative_to(M).as_posix()))
    return validate(rows)


def links():
    for path in M.rglob('*.md'):
        for wiki, normal in re.findall(r'\[\[([^]|#]+)(?:[^]]*)\]\]|\]\(([^)]+)\)',path.read_text()):
            if normal.startswith(('https://','#')):
                continue
            dest = M/(wiki+'.md') if wiki else path.parent/normal.split('#')[0]
            check(dest.is_file(), f'{path} → {dest}')


def index(rows):
    lines = ['# Índice por projeto e estado','']
    for r in sorted(rows.values(),key=lambda r:(r['project'],str(r['created_at']))):
        lines.append(f"- {r['project']} · {r['status']} · [[{r['path'][:-3]}|{r['title']}]]")
    save(M/'index.md','\n'.join(lines)+'\n')


def git(directory,*args):
    return subprocess.check_output(['git','-C',directory,*args],text=True).strip()


def catalog():
    lock = json.loads((ROOT/'skills-lock.json').read_text())['skills']
    lines = ['# Skills por origem','',
             'PRESENTE indica arquivo versionado. O lock registra procedência, sem comprovar execução. '
             'SHA-256 abaixo mede apenas SKILL.md. Uso sugerido pela descrição original. '
             'Evite fora do contexto descrito. Para todas, dependências e licença exigem revisão prévia, '
             'inclusive LICENSE.txt local quando houver. Testes funcionais pendentes em ambos os ambientes. '
             'Codemakers tem variantes por ambiente. As duas últimas entradas pertencem só ao Studio.','']
    for p in sorted(ROOT.glob('**/SKILL.md')):
        name = p.parent.name
        info = lock.get(name,{})
        description = next((s[12:].strip() for s in p.read_text().splitlines()
                            if s.startswith('description:')), 'Consultar fonte')
        lines.extend([f'## {name} · PRESENTE', '', description,'',
                      f"- Dark School · `{p.relative_to(ROOT)}`",
                      f"- {info.get('source','local')} · {info.get('commit','sem versão no lock')}",
                      '- SHA-256 '+hashlib.sha256(p.read_bytes()).hexdigest(),''])
    for name in ('copywriter-studio-joice','ui-ux-pro-max'):
        lines.append(f'- PRESENTE · studio-joice-sousa@d50b73d · `.agents/skills/{name}/SKILL.md` · uso restrito à marca')
    lines.extend(["", "## Outras ocorrências históricas · DOCUMENTADA", "", "- draft/darkads-base44-mobile-audit · .agents/skills/{base44-darkads-landing,darkads-reference-audit}/SKILL.md", "- Studio · .agents/skills/impeccable/SKILL.md e .agents/skills/superpowers/{brainstorming,test-driven-development,using-superpowers,verification-before-completion,writing-plans}/SKILL.md. Não importar sem revisão."])
    save(M/'skills.md','\n'.join(lines)+'\n')


def inventory(paths):
    for p in paths:
        refs = git(p,'branch','-r','--format=%(refname:short)')
        print(Path(p).resolve().name, refs or 'sem refs remotas')
        if refs:
            print(git(p,'log','-1','--format=%H %as %s'))


def select(rows, project, approved=False):
    return [r for r in rows.values() if r['project']==project and
            (not approved or r['status']=='APROVADO' and r['type']=='decisao')]


def route(task):
    names = ROUTES[task].split()
    for name in names:
        check((ROOT/'.agents/skills'/name/'SKILL.md').is_file(),name)
    return names


def session(project,task,key):
    selected = route(task)
    check(re.fullmatch('[a-z0-9-]+',key) and re.fullmatch('[a-z0-9-]+',project),key)
    today = dt.datetime.now(ZoneInfo('America/Sao_Paulo')).date().isoformat()
    data = dict(zip(FIELDS,[key,'Sessão '+key,'sessao',project,today,today,'PENDENTE',
                '1','Git',None,None,None,[task],[],'Registrar testes','public']))
    data.update(selected=selected,executed=[],proofs=[])
    path = M/'sessions'/(key+'.md')
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        validate([*load().values(),data])
        with path.open('x') as out:
            out.write('---\n'+yaml.safe_dump(data,allow_unicode=True)+'---\n# '+key+'\n')


if __name__=='__main__':
    cmd,*args = sys.argv[1:]
    if cmd=='inventario':
        inventory(args or ['.'])
    elif cmd=='skills':
        catalog()
    else:
        if cmd=='sessao':
            session(*args)
        rows = load()
        if cmd in ('indice','sessao'):
            index(rows)
        elif cmd in ('projeto','aprovadas','contexto'):
            for row in select(rows,args[0],cmd!='projeto'):
                print(row['title'],row['source'],row['path'])
            if cmd=='contexto':
                print('Selecionadas',*route(args[1]))
                print('Consultar componentes, agentes e restrições em memory/README.md')
        elif cmd not in ('validar','relatorio'):
            raise SystemExit('Comando desconhecido')
        links()
        print(len(rows),'registros', {s:sum(r['status']==s for r in rows.values()) for s in STATES})
