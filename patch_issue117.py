import re, shutil

shutil.copyfile("index.html", "index.html.bak_before_117_patch")
html = open("index.html", encoding="utf-8-sig").read()

# 1. Replace top body layout (topbar + side stall scenery) & streamline homeOverlay
old_body_head = """<body>
  <div id="topbar">
    <div id="title">Chai &amp; Chakkar</div>
    <div class="pills">
      <div class="pill" id="scorePill" title="Score (level)">0</div>
      <div class="pill" id="chakkarPill">🔔 12</div><div class="pill" id="chaiPill" title="Drops until Cutting Chai Wildcard">☕ 12</div>
      <div class="pill" id="nextPill">Next: <canvas id="nextMini" width="20" height="20"></canvas></div>
    </div>
    <span id="bestHudPill" title="All-Time Personal Best">👑 0</span><span id="chakkarHudPill" title="Drops until next Chakkar tilt">🔔 12</span><span id="comboPill">🔥 x2</span><span id="pingHudPill" style="display:none" title="2-player ping: round trip to your rival through the relay" role="button" aria-label="2-player ping, tap to refresh"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M0.8 8.2h4.6l-.5 3.9a.9.9 0 0 1-.9.8H2.2a.9.9 0 0 1-.9-.8z" fill="#d97706" stroke="#fde68a" stroke-width=".7"/><circle id="pingDot" cx="3.1" cy="5.4" r="1.4" fill="#fde68a"/><rect id="pingBar1" x="6.4" y="9" width="2" height="4" rx=".5" fill="#fde68a" opacity=".25"/><rect id="pingBar2" x="9" y="6" width="2" height="7" rx=".5" fill="#fde68a" opacity=".25"/><rect id="pingBar3" x="11.6" y="2.6" width="2" height="10.4" rx=".5" fill="#fde68a" opacity=".25"/></svg><span id="pingMsText">-- ms</span></span><button class="pill-btn" id="hudMuteBtn" title="Toggle Sound & Haptics" aria-label="Toggle Sound">🔊</button><button id="menuBtn">☰ Menu</button>
  </div>"""

new_body_head = """<body>
  <div id="stallLights" aria-hidden="true"></div>
  <div id="stallCounter" aria-hidden="true"></div>
  <div id="topbar">
    <div class="hudScoreBox">
      <div id="scorePill" title="Score (level)">0</div>
      <div class="hudSubRow">
        <span id="bestHudPill" title="All-Time Personal Best">👑 0</span>
        <span id="comboPill">🔥 x2</span>
        <span id="pingHudPill" style="display:none" title="2-player ping" role="button"><svg width="12" height="12" viewBox="0 0 14 14" aria-hidden="true"><path d="M0.8 8.2h4.6l-.5 3.9a.9.9 0 0 1-.9.8H2.2a.9.9 0 0 1-.9-.8z" fill="#d97706" stroke="#fde68a" stroke-width=".7"/><circle id="pingDot" cx="3.1" cy="5.4" r="1.4" fill="#fde68a"/><rect id="pingBar1" x="6.4" y="9" width="2" height="4" rx=".5" fill="#fde68a" opacity=".25"/><rect id="pingBar2" x="9" y="6" width="2" height="7" rx=".5" fill="#fde68a" opacity=".25"/><rect id="pingBar3" x="11.6" y="2.6" width="2" height="10.4" rx=".5" fill="#fde68a" opacity=".25"/></svg><span id="pingMsText">-- ms</span></span>
      </div>
    </div>
    <div class="katoriNext" id="nextPill" title="Next Snack">
      <span class="nextLbl">NEXT</span>
      <canvas id="nextMini" width="26" height="26"></canvas>
    </div>
    <div class="hudHiddenPills" style="display:none;">
      <div class="pill" id="chakkarPill">🔔 12</div>
      <div class="pill" id="chaiPill">☕ 12</div>
      <span id="chakkarHudPill">🔔 12</span>
      <button class="pill-btn" id="hudMuteBtn">🔊</button>
    </div>
    <button id="menuBtn" aria-label="Menu">☰</button>
  </div>"""

assert old_body_head in html, "old_body_head not found"
html = html.replace(old_body_head, new_body_head, 1)

