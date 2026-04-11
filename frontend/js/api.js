/**
 * api.js — Centralised API wrapper
 * All fetch calls go through apiFetch(), which attaches the JWT header.
 */

// Dynamic API_BASE to support both local development and production deployment
const API_BASE = (window.location.hostname === "localhost" || window.location.hostname === "127.0.0.1") 
  ? "http://localhost:8000" 
  : "";

async function apiFetch(endpoint, options = {}) {
  const token = localStorage.getItem("token");
  const headers = {
    "Content-Type": "application/json",
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...(options.headers || {}),
  };

  const res = await fetch(`${API_BASE}${endpoint}`, { ...options, headers });

  if (res.status === 401) {
    // Token expired or invalid — clear auth and redirect to login
    localStorage.removeItem("token");
    localStorage.removeItem("role");
    localStorage.removeItem("userId");
    localStorage.removeItem("user");
    window.location.href = "/index.html";
    return;
  }

  if (!res.ok) {
    let msg = "Request failed";
    try {
      const data = await res.json();
      msg = data.detail || JSON.stringify(data);
    } catch (_) {}
    throw new Error(msg);
  }

  const contentType = res.headers.get("content-type");
  if (contentType && contentType.includes("application/json")) {
    return res.json();
  }
  return res.text();
}

// ── Helper for multipart form (file upload) ──────────────────────────────────
async function apiUpload(endpoint, formData) {
  const token = localStorage.getItem("token");
  const res = await fetch(`${API_BASE}${endpoint}`, {
    method: "POST",
    headers: token ? { Authorization: `Bearer ${token}` } : {},
    body: formData,
  });
  if (res.status === 401) {
    localStorage.removeItem("token");
    localStorage.removeItem("role");
    localStorage.removeItem("userId");
    localStorage.removeItem("user");
    window.location.href = "/index.html";
    return;
  }
  if (!res.ok) {
    let msg = "Upload failed";
    try { const d = await res.json(); msg = d.detail || msg; } catch (_) {}
    throw new Error(msg);
  }
  return res.json();
}

// ── Toast Notifications ──────────────────────────────────────────────────────
function showToast(message, type = "info", duration = 3500) {
  let container = document.getElementById("toast-container");
  if (!container) {
    container = document.createElement("div");
    container.id = "toast-container";
    document.body.appendChild(container);
  }
  const toast = document.createElement("div");
  toast.className = `toast ${type}`;
  toast.textContent = message;
  container.appendChild(toast);
  setTimeout(() => toast.remove(), duration);
}

// ── Skeleton loader helper ───────────────────────────────────────────────────
function skeletonCard() {
  return `<div class="card intern-card">
    <div class="skeleton" style="height:20px;width:60%;margin-bottom:8px"></div>
    <div class="skeleton" style="height:14px;width:40%;margin-bottom:12px"></div>
    <div class="skeleton" style="height:12px;width:100%;margin-bottom:6px"></div>
    <div class="skeleton" style="height:12px;width:80%"></div>
  </div>`;
}

// ── User info helpers ────────────────────────────────────────────────────────
function getUserRole() { return localStorage.getItem("role"); }
function getUserId()   { return localStorage.getItem("userId"); }
function isLoggedIn()  { return !!localStorage.getItem("token"); }
