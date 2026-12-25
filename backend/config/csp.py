"""Politique de contenu des pages rendues par Django : l'admin des modérateurs et les réponses de
l'API. Celle du site est posée par le front (frontend/src/proxy.ts)."""

POLICY = "; ".join(
    [
        "default-src 'self'",
        "img-src 'self' data: blob:",
        # KaTeX place les formules par des attributs « style » (aperçu d'un énoncé dans l'admin).
        "style-src 'self' 'unsafe-inline'",
        "object-src 'none'",
        "base-uri 'none'",
        "form-action 'self'",
        "frame-ancestors 'none'",
    ]
)


class ContentSecurityPolicyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        # La documentation interactive (développement seulement) charge ses scripts ailleurs.
        if not request.path.startswith("/api/docs"):
            response.headers.setdefault("Content-Security-Policy", POLICY)
        return response
