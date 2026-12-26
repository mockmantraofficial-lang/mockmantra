import re

s = open("index.html").read()

new_login = """<!-- STUDENT SIGN UP / LOGIN & SCORE HISTORY MODAL -->
  <div id="loginModal" class="modal-bg" onclick="if(event.target===this)closeModals()">
    <div class="modal-box" style="max-width:430px;">
      <div class="modal-head">
        <h3 id="authModalTitle">👤 Student Account</h3>
        <button class="foot-btn" style="padding:4px 9px;" onclick="closeModals()">✕</button>
      </div>
      <div id="authLoggedOutView">
        <div style="display:flex;gap:6px;margin-bottom:10px;">
          <button id="tabSignupBtn" class="foot-btn primary" style="flex:1;padding:7px;" onclick="switchAuthTab('signup')">Sign Up</button>
          <button id="tabLoginBtn" class="foot-btn" style="flex:1;padding:7px;" onclick="switchAuthTab('login')">Login</button>
        </div>
        <div id="signupFields">
          <input type="text" id="stuNameInp" class="inp" placeholder="Full Name (e.g. Parmar Aryan)" />
          <select id="stuTargetInp" class="inp">
            <option value="All">Target Exam: All India Exams</option>
            <option value="DDCET">DDCET (GTU Engineering)</option>
            <option value="GUJCET">GUJCET</option>
            <option value="SSC">SSC CGL / CHSL</option>
            <option value="RRB">RRB NTPC / Group D</option>
            <option value="JEE">JEE Main & Adv</option>
            <option value="GATE">GATE</option>
          </select>
        </div>
        <input type="tel" id="stuMobileInp" class="inp" placeholder="10-Digit Mobile Number" maxlength="10" />
        <input type="password" id="stuPassInp" class="inp" placeholder="Create / Enter Password" />
        <button class="foot-btn primary" style="width:100%;margin-top:12px;" onclick="submitAuth()">Continue →</button>
      </div>
      <div id="authLoggedInView" style="display:none;">
        <div style="background:var(--bg);border:1px solid var(--border);border-radius:12px;padding:12px;">
          <div style="font-size:15px;font-weight:800;" id="profNameDisp"></div>
          <div style="font-size:12px;color:var(--muted);margin-top:2px;" id="profMetaDisp"></div>
          <div style="font-size:12px;font-weight:800;color:var(--primary);margin-top:6px;" id="profPlanDisp"></div>
        </div>
        <div style="font-size:12px;font-weight:800;margin-top:12px;margin-bottom:6px;">📊 Recent Mock Test Scores</div>
        <div id="scoreHistoryList" style="max-height:150px;overflow-y:auto;display:flex;flex-direction:column;gap:6px;font-size:12px;"></div>
        <button class="foot-btn" style="width:100%;margin-top:12px;color:#ef4444;border-color:#ef4444;" onclick="logoutStudent()">Logout</button>
      </div>
    </div>
  </div>

  <!-- HIDDEN ADMIN KEY GENERATOR (?admin=aryan) -->
  <div id="adminModal" class="modal-bg" onclick="if(event.target===this)closeModals()">
    <div class="modal-box" style="max-width:400px;">
      <div class="modal-head">
        <h3>🔐 Admin UTR Key Generator</h3>
        <button class="foot-btn" style="padding:4px 9px;" onclick="closeModals()">✕</button>
      </div>
      <p style="font-size:11px;color:var(--muted);">Generate a unique UTR-locked key for a student who paid via UPI.</p>
      <input type="text" id="admUtr" class="inp" placeholder="Student 12-Digit UPI UTR" maxlength="12" />
      <select id="admPlan" class="inp">
        <option value="trial">Trial Pack (₹25 • 15 Days)</option>
        <option value="monthly">Monthly (₹199 • 30 Days)</option>
        <option value="monthly_pro">Monthly Pro (₹299 • 30 Days)</option>
        <option value="season" selected>Exam Season Pass (₹399 • Till Exam)</option>
      </select>
      <button class="foot-btn primary" style="width:100%;margin-top:10px;" onclick="genAdminKey()">⚡ Generate & Copy Key</button>
      <div id="admKeyOut" style="margin-top:10px;padding:10px;border-radius:10px;background:var(--bg);border:1px dashed var(--primary);text-align:center;font-weight:900;font-size:16px;color:var(--primary);display:none;"></div>
    </div>
  </div>"""