# 2. Add desktop chai-stall side props inside canvasWrap & simplify homeOverlay
old_home = """  <div id="canvasWrap">
    <div id="toast"></div>
    <div id="peerBadge">2P: 0</div>
    <div id="stageBar"></div>
    <canvas id="game" width="400" height="600"></canvas>
    <div id="homeOverlay">
      <div class="homeTitle">☕ Chai &amp; Chakkar</div>
      <div class="homeGoal">🎯 Goal: merge snacks all the way up to 👑 <b id="homeTopName">Royal Veg Thali</b>. Keep the pile below the dashed line.</div>
      <canvas id="howClip" width="240" height="200"></canvas>
      <div class="howSteps">
        👆 Move to aim, tap to drop.<br>
        🟰 Two of the same snack merge into a bigger one.<br>
        🔔 Every 12 drops the dabba tilts.<br>
        ☕ Every 12th drop is a Cutting Chai: 2x on any snack.<br>
        ⏳ Stall too long and the steam lid drops 1%/sec — chain combos or score bonus points to clear it!<br>
        🌀 More twists in Menu → Twists.
      </div>
      <div class="homeBtns">
        <button class="btn" id="homeContinueBtn" style="display:none;">▶️ Continue</button>
        <button class="btn" id="homePlayBtn">▶️ Play</button>
        <button class="btn sec" id="homeStageBtn">🎯 Stages</button>
      </div>
    </div>"""

new_home = """  <div id="stageScene">
    <aside class="stallProp stallLeft" aria-hidden="true">
      <svg viewBox="0 0 180 340" width="180" height="340">
        <ellipse cx="90" cy="312" rx="74" ry="12" fill="rgba(0,0,0,0.35)"/>
        <!-- Brass Chai Kettle -->
        <path d="M52 215 C38 215 34 285 52 298 L128 298 C146 285 142 215 128 215 Z" fill="#d97706" stroke="#fde68a" stroke-width="3"/>
        <ellipse cx="90" cy="215" rx="38" ry="9" fill="#f59e0b" stroke="#fde68a" stroke-width="2.5"/>
        <circle cx="90" cy="204" r="7" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
        <path d="M134 258 Q166 244 162 216 Q158 206 148 214 Q150 232 132 242" fill="#d97706" stroke="#fde68a" stroke-width="2.5"/>
        <path d="M56 212 Q90 165 124 212" fill="none" stroke="#fef3c7" stroke-width="5" stroke-linecap="round"/>
        <path class="steamWisp" d="M155 198 Q144 176 158 156 Q168 138 152 118" fill="none" stroke="rgba(255,251,235,0.65)" stroke-width="3.5" stroke-linecap="round"/>
        <path class="steamWisp d2" d="M166 194 Q176 172 162 150 Q152 132 166 112" fill="none" stroke="rgba(255,251,235,0.45)" stroke-width="2.5" stroke-linecap="round"/>
        <!-- Cutting Chai Glass -->
        <path d="M22 262 L44 262 L40 302 L26 302 Z" fill="rgba(255,255,255,0.28)" stroke="#fef3c7" stroke-width="2"/>
        <path d="M24 274 L42 274 L40 301 L26 301 Z" fill="#b45309"/>
      </svg>
      <div class="stallSign">☕ TAPRI SPECIAL</div>
    </aside>
    <div id="canvasWrap">
    <div id="toast"></div>
    <div id="peerBadge">2P: 0</div>
    <div id="stageBar"></div>
    <canvas id="game" width="400" height="600"></canvas>
    <div id="homeOverlay">
      <div class="homeBadge">☕ TAPRI PHYSICS MERGE</div>
      <div class="homeTitle">Chai &amp; Chakkar</div>
      <div class="homeGoal">Merge snacks up to 👑 <b id="homeTopName">Royal Veg Thali</b>!</div>
      <canvas id="howClip" width="210" height="170"></canvas>
      <div class="homeBtns">
        <button class="btn bigPlay" id="homePlayBtn">▶ PLAY</button>
        <div class="homeSubBtns">
          <button class="btn sec" id="homeContinueBtn" style="display:none;">⏯ Continue</button>
          <button class="btn sec" id="homeStageBtn">🎯 Stages</button>
        </div>
      </div>
    </div>"""

assert old_home in html, "old_home not found"
html = html.replace(old_home, new_home, 1)

# Close #stageScene right after #canvasWrap closes (before #modalBackdrop)
old_wrap_end = """      </div>
    </div>
  </div>

  <div id="modalBackdrop">"""
