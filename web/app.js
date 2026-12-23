"use strict";
const $ = (id) => document.getElementById(id);
let apiKey = "", session = crypto.randomUUID(), controller = null, report = null;
let lastOptimized = "", selectedProfile = "";
try { apiKey = sessionStorage.getItem("phedev-key") || ""; } catch (e) { /* storage blocked */ }

const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

function highlight(code) {
  const re = /(\/\/[^\n]*|#[^\n]*)|("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|\b(def|class|return|if|else|elif|for|while|import|from|function|const|let|var|public|private|static|void|fn|struct|new|try|catch|except)\b|\b(\d+)\b/g;
  let out = "", last = 0, m;
  while ((m = re.exec(code))) {
    const cls = m[1] ? "c" : m[2] ? "s" : m[3] ? "k" : "n";
    out += esc(code.slice(last, m.index)) + `<span class="${cls}">${esc(m[0])}</span>`;
    last = re.lastIndex;
  }
  return out + esc(code.slice(last));
}

// All text is escaped before any tag is added.
function markdown(text) {
  return String(text || "").split("```").map((part, i) => {
    if (i % 2) return `<pre><code>${highlight(part.replace(/^[\w+#-]*\n/, ""))}</code></pre>`;
    return esc(part).replace(/`([^`\n]+)`/g, "<code>$1</code>").replace(/\*\*([^*\n]+)\*\*/g, "<b>$1</b>")
      .replace(/^#{1,4} (.*)$/gm, "<b>$1</b>").replace(/^[-*] /gm, "• ").replace(/\n/g, "<br>");
  }).join("");
}

async function request(path, options = {}) {
  options.headers = Object.assign({}, options.headers, apiKey ? {"X-API-Key": apiKey} : {});
  const res = await fetch(path, options);
  if (!res.ok) throw new Error(`${res.status} ${(await res.text()).slice(0, 500)}`);
  return res;
}
const api = async (path, options) => (await request(path, options)).json();
const post = (path, body) => api(path, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)});
const guard = (fn) => async (...a) => { try { await fn(...a); } catch (e) { alert(e.message); } };

function switchTab(tab) {
  document.querySelectorAll("nav button, section").forEach((el) =>
    el.classList.toggle("on", el.dataset.tab === tab || el.id === tab));
  if (loaders[tab]) loaders[tab]().catch((e) => console.error(e));
}

function bubble(role, text) {
  const div = document.createElement("div");
  div.className = "msg " + role;
  div.innerHTML = markdown(text);
  $("messages").append(div);
  div.scrollIntoView({block: "end"});
  return div;
}

async function send(event) {
  event.preventDefault();
  const text = $("input").value.trim();
  if (!text || controller) return;
  $("input").value = "";
  bubble("user", text);
  const out = bubble("assistant", "…");
  let answer = "", buffer = "", optMeta = null;
  controller = new AbortController();
  try {
    const res = await request("/api/chat", {
      method: "POST",
      signal: controller.signal,
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        model: $("model").value || null,
        session_id: session,
        stream: true,
        auto_optimize: $("chat-opt").checked,
        prompt_mode: $("chat-opt-mode").value,
        messages: [{role: "user", content: text}],
      }),
    });
    const reader = res.body.getReader(), decoder = new TextDecoder();
    for (;;) {
      const {done, value} = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, {stream: true});
      const events = buffer.split("\n\n");
      buffer = events.pop();
      for (const raw of events) {
        const data = raw.replace(/^data: /, "");
        if (data === "[DONE]") continue;
        const item = JSON.parse(data);
        if (item.error) throw new Error(item.error);
        if (item.optimization) optMeta = item.optimization;
        answer += item.message.content;
        out.innerHTML = markdown(answer) + (optMeta
          ? `<div><span class="opt-badge">Đã tối ưu prompt: ${esc(optMeta.before_score)} → ${esc(optMeta.after_score)} (+${esc(optMeta.delta)}, ${esc(optMeta.mode)})</span></div>`
          : "");
        out.scrollIntoView({block: "end"});
      }
    }
  } catch (e) {
    out.innerHTML = markdown(answer + "\n\n**Lỗi:** " + (e.name === "AbortError" ? "đã dừng" : e.message));
  } finally { controller = null; }
}

/* ── Prompt Studio & Self-Improvement ── */
const DIM_LABELS = {
  clarity: "Rõ ràng",
  context: "Bối cảnh",
  constraints: "Ràng buộc",
  format: "Định dạng",
  reasoning: "Suy luận",
  specificity: "Cụ thể",
};

function renderScorecard(data, delta = null) {
  const dims = data.dimensions || {};
  const dimRows = Object.entries(DIM_LABELS).map(([k, label]) => {
    const val = Number(dims[k] || 0);
    const cls = val >= 78 ? "good" : (val < 50 ? "low" : "");
    return `<div class="dim-row">
      <span>${esc(label)}</span>
      <div class="dim-track"><div class="dim-fill ${cls}" data-w="${Math.max(0, Math.min(100, val))}"></div></div>
      <span>${val.toFixed(0)}</span>
    </div>`;
  }).join("");
  const deltaHtml = delta !== null && delta !== undefined
    ? `<span class="score-delta">${delta >= 0 ? "+" : ""}${esc(delta)}</span>` : "";
  const issues = (data.issues || []).map((i) => `<li>${esc(i)}</li>`).join("");
  const suggs = (data.suggestions || []).map((s) => `<li>${esc(s)}</li>`).join("");

  $("pr-scorecard").innerHTML = `
    <div class="score-hero">
      <div class="grade-pill">${esc(data.grade || "D")}</div>
      <div>
        <div><span class="score-num">${Number(data.score || 0).toFixed(1)}/100</span>${deltaHtml}</div>
        <div class="muted">Ngôn ngữ: ${esc(data.language || "vi")} • ~${esc(data.tokens_est || 0)} tokens</div>
      </div>
    </div>
    ${dimRows}
    ${issues ? `<h3>Điểm yếu phát hiện</h3><ul class="muted">${issues}</ul>` : ""}
    ${suggs ? `<h3>Gợi ý nâng cấp</h3><ul class="muted">${suggs}</ul>` : ""}
  `;
  // Apply widths via CSSOM (no inline style attributes)
  $("pr-scorecard").querySelectorAll(".dim-fill").forEach((el) => {
    el.style.width = `${el.dataset.w}%`;
  });
}

function showOptimizedResult(title, text, diff) {
  lastOptimized = text || "";
  $("pr-output-wrap").hidden = !text;
  $("pr-out-title").textContent = title;
  $("pr-output").textContent = text || "";
  $("pr-diff").textContent = diff || "(không có thay đổi)";
}

async function loadPromptStudio() {
  const data = await api("/api/prompts/profiles");
  const profs = data.profiles || [];
  $("pr-profiles").innerHTML = profs.length
    ? profs.map((p) => `<div class="card">
        <div class="bar between tight">
          <b>${esc(p.name)}</b>
          <span class="pill ok">v${esc(p.active_version)} • ${Number(p.active_score || 0).toFixed(1)}</span>
        </div>
        <div class="muted">Intent: ${esc(p.intent)} • ${esc(p.version_count)} phiên bản • Runs: ${esc(p.active_runs || 0)}${p.avg_rating ? ` • ★ ${esc(p.avg_rating)}` : ""}</div>
        <div class="bar tight actions-row">
          <button data-pr-hist="${esc(p.name)}">Xem lịch sử</button>
          <button data-pr-del="${esc(p.name)}">Xóa</button>
        </div>
      </div>`).join("")
    : '<p class="muted">Chưa có profile nào. Bấm <b>Tối ưu Prompt</b> hoặc <b>Tự cải thiện (Evolve)</b> để tạo profile tự học đầu tiên.</p>';

  $("pr-blueprints").innerHTML = (data.blueprints || []).map((b) => `<div class="card clickable" data-bp="${esc(b.id)}">
      <div class="bar between tight"><b>${esc(b.title)}</b><span class="pill">${esc(b.intent)}</span></div>
      <div class="muted">${esc(b.description)}</div>
    </div>`).join("");
  window._bpMap = Object.fromEntries((data.blueprints || []).map((b) => [b.id, b]));
}

async function loadProfileHistory(name) {
  selectedProfile = name;
  const data = await api("/api/prompts/profiles/" + encodeURIComponent(name));
  const activeVer = data.active ? data.active.version : 0;
  const versHtml = (data.versions || []).map((v) => `<div class="card">
      <div class="bar between tight">
        <span><b>v${esc(v.version)}</b> <span class="pill ${v.version === activeVer ? "ok" : ""}">${v.version === activeVer ? "ACTIVE" : esc(v.source)}</span></span>
        <span class="pill warn">${Number(v.score || 0).toFixed(1)}/100</span>
      </div>
      <div class="muted">${esc(v.notes || "")} • Runs: ${esc(v.runs)} ${v.success_rate !== null ? `• SR: ${(v.success_rate * 100).toFixed(0)}%` : ""} ${v.avg_rating ? `• ★ ${esc(v.avg_rating)}` : ""}</div>
      <div class="bar wrap tight actions-row">
        ${v.version !== activeVer ? `<button data-pr-act="${esc(name)}" data-pr-ver="${esc(v.version)}">Kích hoạt v${esc(v.version)}</button>` : ""}
        <button data-pr-load="${esc(v.content)}">Nạp vào editor</button>
        <button data-pr-rate="5" data-pr-prof="${esc(name)}" data-pr-ver="${esc(v.version)}">★ 5</button>
        <button data-pr-rate="2" data-pr-prof="${esc(name)}" data-pr-ver="${esc(v.version)}">★ 2 (yếu)</button>
      </div>
    </div>`).join("");
  const lessonsHtml = (data.lessons || []).length
    ? `<h3>Bài học tự rút ra</h3>` + data.lessons.slice(0, 6).map((l) =>
        `<div class="evolve-step"><b>[${esc(l.outcome)}]</b> ${esc(l.lesson)}</div>`).join("")
    : "";
  $("pr-history").innerHTML = `<h3>Lịch sử: ${esc(name)}</h3>${versHtml}${lessonsHtml}`;
}

async function runEvolveStream() {
  const profile = $("pr-profile").value.trim() || "agent:code";
  const prompt = $("pr-input").value.trim();
  const btn = $("pr-evolve");
  btn.disabled = true;
  $("pr-evolve-log").innerHTML = '<h3>Tiến trình tiến hóa (SSE)</h3>';
  let buffer = "";
  try {
    const res = await request("/api/prompts/evolve/stream", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        profile,
        prompt,
        intent: $("pr-intent").value || "code",
        rounds: Number($("pr-rounds").value || 3),
        use_llm: $("pr-llm").checked,
        auto_promote: true,
      }),
    });
    const reader = res.body.getReader(), decoder = new TextDecoder();
    for (;;) {
      const {done, value} = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, {stream: true});
      const frames = buffer.split("\n\n");
      buffer = frames.pop();
      for (const raw of frames) {
        const data = raw.replace(/^data: /, "");
        if (!data || data === "[DONE]") continue;
        const ev = JSON.parse(data);
        if (ev.type === "error") throw new Error(ev.error);
        if (ev.type === "round_done") {
          const div = document.createElement("div");
          div.className = "evolve-step" + (ev.accepted ? " accepted" : "");
          div.innerHTML = `<b>Vòng ${esc(ev.round)}</b>: ${esc(ev.before_score)} → ${esc(ev.after_score)} (${ev.delta >= 0 ? "+" : ""}${esc(ev.delta)}) • <i>${esc(ev.reason)}</i> • ${ev.accepted ? "✓ Chấp nhận" : "· Bỏ qua"}`;
          $("pr-evolve-log").append(div);
        } else if (ev.type === "done" && ev.result) {
          const r = ev.result;
          renderScorecard(r.after, r.delta);
          showOptimizedResult(
            `Tiến hóa ${r.profile}: ${r.baseline_score} → ${r.final_score} (+${r.delta})${r.promoted && r.new_version ? ` • Đã kích hoạt v${r.new_version.version}` : ""}`,
            r.prompt,
            r.diff
          );
          await loadPromptStudio();
          await loadProfileHistory(r.profile);
        }
      }
    }
  } finally {
    btn.disabled = false;
  }
}

/* ── Live Agent Stream ── */
function renderAgentEvent(ev, container) {
  if (ev.type === "start") {
    container.innerHTML = `<div class="card"><b>AGENT RUN</b> — Intent: <span class="pill">${esc(ev.intent)}</span> • Model: <span class="pill">${esc(ev.model)}</span> • Skills: ${esc((ev.skills || []).join(", "))}</div>`;
  } else if (ev.type === "plan" && ev.plan) {
    const steps = (ev.plan.steps || []).map((s) => `<li>${esc(s)}</li>`).join("");
    container.insertAdjacentHTML("beforeend", `<div class="card"><b>Kế hoạch tự động</b><ol>${steps}</ol></div>`);
  } else if (ev.type === "lab" && ev.lab && ev.lab.file_count > 0) {
    const files = (ev.lab.files || []).slice(0, 8).map((f) => `<code>${esc(f)}</code>`).join(", ");
    const analyzed = (ev.lab.analyzed || []).map((a) => `<li><code>${esc(a.path)}</code> (${esc(a.lines)}L, ${esc(a.issue_count)} findings)</li>`).join("");
    container.insertAdjacentHTML("beforeend", `<div class="card"><b>Auto-Lab (${esc(ev.lab.file_count)} files)</b><div>${files}</div>${analyzed ? `<ul>${analyzed}</ul>` : ""}</div>`);
  } else if (ev.type === "action") {
    container.insertAdjacentHTML("beforeend", `<div class="evolve-step"><b>#${esc(ev.step)} ${esc(ev.tool)}</b> ${esc(JSON.stringify(ev.args || {}))}</div>`);
  } else if (ev.type === "proposal" && ev.proposal) {
    const p = ev.proposal;
    container.insertAdjacentHTML("beforeend", `<pre>${esc(p.diff)}</pre><button data-approve="${esc(p.id)}">Duyệt ghi ${esc(p.path)}</button> <button data-reject="${esc(p.id)}">Từ chối</button>`);
  } else if (ev.type === "verified") {
    container.insertAdjacentHTML("beforeend", `<div class="card"><span class="pill ${ev.verified ? "ok" : "err"}">${ev.verified ? "VERIFIED" : "FAIL"}</span> ${esc(ev.command)} (exit=${esc(ev.exit_code)})</div>`);
  } else if (ev.type === "done" && ev.result) {
    const r = ev.result;
    const lrn = r.learning && r.learning.lesson ? `<div class="muted">Bài học tự lưu: ${esc(r.learning.lesson)}</div>` : "";
    container.insertAdjacentHTML("beforeend", `<div class="card"><b>${esc(r.status)}</b> • verified: <b>${esc(r.verified)}</b> • ${esc(r.elapsed_ms)}ms<div>${markdown(r.answer)}</div>${lrn}</div>`);
  } else if (ev.type === "error") {
    container.insertAdjacentHTML("beforeend", `<div class="card"><span class="pill err">ERROR</span> ${esc(ev.error)}</div>`);
  }
}

async function runAgentLive() {
  const btn = $("run");
  const out = $("agentout");
  btn.disabled = true;
  out.textContent = "Đang khởi chạy agent…";
  let buffer = "";
  try {
    const res = await request("/api/agent/stream", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        task: $("task").value,
        workspace: $("ws").value,
        allow_write: $("aw").checked,
        allow_exec: $("ax").checked,
        model: $("model").value || null,
      }),
    });
    const reader = res.body.getReader(), decoder = new TextDecoder();
    for (;;) {
      const {done, value} = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, {stream: true});
      const frames = buffer.split("\n\n");
      buffer = frames.pop();
      for (const raw of frames) {
        const data = raw.replace(/^data: /, "");
        if (!data || data === "[DONE]") continue;
        renderAgentEvent(JSON.parse(data), out);
      }
    }
  } finally {
    btn.disabled = false;
  }
}

