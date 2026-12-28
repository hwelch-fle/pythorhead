from datetime import datetime
from typing import Any

from pythorhead.requestor import Request, Requestor
from pythorhead.types import LanguageType, ListingType, SortType


class User:
    def __init__(self, _requestor: Requestor):
        self._requestor = _requestor

    def get(
        self,
        person_id: str | None = None,
        username: str | None = None,
        sort: SortType | None = None,
        page: int | None = None,
        limit: int | None = None,
        community_id: int | None = None,
        saved_only: bool | None = None,
        return_user_object: bool = False,
    ) -> dict | None:
        """
        Get user details with various filters.

        Args:
            person_id (str | None, optional): Defaults to None.
            username (str | None, optional): Defaults to None.
            sort (CommentSortType | None, optional): Defaults to None.
            page (int | None, optional): Defaults to None.
            limit (int | None, optional): Defaults to None.
            community_id (int | None, optional): Defaults to None.
            saved_only (bool | None, optional): Defaults to None.
            return_user_object: (bool | None, optional): If true, returns a LemmyUser object, instead of the raw dict
        Returns:
            dict: user view
        """
        params: dict[str, Any] = {
            key: value for key, value in locals().items()
            if value is not None
            and value is not True
            and key != "self"
        }
        if saved_only:
            params['saved_only'] = 'true'
        return self._requestor.api(Request.GET, "/user", params=params)

    def purge(
            self,
            id: int,  # FIXME: why is this different? It should be person_id
            reason: str | None = None,
        ) -> dict | None:
        """
        Admin purge / delete a person from the database

        Args:
            id (int)
            reason (str | None): Defaults to None

        Returns:
            dict | None: purge result if successful
        """

        user_purge: dict[str, Any] = {"person_id": id}

        if reason is not None:
            user_purge["reason"] = reason

        return self._requestor.api(Request.POST, "/admin/purge/person", json=user_purge)

    def ban(
            self,
            ban: bool = True,
            expires: datetime | int | None = None,
            person_id: int = None,
            reason: str | None = None,
            remove_data: bool | None = None,
        ) -> dict | None:
        """
        Admin/Mod ban person from instance

        Args:
            ban (bool): Defaults to True. False Unbans the user
            expires (datetime | int | None): Unix time of ban expiration as an integer or a datetime object.
                Defaults to None for permanent ban.
            person_id (int): Defaults to None
            reason (str | None): Defaults to None
            remove_data (bool | None): Defaults to None
        """
        user_ban: dict[str, Any] = {"ban": ban, "person_id": person_id}

        if expires is not None:
            if isinstance(expires, datetime):
                # Convert the datetime to Unix time
                expires = int(expires.timestamp())
            user_ban["expires"] = expires
        if reason is not None:
            user_ban["reason"] = reason
        if remove_data is not None:
            user_ban["remove_data"] = remove_data

        return self._requestor.api(Request.POST, "/user/ban", json=user_ban)

    def save_user_settings(
        self,
        show_nsfw: bool | None = None,
        blur_nsfw: bool | None = None,
        auto_expand: bool | None = None,
        show_scores: bool | None = None,
        theme: str | None = None,
        default_sort_type: SortType | None = None,
        default_listing_type: ListingType | None = None,
        interface_language: str | None = None,
        avatar: str | None = None,
        banner: str | None = None,
        display_name: str | None = None,
        email: str | None = None,
        bio: str | None = None,
        matrix_user_id: str | None = None,
        show_avatars: bool | None = None,
        send_notifications_to_email: bool | None = None,
        bot_account: bool | None = None,
        show_bot_accounts: bool | None = None,
        show_read_posts: bool | None = None,
        discussion_languages: int | LanguageType | None = None,
        open_links_in_new_tab: bool | None = None,
        infinite_scroll_enabled: bool | None = None,
        post_listing_mode: str | None = None,
        enable_keyboard_navigation: bool | None = None,
        enable_animated_images: bool | None = None,
        collapse_bot_comments: bool | None = None,

    ) -> dict | None:
        """
        Get user details with various filters.

        Args:
            TBD
        Returns:
            dict: user view
        """
        params: dict[str, Any] = {key: value for key, value in locals().items() if value is not None and key != "self"}
        return self._requestor.api(Request.PUT, "/user/save_user_settings", json=params)
