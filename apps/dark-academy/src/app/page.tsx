"use client";

import { useState } from "react";

const feed = [
  ["08:42", "SDR", "Lead sim-001 qualificado. Próxima ação pronta para aprovação."],
  ["08:31", "MEMORY", "Contexto Dark School sincronizado via GitHub / branch main."],
  ["07:00", "OPS", "Briefing executivo gerado. 13 handoffs aguardam decisão."],
];

export default function Home() {
  const [command, setCommand] = useState("");
  const [output, setOutput] = useState("Sistema pronto. O mock local está ativo; nenhuma integração externa será simulada.");
  const [pending, setPending] = useState(13);
  const [running, setRunning] = useState(false);\n  const [view, setView] = useState("Command center");\n  const [decision, setDecision] = useState("");

  async function runCommand() {
    if (!command.trim()) return;
    setRunning(true);
    setOutput("Executando orquestrador local…");
    try {
      const res = await fetch("/api/dev/simulate-funnel", { method:"POST", headers:{"content-type":"application/json"}, body:JSON.stringify({eventId:crypto.randomUUID(),contactId:"sim-panel",trigger:"AGENTE"})});
      const data = await res.json();
      setOutput(res.ok ? "completed · " + JSON.stringify(data) : "Falha controlada · " + JSON.stringify(data));
    } catch {
      setOutput("Painel offline: a rota local não está disponível. Nenhuma ação externa foi executada.");
    } finally { setRunning(false); setCommand(""); }
  }

  return <div className="shell">
    <aside className="rail">
      <div className="brand">DARK SCHOOL<strong>ERIN</strong></div>
      <nav className="nav" aria-label="Navegação principal">
        {["Command center","SDR / CRM","Memory","Approvals","Audit log"].map((item)=><button key={item} className={view===item?"active":""} onClick={()=>setView(item)}>{item}</button>)}
      </nav>
      <div className="rail-foot">ERIN OS v1.0<br/>LOCAL-FIRST · R$ 0<br/>FIXTURE MODE · HONEST STATES</div>
    </aside>
    <main className="main">
      <header className="top"><div><div className="eyebrow">ERIN OS / PRIVATE INTELLIGENCE</div><h1 className="title">Command<br/>center.</h1><p className="sub">Orquestre SDR, memória e execução com aprovação explícita. O painel mostra o que é real, mock e pendente.</p></div><div className="status">● LOCAL CORE ONLINE</div></header>
      <section className="grid">
        <div className="panel command"><h2>COMANDO</h2><div className="command-row"><input aria-label="Descreva uma missão" value={command} onChange={e=>setCommand(e.target.value)} onKeyDown={e=>e.key==="Enter"&&runCommand()} placeholder="Ex.: qualifique o lead sim-001" /><button className="primary" onClick={runCommand} disabled={running}>{running?"RUNNING":"EXECUTE"}</button></div><div className="voice">Voz opcional · use o navegador quando disponível. Este MVP mantém texto como caminho confiável.</div><div className="log" role="status">{output}</div></div>
        <div className="panel"><h2>TELEMETRIA · LOCAL</h2><div className="metrics"><div className="metric"><b>15</b><span>AGENTS</span></div><div className="metric"><b>{pending}</b><span>APPROVALS PENDING</span></div><div className="metric"><b>R$ 0</b><span>COST</span></div></div></div>
        <div className="panel"><h2>ACTIVITY STREAM</h2><div className="feed">{feed.map(([time,agent,text])=><div className="feed-item" key={time}><span className="dot"/><div><small>{time} · {agent}</small><p>{text}</p></div></div>)}</div></div>
        <div className="panel"><h2>APPROVAL QUEUE</h2><div className="approval"><div><b>{pending} handoffs</b><p className="sub">Ações de conteúdo, engenharia e ops aguardam autorização.</p></div><div className="approval-actions"><button className="secondary" onClick={()=>setView("Approvals")}>REVIEW</button><button className="secondary" onClick={()=>{setPending(0);setDecision("Decisão registrada localmente. Nenhuma ação externa foi executada.");}} disabled={!pending}>APPROVE</button></div></div></div>
      </section>
    </main>
  </div>;
}
