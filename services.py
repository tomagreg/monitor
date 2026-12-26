# ── services.py ──────────────────────────────────────────────────────────────
# Ajoute une entrée ici pour chaque service à surveiller.
# "systemd" = nom exact de l'unité systemd (sans .service)
# "disabled" = service volontairement hors service : carte grisée, actions refusées
# ─────────────────────────────────────────────────────────────────────────────

SERVICES = [
    {"name": "BarTracker",   "systemd": "bartracker",   "url": None,                   "controllable": True, "disabled": True},
    {"name": "Cloudflared",  "systemd": "cloudflared",  "url": None,                   "controllable": False},
    {"name": "Tailscale",    "systemd": "tailscaled",   "url": None,                   "controllable": False},
    {"name": "MCP Obsidian", "systemd": "mcp-obsidian", "url": None,                   "controllable": True},
    {"name": "Postroom",     "systemd": "postroom",     "url": "http://100.67.37.21:5002", "controllable": True},
    {"name": "Shoals",       "systemd": "shoals",       "url": "http://100.67.37.21:5003", "controllable": True},
    {"name": "Memo",         "systemd": "memo",         "url": "http://100.67.37.21:5005", "controllable": True},
    {"name": "Synapse",      "systemd": "synapse",      "url": "http://100.67.37.21:5004", "controllable": True},
    {"name": "Candidatures", "systemd": "candidatures", "url": "http://100.67.37.21:5006", "controllable": True},
    {"name": "Solera",       "systemd": "solera",       "url": "http://100.67.37.21:5007", "controllable": True},
]

# Proxy de journalisation du LXC llm (Ollama), lu par /api/llm.
LLM_PROXY_URL = "http://100.103.135.111:11435"
