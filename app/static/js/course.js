const $ = (sel, el = document) => el.querySelector(sel);

const state = {
  modules: [],
  roadmap: null,
  currentLessonId: null,
  openModuleId: null,
};

async function api(path, options = {}) {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const text = await res.text();
  let body;
  try {
    body = text ? JSON.parse(text) : null;
  } catch {
    body = text;
  }
  return { ok: res.ok, status: res.status, body };
}

function esc(s) {
  return String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function renderRoadmapChrome() {
  const stages = state.roadmap?.stages || [];
  const strip = $("#roadmapStrip");
  strip.innerHTML = stages
    .map((s) => {
      const active = state.openModuleId === s.id ? "active" : "";
      return `<button type="button" class="${active}" data-stage-mod="${esc(s.id)}"
        style="--stage:${esc(s.color || "#3dd6c6")}">${esc(s.stage)}</button>`;
    })
    .join("");
  strip.querySelectorAll("[data-stage-mod]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-stage-mod");
      state.openModuleId = id;
      renderNav();
      renderRoadmapChrome();
      const first = state.modules.find((m) => m.id === id)?.lessons?.[0]?.id;
      if (first) loadLesson(first);
    });
  });

  const welcome = $("#welcomeRoadmap");
  if (welcome) {
    welcome.innerHTML = stages
      .map((s) => {
        return `<button type="button" class="road-card" data-stage-mod="${esc(s.id)}"
          style="--stage:${esc(s.color || "#3dd6c6")}">
          <div class="num">0${s.order} · ${esc(s.stage)}</div>
          <h3>${esc(s.title.replace(/^.*?—\s*/, ""))}</h3>
          <p>${esc(s.subtitle)}</p>
        </button>`;
      })
      .join("");
    welcome.querySelectorAll("[data-stage-mod]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.getAttribute("data-stage-mod");
        const first = state.modules.find((m) => m.id === id)?.lessons?.[0]?.id;
        if (first) loadLesson(first);
      });
    });
  }
}

function renderNav() {
  const root = $("#moduleNav");
  root.innerHTML = state.modules
    .map((m) => {
      const open = state.openModuleId === m.id ? "open" : "";
      const lessons = m.lessons
        .map((l) => {
          const active = state.currentLessonId === l.id ? "active" : "";
          const badge = l.sandbox ? " · lab" : "";
          return `<li>
            <button type="button" data-lesson="${esc(l.id)}" class="${active}">
              <span>${esc(l.title)}${badge}</span>
              <span class="dur">${esc(l.duration)}</span>
            </button>
          </li>`;
        })
        .join("");
      return `<div class="module ${open}" data-module="${esc(m.id)}">
        <button type="button" class="module-head" data-toggle-module="${esc(m.id)}">
          <span class="module-num" style="color:${esc(m.color || "var(--accent)")}">0${m.order}</span>
          <span class="module-titles">
            <strong>${esc(m.stage || "")} · ${esc(m.title.replace(/^.*?—\s*/, ""))}</strong>
            <small>${esc(m.subtitle)}</small>
          </span>
        </button>
        <ul class="lesson-list">${lessons}</ul>
      </div>`;
    })
    .join("");

  root.querySelectorAll("[data-toggle-module]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-toggle-module");
      state.openModuleId = state.openModuleId === id ? null : id;
      renderNav();
      renderRoadmapChrome();
    });
  });

  root.querySelectorAll("[data-lesson]").forEach((btn) => {
    btn.addEventListener("click", () => loadLesson(btn.getAttribute("data-lesson")));
  });
}