/* ── Other Tabs ── */
async function loadModels() {
  const {models} = await api("/api/models");
  $("model").innerHTML = '<option value="">Tự chọn model</option>' + models.map((m) => `<option>${esc(m.name)}</option>`).join("");
}
async function loadSkills() {
  const {skills} = await api("/api/skills?q=" + encodeURIComponent($("skillq").value));
  $("skilllist").innerHTML = `<p class="muted">${skills.length} skill</p>` + skills.map((s) => `<div class="card clickable" data-skill="${esc(s.name)}"><b>${esc(s.name)}</b> <span class="pill">${esc(s.category || "")}</span><br><span class="muted">${esc(s.description)}</span></div>`).join("");
}
async function loadMemory() {
  const data = await api("/api/memory");
  $("memlist").innerHTML = "<h3>Ghi chú</h3>" + data.notes.map((n) => `<div class="card">${esc(n.content)} <button data-note="${n.id}">Xóa</button></div>`).join("") +
    "<h3>Hội thoại</h3>" + data.sessions.map((s) => `<div class="card">${esc(s.session)} (${s.messages}) <button data-session="${esc(s.session)}">Xóa</button></div>`).join("");
}

const loaders = {
  prompts: loadPromptStudio,
  skills: loadSkills,
  memory: loadMemory,
  server: async () => { $("monitor").textContent = JSON.stringify(await api("/api/monitor"), null, 2); },
  logs: async () => { const d = await api("/api/logs"); $("logout").textContent = d.engine + "\n\n" + d.audit.map((a) => `${new Date(a.created * 1000).toLocaleString()} ${a.action} ${a.detail}`).join("\n"); },
  settings: async () => { $("cfg").textContent = JSON.stringify(await api("/api/settings"), null, 2); },
};

