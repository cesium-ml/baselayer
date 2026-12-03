import asyncio

from baselayer.app.access import permissions
from baselayer.app.handlers.base import BaseHandler
from baselayer.tools.memory_usage import service_info


class ServicesHandler(BaseHandler):
    @permissions(["System admin"])
    async def get(self):
        """Return the state and memory use of each supervisor service."""
        try:
            services = await asyncio.to_thread(service_info)
        except OSError:
            return self.error("Cannot connect to supervisord", status=503)
        return self.success(data={"services": services})