s, n1 = re.subn(r'<div id="loginModal"[\s\S]*?saveProfile\(\)">Save Profile</button>\s*</div>\s*</div>', lambda m: new_login, s, count=1)
assert n1 == 1, f"loginModal match count: {n1}"

new_js = """// UTR-LINKED DYNAMIC KEY ENGINE (Salt: MM@ARYAN26)
    function computeUtrKey(utr, planId) {
      const raw = `${utr.trim()}|${planId}|MM@ARYAN26`;
      let h1 = 0x811c9dc5, h2 = 0x1b873593;
      for (let i = 0; i < raw.length; i++) {
        const c = raw.charCodeAt(i);
        h1 ^= c; h1 = Math.imul(h1, 0x01000193);
        h2 ^= (c + i); h2 = Math.imul(h2, 0x85ebca6b);
      }
      const p1 = (h1 >>> 0).toString(36).toUpperCase().padStart(5, "0").slice(0, 5);
      const p2 = (h2 >>> 0).toString(36).toUpperCase().padStart(4, "0").slice(0, 4);
      const tag = { trial: "T25", monthly: "M199", monthly_pro: "P299", season: "S399" }[planId] || "PRO";
      return `MM-${tag}-${p1}${p2}`;
    }

    function verifyProPayment() {
      const utr = document.getElementById("utrInput").value.trim();
      const key = document.getElementById("keyInput").value.trim().toUpperCase();
      if (!/^\\d{12}$/.test(utr)) {
        alert("Please enter the exact 12-digit UPI UTR number you paid with first!");
        return;
      }
      const planNames = {
        trial: "Trial Pack (15 Days)",
        monthly: "Monthly Plan (30 Days)",
        monthly_pro: "Monthly Pro (30 Days)",
        season: "Exam Season Pass (Till Exam & ACPC)"
      };
      let matchedPlan = null;
      for (const pid of Object.keys(planNames)) {
        if (key === computeUtrKey(utr, pid)) {
          matchedPlan = planNames[pid];
          break;
        }
      }
      if (matchedPlan) {
        state.isPro = true;
        localStorage.setItem("mm_pro", "true");
        localStorage.setItem("mm_plan", matchedPlan);
        localStorage.setItem("mm_utr", utr);
        syncCurrentUser();
        updateProUI();
        closeModals();
        renderHome();
        alert("🎉 Verified & Activated: " + matchedPlan + "! Tied to UTR: " + utr);
      } else {
        alert("❌ Invalid Key for UTR " + utr + "! Make sure you entered the exact UTR and the key received on WhatsApp.");
      }
    }

    function genAdminKey() {
      const utr = document.getElementById("admUtr").value.trim();
      const pid = document.getElementById("admPlan").value;
      if (!/^\\d{12}$/.test(utr)) { alert("Enter valid 12-digit UTR!"); return; }
      const k = computeUtrKey(utr, pid);
      const out = document.getElementById("admKeyOut");
      out.style.display = "block";
      out.textContent = k;
      if (navigator.clipboard) navigator.clipboard.writeText(k);
      alert("✅ Key Generated & Copied: " + k);
    }

    let authMode = "signup";
    function switchAuthTab(mode) {
      authMode = mode;
      document.getElementById("signupFields").style.display = mode === "signup" ? "block" : "none";
      document.getElementById("tabSignupBtn").classList.toggle("primary", mode === "signup");
      document.getElementById("tabLoginBtn").classList.toggle("primary", mode === "login");
    }

    function getUsersDB() {
      try { return JSON.parse(localStorage.getItem("mm_users") || "{}"); } catch { return {}; }
    }
    function saveUsersDB(db) { localStorage.setItem("mm_users", JSON.stringify(db)); }

    function syncCurrentUser() {
      const mob = localStorage.getItem("mm_active_mob");
      if (!mob) return;
      const db = getUsersDB();
      if (db[mob]) {
        db[mob].isPro = state.isPro;
        db[mob].plan = localStorage.getItem("mm_plan") || "Free (5 Mocks)";
        saveUsersDB(db);
      }
    }

    function submitAuth() {
      const mob = document.getElementById("stuMobileInp").value.trim();
      const pass = document.getElementById("stuPassInp").value.trim();
      if (!/^\\d{10}$/.test(mob)) { alert("Enter valid 10-digit mobile number."); return; }
      if (pass.length < 4) { alert("Password must be at least 4 characters."); return; }
      const db = getUsersDB();

      if (authMode === "signup") {
        const name = document.getElementById("stuNameInp").value.trim();
        const target = document.getElementById("stuTargetInp").value;
        if (!name) { alert("Enter your full name."); return; }
        db[mob] = { name, mob, pass, target, isPro: state.isPro, plan: localStorage.getItem("mm_plan") || "Free (5 Mocks)", scores: [] };
        saveUsersDB(db);
        loginSuccess(db[mob]);
      } else {
        if (!db[mob] || db[mob].pass !== pass) {
          alert("Account not found or wrong password. Tap Sign Up to create an account.");
          return;
        }
        loginSuccess(db[mob]);
      }
    }

    function loginSuccess(u) {
      localStorage.setItem("mm_active_mob", u.mob);
      state.userName = u.name;
      state.targetExam = u.target || "All";
      state.isPro = !!u.isPro;
      localStorage.setItem("mm_name", state.userName);
      localStorage.setItem("mm_target", state.targetExam);
      localStorage.setItem("mm_pro", state.isPro ? "true" : "false");
      if (u.plan) localStorage.setItem("mm_plan", u.plan);
      updateProUI();
      closeModals();
      renderHome();
      alert("👋 Welcome, " + u.name + "!");
    }

    function logoutStudent() {
      localStorage.removeItem("mm_active_mob");
      localStorage.removeItem("mm_pro");
      localStorage.removeItem("mm_plan");
      localStorage.removeItem("mm_name");
      state.isPro = false;
      state.userName = "Student Guest";
      updateProUI();
      closeModals();
      renderHome();
    }

    const _origOpenLogin = openLoginModal;
    openLoginModal = function() {
      const mob = localStorage.getItem("mm_active_mob");
      const db = getUsersDB();
      if (mob && db[mob]) {
        const u = db[mob];
        document.getElementById("authLoggedOutView").style.display = "none";
        document.getElementById("authLoggedInView").style.display = "block";
        document.getElementById("profNameDisp").textContent = u.name;
        document.getElementById("profMetaDisp").textContent = `📱 +91 ${u.mob} • Target: ${u.target}`;
        document.getElementById("profPlanDisp").textContent = "Plan: " + (u.isPro ? "✅ " + (u.plan || "Pro Active") : "🆓 Free (First 5 Mocks)");
        const scList = document.getElementById("scoreHistoryList");
        scList
cat << 'EOF' > p1.py
import re
s = open("index.html").read()
m = """<!-- STUDENT SIGN UP / LOGIN & SCORE HISTORY MODAL -->
  <div id="loginModal" class="modal-bg" onclick="if(event.target===this)closeModals()">
    <div class="modal-box" style="max-width:430px;">
      <div class="modal-head">
        <h3 id="authModalTitle">👤 Student Account</h3>
        <button class="foot-btn" style="padding:4px 9px;" onclick="closeModals()">✕</button>
      </div>
      <div id="authLoggedOutView">
        <div style="display:flex;gap:6px;margin-bottom:10px;">
          <button id="tabSignupBtn" class="foot-btn primary" style="flex:1;padding:7px;" onclick="switchAuthTab('signup')">Sign Up</button>
          <button id="tabLoginBtn" class="foot-btn" style="flex:1;padding:7px;" onclick="switchAuthTab('login')">Login</button>
        </div>
        <div id="signupFields">
          <input type="text" id="stuNameInp" class="inp" placeholder="Full Name (e.g. Parmar Aryan)" />
          <select id="stuTargetInp" class="inp">
            <option value="All">Target Exam: All India Exams</option>
            <option value="DDCET">DDCET (GTU Engineering)</option>
            <option value="GUJCET">GUJCET</option>
            <option value="SSC">SSC CGL / CHSL</option>
            <option value="RRB">RRB NTPC / Group D</option>
            <option value="JEE">JEE Main & Adv</option>
            <option value="GATE">GATE</option>
          </select>
        </div>
        <input type="tel" id="stuMobileInp" class="inp" placeholder="10-Digit Mobile Number" maxlength="10" />
        <input type="password" id="stuPassInp" class="inp" placeholder="Create / Enter Password" />
        <button class="foot-btn primary" style="width:100%;margin-top:12px;" onclick="submitAuth()">Continue →</button>
      </div>
      <div id="authLoggedInView" style="display:none;">
        <div style="background:var(--bg);border:1px solid var(--border);border-radius:12px;padding:12px;">
          <div style="font-size:15px;font-weight:800;" id="profNameDisp"></div>
          <div style="font-size:12px;color:var(--muted);margin-top:2px;" id="profMetaDisp"></div>
          <div style="font-size:12px;font-weight:800;color:var(--primary);margin-top:6px;" id="profPlanDisp"></div>
        </div>
        <div style="font-size:12px;font-weight:800;margin-top:12px;margin-bottom:6px;">📊 Recent Mock Test Scores</div>
        <div id="scoreHistoryList" style="max-height:150px;overflow-y:auto;display:flex;flex-direction:column;gap:6px;font-size:12px;"></div>
        <button class="foot-btn" style="width:100%;margin-top:12px;color:#ef4444;border-color:#ef4444;" onclick="logoutStudent()">Logout</button>
      </div>
    </div>
  </div>
  <!-- HIDDEN ADMIN KEY GENERATOR (?admin=aryan) -->
  <div id="adminModal" class="modal-bg" onclick="if(event.target===this)closeModals()">
    <div class="modal-box" style="max-width:400px;">
      <div class="modal-head">
        <h3>🔐 Admin UTR Key Generator</h3>
        <button class="foot-btn" style="padding:4px 9px;" onclick="closeModals()">✕</button>
      </div>
      <p style="font-size:11px;color:var(--muted);">Generate a unique UTR-locked key for a student who paid via UPI.</p>
      <input type="text" id="admUtr" class="inp" placeholder="Student 12-Digit UPI UTR" maxlength="12" />
      <select id="admPlan" class="inp">
        <option value="trial">Trial Pack (₹25 • 15 Days)</option>
        <option value="monthly">Monthly (₹199 • 30 Days)</option>
        <option value="monthly_pro">Monthly Pro (₹299 • 30 Days)</option>
        <option value="season" selected>Exam Season Pass (₹399 • Till Exam)</option>
      </select>
      <button class="foot-btn primary" style="width:100%;margin-top:10px;" onclick="genAdminKey()">⚡ Generate & Copy Key</button>
      <div id="admKeyOut" style="margin-top:10px;padding:10px;border-radius:10px;background:var(--bg);border:1px dashed var(--primary);text-align:center;font-weight:900;font-size:16px;color:var(--primary);display:none;"></div>
    </div>
  </div>"""
s, n = re.subn(r'<div id="loginModal"[\s\S]*?saveProfile\(\)">Save Profile</button>\s*</div>\s*</div>', lambda _: m, s, count=1)
assert n == 1, f"n={n}"
open("index.html", "w").write(s)
print("✅ PART 1 DONE")