new_wrap_end = """      </div>
    </div>
  </div>
    <aside class="stallProp stallRight" aria-hidden="true">
      <svg viewBox="0 0 180 340" width="180" height="340">
        <ellipse cx="90" cy="312" rx="72" ry="12" fill="rgba(0,0,0,0.35)"/>
        <!-- Stacked Steel Tiffin Dabba -->
        <rect x="44" y="258" width="92" height="42" rx="8" fill="#cbd5e1" stroke="#f8fafc" stroke-width="2.5"/>
        <rect x="44" y="216" width="92" height="42" rx="8" fill="#e2e8f0" stroke="#f8fafc" stroke-width="2.5"/>
        <rect x="44" y="174" width="92" height="42" rx="8" fill="#cbd5e1" stroke="#f8fafc" stroke-width="2.5"/>
        <path d="M40 174 Q90 162 140 174" fill="none" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/>
        <path d="M38 174 L38 302 M142 174 L142 302" stroke="#94a3b8" stroke-width="4"/>
        <!-- Spice Jar -->
        <rect x="14" y="244" width="26" height="54" rx="6" fill="#f59e0b" stroke="#fef3c7" stroke-width="2"/>
        <rect x="17" y="236" width="20" height="8" rx="3" fill="#dc2626"/>
      </svg>
      <div class="stallSign">🔥 GARAM SNACKS</div>
    </aside>
  </div>

  <div id="modalBackdrop">"""
assert old_wrap_end in html, "old_wrap_end not found"
html = html.replace(old_wrap_end, new_wrap_end, 1)