function diagramSvg(kind) {
  const maps = {
    "zero-client": `<svg viewBox="0 0 460 160" xmlns="http://www.w3.org/2000/svg">
      <rect x="20" y="50" width="100" height="50" rx="8" fill="#1a2330" stroke="#5b8def"/>
      <text x="70" y="80" text-anchor="middle" fill="#e7eef7" font-size="13">Client</text>
      <rect x="180" y="50" width="100" height="50" rx="8" fill="#1a2330" stroke="#8b9bb0"/>
      <text x="230" y="80" text-anchor="middle" fill="#e7eef7" font-size="13">Internet</text>
      <rect x="340" y="50" width="100" height="50" rx="8" fill="#1a2330" stroke="#3dd6c6"/>
      <text x="390" y="80" text-anchor="middle" fill="#e7eef7" font-size="13">Server</text>
      <path d="M120 75 H180 M280 75 H340" stroke="#5b8def" stroke-width="2"/>
    </svg>`,
    "zero-network": `<svg viewBox="0 0 480 140" xmlns="http://www.w3.org/2000/svg">
      <text x="40" y="40" fill="#8b9bb0" font-size="12">DNS</text>
      <text x="40" y="70" fill="#e7eef7" font-size="14">api.shop.com</text>
      <text x="200" y="55" fill="#5b8def" font-size="20">→</text>
      <text x="240" y="40" fill="#8b9bb0" font-size="12">IP</text>
      <text x="240" y="70" fill="#e7eef7" font-size="14">48.29.2.23</text>
      <text x="380" y="55" fill="#5b8def" font-size="20">→</text>
      <text x="410" y="40" fill="#8b9bb0" font-size="12">Port</text>
      <text x="410" y="70" fill="#e7eef7" font-size="14">:443</text>
      <text x="40" y="110" fill="#5c6d82" font-size="12">How do devices talk? Name → number → connection → HTTP</text>
    </svg>`,
    "http-cycle": `<svg viewBox="0 0 460 150" xmlns="http://www.w3.org/2000/svg">
      <rect x="30" y="30" width="160" height="90" rx="10" fill="#122018" stroke="#3dd6c6"/>
      <text x="110" y="55" text-anchor="middle" fill="#3dd6c6" font-size="12">REQUEST</text>
      <text x="110" y="80" text-anchor="middle" fill="#e7eef7" font-size="12">GET POST PUT DELETE</text>
      <text x="230" y="80" fill="#3dd6c6" font-size="22">⇄</text>
      <rect x="270" y="30" width="160" height="90" rx="10" fill="#1f1a12" stroke="#f0b429"/>
      <text x="350" y="55" text-anchor="middle" fill="#f0b429" font-size="12">RESPONSE</text>
      <text x="350" y="80" text-anchor="middle" fill="#e7eef7" font-size="12">JSON HTML 200</text>
    </svg>`,
    "api-waiter": `<svg viewBox="0 0 460 150" xmlns="http://www.w3.org/2000/svg">
      <rect x="20" y="55" width="90" height="40" rx="8" fill="#1a2330" stroke="#8b9bb0"/>
      <text x="65" y="80" text-anchor="middle" fill="#e7eef7" font-size="12">Client</text>
      <rect x="160" y="45" width="140" height="60" rx="8" fill="#122018" stroke="#3dd6c6"/>
      <text x="230" y="70" text-anchor="middle" fill="#3dd6c6" font-size="12">API WAITER</text>
      <text x="230" y="88" text-anchor="middle" fill="#8b9bb0" font-size="11">routes / OpenAPI</text>
      <rect x="350" y="55" width="90" height="40" rx="8" fill="#1a2330" stroke="#f0b429"/>
      <text x="395" y="80" text-anchor="middle" fill="#e7eef7" font-size="12">Kitchen</text>
      <path d="M110 75 H160 M300 75 H350" stroke="#3dd6c6"/>
    </svg>`,
    engine: `<svg viewBox="0 0 420 180" xmlns="http://www.w3.org/2000/svg">
      <rect x="60" y="20" width="300" height="140" rx="12" fill="#161d25" stroke="#f0b429"/>
      <text x="210" y="48" text-anchor="middle" fill="#f0b429" font-size="13">BACKEND MACHINE</text>
      <rect x="90" y="70" width="110" height="60" rx="8" fill="#1a2330" stroke="#5b8def"/>
      <text x="145" y="105" text-anchor="middle" fill="#e7eef7" font-size="12">Auth</text>
      <rect x="220" y="70" width="110" height="60" rx="8" fill="#1a2330" stroke="#3dd6c6"/>
      <text x="275" y="105" text-anchor="middle" fill="#e7eef7" font-size="12">Business</text>
    </svg>`,
    vault: `<svg viewBox="0 0 420 160" xmlns="http://www.w3.org/2000/svg">
      <rect x="40" y="40" width="140" height="80" rx="40" fill="#122018" stroke="#6dd48c"/>
      <text x="110" y="85" text-anchor="middle" fill="#e7eef7" font-size="13">SQL</text>
      <rect x="240" y="40" width="140" height="80" rx="40" fill="#122018" stroke="#6dd48c"/>
      <text x="310" y="85" text-anchor="middle" fill="#e7eef7" font-size="13">NoSQL</text>
      <text x="210" y="145" text-anchor="middle" fill="#8b9bb0" font-size="12">THE VAULT — permanent storage</text>
    </svg>`,
    hero: `<svg viewBox="0 0 460 140" xmlns="http://www.w3.org/2000/svg">
      <rect x="30" y="40" width="100" height="50" rx="8" fill="#1a2330" stroke="#ff8f6b"/>
      <text x="80" y="70" text-anchor="middle" fill="#e7eef7" font-size="12">Docker</text>
      <text x="150" y="70" fill="#ff8f6b" font-size="18">→</text>
      <rect x="180" y="40" width="100" height="50" rx="8" fill="#1a2330" stroke="#ff8f6b"/>
      <text x="230" y="70" text-anchor="middle" fill="#e7eef7" font-size="12">Cloud</text>
      <text x="300" y="70" fill="#ff8f6b" font-size="18">→</text>
      <rect x="330" y="40" width="100" height="50" rx="8" fill="#1a2330" stroke="#6dd48c"/>
      <text x="380" y="70" text-anchor="middle" fill="#e7eef7" font-size="12">Secure</text>
    </svg>`,
    layered: `<svg viewBox="0 0 420 200" xmlns="http://www.w3.org/2000/svg">
      <rect x="70" y="16" width="280" height="40" rx="8" fill="#1a2330" stroke="#3dd6c6"/>
      <text x="210" y="41" text-anchor="middle" fill="#e7eef7" font-size="13">Routes</text>
      <rect x="70" y="70" width="280" height="40" rx="8" fill="#1a2330" stroke="#f0b429"/>
      <text x="210" y="95" text-anchor="middle" fill="#e7eef7" font-size="13">Services</text>
      <rect x="70" y="124" width="280" height="40" rx="8" fill="#1a2330" stroke="#6dd48c"/>
      <text x="210" y="149" text-anchor="middle" fill="#e7eef7" font-size="13">Repositories → Vault</text>
    </svg>`,
    e2e: `<svg viewBox="0 0 520 110" xmlns="http://www.w3.org/2000/svg">
      ${["ZERO", "HTTP", "ENGINE", "VAULT", "HERO"]
        .map((label, i) => {
          const x = 20 + i * 100;
          const colors = ["#5b8def", "#3dd6c6", "#f0b429", "#6dd48c", "#ff8f6b"];
          return `<rect x="${x}" y="35" width="88" height="40" rx="8" fill="#1a2330" stroke="${colors[i]}"/>
            <text x="${x + 44}" y="60" text-anchor="middle" fill="#e7eef7" font-size="12">${label}</text>`;
        })
        .join("")}
    </svg>`,
  };
  return maps[kind] || "";
}

