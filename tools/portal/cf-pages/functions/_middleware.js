import { handleGate, isPublic, PORTAL, readCookie, timingSafeEqual, token } from "./_gate.js";

export async function onRequest(context) {
  const url = new URL(context.request.url);
  const path = url.pathname;
  const method = context.request.method;
  const gatePost = method === "POST" && (path === "/" || path === "/index.html" || path === "/__gate");

  if (gatePost) {
    return handleGate(context);
  }

  if (path === "/__gate") {
    return Response.redirect(new URL("/?e=1", url), 303);
  }

  const ok = timingSafeEqual(readCookie(context.request), await token());

  if ((path === "/" || path === "/index.html") && ok) {
    return Response.redirect(new URL(PORTAL, url), 302);
  }

  if (isPublic(path) || method === "OPTIONS") {
    return context.next();
  }

  if (ok) return context.next();

  return Response.redirect(new URL("/", url), 302);
}
