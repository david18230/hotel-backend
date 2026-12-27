import uuid
from loguru import logger
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
import time
from starlette.responses import JSONResponse

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
     request_id = uuid.uuid4()
     start = time.time()
     content_length = request.headers.get("content-length")
     if content_length and int(content_length) > 1_000_000:
      return JSONResponse(status_code = 413, content = "Слишком большой запрос")
     response = await call_next(request)
     duration = time.time() - start
     if response.status_code >= 500:
       logger.exception(f"[{str(request_id)}] {request.method} {request.url.path} -> {request.status_code}")
     else:
         logger.bind(
             request_id=str(request_id),
             method=request.method,
             path=request.url.path,
             status=response.status_code,
             duration=f"{duration:.3f}s"
         ).info("Запрос обработан")
     response.headers["X-Request-ID"] = str(request_id)
     response.headers.update({"server" : "My-hotel"})
     return response