function renderQuiz(quiz) {
  if (!quiz?.length) return "";
  const items = quiz
    .map((item, qi) => {
      const choices = item.choices
        .map(
          (c, ci) => `<label>
            <input type="radio" name="q${qi}" value="${ci}" />
            <span>${esc(c)}</span>
          </label>`
        )
        .join("");
      return `<div class="quiz-item" data-qi="${qi}" data-answer="${item.answer}" data-explain="${esc(item.explain)}">
        <p>${esc(item.q)}</p>
        ${choices}
        <div class="quiz-feedback" data-fb></div>
      </div>`;
    })
    .join("");
  return `<section class="quiz"><h3>Check understanding</h3>${items}
    <button class="btn btn-accent btn-sm" type="button" id="checkQuiz">Check answers</button>
  </section>`;
}

async function loadLesson(lessonId) {
  const { ok, body } = await api(`/api/course/lessons/${lessonId}`);
  if (!ok) {
    alert(body?.detail || "Lesson not found");
    return;
  }

  state.currentLessonId = lessonId;
  state.openModuleId = body.module_id;
  renderNav();
  renderRoadmapChrome();

  $("#welcome").hidden = true;
  const view = $("#lessonView");
  view.hidden = false;

  const sandboxBadge = body.sandbox
    ? `<span class="pill">sandbox: ${esc(body.sandbox)}</span>`
    : "";
  const sample = body.sample_html
    ? `<a class="sample-link" href="${esc(body.sample_html)}" target="_blank" rel="noopener">Open HTML sample ↗</a>`
    : "";

  const codeBlock = body.code
    ? `<div class="code-panel">
        <header>
          <span>${esc(body.code.label)} · ${esc(body.code.language)}</span>
          <button class="btn btn-sm" type="button" data-copy>Copy</button>
        </header>
        <pre><code>${esc(body.code.source)}</code></pre>
      </div>`
    : "";

  const diagram = body.diagram
    ? `<div class="diagram">${diagramSvg(body.diagram)}</div>`
    : "";

  const objectives = `<div class="objectives"><h3>Objectives</h3><ul>${body.objectives
    .map((o) => `<li>${esc(o)}</li>`)
    .join("")}</ul></div>`;

  const htmlBody = window.marked?.parse
    ? window.marked.parse(body.body_md || "")
    : `<pre>${esc(body.body_md || "")}</pre>`;

  view.innerHTML = `
    <div class="lesson-meta">
      <span class="crumb">${esc(body.module_stage || "")} · ${esc(body.module_title)}</span>
      <span class="pill">${esc(body.duration)}</span>
      ${sandboxBadge}
    </div>
    <h2 class="lesson-title">${esc(body.title)}</h2>
    ${sample}
    ${objectives}
    <div class="prose">${htmlBody}</div>
    ${diagram}
    ${codeBlock}
    ${renderQuiz(body.quiz)}
  `;

  view.querySelector("[data-copy]")?.addEventListener("click", async (e) => {
    await navigator.clipboard.writeText(body.code?.source || "");
    e.currentTarget.textContent = "Copied";
    setTimeout(() => (e.currentTarget.textContent = "Copy"), 1200);
  });

  $("#checkQuiz")?.addEventListener("click", () => {
    view.querySelectorAll(".quiz-item").forEach((item) => {
      const answer = Number(item.dataset.answer);
      const selected = item.querySelector("input:checked");
      const fb = item.querySelector("[data-fb]");
      if (!selected) {
        fb.className = "quiz-feedback bad";
        fb.textContent = "Pick an option.";
        return;
      }
      const correct = Number(selected.value) === answer;
      fb.className = `quiz-feedback ${correct ? "ok" : "bad"}`;
      fb.textContent = correct
        ? `Correct. ${item.dataset.explain}`
        : `Not quite. ${item.dataset.explain}`;
    });
  });

  renderSandbox(body.sandbox);
  view.scrollIntoView({ behavior: "smooth", block: "start" });
}

