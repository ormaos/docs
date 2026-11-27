// Serves dist/ at http://localhost:8788, as Cloudflare Pages would: /path/
// is /path/index.html, and a request that accepts text/markdown and not
// text/html gets /path.md (what functions/_middleware.js does).
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const DIST = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "dist");
const PORT = Number(process.env.PORT || 8788);
const TYPES = {
  ".html": "text/html; charset=utf-8", ".md": "text/markdown; charset=utf-8", ".txt": "text/plain; charset=utf-8",
  ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".json": "application/json",
  ".svg": "image/svg+xml", ".png": "image/png", ".xml": "application/xml", ".wasm": "application/wasm",
};

function wantsMarkdown(accept) {
  const types = (accept || "").toLowerCase().split(",").map((t) => t.split(";")[0].trim());
  return types.includes("text/markdown") && !types.includes("text/html");
}

http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost");
  let p = decodeURIComponent(url.pathname);
  const isPage = !/\.[\w-]+$/.test(p);
  if (isPage && wantsMarkdown(req.headers.accept)) {
    const trimmed = p.replace(/\/+$/, "");
    p = trimmed === "" ? "/index.md" : `${trimmed}.md`;
  } else if (isPage) {
    if (!p.endsWith("/")) {
      res.writeHead(308, { Location: p + "/" + url.search });
      return res.end();
    }
    p += "index.html";
  }
  const file = path.join(DIST, path.normalize(p));
  if (!file.startsWith(DIST) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    res.writeHead(404, { "Content-Type": TYPES[".html"], "Cache-Control": "no-store" });
    return res.end(fs.readFileSync(path.join(DIST, "404.html")));
  }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream", Vary: "Accept", "Cache-Control": "no-cache" });
  fs.createReadStream(file).pipe(res);
}).listen(PORT, () => console.log(`serving dist/ at http://localhost:${PORT}`));
