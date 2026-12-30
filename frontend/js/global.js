/**
 * global.js — Shared UI components injected into every page
 *
 * Components:
 *  1. Floating AI Assistant Button (FAB)
 *  2. Command Palette (Ctrl+K)
 *  3. Dark/Light Theme Toggle
 *  4. Bottom Mobile Navigation
 *  5. Scroll Reveal Animations
 *  6. Notification Bell System
 *  7. Bookmark/Save System
 *  8. Animated Counter Utility
 */

(function () {
  // ── 1. Floating AI Button ──────────────────────────────────────────────────
  const fab = document.createElement("button");
  fab.className = "fab-ai";
  fab.innerHTML = "🧠";
  fab.title = "AI Mentor";
  fab.onclick = () => (window.location.href = "mentor.html");
  // Don't show on mentor page itself
  if (!window.location.pathname.includes("mentor.html")) {
    document.body.appendChild(fab);
  }

  // ── 2. Theme Toggle ────────────────────────────────────────────────────────
  const savedTheme = localStorage.getItem("theme");
  document.body.classList.toggle("light-mode", savedTheme !== "dark")
  document.body.classList.toggle("dark-mode", savedTheme === "dark")

  const toggle = document.createElement("button");
  toggle.className = "theme-toggle";
  toggle.innerHTML = document.body.classList.contains("light-mode") ? "☀️" : "🌙";
  toggle.title = "Toggle theme";
  toggle.onclick = () => {
    document.body.classList.toggle("light-mode");
    const isLight = document.body.classList.contains("light-mode");
    document.body.classList.toggle("dark-mode", !isLight);
    localStorage.setItem("theme", isLight ? "light" : "dark");
    toggle.innerHTML = isLight ? "☀️" : "🌙";
  };
  document.body.appendChild(toggle);

  // ── 3. Command Palette (Ctrl+K) ────────────────────────────────────────────
  const NAV_ITEMS = [
    { icon: "🏠", label: "Dashboard", href: "dashboard.html" },
    { icon: "🧠", label: "AI Mentor", href: "mentor.html" },
    { icon: "💬", label: "AI Chatbot", href: "chatbot.html" },
    { icon: "📄", label: "Resume Builder", href: "resume-builder.html" },
    { icon: "🗺️", label: "Career Roadmap", href: "roadmap.html" },
    { icon: "📚", label: "Courses", href: "courses.html" },
    { icon: "📊", label: "Skill Graph", href: "skills.html" },
    { icon: "🎮", label: "Gamification", href: "gamification.html" },
    { icon: "💼", label: "Browse Internships", href: "internships.html" },
    { icon: "🔖", label: "Saved Internships", href: "internships.html?saved=1" },
    { icon: "🌐", label: "CareerOS", href: "career-os.html" },
    { icon: "🎤", label: "Mock Interview", href: "mock-interview.html" },
    { icon: "👤", label: "Profile", href: "profile.html" },
    { icon: "ℹ️", label: "About", href: "about.html" },
    { icon: "📩", label: "Contact", href: "contact.html" },
  ];

  const overlay = document.createElement("div");
  overlay.className = "cmd-overlay";
  overlay.id = "cmd-palette";
  overlay.innerHTML = `
    <div class="cmd-box">
      <input class="cmd-input" id="cmd-input" placeholder="Search pages… (type to filter)" autocomplete="off">
      <div class="cmd-results" id="cmd-results"></div>
      <div class="cmd-footer"><span><kbd>↑↓</kbd> Navigate</span><span><kbd>Enter</kbd> Open</span><span><kbd>Esc</kbd> Close</span></div>
    </div>`;
  document.body.appendChild(overlay);

  function renderCmdResults(filter = "") {
    const results = document.getElementById("cmd-results");
    const q = filter.toLowerCase();
    const items = NAV_ITEMS.filter(
      (n) => n.label.toLowerCase().includes(q) || n.href.toLowerCase().includes(q)
    );
    results.innerHTML = items
      .map(
        (n, i) =>
          `<a class="cmd-item${i === 0 ? " active" : ""}" href="${n.href}"><span class="cmd-icon">${n.icon}</span><span class="cmd-label">${n.label}</span></a>`
      )
      .join("");
  }

  function openCmd() {
    overlay.classList.add("open");
    const inp = document.getElementById("cmd-input");
    inp.value = "";
    renderCmdResults();
    setTimeout(() => inp.focus(), 50);
  }
  function closeCmd() {
    overlay.classList.remove("open");
  }

  overlay.addEventListener("click", (e) => {
    if (e.target === overlay) closeCmd();
  });

  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "k") {
      e.preventDefault();
      overlay.classList.contains("open") ? closeCmd() : openCmd();
    }
    if (e.key === "Escape" && overlay.classList.contains("open")) {
      closeCmd();
    }
    // Arrow key navigation in command palette
    if (overlay.classList.contains("open")) {
      const items = document.querySelectorAll(".cmd-item");
      const active = document.querySelector(".cmd-item.active");
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        const arr = Array.from(items);
        const idx = arr.indexOf(active);
        const next = e.key === "ArrowDown" ? Math.min(idx + 1, arr.length - 1) : Math.max(idx - 1, 0);
        arr.forEach((a) => a.classList.remove("active"));
        arr[next]?.classList.add("active");
        arr[next]?.scrollIntoView({ block: "nearest" });
      }
      if (e.key === "Enter" && active) {
        e.preventDefault();
        window.location.href = active.getAttribute("href");
      }
    }
  });

  const cmdInput = document.getElementById("cmd-input");
  if (cmdInput) {
    cmdInput.addEventListener("input", (e) => renderCmdResults(e.target.value));
  }

  // ── 4. Bottom Mobile Nav ───────────────────────────────────────────────────
  const currentPage = window.location.pathname.split("/").pop() || "index.html";
  const mobileNav = document.createElement("nav");
  mobileNav.className = "mobile-nav";
  const mobileItems = [
    { icon: "🏠", label: "Home", href: "dashboard.html" },
    { icon: "🧠", label: "Mentor", href: "mentor.html" },
    { icon: "📄", label: "Resume", href: "resume-builder.html" },
    { icon: "💼", label: "Jobs", href: "internships.html" },
    { icon: "👤", label: "Profile", href: "profile.html" },
  ];
  mobileNav.innerHTML = `<div class="mobile-nav-items">${mobileItems
    .map(
      (m) =>
        `<a class="mobile-nav-item${currentPage === m.href ? " active" : ""}" href="${m.href}"><span class="mn-icon">${m.icon}</span>${m.label}</a>`
    )
    .join("")}</div>`;
  document.body.appendChild(mobileNav);

  // ── 5. Scroll Reveal Animations ────────────────────────────────────────────
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          revealObserver.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.1, rootMargin: "0px 0px -40px 0px" }
  );

  // Auto-detect elements with reveal classes
  setTimeout(() => {
    document.querySelectorAll(".reveal, .reveal-left, .reveal-scale, .reveal-stagger").forEach((el) => {
      revealObserver.observe(el);
    });
  }, 100);

  // ── 6. Notification Bell System ────────────────────────────────────────────
  // Only add to authenticated pages (those with .navbar, not .pub-nav)
  const navbar = document.querySelector(".navbar .navbar-links");
  if (navbar) {
    const bellWrap = document.createElement("div");
    bellWrap.style.cssText = "position:relative;";
    bellWrap.innerHTML = `
      <button class="notif-bell" id="notif-bell" onclick="toggleNotifications()">
        🔔
        <span class="notif-dot" id="notif-dot" style="display:none"></span>
      </button>
      <div class="notif-dropdown" id="notif-dropdown">
        <div style="padding:0.5rem 0.75rem;border-bottom:1px solid var(--glass-border);display:flex;justify-content:space-between;align-items:center">
          <strong style="font-size:0.85rem">Notifications</strong>
          <button onclick="clearNotifications()" style="background:none;border:none;color:var(--text-muted);font-size:0.72rem;cursor:pointer">Clear all</button>
        </div>
        <div id="notif-list" style="padding:0.25rem"></div>
      </div>
    `;
    // Insert before the Sign Out button
    const signOutBtn = navbar.querySelector("button");
    if (signOutBtn) {
      navbar.insertBefore(bellWrap, signOutBtn);
    } else {
      navbar.appendChild(bellWrap);
    }

    // Load notifications
    loadNotifications();
  }

  // ── 7. Animated Counter Utility ────────────────────────────────────────────
  window.animateCounter = function (el, target, duration = 1500) {
    const start = 0;
    const startTime = performance.now();
    function update(time) {
      const elapsed = time - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3); // easeOutCubic
      const current = Math.round(start + (target - start) * eased);
      el.textContent = current;
      if (progress < 1) requestAnimationFrame(update);
    }
    requestAnimationFrame(update);
  };

  window.animateCounterWithSuffix = function (el, target, suffix = "", duration = 1500) {
    const start = 0;
    const startTime = performance.now();
    function update(time) {
      const elapsed = time - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      const current = Math.round(start + (target - start) * eased);
      el.textContent = current + suffix;
      if (progress < 1) requestAnimationFrame(update);
    }
    requestAnimationFrame(update);
  };
})();