function responseBox(status, body) {
  const cls = status >= 200 && status < 300 ? "status-ok" : "status-err";
  const pretty = typeof body === "string" ? body : JSON.stringify(body, null, 2);
  return `<div class="response">
    <header><span class="${cls}">HTTP ${status}</span><span>/api/sandbox</span></header>
    <pre>${esc(pretty)}</pre>
  </div>`;
}

function timelineBox(steps) {
  if (!steps?.length) return "";
  return `<div class="timeline">${steps
    .map((s) => {
      const label = s.stage ? `${s.stage} · ${s.layer}` : s.layer;
      return `<div class="timeline-step">
        <strong>${esc(label)}</strong>
        <span>${esc(s.message || s.detail || "")}</span>
      </div>`;
    })
    .join("")}</div>`;
}

function sandboxShell(title, hint, controlsHtml) {
  return `
    <div>
      <strong style="font-size:0.9rem">${esc(title)}</strong>
      <p style="margin:0.25rem 0 0.75rem;color:var(--muted);font-size:0.78rem">${esc(hint)}</p>
      ${controlsHtml}
      <div id="sandboxOut" style="margin-top:0.75rem"></div>
    </div>`;
}

function setOut(html) {
  const el = $("#sandboxOut");
  if (el) el.innerHTML = html;
}

async function run(path, options) {
  const result = await api(path, options);
  let extra = "";
  if (result.body?.path) extra = timelineBox(result.body.path.map((p) => ({
    stage: "ZERO",
    layer: p.name,
    detail: p.detail,
  })));
  if (result.body?.narration) {
    extra = timelineBox(result.body.narration.map((n) => ({ layer: "waiter", detail: n })));
  }
  if (result.body?.timeline) extra = timelineBox(result.body.timeline);
  setOut(extra + responseBox(result.status, result.body));
  return result;
}