# 3. Inject vibrant chai-stall CSS theme, string lights, wooden counter, 3-item HUD, and big Play button
stall_css = """
  /* === ISSUE #117 CHAI-STALL SCENE, 3-ITEM HUD & HOME SCREEN === */
  body {
    background:
      radial-gradient(circle at 50% 18%, rgba(251, 191, 36, 0.34) 0%, rgba(217, 119, 6, 0.14) 42%, transparent 72%),
      linear-gradient(180deg, #2b160c 0%, #4a2511 54%, #6b3416 78%, #3d1d0c 100%) !important;
    color: #fffbeb;
  }
  body.night {
    background:
      radial-gradient(circle at 50% 16%, rgba(245, 158, 11, 0.25) 0%, rgba(120, 53, 15, 0.12) 45%, transparent 74%),
      linear-gradient(180deg, #120905 0%, #231209 58%, #361b0d 80%, #1c0d06 100%) !important;
  }
  #stallLights {
    position: fixed; top: 0; left: 0; right: 0; height: 34px; pointer-events: none; z-index: 1;
    background-image:
      radial-gradient(circle at 8% 14px, #fde047 0 5px, rgba(253,224,71,0.28) 6px 14px, transparent 15px),
      radial-gradient(circle at 24% 20px, #fb7185 0 5px, rgba(251,113,133,0.28) 6px 14px, transparent 15px),
      radial-gradient(circle at 42% 13px, #34d399 0 5px, rgba(52,211,153,0.28) 6px 14px, transparent 15px),
      radial-gradient(circle at 58% 20px, #fbbf24 0 5px, rgba(251,191,36,0.28) 6px 14px, transparent 15px),
      radial-gradient(circle at 76% 14px, #60a5fa 0 5px, rgba(96,165,250,0.28) 6px 14px, transparent 15px),
      radial-gradient(circle at 92% 19px, #f472b6 0 5px, rgba(244,114,182,0.28) 6px 14px, transparent 15px);
    background-size: 260px 34px;
    opacity: 0.92;
  }
  #stallCounter {
    position: fixed; left: 0; right: 0; bottom: 0; height: 22vh; pointer-events: none; z-index: 1;
    background:
      repeating-linear-gradient(90deg, rgba(255,255,255,0.03) 0 2px, transparent 2px 38px),
      linear-gradient(180deg, #9a4e21 0%, #7c3a14 14%, #5c280c 100%);
    border-top: 5px solid #d97706;
    box-shadow: 0 -10px 30px rgba(0,0,0,0.45), inset 0 4px 10px rgba(254,243,199,0.25);
  }
  #topbar, #lvBarWrap, #stageScene { position: relative; z-index: 3; }
  #topbar {
    width: min(410px, 94vw) !important;
    display: flex !important; align-items: center !important; justify-content: space-between !important;
    flex-wrap: nowrap !important; padding: 6px 8px !important; gap: 8px !important;
  }
  .hudScoreBox {
    display: flex; flex-direction: column; align-items: flex-start;
    background: rgba(28, 14, 7, 0.78); border: 1.5px solid rgba(251, 191, 36, 0.55);
    border-radius: 14px; padding: 4px 12px; min-width: 112px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.28);
  }
  #scorePill {
    background: transparent !important; border: none !important; box-shadow: none !important;
    padding: 0 !important; color: #fef3c7 !important; font-size: 1.05rem !important; font-weight: 900 !important;
  }
  .hudSubRow { display: flex; align-items: center; gap: 6px; font-size: 0.7rem; font-weight: 800; color: #fcd34d; }
  .katoriNext {
    display: flex; align-items: center; gap: 6px;
    background: linear-gradient(180deg, #f8fafc 0%, #cbd5e1 100%);
    color: #1e293b; border: 2px solid #f59e0b; border-radius: 999px;
    padding: 3px 12px 3px 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.3), inset 0 2px 3px #fff;
  }
  .katoriNext .nextLbl { font-size: 0.66rem; font-weight: 900; letter-spacing: 0.6px; color: #78350f; }
  #menuBtn {
    width: 42px; height: 42px; border-radius: 14px !important; padding: 0 !important;
    font-size: 1.2rem !important; display: flex; align-items: center; justify-content: center;
    background: linear-gradient(180deg, #fbbf24, #d97706) !important; color: #291205 !important;
    border: 2px solid #fef3c7 !important; box-shadow: 0 4px 12px rgba(0,0,0,0.3) !important;
  }
  #lvBarWrap {
    width: min(400px, 94vw) !important; height: 7px !important;
    background: rgba(28, 14, 7, 0.7) !important; border: 1px solid rgba(251,191,36,0.45) !important;
  }
  #stageScene {
    display: flex; align-items: center; justify-content: center; gap: 26px; width: 100%;
  }
  .stallProp {
    display: none; flex-direction: column; align-items: center; justify-content: flex-end;
    width: 185px; height: min(580px, 78dvh); pointer-events: none;
  }
  @media (min-width: 840px) {
    .stallProp { display: flex; }
  }
  .stallSign {
    margin-top: -10px; padding: 5px 12px; border-radius: 8px;
    background: #7c2d12; color: #fef3c7; border: 2px solid #fbbf24;
    font-size: 0.72rem; font-weight: 900; letter-spacing: 0.8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.35);
  }
  @keyframes steamFloat {
    0%, 100% { transform: translateY(0) scaleX(1); opacity: 0.65; }
    50% { transform: translateY(-8px) scaleX(1.08); opacity: 0.3; }
  }
  .steamWisp { animation: steamFloat 2.8s ease-in-out infinite; }
  .steamWisp.d2 { animation-delay: 1.3s; }
  canvas#game {
    box-shadow: 0 18px 40px rgba(0,0,0,0.48), 0 0 0 3px rgba(251,191,36,0.45) !important;
  }
  #homeOverlay {
    background: radial-gradient(circle at 50% 35%, rgba(69, 26, 3, 0.92), rgba(28, 12, 5, 0.96)) !important;
    backdrop-filter: blur(4px); border-radius: 18px; padding: 18px 16px !important;
    justify-content: center !important; gap: 10px !important;
  }
  .homeBadge {
    background: rgba(245, 158, 11, 0.22); border: 1px solid #fbbf24; color: #fde68a;
    padding: 3px 10px; border-radius: 999px; font-size: 0.68rem; font-weight: 900; letter-spacing: 0.8px;
  }
  .homeTitle {
    font-size: 1.75rem !important; font-weight: 900 !important; color: #fef3c7 !important;
    text-shadow: 0 3px 10px rgba(245, 158, 11, 0.55);
  }
  .homeGoal {
    font-size: 0.88rem !important; color: #fde68a !important; max-width: 290px; line-height: 1.35;
  }
  .homeBtns {
    display: flex !important; flex-direction: column !important; align-items: center !important;
    gap: 8px !important; width: 100% !important; margin-top: 4px !important;
  }
  .btn.bigPlay {
    width: 82%; padding: 14px 20px !important; font-size: 1.18rem !important; font-weight: 900 !important;
    border-radius: 16px !important; letter-spacing: 0.6px;
    background: linear-gradient(180deg, #34d399 0%, #059669 100%) !important;
    color: #fff !important; border: 2px solid #a7f3d0 !important;
    box-shadow: 0 8px 20px rgba(5, 150, 105, 0.45) !important;
  }
  .homeSubBtns { display: flex; gap: 8px; justify-content: center; width: 82%; }
  .homeSubBtns .btn { flex: 1; background: rgba(254, 243, 199, 0.14) !important; color: #fef3c7 !important; border-color: rgba(251, 191, 36, 0.45) !important; }
"""
assert "</style>" in html
html = html.replace("</style>", stall_css + "\n  </style>", 1)

