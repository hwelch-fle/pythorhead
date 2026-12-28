from typing import Any, List, Optional, Union

from datetime import datetime
from pythorhead.requestor import Request, Requestor
from pythorhead.types import LanguageType, ListingType, SortType


class Community:
    def __init__(self, _requestor: Requestor):
        self._requestor = _requestor

    def create(
        self,
        name: str,
        title: str,
        description: str | None = None,
        icon: str | None = None,
        banner: str | None = None,
        nsfw: bool | None = None,
        posting_restricted_to_mods: bool | None = None,
        discussion_languages: list[int | LanguageType] | None = None,
    ) -> dict | None:
        """
        Create a community

        Args:
            name (str)
            title (str)
            description (str, optional): Defaults to None
            icon (str, optional): Defaults to None
            nsfw (bool, optional): Defaults to None
            posting_restricted_to_mods (bool, optional): Defaults to None
            discussion_languages: (list[int | LanguageType], optional): Defaults to None

        Returns:
            dict | None: post data if successful
        """
        new_community: dict[str, Any] = {
            "name": name,
            "title": title,
        }
        if description is not None:
            new_community["description"] = description
        if icon is not None:
            new_community["icon"] = icon
        if nsfw is not None:
            new_community["nsfw"] = nsfw
        if [posting_restricted_to_mods] is not None:
            new_community["[posting_restricted_to_mods]"] = [posting_restricted_to_mods]
        if discussion_languages is not None:
            new_community["discussion_languages"] = [
                language.value for language in discussion_languages if isinstance(language, LanguageType)
            ]

        return self._requestor.api(Request.POST, "/community", json=new_community)

    def edit(
        self,
        community_id: int,
        title: str | None = None,
        description: str | None = None,
        icon: str | None = None,
        banner: str | None = None,
        nsfw: bool | None = None,
        posting_restricted_to_mods: bool | None = None,
        discussion_languages: list[int | LanguageType] | None = None,
    ) -> dict | None:
        """
        Edit a community

        Args:
            name (str)
            title (str)
            description (str, optional): Defaults to None
            icon (str, optional): Defaults to None
            nsfw (bool, optional): Defaults to None
            posting_restricted_to_mods (bool, optional): Defaults to None
            discussion_languages: (list[int | LanguageType], optional): Defaults to None

        Returns:
            dict | None: post data if successful
        """
        params: dict[str, Any] = {key: value for key, value in locals().items() if value is not None and key != "self"}
        if discussion_languages is not None:
            params["discussion_languages"] = [
                language.value for language in discussion_languages if isinstance(language, LanguageType)
            ]
        return self._requestor.api(Request.PUT, "/community", json=params)

    def get(self, id: int | None = None, name: str | None = None) -> dict | None:
        """
        Get a community by id or name

        Args:
            id (int | None): Defaults to None
            name (str | None): Defaults to None

        Returns:
            dict | None: community data if successful
        """
        get_community: dict = {}

        if id is not None:
            get_community["id"] = id
        if name is not None:
            get_community["name"] = name

        return self._requestor.api(Request.GET, "/community", params=get_community)

    def list(  # noqa: A003
        self,
        limit: int | None = None,
        page: int | None = None,
        sort: SortType | None = None,
        type_: ListingType | None = None,
    ) -> list[dict]:
        """

        Get communities, with various filters.

        Args:
            limit (int | None, optional): Defaults to None.
            page (int | None, optional): Defaults to None.
            sort (SortType | None, optional): Defaults to None.
            type_ (ListingType | None, optional): Defaults to None. 

        Returns:
            list[dict]: list of communities
        """

        params: list[str, Any] = {key: value for key, value in locals().items() if value is not None and key != "self"}
        if data := self._requestor.api(Request.GET, "/community/list", params=params):
            return data["communities"]
        return []

    def follow(self, id: int, follow: bool | None = True):
        """

        Subscribe to the community with supplied id.
        Args:
            id (int)
            follow (bool | None, optional): Defaults to True

        Returns:
            dict | None: community info if successful

        """

        follow_community: dict = {}
        follow_community["community_id"] = id
        follow_community["follow"] = follow

        if data := self._requestor.api(Request.POST, "/community/follow", json=follow_community):
            return data["community_view"]
        return None

    def purge(self, id: int, reason: str] = None) -> dict | None:
        """
        Admin  purge / delete a community from the database

        Args:
            id (int)
            reason (str | None): Defaults to None

        Returns:
            dict | None: purge result if successful
        """

        purge_community: dict[str, Any] = {
            "community_id": id,
        }

        if reason is not None:
            purge_community["reason"] = reason

        return self._requestor.api(Request.POST, "/admin/purge/community", json=purge_community)
        
    def add_mod_to_community(self, added: bool, community_id: int, person_id: int) -> dict | None:
        """

        Add a mod to community

        Args:
            added (bool)
            community_id (int)
            person_id (bool)

        Returns:
            dict | None: 
        """

        addmodtocommunity = {
            "added": added,
            "community_id": community_id,
            "person_id": person_id
        }
        return self._requestor.api(Request.POST, "/community/mod", json=addmodtocommunity)
    
    def ban_user(
            self, 
            ban: bool = True, 
            expires: datetime | int | None = None, 
            person_id: int = None,
            community_id: int = None,
            reason: str | None = None, 
            remove_data: bool | None = None
        ) -> dict | None:
        """

        Ban user from community

        Args:
            ban (bool): Defaults to True. False Unbans the user
            expires (datetime | int | None): Unix time of ban expiration as an integer or a datetime object. Defaults to None for permanent ban.
            person_id (int): Defaults to None
            community_id (int): Defaults to None
            reason (str | None): Defaults to None
            remove_data (bool | None): Defaults to None 
        
        Returns:
            dict | None: 
        """
    
        banFromCommunity: dict[str, Any] = {"ban": ban, "person_id": person_id, "community_id": community_id}

        if expires is not None:
            if isinstance(expires, datetime):
                # Convert the datetime to Unix time
                expires = int(expires.timestamp())
            banFromCommunity["expires"] = expires
        if reason is not None:
            banFromCommunity["reason"] = reason
        if remove_data is not None:
            banFromCommunity["remove_data"] = remove_data

        return self._requestor.api(Request.POST, "/community/ban_user", json=banFromCommunity)
    
    def hide(
            self,
            community_id: int,
            reason: str | None = None,
            hidden: bool = False,
        ) -> dict | None:
            """
            Hide a communtiy from public / "All" view (Admin only)

            Args:
                community ID(int)
                reason (str, optional): Defaults to None
                hidden (bool): Defaults to False
                
            Returns:
                dict | None: 
            """
            params: dict[str, Any] = {key: value for key, value in locals().items() if value is not None and key != "self"}
            return self._requestor.api(Request.PUT, "/community/hide", json=params)