function renderSandbox(sandboxId) {
  const body = $("#sandboxBody");
  if (!sandboxId) {
    body.innerHTML = `<div class="sandbox-empty">This lesson is read-only. Open its HTML sample or pick a lab lesson.</div>`;
    return;
  }

  const demos = {
    "client-sim": () => {
      body.innerHTML = sandboxShell(
        "You are the client",
        "Click once. Your browser asks the server — that ask is a client request.",
        `<button class="btn btn-accent btn-sm" id="sbSend" type="button">Send my ask</button>`
      );
      $("#sbSend").onclick = () => run("/api/sandbox/client-sim");
    },
    "network-trace": () => {
      body.innerHTML = sandboxShell(
        "How the ask travels",
        "Catch phrase: Name → Number → Door → Message.",
        `<div class="field"><label>host</label><input id="sbHost" value="127.0.0.1" /></div>
         <div class="field"><label>port</label><input id="sbPort" value="8001" /></div>
         <button class="btn btn-accent btn-sm" id="sbSend" type="button">Show path</button>`
      );
      $("#sbSend").onclick = () =>
        run(
          `/api/sandbox/network-trace?host=${encodeURIComponent($("#sbHost").value)}&port=${encodeURIComponent($("#sbPort").value)}`
        );
    },
    "http-cycle": () => {
      body.innerHTML = sandboxShell(
        "Ask and answer",
        "GET = read · POST = create · PUT = change · DELETE = remove.",
        `<div class="field"><label>method</label>
          <select id="sbMethod"><option>GET</option><option>POST</option><option>PUT</option><option>DELETE</option></select>
         </div>
         <button class="btn btn-accent btn-sm" id="sbSend" type="button">Send ask</button>`
      );
      $("#sbSend").onclick = () => {
        const method = $("#sbMethod").value;
        run(`/api/sandbox/http-cycle?method=${method}`, {
          method: method === "GET" || method === "DELETE" ? method : "POST",
          body: method === "GET" || method === "DELETE" ? undefined : "{}",
        });
      };
    },
    "api-waiter": () => {
      body.innerHTML = sandboxShell(
        "Call the waiter",
        "You order → waiter checks → kitchen works → JSON plate comes back.",
        `<div class="field"><label>dish name</label><input id="sbTitle" value="Margherita" /></div>
         <button class="btn btn-accent btn-sm" id="sbSend" type="button">Place order</button>`
      );
      $("#sbSend").onclick = () =>
        run("/api/sandbox/api-waiter", {
          method: "POST",
          body: JSON.stringify({ title: $("#sbTitle").value, body: "from lab" }),
        });
    },
    "engine-echo": () => {
      body.innerHTML = sandboxShell(
        "Meet the brain",
        "Login checks + rules + storage door live here.",
        `<button class="btn btn-accent btn-sm" id="sbSend" type="button">Peek inside</button>`
      );
      $("#sbSend").onclick = () =>
        run("/api/sandbox/engine-echo", {
          method: "POST",
          body: JSON.stringify({ message: "spin the gears" }),
        });
    },
    "auth-demo": () => {
      body.innerHTML = sandboxShell(
        "Who are you?",
        "Try student-token, then admin-token. Only admin passes the admin door.",
        `<div class="field"><label>token</label>
          <select id="sbToken">
            <option value="student-token">student-token</option>
            <option value="admin-token">admin-token</option>
            <option value="">(none)</option>
          </select></div>
         <div class="row-actions">
           <button class="btn btn-accent btn-sm" id="sbMe" type="button">Who am I?</button>
           <button class="btn btn-sm" id="sbAdmin" type="button">Admin only</button>
         </div>`
      );
      const headers = () => {
        const t = $("#sbToken").value;
        return t ? { Authorization: `Bearer ${t}` } : {};
      };
      $("#sbMe").onclick = () => run("/api/sandbox/auth/me", { headers: headers() });
      $("#sbAdmin").onclick = () => run("/api/sandbox/auth/admin", { headers: headers() });
    },
    "business-logic": () => {
      body.innerHTML = sandboxShell(
        "Is there stock?",
        "qty 1 should work. qty 99 should fail (409).",
        `<div class="field"><label>sku</label><input id="sbSku" value="KB-01" /></div>
         <div class="field"><label>qty</label><input id="sbQty" type="number" value="1" min="1" /></div>
         <button class="btn btn-accent btn-sm" id="sbSend" type="button">Checkout</button>`
      );
      $("#sbSend").onclick = () =>
        run("/api/sandbox/business/checkout", {
          method: "POST",
          body: JSON.stringify({
            sku: $("#sbSku").value,
            qty: Number($("#sbQty").value),
          }),
        });
    },
    "vault-crud": () => {
      body.innerHTML = sandboxShell(
        "Save into the vault",
        "Save a note, then list it. Real apps use a database instead of memory.",
        `<div class="field"><label>title</label><input id="sbTitle" value="My note" /></div>
         <div class="row-actions">
           <button class="btn btn-accent btn-sm" id="sbSave" type="button">Save</button>
           <button class="btn btn-sm" id="sbList" type="button">Show all</button>
         </div>`
      );
      $("#sbSave").onclick = () =>
        run("/api/sandbox/vault/notes", {
          method: "POST",
          body: JSON.stringify({ title: $("#sbTitle").value, body: "vault" }),
        });
      $("#sbList").onclick = () => run("/api/sandbox/vault/notes");
    },
    "schema-lab": () => {
      body.innerHTML = sandboxShell(
        "Check the shape",
        "Like a form: sku + qty must look right. Then see SQL vs NoSQL views.",
        `<div class="field"><label>JSON</label>
          <textarea id="sbJson">{"sku":"KB-01","qty":2,"note":"optional"}</textarea></div>
         <button class="btn btn-accent btn-sm" id="sbSend" type="button">Check shape</button>`
      );
      $("#sbSend").onclick = async () => {
        try {
          const payload = JSON.parse($("#sbJson").value);
          await run("/api/sandbox/schema-lab", {
            method: "POST",
            body: JSON.stringify(payload),
          });
        } catch (e) {
          setOut(responseBox(0, String(e)));
        }
      };
    },
    "health-probe": () => {
      body.innerHTML = sandboxShell(
        "Are you alive?",
        "Cloud systems ask this so they know where to send traffic.",
        `<div class="row-actions">
           <button class="btn btn-accent btn-sm" id="sbShallow" type="button">Quick check</button>
           <button class="btn btn-sm" id="sbDeep" type="button">Deeper check</button>
         </div>`
      );
      $("#sbShallow").onclick = () => run("/api/sandbox/health");
      $("#sbDeep").onclick = () => run("/api/sandbox/health?deep=true");
    },
    "capstone-echo": () => {
      body.innerHTML = sandboxShell(
        "Whole story in one click",
        "Watch Zero → HTTP → Engine → Vault → Hero in order.",
        `<div class="field"><label>title</label><input id="sbTitle" value="Ship it" /></div>
         <button class="btn btn-accent btn-sm" id="sbSend" type="button">Play the path</button>`
      );
      $("#sbSend").onclick = () =>
        run("/api/sandbox/capstone", {
          method: "POST",
          body: JSON.stringify({ title: $("#sbTitle").value, body: "hero" }),
        });
    },
  };

  const fn = demos[sandboxId];
  if (!fn) {
    body.innerHTML = `<div class="sandbox-empty">Unknown sandbox: ${esc(sandboxId)}</div>`;
    return;
  }
  fn();
}

