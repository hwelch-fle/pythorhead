import logging
from collections.abc import Callable
from enum import Enum
from typing import Any

import requests
import semver

from pythorhead import get_version
from pythorhead.auth import Authentication
from pythorhead.types.api.site import Image, NodeInfo

logger = logging.getLogger(__name__)


class Request(Enum):
    GET = "GET"
    PUT = "PUT"
    POST = "POST"


REQUEST_MAP: dict[Request, Callable[..., requests.Response]] = {
    Request.GET: requests.get,
    Request.PUT: requests.put,
    Request.POST: requests.post,
}


EmptyDict = dict[str, Any]


class Requestor:
    _nodeinfo: NodeInfo | None = None
    domain: str | None = None
    raise_exceptions: bool | None = False
    request_timeout: int | None = 3
    logged_in_username: str | None = None
    current_password: str | None = None

    def __init__(self, raise_exceptions: bool = False, request_timeout: int = 3):
        self._auth = Authentication()
        self.set_api_base_url = self._auth.set_api_base_url
        self.raise_exceptions = raise_exceptions
        self.request_timeout = request_timeout

    def _is_ok(self, r: requests.Response) -> bool:
        if r.ok:
            return True

        endpoint_message = f' on endpoint {r.request.url}'
        error = f"Error encountered while {r.request.method}{endpoint_message}: {r.text}"
        if not self.raise_exceptions:
            logger.error(error)
            return False
        raise Exception(error)

    @property
    def nodeinfo(self) -> NodeInfo | EmptyDict:
        if self._nodeinfo:
            return self._nodeinfo
        try:
            headers = {
                "Sec-Fetch-Dest": "document",
                "Sec-Fetch-Mode": "navigate",
                "Sec-Fetch-Site": "cross-site",
                "Sec-Fetch-User": "?1",
                "Sec-GPC": "1",
                "User-Agent": f"pythorhead/{get_version()}",
            }
            self._nodeinfo = requests.get(
                f"{self.domain}/nodeinfo/2.0.json",
                headers=headers,
                timeout=self.request_timeout,
            ).json()
            return self._nodeinfo or {}
        except Exception as err:
            if not self.raise_exceptions:
                logger.error(f"Problem encountered retrieving Lemmy nodeinfo: {err}")
                return {}
            raise err

    def get_instance_version(self):
        return semver.Version.parse(self.nodeinfo["software"]["version"])

    def set_domain(self, domain: str):
        self.domain = domain
        self._auth.set_api_base_url(self.domain)
        software = self.nodeinfo.get("software", {}).get("name")
        if software != "lemmy":
            logger.error(f"Domain name does not appear to contain a lemmy software, but instead '{software}")
            return
        logger.info(f"Connected succesfully to Lemmy v{self.nodeinfo['software']['version']} instance {self.domain}")

    def api(self, method: Request, endpoint: str, **kwargs: Any) -> Any | None:
        logger.info(f"Requesting API {method} {endpoint}")
        headers = {
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-User": "?1",
            "Sec-GPC": "1",
            "User-Agent": f"pythorhead/{get_version()}",
        }
        if self._auth.token:
            # < 0.19 requires a different auth method
            if self.get_instance_version().compare("0.19.0") < 0:
                if (data := kwargs.get("json")) is not None:
                    data["auth"] = self._auth.token
                if (data := kwargs.get("params")) is not None:
                    data["auth"] = self._auth.token
            else:
                headers["Authorization"] = f"Bearer {self._auth.token}"
        r = REQUEST_MAP[method](
            f"{self._auth.api_url}{endpoint}",
            headers=headers,
            timeout=self.request_timeout,
            **kwargs,
        )

        return r.json() if self._is_ok(r) else None

    def image(self, method: Request, **kwargs: Any) -> Image | None:
        logger.info(f"Requesting image {method}")
        cookies = {}
        if self._auth.token:
            cookies["jwt"] = self._auth.token
        r = REQUEST_MAP[method](
            self._auth.image_url,
            cookies=cookies,
            timeout=self.request_timeout,
            **kwargs,
        )
        return r.json() if self._is_ok(r) else None

    def image_del(self, method: Request, image_delete_url: str, **kwargs: Any) -> Image | None:
        logger.info(f"Deleting image {method}")
        cookies = {}
        if self._auth.token:
            cookies["jwt"] = self._auth.token
        r = REQUEST_MAP[method](
            image_delete_url,
            cookies=cookies,
            timeout=self.request_timeout,
            **kwargs,
        )
        return r.json() if self._is_ok(r) else None

    def log_in(self, username_or_email: str, password: str, totp: str | None = None) -> bool:
        self.logged_in_username = username_or_email
        self.current_password = password
        return self._log_in(totp)

    def _log_in(self, totp: str | None = None) -> bool:
        payload = {
            "username_or_email": self.logged_in_username,
            "password": self.current_password,
            "totp_2fa_token": totp,
        }
        if data := self.api(Request.POST, "/user/login", json=payload):
            self._auth.set_token(data["jwt"])
        else:
            self.logged_in_username = None
            self.current_password = None
        return self._auth.token is not None

    def log_out(self) -> None:
        self._auth.token = None
        self.logged_in_username = None

    def is_logged_in(self) -> bool:
        return self.logged_in_username is not None
