// Cloudflare Pages: a request that accepts text/markdown and not text/html
// gets the Markdown of the page instead of its HTML.
//
//   curl -H 'Accept: text/markdown' https://docs.ormaos.com/python/install/
//
// Every other request is served as it is.

function wantsMarkdown(accept) {
  const types = accept.toLowerCase().split(",").map((t) => t.split(";")[0].trim());
  return types.includes("text/markdown") && !types.includes("text/html");
}

export async function onRequest(context) {
  const { request, next, env } = context;
  const url = new URL(request.url);
  const accept = request.headers.get("Accept") || "";
  const isPage = !/\.[a-z0-9]+$/i.test(url.pathname);
  if ((request.method === "GET" || request.method === "HEAD") && isPage && wantsMarkdown(accept)) {
    const trimmed = url.pathname.replace(/\/+$/, "");
    const md = new URL(trimmed === "" ? "/index.md" : `${trimmed}.md`, url.origin);
    const found = await env.ASSETS.fetch(md);
    if (found.ok) {
      return new Response(request.method === "HEAD" ? null : found.body, {
        status: 200,
        headers: {
          "Content-Type": "text/markdown; charset=utf-8",
          Vary: "Accept",
          "Content-Location": md.pathname,
        },
      });
    }
  }
  const response = await next();
  if (isPage) {
    const out = new Response(response.body, response);
    out.headers.append("Vary", "Accept");
    return out;
  }
  return response;
}
