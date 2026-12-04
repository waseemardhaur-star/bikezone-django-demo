"""
TOPIC: custom middleware.

Middleware is just a callable class wrapping get_response. Every request
flows IN through the top of this function, down to the view, and the
response flows back OUT through the bottom -- a textbook example of the
"chain of responsibility" pattern, built from plain Python closures/classes.
"""
import time


class SimpleRequestLogMiddleware:
    def __init__(self, get_response):
        # Called once, when the server starts.
        self.get_response = get_response

    def __call__(self, request):
        # Called on EVERY request. Code before get_response() runs on the
        # way in; code after it runs on the way out.
        start = time.time()

        response = self.get_response(request)

        duration_ms = (time.time() - start) * 1000
        print(f"[{request.method}] {request.path} -> {response.status_code} "
              f"({duration_ms:.1f} ms)")
        return response
