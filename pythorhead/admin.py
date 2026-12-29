from typing import Any

from pythorhead.requestor import Request, Requestor
from pythorhead.types.api.site import Application

class Admin:
    def __init__(self, _requestor: Requestor):
        self._requestor = _requestor

    def list_applications(
        self,
        limit: int | None = None,
        page: int | None = None,
        unread_only: str | None = None,
    ) -> Application | None:
        """
        Pull applications from site. Note user must be admin.

        Args:
            limit (int | None, optional): Defaults to None.
            page (int | None, optional): Defaults to None.
            undread_only (str | None, optional): Must be "true" or "false". Defaults to false
        Returns:
            dict: list applications
        """
        params: dict[str, Any] = {
            key: value for key, value in locals().items()
            if value is not None
            and key != "self"
        }
        return self._requestor.api(
            Request.GET, "/admin/registration_application/list",
            params=params,
        )

    def process_application(
        self,
        application_id: int,
        approve: bool | None = True,
        deny_reason: str | None = None,
    ) -> Application | None:
        """
        Accept or deny a specific user application. Note user must be admin.

        Args:
            application_id (int): The application application_id.
            approve (bool | None, optional): Defaults to True.
            deny_reason (str | None): Defaults to None.
        Returns:
            dict | None: application data if successful
        """

        process_application = {
            "id": application_id,
            "approve": approve,
        }

        if deny_reason is not None:
            process_application["deny_reason"] = deny_reason

        return self._requestor.api(
            Request.PUT,
            "/admin/registration_application/approve",
            json=process_application,
        )