# 4. Bright, distinct colors per snack tier in PACKS.veg
old_veg_items = """      items: [
        { art: "elaichi", icon: "🌿", label: "Elaichi", color: "#365314", r: 15 },
        { art: "rasgulla", icon: "⚪", label: "Rasgulla", color: "#92400e", r: 20 },
        { art: "kulfi", icon: "🍡", label: "Kulfi Stick", color: "#b45309", r: 25 },
        { art: "panipuri", icon: "🥟", label: "Pani Puri", color: "#78350f", r: 31 },
        { art: "samosa", icon: "🔺", label: "Samosa", color: "#9a3412", r: 37 },
        { art: "coffee", icon: "🧋", label: "Cold Coffee", color: "#451a03", r: 44 },
        { art: "lassi", icon: "🥭", label: "Mango Lassi", color: "#854d0e", r: 51 },
        { art: "vadapav", icon: "🍔", label: "Vada Pav", color: "#991b1b", r: 59 },
        { art: "jalebi", icon: "🥨", label: "Jalebi Coil", color: "#7c2d12", r: 67 },
        { art: "chai", icon: "☕", label: "Masala Chai", color: "#431407", r: 76 },
        { art: "sundae", icon: "🍨", label: "Ice Sundae", color: "#831843", r: 85 },
        { art: "paneer", icon: "🧀", label: "Paneer Tikka", color: "#881337", r: 95 },
        { art: "dosa", icon: "🌮", label: "Masala Dosa", color: "#713f12", r: 106 },
        { art: "thali", icon: "👑", label: "Royal Veg Thali", color: "#4c1d95", r: 118 }
      ]"""

new_veg_items = """      items: [
        { art: "elaichi", icon: "🌿", label: "Elaichi", color: "#16a34a", r: 15 },
        { art: "rasgulla", icon: "⚪", label: "Rasgulla", color: "#0284c7", r: 20 },
        { art: "kulfi", icon: "🍡", label: "Kulfi Stick", color: "#db2777", r: 25 },
        { art: "panipuri", icon: "🥟", label: "Pani Puri", color: "#0d9488", r: 31 },
        { art: "samosa", icon: "🔺", label: "Samosa", color: "#ea580c", r: 37 },
        { art: "coffee", icon: "🧋", label: "Cold Coffee", color: "#7c3aed", r: 44 },
        { art: "lassi", icon: "🥭", label: "Mango Lassi", color: "#eab308", r: 51 },
        { art: "vadapav", icon: "🍔", label: "Vada Pav", color: "#e11d48", r: 59 },
        { art: "jalebi", icon: "🥨", label: "Jalebi Coil", color: "#f97316", r: 67 },
        { art: "chai", icon: "☕", label: "Masala Chai", color: "#d97706", r: 76 },
        { art: "sundae", icon: "🍨", label: "Ice Sundae", color: "#c026d3", r: 85 },
        { art: "paneer", icon: "🧀", label: "Paneer Tikka", color: "#dc2626", r: 95 },
        { art: "dosa", icon: "🌮", label: "Masala Dosa", color: "#65a30d", r: 106 },
        { art: "thali", icon: "👑", label: "Royal Veg Thali", color: "#4f46e5", r: 118 }
      ]"""

assert old_veg_items in html, "old_veg_items not found"
html = html.replace(old_veg_items, new_veg_items, 1)

# 5. Add soft kettle-sizzle sound layer to playTablaMerge
old_tabla_end = """    // Bright harmonic chime + combo sparkle
    tone(root, 0.16, "triangle", 0.13, 0);
    if (streak >= 2) tone(root * 1.25, 0.18, "sine", 0.10, 0.045);
    if (streak >= 3) tone(root * 1.5, 0.22, "triangle", 0.11, 0.09);
  }"""

