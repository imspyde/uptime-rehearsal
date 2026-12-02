import time
from dataclasses import dataclass
from urllib.request import Request, urlopen

from dagflows.authoring import Workflow
from dagflows.runtime import Ctx

wf = Workflow("uptime")
HEADERS = {"User-Agent": "uptime-check"}


@dataclass
class Site:
    url: str = "https://dagflows.com"


ping = wf.trigger("ping", event=Site)


@wf.node(depends=[ping])
def check_site(site: Site, ctx: Ctx) -> dict:
    start = time.perf_counter()
    request = Request(site.url, headers=HEADERS)
    with urlopen(request, timeout=10) as response:
        status = response.status
    ms = round((time.perf_counter() - start) * 1000)

    ctx.log.info(f"{site.url} is up: {status} in {ms} ms")

    return {"url": site.url, "status": status, "ms": ms}