async function init() {
  const health = await api("/health");
  const pill = $("#healthPill");
  if (health.ok) {
    pill.textContent = "sandbox online";
    pill.style.color = "var(--ok)";
  } else {
    pill.textContent = "offline";
    pill.style.color = "var(--danger)";
  }

  const [mods, road] = await Promise.all([
    api("/api/course/modules"),
    api("/api/course/roadmap"),
  ]);
  if (!mods.ok) {
    $("#moduleNav").innerHTML = `<p style="color:var(--danger);padding:0.5rem">Failed to load curriculum</p>`;
    return;
  }
  state.modules = mods.body.modules;
  state.roadmap = road.ok ? road.body : { stages: [] };
  state.openModuleId = state.modules[0]?.id || null;
  renderNav();
  renderRoadmapChrome();

  $("#startBtn")?.addEventListener("click", () => {
    const first = state.modules[0]?.lessons[0]?.id;
    if (first) loadLesson(first);
  });

  $("#resetSandbox")?.addEventListener("click", async () => {
    await api("/api/sandbox/reset", { method: "POST" });
    pill.textContent = "store reset";
    setTimeout(() => {
      if (pill.textContent === "store reset") pill.textContent = "sandbox online";
    }, 1200);
  });

  $("#toggleSide")?.addEventListener("click", () => {
    $("#sidebar").classList.toggle("collapsed");
  });
  $("#toggleSandbox")?.addEventListener("click", () => {
    $("#sandboxPane").classList.toggle("collapsed");
  });
}

init();