new_tabla_end = """    // Bright harmonic chime + combo sparkle + soft kettle sizzle
    tone(root, 0.16, "triangle", 0.13, 0);
    if (streak >= 2) tone(root * 1.25, 0.18, "sine", 0.10, 0.045);
    if (streak >= 3) tone(root * 1.5, 0.22, "triangle", 0.11, 0.09);
    try {
      const dur = 0.14, sr = ac.sampleRate, buf = ac.createBuffer(1, sr * dur, sr), d = buf.getChannelData(0);
      for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / (sr * 0.045));
      const src = ac.createBufferSource(), flt = ac.createBiquadFilter(), gn = ac.createGain();
      src.buffer = buf; flt.type = "bandpass"; flt.frequency.value = 3400; flt.Q.value = 1.6;
      gn.gain.setValueAtTime(0.08, ac.currentTime); gn.gain.exponentialRampToValueAtTime(0.001, ac.currentTime + dur);
      src.connect(flt); flt.connect(gn); gn.connect(ac.destination); src.start();
    } catch {}
  }"""

assert old_tabla_end in html, "old_tabla_end not found"
html = html.replace(old_tabla_end, new_tabla_end, 1)

# 6. Upgrade spawnParticles with steam puffs + glow ring
old_particles = """  function spawnParticles(x, y, color, count = 14) {
    for (let i = 0; i < count; i++) {
      const a = (Math.PI * 2 * i) / count + Math.random() * 0.4;
      const spd = 60 + Math.random() * 140;
      particles.push({ x, y, vx: Math.cos(a) * spd, vy: Math.sin(a) * spd, life: 0.45, color });
    }
  }"""

new_particles = """  function spawnParticles(x, y, color, count = 14) {
    // Expanding tier glow ring
    particles.push({ x, y, vx: 0, vy: 0, life: 0.36, maxLife: 0.36, color, kind: "ring", rad: 12 });
    // Rising warm steam puffs
    for (let s = 0; s < 5; s++) {
      particles.push({
        x: x + (Math.random() - 0.5) * 24, y: y + (Math.random() - 0.5) * 12,
        vx: (Math.random() - 0.5) * 26, vy: -38 - Math.random() * 44,
        life: 0.58, maxLife: 0.58, color: "rgba(255,251,235,0.8)", kind: "steam", rad: 7 + Math.random() * 6
      });
    }
    // Crisp sparks
    for (let i = 0; i < count; i++) {
      const a = (Math.PI * 2 * i) / count + Math.random() * 0.4;
      const spd = 70 + Math.random() * 155;
      particles.push({ x, y, vx: Math.cos(a) * spd, vy: Math.sin(a) * spd, life: 0.48, maxLife: 0.48, color, kind: "spark", rad: 3.5 + Math.random() * 2.5 });
    }
  }"""

assert old_particles in html, "old_particles not found"
html = html.replace(old_particles, new_particles, 1)

# 7. Brushed stainless-steel & brass dabba container, rich particle rendering, squash-and-stretch + cute faces
old_dabba_bg = """    const grad = ctx.createLinearGradient(0, 0, 0, H);
    grad.addColorStop(0, nightMode ? "#2a1f18" : "#fff7e6");
    grad.addColorStop(1, nightMode ? "#1f1611" : "#f3dfb9");
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.roundRect(10, 10, W - 20, H - 20, 18);
    ctx.fill();
    ctx.lineWidth = 6;
    ctx.strokeStyle = nightMode ? "#8c6239" : "#c59249";
    ctx.stroke();"""

new_dabba_bg = """    // Brushed steel tiffin dabba interior with warm lantern depth
    const grad = ctx.createLinearGradient(0, 0, W, H);
    if (nightMode) {
      grad.addColorStop(0, "#1e1b24");
      grad.addColorStop(0.5, "#2b211d");
      grad.addColorStop(1, "#18141c");
    } else {
      grad.addColorStop(0, "#334155");
      grad.addColorStop(0.22, "#475569");
      grad.addColorStop(0.5, "#3b2c24");
      grad.addColorStop(0.85, "#29201c");
      grad.addColorStop(1, "#1e293b");
    }
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.roundRect(10, 10, W - 20, H - 20, 18);
    ctx.fill();
    // Subtle vertical metallic sheen bands inside steel dabba
    const sheen = ctx.createLinearGradient(10, 0, W - 10, 0);
    sheen.addColorStop(0, "rgba(255,255,255,0.08)");
    sheen.addColorStop(0.25, "rgba(255,255,255,0.01)");
    sheen.addColorStop(0.55, "rgba(251,191,36,0.07)");
    sheen.addColorStop(1, "rgba(255,255,255,0.06)");
    ctx.fillStyle = sheen;
    ctx.fill();
    // Outer steel rim + inner brass trim
    ctx.lineWidth = 7;
    ctx.strokeStyle = "#cbd5e1";
    ctx.stroke();
    ctx.lineWidth = 2.5;
    ctx.strokeStyle = "#f59e0b";
    ctx.stroke();"""

