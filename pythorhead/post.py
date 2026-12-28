from typing import Any, List, Literal, Optional, Union

from pythorhead.requestor import Request, Requestor
from pythorhead.types import FeatureType, LanguageType, ListingType, SortType


class Post:
    def __init__(self, _requestor: Requestor):
        self._requestor = _requestor

    def get(
        self,
        post_id: int,
        comment_id: int | None = None,
    ) -> dict | None:
        """
        Get a post.

        Args:
            post_id (int)
            comment_id (int, optional) Defaults to None.

        Returns:
            dict: post view
        """
        get_post = {
            "id": post_id,
        }

        if comment_id is not None:
            get_post["comment_id"] = comment_id

        return self._requestor.api(Request.GET, "/post", params=get_post)

    def list(  # noqa: A003
        self,
        community_id: int | None = None,
        community_name: str | None = None,
        limit: int | None = None,
        page: int | None = None,
        saved_only: bool | None = None,
        sort: SortType | None = None,
        type_: ListingType | None = None,
    ) -> list[dict]:
        """

        Get posts, with various filters.

        Args:
            community_id (int, optional): Defaults to None.
            community_name (str, optional): Defaults to None.
            limit (int, optional): Defaults to None.
            page (int, optional): Defaults to None.
            saved_only (bool, optional): Defaults to None.
            sort (SortType, optional): Defaults to None.
            type_ (ListingType, optional): Defaults to None.

        Returns:
            list[dict]: list of posts
        """
        list_post: dict = {}

        if community_id is not None:
            list_post["community_id"] = community_id
        if community_name is not None:
            list_post["community_name"] = community_name
        if limit is not None:
            list_post["limit"] = limit
        if page is not None:
            list_post["page"] = page
        if saved_only is not None:
            list_post["saved_only"] = saved_only
        if sort is not None:
            list_post["sort"] = sort.value
        if type_ is not None:
            list_post["type_"] = type_.value
        if data := self._requestor.api(Request.GET, "/post/list", params=list_post):
            return data["posts"]
        return []

    def create(
        self,
        community_id: int,
        name: str,
        url: str | None = None,
        body: str | None = None,
        alt_text: str | None = None,
        nsfw: bool | None = None,
        honeypot: str | None = None,
        language_id: int, LanguageType | None = None,
    ) -> dict | None:
        """
        Create a post

        Args:
            community_id (int)
            name (str)
            url (str, optional): Defaults to None.
            body (str, optional): Defaults to None.
            alt_text (ste, optional): Defaults to None. Lemmy 0.19.4+
            nsfw (bool, optional): Defaults to None.
            honeypot (str, optional): Defaults to None.
            language_id (int | LanguageType, optional): Defaults to None.

        Returns:
            dict | None: post data if successful
        """
        new_post = {
            "community_id": community_id,
            "name": name,
        }

        if url is not None:
            new_post["url"] = url
        if body is not None:
            new_post["body"] = body
        if alt_text is not None:
            new_post["alt_text"] = alt_text
        if nsfw is not None:
            new_post["nsfw"] = nsfw
        if honeypot is not None:
            new_post["honeypot"] = honeypot
        if language_id is not None:
            if isinstance(language_id, LanguageType):
                new_post["language_id"] = language_id.value
            else:
                new_post["language_id"] = language_id

        return self._requestor.api(Request.POST, "/post", json=new_post)

    def delete(self, post_id: int, deleted: bool) -> dict | None:
        """
        Deletes / Restore a post

        Args:
            post_id (int)
            deleted (bool)

        Returns:
            dict | None: post data if successful
        """
        delete_post = {
            "post_id": post_id,
            "deleted": deleted,
        }
        return self._requestor.api(Request.POST, "/post/delete", json=delete_post)

    def remove(self, post_id: int, removed: bool, reason: str] = None) -> dict | None:
        """

        Moderator remove / restore a post.

        Args:
            post_id (int)
            removed (bool)
            reason (str, optional): Defaults to None.

        Returns:
            dict | None: post data if successful
        """
        remove_post = {
            "post_id": post_id,
            "removed": removed,
        }
        if reason is not None:
            remove_post["reason"] = reason

        return self._requestor.api(Request.POST, "/post/remove", json=remove_post)

    def edit(
        self,
        post_id: int,
        name: str | None = None,
        url: str | None = None,
        body: str | None = None,
        alt_text: str | None = None,
        nsfw: bool | None = None,
        language_id: int, LanguageType | None = None,
    ) -> dict | None:
        """

        Edit a post

        Args:
            post_id (int)
            name (str, optional): Defaults to None.
            url (str, optional): Defaults to None.
            body (str, optional): Defaults to None.
            alt_text (str, optional): Defaults to None. Lemmy 0.19.4+
            nsfw (bool, optional): Defaults to None.
            language_id (int | LanguageType, optional): Defaults to None.

        Returns:
            dict | None: post data if successful
        """
        edit_post: dict[str, Any] = {
            "post_id": post_id,
        }
        if name is not None:
            edit_post["name"] = name
        if url is not None:
            edit_post["url"] = url
        if body is not None:
            edit_post["body"] = body
        if alt_text is not None:
            edit_post["alt_text"] = alt_text
        if nsfw is not None:
            edit_post["nsfw"] = nsfw
        if language_id is not None:
            if isinstance(language_id, LanguageType):
                edit_post["language_id"] = language_id.value
            else:
                edit_post["language_id"] = language_id

        return self._requestor.api(Request.PUT, "/post", json=edit_post)

    def like(self, post_id: int, score: Literal[-1, 0, 1]) -> dict | None:
        """
        Like / Dislike a post

        Args:
            post_id (int)
            score (int)

        Returns:
            dict | None: post data if successful
        """
        like_post = {
            "post_id": post_id,
            "score": score,
        }
        return self._requestor.api(Request.POST, "/post/like", json=like_post)

    def save(self, post_id: int, saved: bool) -> dict | None:
        """

        Add / Remove a post to saved posts

        Args:
            post_id (int)
            saved (bool)

        Returns:
            dict | None: post data if successful
        """
        save_post = {
            "post_id": post_id,
            "save": saved,
        }
        return self._requestor.api(Request.PUT, "/post/save", json=save_post)

    def report(self, post_id: int, reason: str) -> dict | None:
        """

        Report a post

        Args:
            post_id (int)
            reason (str)

        Returns:
            dict | None: post report data if successful
        """
        report_post = {
            "post_id": post_id,
            "reason": reason,
        }
        return self._requestor.api(Request.POST, "/post/report", json=report_post)

    def feature(self, post_id: int, feature: bool, feature_type: FeatureType) -> dict | None:
        """

        Add / Remove Feature from a post

        Args:
            post_id (int)
            feature (bool)
            feature_type (FeatureType)

        Returns:
            dict | None: post data if successful
        """

        feature_post = {
            "post_id": post_id,
            "featured": feature,
            "feature_type": feature_type.value,
        }
        return self._requestor.api(Request.POST, "/post/feature", json=feature_post)

    def lock(self, post_id: int, locked: bool) -> dict | None:
        """

        A moderator can lock a post ( IE disable new comments )

        Args:
            post_id (int)
            locked (bool)

        Returns:
            dict | None: post data if successful
        """

        lock_post = {
            "post_id": post_id,
            "locked": locked,
        }
        return self._requestor.api(Request.POST, "/post/lock", json=lock_post)

    def hide(self, post_id: int, hide: bool) -> dict | None:
        """

        Hide a post

        Args:
            post_id (int)
            hide (bool)

        Returns:
            dict | None: post data if successful
        """
        hide_post = {
            "post_ids": [post_id],
            "hide": hide,
        }
        return self._requestor.api(Request.POST, "/post/hide", json=hide_post)

    def mark_as_read(self, post_id: int, read: bool) -> dict | None:
        """

        Mark a post as read

        Args:
            post_id (int)
            read (bool)

        Returns:
            dict | None: post data if successful
        """
        # < 0.19.4 allows a single post only
        if self._requestor.get_instance_version().compare("0.19.4") < 0:
            mark_as_read_post = {
                "post_id": post_id,
                "read": read,
            }
        else:
            mark_as_read_post = {
                "post_ids": [post_id],
                "read": read,
            }
        return self._requestor.api(Request.POST, "/post/mark_as_read", json=mark_as_read_post)

    def mark_multiple_as_read(self, post_ids: list, read: bool) -> dict | None:
        """

        Mark many posts as read

        Args:
            post_ids (list)
            read (bool)

        Returns:
            dict | None: post data if successful
        """
        mark_as_read_posts = {
            "post_ids": post_ids,
            "read": read,
        }
        return self._requestor.api(Request.POST, "/post/mark_as_read", json=mark_as_read_posts)

    def site_metadata(self, url: str) -> dict | None:
        """

        Fetch metadata for any given site.

        Args:
            url (str)

        Returns:
            dict | None: post data if successful
        """

        site_metadata_post = {
            "url": url,
        }
        return self._requestor.api(Request.GET, "/post/site_metadata", params=site_metadata_post)

    def report_list(
            self,
            community_id: int | None = None,
            limit: int | None = None,
            page: int | None = None,
            unresolved_only: bool | None = None,
    ) -> list[dict]:
        """
        Returns a list of reported posts

        https://github.com/LemmyNet/lemmy/blob/main/crates/api/src/post_report/list.rs#L14

        Args:
            community_id: int | None, defaults to None
            unresolved_only: bool | None, defaults to None
            limit: int | None, defaults to None
            page: int | None, defaults to None
        
        Returns:
          list[dict]
        """

        list_reports = {}
        if community_id is not None:
            list_reports["community_id"] = community_id
        if unresolved_only is not None:
            list_reports['unresolved_only'] = unresolved_only
        if limit is not None:
            list_reports["limit"] = limit
        if page is not None:
            list_reports["page"] = page

        if data := self._requestor.api(Request.GET, "/post/report/list", params=list_reports):
            return data["post_reports"]
        return []

    def resolve_report(self, report_id: int) -> dict | None:
        """
        Resolve a post report

        https://github.com/LemmyNet/lemmy/blob/main/crates/api_common/src/post.rs#L202
        
        Args:
            report_id: int
        Returns:
            dict | None
        """
        return self._requestor.api(
            Request.PUT,
            "/post/report/resolve",
            json={
                "report_id": report_id,
                "resolved": True
            })

    def purge(self, id: int, reason: str]) -> dict | None:
        """
        Admin purge / delete a post from the database

        Args:
            id (int)
            reason (str | None): Defaults to None

        Returns:
            dict | None: purge result if successful
        """
        purge_post: dict[str, Any] = {
            "post_id": id,
        }
        if reason is not None:
            purge_post["reason"] = reason

        return self._requestor.api(Request.POST, "/admin/purge/post", json=purge_post)

    __call__ = create


    def list_votes(self, post_id: int, page: int = 1, limit: int = 50) -> dict | None:
        """

        List the likes of a post

        Args:
            post_id (int)
            page (int)
            limit (int)

        Returns:
            dict | None: list of likes if successful
        """
        list_votes_params = {
            "post_id": post_id,
            "page": page,
            "limit": limit,
        }
        return self._requestor.api(Request.GET, "/post/like/list", params=list_votes_params)