// ── Notification Functions (global scope) ──────────────────────────────────
function toggleNotifications() {
  const dropdown = document.getElementById("notif-dropdown");
  dropdown?.classList.toggle("open");
  const dot = document.getElementById("notif-dot");
  if (dot) dot.style.display = "none";
}

function loadNotifications() {
  const list = document.getElementById("notif-list");
  if (!list) return;

  const notifications = getStoredNotifications();
  if (notifications.length === 0) {
    list.innerHTML = `<div style="padding:1.5rem;text-align:center;color:var(--text-muted);font-size:0.82rem">No notifications yet</div>`;
    return;
  }

  const dot = document.getElementById("notif-dot");
  const unread = notifications.filter((n) => !n.read).length;
  if (dot && unread > 0) dot.style.display = "block";

  list.innerHTML = notifications
    .slice(0, 8)
    .map(
      (n) => `
    <div class="notif-item" style="${n.read ? "opacity:0.6" : ""}">
      <span class="notif-icon">${n.icon}</span>
      <div>
        <div class="notif-text"><strong>${n.title}</strong> ${n.message}</div>
        <div class="notif-time">${n.time}</div>
      </div>
    </div>`
    )
    .join("");
}

function getStoredNotifications() {
  try {
    const stored = localStorage.getItem("notifications");
    if (stored) return JSON.parse(stored);
  } catch (e) {}

  // Generate smart default notifications
  const defaults = [
    { icon: "🎯", title: "New Match!", message: "3 internships match your skills", time: "Just now", read: false },
    { icon: "📈", title: "Skill tip:", message: "Add React to boost match scores by 15%", time: "2h ago", read: false },
    { icon: "📄", title: "Resume tip:", message: "Your resume ATS score can improve", time: "5h ago", read: true },
    { icon: "🔔", title: "Deadline:", message: "Google SWE intern closes in 3 days", time: "1d ago", read: true },
  ];
  localStorage.setItem("notifications", JSON.stringify(defaults));
  return defaults;
}