assert old_dabba_bg in html, "old_dabba_bg not found"
html = html.replace(old_dabba_bg, new_dabba_bg, 1)

old_bodies_loop = """    for (const b of bodies) {
      if (b.mystery) { drawMysteryBox(ctx, b.x, b.y, b.r); continue; }
      if (masalaGlow) { ctx.save(); ctx.shadowColor = "#dc2626"; ctx.shadowBlur = 12; }
      drawTreat(b.x, b.y, b.r, b.tier === -1 ? CHAI_WILDCARD : tiers[b.tier]);
      if (masalaGlow) ctx.restore();
    }"""

new_bodies_loop = """    for (const b of bodies) {
      if (b.mystery) { drawMysteryBox(ctx, b.x, b.y, b.r); continue; }
      const age = b.age || 0;
      let sx = 1, sy = 1;
      if (age < 0.32) {
        const t = age / 0.32;
        const pop = Math.sin(t * Math.PI * 2.5) * Math.exp(-t * 4.5) * 0.34;
        sx = 1 + pop; sy = 1 - pop * 0.85;
      }
      const falling = (b.vy || 0) > 160;
      if (masalaGlow) { ctx.save(); ctx.shadowColor = "#dc2626"; ctx.shadowBlur = 12; }
      drawTreat(b.x, b.y, b.r, b.tier === -1 ? CHAI_WILDCARD : tiers[b.tier], sx, sy, falling ? "fall" : (age < 0.45 ? "happy" : "idle"));
      if (masalaGlow) ctx.restore();
    }"""

assert old_bodies_loop in html, "old_bodies_loop not found"
html = html.replace(old_bodies_loop, new_bodies_loop, 1)

old_particle_draw = """    for (const p of particles) {
      ctx.globalAlpha = Math.max(0, p.life * 2);
      ctx.fillStyle = p.color;
      ctx.beginPath();
      ctx.arc(p.x, p.y, 4, 0, Math.PI * 2);
      ctx.fill();
    }"""

new_particle_draw = """    for (const p of particles) {
      const ratio = Math.max(0, p.life / (p.maxLife || 0.45));
      ctx.save();
      ctx.globalAlpha = ratio;
      if (p.kind === "ring") {
        ctx.strokeStyle = p.color;
        ctx.lineWidth = 4 * ratio;
        ctx.beginPath();
        ctx.arc(p.x, p.y, (p.rad || 12) + (1 - ratio) * 44, 0, Math.PI * 2);
        ctx.stroke();
      } else if (p.kind === "steam") {
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, (p.rad || 8) * (1.35 - ratio * 0.4), 0, Math.PI * 2);
        ctx.fill();
      } else {
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, (p.rad || 4) * ratio, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.restore();
    }"""

assert old_particle_draw in html, "old_particle_draw not found"
html = html.replace(old_particle_draw, new_particle_draw, 1)

old_draw_treat = """  function drawTreat(x, y, r, tier) {
    ctx.save();
    ctx.translate(x, y);
    ctx.beginPath();
    ctx.arc(0, 0, r, 0, Math.PI * 2);
    ctx.fillStyle = tier.color;
    if (tier.wildcard) { ctx.shadowColor = "#fbbf24"; ctx.shadowBlur = 14; }
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.lineWidth = 2.2;
    ctx.strokeStyle = tier.wildcard ? "#fde68a" : "rgba(255,255,255,0.68)";
    ctx.stroke();
    drawVectorArt(ctx, tier.art, r);
    ctx.restore();
  }"""