$("nav").onclick = guard(async (e) => {
  const tab = e.target.dataset.tab;
  if (!tab) return;
  switchTab(tab);
});

document.body.addEventListener("click", guard(async (e) => {
  const d = e.target.dataset;
  const skillCard = e.target.closest("[data-skill]");
  const bpCard = e.target.closest("[data-bp]");
  if (d.approve) { await post("/api/agent/approve", {id: d.approve}); e.target.disabled = true; e.target.textContent = "Đã ghi (chưa kiểm thử)"; return; }
  if (d.reject) { await post("/api/agent/reject", {id: d.reject}); e.target.disabled = true; e.target.textContent = "Đã từ chối"; return; }
  if (d.note) { await api("/api/memory?note=" + d.note, {method: "DELETE"}); await loadMemory(); return; }
  if (d.session) { await api("/api/memory?session=" + encodeURIComponent(d.session), {method: "DELETE"}); await loadMemory(); return; }
  if (d.prHist) { await loadProfileHistory(d.prHist); return; }
  if (d.prDel) {
    if (confirm(`Xóa profile ${d.prDel}?`)) {
      await api("/api/prompts/profiles/" + encodeURIComponent(d.prDel), {method: "DELETE"});
      if (selectedProfile === d.prDel) $("pr-history").innerHTML = "";
      await loadPromptStudio();
    }
    return;
  }
  if (d.prAct) {
    await post(`/api/prompts/profiles/${encodeURIComponent(d.prAct)}/activate`, {version: Number(d.prVer)});
    await loadPromptStudio();
    await loadProfileHistory(d.prAct);
    return;
  }
  if (d.prLoad) { $("pr-input").value = d.prLoad; return; }
  if (d.prRate) {
    await post("/api/prompts/feedback", {
      profile: d.prProf, version: Number(d.prVer), rating: Number(d.prRate),
      lesson: Number(d.prRate) <= 2 ? "Tăng tính cụ thể, ràng buộc và kiểm chứng rõ ràng hơn." : "",
    });
    await loadProfileHistory(d.prProf);
    return;
  }
  if (bpCard && window._bpMap && window._bpMap[bpCard.dataset.bp]) {
    const bp = window._bpMap[bpCard.dataset.bp];
    $("pr-input").value = bp.template;
    $("pr-intent").value = bp.intent;
    $("pr-mode").value = bp.mode;
    $("pr-profile").value = `blueprint:${bp.id}`;
    const rep = await post("/api/prompts/analyze", {prompt: bp.template});
    renderScorecard(rep);
    return;
  }
  if (skillCard) alert((await api("/api/skills/" + encodeURIComponent(skillCard.dataset.skill))).body);
}));

