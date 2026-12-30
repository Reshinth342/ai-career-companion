/**
 * auth.js — Login, Register, Google OAuth, Logout
 *
 * Fixes applied:
 *  - Prevent double login/register calls with _authLoading guard
 *  - Always read token from localStorage (not React state)
 *  - Single redirect after login (no race conditions)
 *  - Google OAuth redirect goes to dashboard, not index
 *  - Session check helper for protected pages
 */

// ── Global loading guard — prevents duplicate API calls ────────────────────
let _authLoading = false;

// ── Check for Google OAuth redirect tokens in URL ────────────────────────────
(function () {
  const params = new URLSearchParams(window.location.hash.slice(1));
  const token = params.get("token");
  const role = params.get("role");
  const userId = params.get("userId");
  if (token && role && userId) {
    localStorage.setItem("token", token);
    localStorage.setItem("role", role);
    localStorage.setItem("userId", userId);
    // Clean URL so tokens don't leak in browser history
    window.history.replaceState({}, "", window.location.pathname);
    // Redirect ONCE — go straight to the correct page
    redirectAfterLogin(role);
  }
})();

/**
 * Login — POST credentials, store token, redirect.
 * Returns only after redirect or throws on failure.
 */
async function login(email, password) {
  if (_authLoading) return;          // ← prevent double-clicks
  _authLoading = true;

  try {
    const data = await apiFetch("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    });

    if (!data || !data.access_token) {
      throw new Error("Login failed — no token received");
    }

    // Persist everything BEFORE redirect
    localStorage.setItem("token", data.access_token);
    localStorage.setItem("role", data.role || "student");
    localStorage.setItem("userId", data.user_id);

    redirectAfterLogin(data.role);
  } finally {
    _authLoading = false;
  }
}

/**
 * Register — POST new account, store token, redirect.
 */
async function register(email, password, role = "student") {
  if (_authLoading) return;          // ← prevent double-clicks
  _authLoading = true;

  try {
    const data = await apiFetch("/api/auth/register", {
      method: "POST",
      body: JSON.stringify({ email, password, role }),
    });

    if (!data || !data.access_token) {
      throw new Error("Registration failed — no token received");
    }

    localStorage.setItem("token", data.access_token);
    localStorage.setItem("role", data.role || "student");
    localStorage.setItem("userId", data.user_id);

    redirectAfterLogin(data.role);
  } finally {
    _authLoading = false;
  }
}

/**
 * Redirect ONCE after successful login/register.
 * Uses window.location.href for a clean full-page navigation.
 */
function redirectAfterLogin(role) {
  if (role === "admin") {
    window.location.href = "admin.html";
  } else {
    window.location.href = "dashboard.html";
  }
}

/**
 * Logout — clear ALL auth data and go to landing page.
 */
function logout() {
  localStorage.removeItem("token");
  localStorage.removeItem("role");
  localStorage.removeItem("userId");
  localStorage.removeItem("user");
  window.location.href = "index.html";
}

/**
 * Guard: call at the top of every protected page.
 * Redirects to index.html if no valid token exists.
 * Optionally checks for a specific role.
 */
function requireAuth(requiredRole) {
  const token = localStorage.getItem("token");
  if (!token) {
    window.location.href = "index.html";
    return false;
  }
  const role = localStorage.getItem("role");
  if (requiredRole && role !== requiredRole) {
    window.location.href = role === "admin" ? "admin.html" : "dashboard.html";
    return false;
  }
  return true;
}
