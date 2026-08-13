const PASS_SHA256 = "220f32adc2f0c9366c79e5393a3c759b46f3d0112789a0fdcdcf8f0f66a032bb";
export const COOKIE = "cov_gate";
const MAX_AGE = 60 * 60 * 24 * 7;
export const PORTAL = "/assets/covalence-ecosystem-portal/";

export function timingSafeEqual(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let out = 0;
  for (let i = 0; i < a.length; i++) out |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return out === 0;
}

export async function sha256Hex(s) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, "0")).join("");
}

export async function token() {
  return sha256Hex("covalence-gate-v1:" + PASS_SHA256);
}

export function readCookie(request) {
  const raw = request.headers.get("Cookie") || "";
  const hit = raw.split(";").map(p => p.trim()).find(p => p.startsWith(COOKIE + "="));
  return hit ? hit.slice(COOKIE.length + 1) : "";
}

export function isPublic(path) {
  return path === "/" || path === "/index.html" || path === "/lock/logo.png" || path === "/favicon.ico";
}

function setCookie(url, value) {
  const secure = url.protocol === "https:" ? "; Secure" : "";
  return `${COOKIE}=${value}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${MAX_AGE}${secure}`;
}

export async function handleGate(context) {
  const url = new URL(context.request.url);
  let password = "";
  const ct = context.request.headers.get("content-type") || "";
  if (ct.includes("application/x-www-form-urlencoded") || ct.includes("multipart/form-data")) {
    const form = await context.request.formData();
    password = String(form.get("password") || "");
  } else {
    try {
      const body = await context.request.json();
      password = String(body.password || "");
    } catch {
      password = "";
    }
  }
  const digest = await sha256Hex(password);
  if (!timingSafeEqual(digest, PASS_SHA256)) {
    return Response.redirect(new URL("/?e=1", url), 303);
  }
  const headers = new Headers({
    Location: PORTAL,
    "Set-Cookie": setCookie(url, await token()),
  });
  return new Response(null, { status: 303, headers });
}