/* ── Event Bindings ── */
$("chatform").onsubmit = send;
$("input").onkeydown = (e) => { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) send(e); };
$("abort").onclick = () => controller && controller.abort();
$("newchat").onclick = () => { if (controller) controller.abort(); session = crypto.randomUUID(); $("messages").textContent = ""; };

$("pr-analyze").onclick = guard(async () => {
  const rep = await post("/api/prompts/analyze", {prompt: $("pr-input").value});
  renderScorecard(rep);
});
$("pr-optimize").onclick = guard(async () => {
  const btn = $("pr-optimize");
  btn.disabled = true;
  try {
    const res = await post("/api/prompts/optimize", {
      prompt: $("pr-input").value,
      intent: $("pr-intent").value,
      mode: $("pr-mode").value,
      workspace: ".",
      use_llm: $("pr-llm").checked,
      profile: $("pr-profile").value.trim(),
      save: $("pr-save").checked,
    });
    renderScorecard(res.after, res.delta);
    showOptimizedResult(
      `Tối ưu (${res.source}): ${res.before.score} → ${res.after.score} (+${res.delta})`,
      res.optimized,
      res.diff
    );
    if ($("pr-save").checked) {
      await loadPromptStudio();
      await loadProfileHistory($("pr-profile").value.trim() || `custom:${res.intent}`);
    }
  } finally { btn.disabled = false; }
});
$("pr-evolve").onclick = guard(runEvolveStream);
$("pr-refresh").onclick = guard(loadPromptStudio);
$("pr-copy").onclick = guard(async () => {
  await navigator.clipboard.writeText(lastOptimized);
  $("pr-copy").textContent = "Đã copy ✓";
  setTimeout(() => { $("pr-copy").textContent = "Copy"; }, 1200);
});
$("pr-to-chat").onclick = () => { $("input").value = lastOptimized; switchTab("chat"); };
$("pr-to-agent").onclick = () => { $("task").value = lastOptimized; switchTab("project"); };