function addNotification(icon, title, message) {
  const notifications = getStoredNotifications();
  notifications.unshift({
    icon,
    title,
    message,
    time: "Just now",
    read: false,
  });
  localStorage.setItem("notifications", JSON.stringify(notifications.slice(0, 20)));
  loadNotifications();
}

function clearNotifications() {
  localStorage.setItem("notifications", JSON.stringify([]));
  loadNotifications();
  const dot = document.getElementById("notif-dot");
  if (dot) dot.style.display = "none";
}

// Close notifications when clicking outside
document.addEventListener("click", (e) => {
  const dropdown = document.getElementById("notif-dropdown");
  const bell = document.getElementById("notif-bell");
  if (dropdown && dropdown.classList.contains("open") && !dropdown.contains(e.target) && !bell?.contains(e.target)) {
    dropdown.classList.remove("open");
  }
});

// ── Bookmark/Save System ──────────────────────────────────────────────────
function getSavedInternships() {
  try {
    return JSON.parse(localStorage.getItem("savedInternships") || "[]");
  } catch (e) {
    return [];
  }
}

function toggleSaveInternship(id) {
  let saved = getSavedInternships();
  if (saved.includes(id)) {
    saved = saved.filter((s) => s !== id);
    showToast("Removed from saved", "info");
  } else {
    saved.push(id);
    showToast("Saved internship! 🔖", "success");
    addNotification("🔖", "Saved!", "Internship added to your bookmarks");
  }
  localStorage.setItem("savedInternships", JSON.stringify(saved));
  // Update all bookmark buttons on page
  document.querySelectorAll(`.bookmark-btn[data-id="${id}"]`).forEach((btn) => {
    btn.classList.toggle("saved", saved.includes(id));
    btn.textContent = saved.includes(id) ? "★" : "☆";
  });
  return saved.includes(id);
}

function isInternshipSaved(id) {
  return getSavedInternships().includes(id);
}

// ── Application Tracking System ──────────────────────────────────────────
function getAppliedInternships() {
  try {
    return JSON.parse(localStorage.getItem("applied_internships") || "[]");
  } catch (e) { return []; }
}

function trackApplication(id) {
  let applied = getAppliedInternships();
  if (!applied.includes(id)) {
    applied.push(id);
    localStorage.setItem("applied_internships", JSON.stringify(applied));
    showToast("Application submitted! 🎉", "success");
    addNotification("💼", "Applied!", "Your application was sent successfully");
  }
  return true;
}

function isApplied(id) {
  return getAppliedInternships().includes(id);
}

// ── Match Score Color Helper ──────────────────────────────────────────────
function getScoreColorClass(score) {
  if (score >= 80) return "score-high";
  if (score >= 60) return "score-med";
  return "score-low";
}

// ── Premium Redirection Interstitial ──────────────────────────────────────
function launchExternal(url, platform) {
  let overlay = document.getElementById("redirection-overlay");
  if (!overlay) {
    overlay = document.createElement("div");
    overlay.id = "redirection-overlay";
    overlay.className = "redirection-overlay";
    overlay.innerHTML = `
      <div class="loader-ring"></div>
      <h2 style="margin-bottom:0.5rem;color:#ffffff">Launching ${platform}...</h2>
      <p style="color:rgba(255,255,255,0.6);font-size:0.9rem">We're taking you to the official platform.</p>
    `;
    document.body.appendChild(overlay);
  } else {
    overlay.querySelector("h2").textContent = `Launching ${platform}...`;
  }

  overlay.classList.add("open");

  // Keep open for 1s for "premium" feel, then open tab
  setTimeout(() => {
    window.open(url, "_blank");
    setTimeout(() => {
      overlay.classList.remove("open");
    }, 500);
  }, 1000);
}