new_draw_treat = """  function drawTreat(x, y, r, tier, sx = 1, sy = 1, mood = "idle") {
    ctx.save();
    ctx.translate(x, y);
    ctx.scale(sx, sy);
    // Glossy candy-shaded snack body
    const g = ctx.createRadialGradient(-r * 0.3, -r * 0.35, r * 0.12, 0, 0, r);
    g.addColorStop(0, "#ffffff");
    g.addColorStop(0.22, tier.color);
    g.addColorStop(1, tier.color);
    ctx.beginPath();
    ctx.arc(0, 0, r, 0, Math.PI * 2);
    ctx.fillStyle = g;
    if (tier.wildcard) { ctx.shadowColor = "#fbbf24"; ctx.shadowBlur = 16; }
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.lineWidth = Math.max(2, r * 0.065);
    ctx.strokeStyle = tier.wildcard ? "#fde68a" : "rgba(255,255,255,0.85)";
    ctx.stroke();
    // Larger snack illustration (scaled up ~18% for clear silhouette readability)
    ctx.save();
    ctx.scale(1.16, 1.16);
    drawVectorArt(ctx, tier.art, r);
    ctx.restore();
    // Cute expressive Momo-style kawaii face on snacks r >= 18
    if (r >= 18) {
      const blink = ((Math.floor(performance.now() / 220) + Math.round(r)) % 19) === 0;
      const ey = r * 0.24, ex = r * 0.24, er = Math.max(1.6, r * 0.075);
      ctx.fillStyle = "#1c1008";
      if (blink) {
        ctx.lineWidth = Math.max(1.4, r * 0.05);
        ctx.strokeStyle = "#1c1008";
        ctx.beginPath();
        ctx.moveTo(-ex - er, ey); ctx.lineTo(-ex + er, ey);
        ctx.moveTo(ex - er, ey); ctx.lineTo(ex + er, ey);
        ctx.stroke();
      } else {
        ctx.beginPath(); ctx.arc(-ex, ey, er, 0, Math.PI * 2); ctx.arc(ex, ey, er, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = "#ffffff";
        ctx.beginPath(); ctx.arc(-ex - er * 0.28, ey - er * 0.28, er * 0.36, 0, Math.PI * 2);
        ctx.arc(ex - er * 0.28, ey - er * 0.28, er * 0.36, 0, Math.PI * 2); ctx.fill();
      }
      // Rosy cheeks
      ctx.fillStyle = "rgba(251, 113, 133, 0.55)";
      ctx.beginPath(); ctx.ellipse(-ex * 1.35, ey + er * 1.1, er * 1.1, er * 0.65, 0, 0, Math.PI * 2);
      ctx.ellipse(ex * 1.35, ey + er * 1.1, er * 1.1, er * 0.65, 0, 0, Math.PI * 2); ctx.fill();
      // Mouth
      ctx.strokeStyle = "#1c1008"; ctx.lineWidth = Math.max(1.4, r * 0.05); ctx.lineCap = "round";
      ctx.beginPath();
      if (mood === "fall") {
        ctx.arc(0, ey + er * 1.35, er * 0.85, 0, Math.PI * 2);
      } else if (mood === "happy") {
        ctx.arc(0, ey + er * 0.7, er * 1.25, 0.15 * Math.PI, 0.85 * Math.PI);
      } else {
        ctx.arc(0, ey + er * 0.8, er * 1.0, 0.2 * Math.PI, 0.8 * Math.PI);
      }
      ctx.stroke();
    }
    ctx.restore();
  }"""

assert old_draw_treat in html, "old_draw_treat not found"
html = html.replace(old_draw_treat, new_draw_treat, 1)

# Update nextMini canvas rendering to match 26x26 size
html = html.replace("nextMini.clearRect(0, 0, 20, 20);", "nextMini.clearRect(0, 0, 26, 26);")
html = html.replace("drawMysteryBox(nextMini, 10, 10, 6.2);", "drawMysteryBox(nextMini, 13, 13, 8.5);")
html = html.replace("nextMini.translate(10, 10);", "nextMini.translate(13, 13);")
html = html.replace("nextMini.arc(0, 0, 9, 0, Math.PI * 2);", "nextMini.arc(0, 0, 11.5, 0, Math.PI * 2);")
html = html.replace("drawVectorArt(nextMini, nextInfo.art, 9);", "drawVectorArt(nextMini, nextInfo.art, 12);")

open("index.html", "w", encoding="utf-8").write(html)
print("Successfully patched index.html for Issue #117!")