$("listfiles").onclick = guard(async () => {
  $("files").textContent = (await api("/api/project?path=" + encodeURIComponent($("ws").value))).files.join("\n");
});
$("tool-outline").onclick = guard(async () => {
  const d = await api("/api/tools/outline?project=" + encodeURIComponent($("ws").value));
  $("files").textContent = d.text;
});
$("tool-git").onclick = guard(async () => {
  const d = await api("/api/tools/git?project=" + encodeURIComponent($("ws").value));
  $("files").textContent = d.available ? `${d.status}\n\n${d.diff_stat}\n\n${d.recent_commits}` : d.reason;
});
$("tool-analyze").onclick = guard(async () => {
  const p = $("tool-file").value.trim();
  if (!p) return alert("Nhập đường dẫn file cần phân tích");
  const d = await api(`/api/tools/analyze?project=${encodeURIComponent($("ws").value)}&path=${encodeURIComponent(p)}`);
  $("files").textContent = JSON.stringify(d, null, 2);
});
$("tool-imports").onclick = guard(async () => {
  const p = $("tool-file").value.trim();
  if (!p) return alert("Nhập đường dẫn file");
  const d = await api(`/api/tools/imports?project=${encodeURIComponent($("ws").value)}&path=${encodeURIComponent(p)}`);
  $("files").textContent = JSON.stringify(d, null, 2);
});
$("tool-calc").onclick = guard(async () => {
  const d = await post("/api/tools/calc", {expression: $("tool-calc-in").value});
  $("files").textContent = `${d.expression} = ${d.result}`;
});
$("run").onclick = guard(runAgentLive);

