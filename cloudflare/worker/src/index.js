const json = (data, status = 200) => new Response(JSON.stringify(data, null, 2), {
  status,
  headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" }
});

function isAuthorized(request, env) {
  const supplied = request.headers.get("authorization") || "";
  return Boolean(env.ADMIN_ACCESS_TOKEN) &&
    supplied === "Bearer " + env.ADMIN_ACCESS_TOKEN;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (request.method === "GET" && url.pathname === "/health") {
      return json({
        ok: true,
        service: "pharma-api-youtube-automation",
        stage: "starter",
        publicPublishing: false,
        timestamp: new Date().toISOString()
      });
    }

    if (url.pathname.startsWith("/api/")) {
      if (!isAuthorized(request, env)) {
        return json({ ok: false, error: "Unauthorized" }, 401);
      }

      if (request.method === "GET" && url.pathname === "/api/status") {
        return json({
          ok: true,
          service: "pharma-api-youtube-automation",
          integrations: {
            cloudflareWorker: "active",
            database: "not-configured",
            mediaStorage: "not-configured",
            youtubeOAuth: "not-configured"
          },
          safeguards: {
            uploadMode: "disabled",
            publicPublishing: "disabled",
            scheduling: "disabled",
            explicitPerVideoApprovalRequired: true
          }
        });
      }

      return json({ ok: false, error: "Route not implemented yet" }, 404);
    }

    return json({ ok: false, error: "Not found" }, 404);
  }
};
