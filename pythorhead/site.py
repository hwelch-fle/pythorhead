from typing import Any, List, Optional, Union

from pythorhead.requestor import Request, Requestor
from pythorhead.types import LanguageType, ListingType


class Site:
    def __init__(self, _requestor: Requestor):
        self._requestor = _requestor

    def get(
        self,
    ) -> dict | None:
        """
        Get site details.

        Returns:
            dict: site view
        """
        return self._requestor.api(Request.GET, "/site")

    def edit(
        self,
        name: str | None = None,
        sidebar: str | None = None,
        description: str | None = None,
        icon: str | None = None,
        banner: str | None = None,
        enable_downvotes: bool | None = None,
        enable_nsfw: bool | None = None,
        community_creation_admin_only: bool | None = None,
        require_email_verification: bool | None = None,
        application_question: str | None = None,
        private_instance: bool | None = None,
        default_theme: str | None = None,
        default_post_listing_type: ListingType | None = None,
        legal_information: str | None = None,
        application_email_admins: bool | None = None,
        hide_modlog_mod_names: bool | None = None,
        discussion_languages: list[int | LanguageType] | None = None,
        slur_filter_regex: str | None = None,
        actor_name_max_length: int | None = None,
        rate_limit_message: int | None = None,
        rate_limit_message_per_second: int | None = None,
        rate_limit_post: int | None = None,
        rate_limit_post_per_second: int | None = None,
        rate_limit_register: int | None = None,
        rate_limit_register_per_second: int | None = None,
        rate_limit_image: int | None = None,
        rate_limit_image_per_second: int | None = None,
        rate_limit_comment: int | None = None,
        rate_limit_comment_per_second: int | None = None,
        rate_limit_search: int | None = None,
        rate_limit_search_per_second: int | None = None,
        federation_enabled: bool | None = None,
        federation_debug: bool | None = None,
        federation_worker_count: int | None = None,
        captcha_enabled: bool | None = None,
        captcha_difficulty: str | None = None,
        allowed_instances: list[str] | None = None,
        blocked_instances: list[str] | None = None,
        taglines: list[str] | None = None,
        registration_mode: str | None = None,
        reports_email_admins: bool | None = None,
    ) -> dict | None:
        """

        Edit site details

        Args:
            name (str, optional): Defaults to None.
            sidebar (str, optional): Defaults to None.
            description (str, optional): Defaults to None.
            icon (str, optional): Defaults to None.
            banner (str, optional): Defaults to None.
            enable_downvotes (bool, optional): Defaults to None.
            enable_nsfw (bool, optional): Defaults to None.
            community_creation_admin_only (bool, optional): Defaults to None.
            require_email_verification (bool, optional): Defaults to None.
            application_question (str, optional): Defaults to None.
            private_instance (bool, optional): Defaults to None.
            default_theme (str, optional): Defaults to None.
            default_post_listing_type (ListingType, optional): Defaults to None.
            legal_information (str, optional): Defaults to None.
            application_email_admins (bool, optional): Defaults to None.
            hide_modlog_mod_names (bool, optional): Defaults to None.
            discussion_languages: (list[int | LanguageType], optional): Defaults to None
            slur_filter_regex (str, optional): Defaults to None.
            actor_name_max_length (int, optional): Defaults to None.
            rate_limit_message (int, optional): Defaults to None.
            rate_limit_message_per_second (int, optional): Defaults to None.
            rate_limit_post (int, optional): Defaults to None.
            rate_limit_post_per_second (int, optional): Defaults to None.
            rate_limit_register (int, optional): Defaults to None.
            rate_limit_register_per_second (int, optional): Defaults to None.
            rate_limit_image (int, optional): Defaults to None.
            rate_limit_image_per_second (int, optional): Defaults to None.
            rate_limit_comment (int, optional): Defaults to None.
            rate_limit_comment_per_second (int, optional): Defaults to None.
            rate_limit_search (int, optional): Defaults to None.
            rate_limit_search_per_second (int, optional): Defaults to None.
            federation_enabled (bool, optional): Defaults to None.
            federation_debug (bool, optional): Defaults to None.
            federation_worker_count (int, optional): Defaults to None.
            captcha_enabled (bool, optional): Defaults to None.
            captcha_difficulty (str, optional): Defaults to None.
            allowed_instances (List(str), optional): Defaults to None.
            blocked_instances (List(str), optional): Defaults to None.
            taglines (List(str), optional): Defaults to None.
            registration_mode Defaults to None.
            reports_email_admins (bool, optional): Defaults to None.
        Returns:
            dict | None: post data if successful
        """
        if discussion_languages:
            discussion_languages = [l.value for l in discussion_languages if isinstance(l, LanguageType)]
        edit_site: dict[str, Any] = {
            key: value for key, value in locals().items() if value is not None and key != "self"
        }
        if len(edit_site) == 0:
            raise Exception("Must provide at least one site property to change")

        return self._requestor.api(Request.PUT, "/site", json=edit_site)