$("analyze").onclick = guard(async () => {
  const file = $("apkfile").files[0];
  if (!file) return alert("Chọn file APK");
  $("apkout").textContent = "Đang phân tích…";
  report = await api(`/api/apk/analyze?name=${encodeURIComponent(file.name)}&decompile=${$("jadx").checked}`,
    {method: "POST", headers: {"Content-Type": "application/octet-stream"}, body: file});
  $("apkout").innerHTML = markdown(report.markdown).replace(/\\(&lt;|&gt;|[\\`*_\[\]|#])/g, "$1");
  $("export").hidden = false;
});
$("export").onclick = () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([report.markdown], {type: "text/markdown"}));
  a.download = "apk-report.md";
  a.click();
  URL.revokeObjectURL(a.href);
};
$("skillq").onchange = guard(loadSkills);
$("addnote").onclick = guard(async () => { await post("/api/memory", {content: $("note").value}); $("note").value = ""; await loadMemory(); });
$("wipe").onclick = guard(async () => { if (confirm("Xóa toàn bộ bộ nhớ?")) { await api("/api/memory?everything=true", {method: "DELETE"}); await loadMemory(); } });
$("refresh").onclick = guard(loaders.server);
$("unload").onclick = guard(async () => { await post("/api/unload", {}); await loaders.server(); });
$("savekey").onclick = guard(async () => {
  apiKey = $("key").value;
  try { sessionStorage.setItem("phedev-key", apiKey); } catch (e) { /* ignore */ }
  await loadModels();
  await loaders.settings();
});

loadModels().catch(() => {});
