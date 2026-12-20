"use strict";
/* Curso interativo: dados em data/chapters.json (gerado por scripts/build_data.py).
   Progresso salvo em localStorage, por capítulo e por estação. */
const KEY = "curso-arquitetura-ia-progresso-v1";
let DATA = null, current = 1;
const state = JSON.parse(localStorage.getItem(KEY) || "{}");
state.done = state.done || {}; state.answers = state.answers || {}; state.lab = state.lab || {};
const save = () => localStorage.setItem(KEY, JSON.stringify(state));
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const chap = () => DATA.chapters.find(c => c.id === current);
const doneCount = c => c.stations.filter((_, i) => state.done[c.id + ":" + i]).length;

function mark(station) { state.done[current + ":" + station] = true; save(); renderNav(); }
function quizHtml(q, id) {
  const picked = state.answers[id];
  return `<p>${esc(q.q)}</p>` + q.options.map((o, i) => {
    const cls = picked === undefined ? "" : (i === q.answer ? "right" : (i === picked ? "wrong" : ""));
    return `<button class="opt ${cls}" data-quiz="${id}" data-i="${i}">${esc(o)}</button>`;
  }).join("") + (picked === undefined ? "" :
    `<p class="feedback ${picked === q.answer ? "ok" : "bad"}">${picked === q.answer ? "Correto." : "Não é isso."} ${esc(q.why || "")}</p>`);
}

function correctLab(c, values) {
  const errors = [], r = c.lab.rules;
  for (const f of c.lab.fields)
    if ((values[f.id] || "").trim().length < r.min_chars)
      errors.push(`Campo "${f.label}" curto demais (mín. ${r.min_chars} caracteres úteis).`);
  if (r.evidence_needs_number_or_test && !/\d|teste|verde|%|exit|recall/i.test(values.evidencia || ""))
    errors.push("Evidência sem número/teste: precisa ser verificável (métrica, teste verde, comando).");
  const risks = (values.riscos || "").split(/mitiga/i).length - 1;
  if (risks < r.min_risks) errors.push(`Riscos: pelo menos ${r.min_risks}, cada um com "Mitigação:".`);
  if (/parece funcionar|respostas boas|usuários em geral/i.test(Object.values(values).join(" ")))
    errors.push("Termo vago encontrado: concretize quem, o quê e como prova.");
  return errors;
}

function renderNav() {
  const total = DATA.chapters.reduce((a, c) => a + doneCount(c), 0);
  const max = DATA.chapters.length * 8, pct = Math.round(100 * total / max);
  document.getElementById("course-bar").style.width = pct + "%";
  document.getElementById("course-progress").textContent = `Progresso do curso: ${pct}% (${total}/${max} estações)`;
  document.getElementById("chapters").innerHTML =
    DATA.chapters.map(c => `<button data-ch="${c.id}" class="${c.id === current ? "active" : ""}">
      Capítulo ${c.id} — ${esc(c.title)}<br><small>${doneCount(c)}/8 estações</small></button>`).join("") +
    `<button data-ch="fim" class="${current === "fim" ? "active" : ""}">Conclusão do curso</button>`;
  document.querySelectorAll("[data-ch]").forEach(b => b.onclick = () => {
    current = b.dataset.ch === "fim" ? "fim" : Number(b.dataset.ch); render(); });
}

