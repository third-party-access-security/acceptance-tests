// Cloudflare Worker that serves thirdpartyaccess.org from the committed site/ folder.
// The deploy workflow replaces __COMMIT__ with the commit being deployed, so the site
// always shows exactly one reviewed commit of main.
const COMMIT = "__COMMIT__";
const BASE = "https://raw.githubusercontent.com/third-party-access-security/acceptance-tests/" + COMMIT + "/site/";

// Every file in site/ must be listed here; verification/test_site_rules.py checks it.
const FILES = {
  "index.html": "text/html; charset=utf-8",
  "mapping.html": "text/html; charset=utf-8",
  "glossary.html": "text/html; charset=utf-8",
  "print.html": "text/html; charset=utf-8",
  "tpa-1.html": "text/html; charset=utf-8",
  "tpa-2.html": "text/html; charset=utf-8",
  "tpa-3.html": "text/html; charset=utf-8",
  "tpa-4.html": "text/html; charset=utf-8",
  "tpa-5.html": "text/html; charset=utf-8",
  "tpa-6.html": "text/html; charset=utf-8",
  "tpa-7.html": "text/html; charset=utf-8",
  "tpa-8.html": "text/html; charset=utf-8",
  "tpa-9.html": "text/html; charset=utf-8",
  "tpa-10.html": "text/html; charset=utf-8",
  "favicon.svg": "image/svg+xml",
  "og.png": "image/png",
  "checklist.xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
  "checklist.pdf": "application/pdf",
  "sitemap.xml": "application/xml; charset=utf-8",
};
const DOWNLOAD_NAMES = { "checklist.xlsx": "tpa-top10-core-checklist.xlsx" };

const SECURITY_HEADERS = {
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "x-frame-options": "DENY",
  "strict-transport-security": "max-age=31536000",
  "permissions-policy": "camera=(), microphone=(), geolocation=()",
};

async function serve(file, req) {
  const upstream = await fetch(BASE + file, { cf: { cacheTtl: 86400, cacheEverything: true } });
  if (!upstream.ok) return new Response("Upstream error", { status: 502, headers: SECURITY_HEADERS });
  const headers = { ...SECURITY_HEADERS, "content-type": FILES[file], "cache-control": "public, max-age=3600" };
  if (DOWNLOAD_NAMES[file]) headers["content-disposition"] = 'attachment; filename="' + DOWNLOAD_NAMES[file] + '"';
  return new Response(req.method === "HEAD" ? null : upstream.body, { status: 200, headers });
}

export default {
  async fetch(req) {
    const url = new URL(req.url);
    if (req.method !== "GET" && req.method !== "HEAD") {
      return new Response("Method not allowed", { status: 405, headers: SECURITY_HEADERS });
    }
    if (url.hostname.startsWith("www.")) {
      url.hostname = url.hostname.slice(4);
      return Response.redirect(url.toString(), 301);
    }
    let path = url.pathname.replace(/^\/+/, "");
    if (path === "favicon.ico") return Response.redirect(url.origin + "/favicon.svg", 301);
    if (path === "") path = "index.html";
    if (!(path in FILES) && (path + ".html") in FILES) path += ".html";
    if (!(path in FILES)) {
      return new Response("Not found", { status: 404, headers: { ...SECURITY_HEADERS, "content-type": "text/plain; charset=utf-8" } });
    }
    return serve(path, req);
  },
};
