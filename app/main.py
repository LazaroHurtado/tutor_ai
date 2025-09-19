import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi_mcp import FastApiMCP

from .config.config import settings
from .routers import edstem_proxy
from .clients.edstem import EdStemClient
from .clients.kaltura import KalturaClient


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.edstem_client = EdStemClient.create(settings.edstem_config)
    app.state.kaltura_client = KalturaClient.create(settings.kaltura_config)

    try:
        yield
    finally:
        await app.state.edstem_client.close()
        await app.state.kaltura_client.close()


def create_app() -> FastAPI:
    app = FastAPI(title="EdStem Sync Service", lifespan=lifespan)
    app.include_router(edstem_proxy.router)

    mcp = FastApiMCP(app)
    mcp.mount()

    return app, mcp


app, mcp = create_app()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=6465)