function renderChapter(c) {
  const seen = state.answers["diagram:" + c.id] || {};
  const videos = c.videos.map((v, vi) => `
    <div class="video">
      <h3>Vídeo ${vi + 1}: <a href="${esc(v.url)}" target="_blank" rel="noopener">${esc(v.title)}</a> (${v.minutes} min)</h3>
      <p><strong>Resumo executivo.</strong> ${esc(v.summary)}</p>
      ${v.concepts.map(x => `<p><strong>${esc(x.name)}.</strong> ${esc(x.explain)}</p>`).join("")}
      <p><strong>Insights e conexões:</strong></p><ul>${v.insights.map(i => `<li>${esc(i)}</li>`).join("")}</ul>
      ${quizHtml(v.quiz, `video:${c.id}:${vi}`)}
      <p><strong>Checklist de revisão deste vídeo:</strong></p>
      ${v.checklist.map((x, xi) => `<label><input type="checkbox" data-check="v${c.id}-${vi}-${xi}"
        ${state.answers[`check:v${c.id}-${vi}-${xi}`] ? "checked" : ""}> ${esc(x)}</label>`).join("")}
    </div>`).join("");
  const labValues = state.lab[c.id] || {};
  const labResult = state.answers["lab:" + c.id];
  document.getElementById("main").innerHTML = `
  <section><h2>Capítulo ${c.id} — ${esc(c.title)}</h2>
    <p><strong>Pré-requisitos:</strong> ${esc(c.prereq)} · <strong>Peça construída:</strong> ${esc(c.piece)}</p>
    <p>Estações: ${c.stations.map((s, i) => `${state.done[c.id + ":" + i] ? "✓" : "○"} ${esc(s)}`).join(" · ")}</p></section>
  <section><h3>1. Recuperação (sem consultar)</h3>${quizHtml(c.recovery, "recovery:" + c.id)}</section>
  <section><h3>2. Objetivo e diagrama de fluxo</h3><p>${esc(c.objective)}</p>
    <div class="flow">${c.diagram.map((n, i) =>
      `${i ? '<span class="arrow">→</span>' : ""}<button class="node ${seen[i] ? "seen" : ""}" data-node="${i}">${esc(n.label)}</button>`).join("")}</div>
    <p id="node-explain">${esc(state.answers["node:" + c.id] || "Clique em cada caixa do fluxo para explorar.")}</p></section>
  <section><h3>3. Vídeos — conteúdo de cada um logo abaixo dele</h3>${videos}
    <label>Diário de bordo do capítulo<textarea id="journal" rows="3">${esc(state.answers["journal:" + c.id] || "")}</textarea></label>
    <button class="action" id="save-journal">Salvar diário e concluir estação</button></section>
  <section><h3>4. Exemplo resolvido</h3><p>${esc(c.example)}</p>
    <button class="action" data-done="3">Entendi, concluir estação</button></section>
  <section><h3>5. Lacunas</h3><p>${esc(c.gaps.prompt)}</p>
    ${c.gaps.answers.map((a, i) => `<label>Lacuna ${i + 1}<input type="text" data-gap="${i}" value="${esc((state.answers["gaps:" + c.id] || [])[i] || "")}"></label>`).join("")}
    <button class="action" id="check-gaps">Verificar</button><p id="gaps-feedback" class="feedback"></p></section>
  <section><h3>6. Cenário de decisão</h3><p>${esc(c.scenario.q)}</p>
    ${c.scenario.options.map((o, i) => `<button class="opt" data-scenario="${i}">${esc(o.label)}</button>`).join("")}
    <p id="scenario-feedback" class="feedback">${esc(state.answers["scenario:" + c.id] || "")}</p></section>
  <section><h3>7. ${esc(c.lab.title)} (corrigido no app)</h3><p>${esc(c.lab.task)}</p>
    <p><strong>Aceite:</strong> ${esc(c.lab.acceptance)}</p>
    ${c.lab.fields.map(f => `<label>${esc(f.label)}<textarea rows="3" data-lab="${f.id}">${esc(labValues[f.id] || "")}</textarea></label>`).join("")}
    <button class="action" id="correct-lab">Corrigir laboratório</button>
    <div id="lab-result">${labResult ? `<p class="feedback ${labResult.ok ? "ok" : "bad"}">${labResult.ok ? "APROVADO" : "REPROVADO"}</p><ul>${labResult.errors.map(e => `<li>${esc(e)}</li>`).join("")}</ul>` : ""}</div></section>
  <section><h3>8. Aceite e quiz de saída</h3>
    ${c.checklist.map((x, xi) => `<label><input type="checkbox" data-check="final${c.id}-${xi}"
      ${state.answers[`check:final${c.id}-${xi}`] ? "checked" : ""}> ${esc(x)}</label>`).join("")}
    ${c.exit_quiz.map((q, qi) => quizHtml(q, `exit:${c.id}:${qi}`)).join("")}
    <button class="action" data-done="7">Concluir capítulo</button></section>`;
  wire(c);
}

