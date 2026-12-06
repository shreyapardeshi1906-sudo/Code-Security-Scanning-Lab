
// INTENTIONALLY VULNERABLE STATIC-ANALYSIS FIXTURE. Do not deploy.

// VULN-08 DOM XSS
function showSearchResult() {
  const q = new URLSearchParams(window.location.search).get("q");
  document.getElementById("result").innerHTML = q;
}

// VULN-09 Unsafe eval / dynamic code execution
function calculateUserExpression(expression) {
  return eval(expression);
}

// VULN-10 Hardcoded secret (fake marker only)
const SERVICE_TOKEN = "LAB_ONLY_FAKE_FRONTEND_TOKEN";

// VULN-19 Security misconfiguration: verbose error details exposed to client
function showError(error) {
  document.getElementById("error").textContent = error.stack;
}

// VULN-20 Overly permissive CORS example is represented in server config below.

// VULN-28 Missing security headers: see server_config.js

// VULN-29 Prototype Pollution pattern: merges arbitrary user-controlled keys
function mergeOptions(target, source) {
  for (const key in source) {
    target[key] = source[key];
  }
  return target;
}

// VULN-34 Weak randomness used for security-sensitive token generation
function makeResetToken() {
  return Math.random().toString(36).slice(2);
}

// VULN-36 Dependency sourcing risk is represented in package.json / lockfile guidance.

// VULN-37 Excessive trust in user-provided object properties
function applyUserSettings(settings, userInput) {
  Object.assign(settings, userInput);
  return settings;
}