function wire(c) {
  document.querySelectorAll("[data-quiz]").forEach(b => b.onclick = () => {
    state.answers[b.dataset.quiz] = Number(b.dataset.i);
    if (b.dataset.quiz.startsWith("recovery:")) mark(0);
    if (b.dataset.quiz.startsWith("video:")) mark(2);
    save(); render(); });
  document.querySelectorAll("[data-node]").forEach(b => b.onclick = () => {
    const seen = state.answers["diagram:" + c.id] || {}; seen[b.dataset.node] = true;
    state.answers["diagram:" + c.id] = seen;
    state.answers["node:" + c.id] = c.diagram[b.dataset.node].explain;
    if (Object.keys(seen).length === c.diagram.length) mark(1);
    save(); render(); });
  document.querySelectorAll("[data-check]").forEach(x => x.onchange = () => {
    state.answers["check:" + x.dataset.check] = x.checked; save(); });
  document.querySelectorAll("[data-done]").forEach(b => b.onclick = () => { mark(Number(b.dataset.done)); render(); });
  const journal = document.getElementById("save-journal");
  if (journal) journal.onclick = () => {
    state.answers["journal:" + c.id] = document.getElementById("journal").value; mark(2); save(); render(); };
  document.getElementById("check-gaps").onclick = () => {
    const vals = [...document.querySelectorAll("[data-gap]")].map(x => x.value);
    state.answers["gaps:" + c.id] = vals;
    const ok = vals.every(v => v.trim().length >= 15);
    document.getElementById("gaps-feedback").textContent = ok
      ? "Lacunas preenchidas com concretude. Compare com o objetivo/peça/aceite do capítulo."
      : "Lacuna vaga ou curta: concretize peça, objetivo e prova (mín. 15 caracteres cada).";
    document.getElementById("gaps-feedback").className = "feedback " + (ok ? "ok" : "bad");
    if (ok) mark(4); save(); renderNav(); };
  document.querySelectorAll("[data-scenario]").forEach(b => b.onclick = () => {
    const i = Number(b.dataset.scenario);
    state.answers["scenario:" + c.id] = c.scenario.options[i].consequence;
    if (i === c.scenario.answer) mark(5); save(); render(); });
  document.getElementById("correct-lab").onclick = () => {
    const values = {}; document.querySelectorAll("[data-lab]").forEach(x => values[x.dataset.lab] = x.value);
    state.lab[c.id] = values;
    const errors = correctLab(c, values);
    state.answers["lab:" + c.id] = { ok: errors.length === 0, errors };
    if (!errors.length) mark(6); save(); render(); };
}

function renderEnd() {
  document.getElementById("main").innerHTML = `<section><h2>Conclusão do curso</h2>
    ${DATA.chapters.map(c => `<p>Capítulo ${c.id} — ${esc(c.title)}: <strong>${doneCount(c)}/8</strong> estações ·
      peça: ${esc(c.piece)}</p>`).join("")}
    <p><strong>Aceite final:</strong> benchmark em repo não visto, 2 rodadas verdes consecutivas,
    custo por tarefa dentro do orçamento e defesa com traces/evals.</p></section>`;
}
function render() { renderNav(); current === "fim" ? renderEnd() : renderChapter(chap()); }

fetch("data/chapters.json").then(r => r.json()).then(d => { DATA = d; render(); })
  .catch(e => { document.getElementById("main").textContent = "Erro ao carregar dados: " + e; });
