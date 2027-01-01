import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

from .helpers import _escape


class Feed:
    def __init__(self, namespaces: dict[str, str] | None = None) -> None:
        """
        Create Feed class.

        :param namespaces: (optional) dictionary with namespace and it's url.
        :type namespaces: dict[str, str]
        """
        xml_declaration = {"version": "2.0"}
        if namespaces is not None:
            xml_declaration = xml_declaration | namespaces

        self.root: ET.Element = ET.Element("rss", xml_declaration)
        self.channel: ET.Element = ET.SubElement(self.root, "channel")
        self.tree: ET.ElementTree = ET.ElementTree(self.root)
        self.item_list: list[ET.Element] = []

    def _tag(
        self,
        index: int | ET.Element | None,
        tag: str,
        content: str | None = None,
        **kwargs: str,
    ):

        # initialize empty attribute dictionary
        attributes: dict[str, str] = {}

        # add kwargs to attributes
        for attrib, value in kwargs.items():
            attributes[attrib] = value

        # create element
        def element(
            parent_element: ET.Element,
            tag: str,
            attributes: dict[str, str],
            content: str | None,
        ) -> ET.Element:
            element = ET.SubElement(parent_element, tag, attributes)
            if content is not None:
                element.text = content
            return element

        # set specific parent elements depending on type of index
        if isinstance(index, ET.Element):
            return element(index, tag, attributes, content)
        elif index is None:
            return element(self.channel, tag, attributes, content)
        else:
            return element(self.item_list[index], tag, attributes, content)

    def channel_tag(self, tag: str, content: str | None = None, **kwargs: str):
        """
        Create element in channel tag.

        :param tag: name of the element.
        :type tag: string
        :param content: (optional) value enclosed in between the start and end of the element.
        :type content: string
        :param kwargs: (optional) name-value pair in the element.
        :type kwargs: string
        """
        return self._tag(None, tag, content, **kwargs)

    def item_tag(
        self, tag: str, content: str | None = None, index: int = -1, **kwargs: str
    ):
        """
        Create element in already exisisting item tag.

        :param tag: name of the element.
        :type tag: string
        :param content: (optional) value enclosed in between the start and end of the element.
        :type content: string
        :param index: (optional) index of item; defaults to last created.
        :type index: int
        :param kwargs: (optional) name-value pair in the element.
        :type kwargs: string
        """
        return self._tag(index, tag, content, **kwargs)

    def get_post_index(self, title: str) -> int:
        """
        Find the index of an item from the title.

        :param title: exact title of the item.
        :type title: string
        :return: Index number of post if found, ``-1`` if not found.
        :rtype: int
        """
        index = 0
        for index, item in enumerate(self.root.findall(".//item")):
            title_element = item.find("title")
            if title_element is not None and title_element.text == title:
                return index
            index += 1
        return -1  # if title not found return -1 index

    def new_item(
        self, tag: str | None = None, content: str | None = None, **kwargs: str
    ):
        """
        Create new item item tag and optionally add one element.

        :param tag: (optional) name of the element.
        :type tag: string
        :param content: (optional) value enclosed in between the start and end of the element.
        :type content: string
        :param index: (optional) index of item; defaults to last created.
        :type index: int
        :param kwargs: (optional) name-value pair in the element.
        :type kwargs: string
        """
        self.item_list.append(ET.SubElement(self.channel, "item"))
        if tag is not None:
            self.item_tag(tag, content, -1, **kwargs)

    def _date_format(self, date: str | datetime) -> str:
        if isinstance(date, str):
            return date
        else:  # if datetime object
            if date.tzinfo is not None:
                date_str = date.strftime("%a, %d %b %Y %H:%M:%S %z")
            else:
                date_str = date.strftime("%a, %d %b %Y %H:%M:%S +0000")  # assume utc

        return date_str

    def _parse_kwargs(self, func_map, **kwargs):
        """
        Parse kwargs and run function if in map
        :param func_map: map of names and functions.
        :type func_map: dict[str, func]
        :param kwargs: arguments from function call.
        :type kwargs: dict
        """
        for func, value in kwargs.items():
            if func in func_map:
                mapped_function = func_map[func]
                if isinstance(value, tuple):
                    mapped_function(*value)
                else:
                    mapped_function(value)

    def write(self, path: Path | str):
        """
        Write tree to .xml file.

        :param path: location of output file.
        :type path: path object or string
        """
        self.tree = ET.ElementTree(self.root)
        self.tree.write(path, xml_declaration=True, encoding="UTF-8")

    # shared tags

    # channel tags

    def title(self, text):
        """
        Set title.

        :param text: title.
        :type text: string
        """
        self.channel_tag("title", text)

    def link(self, url: str):
        """
        Set link to show's external website.

        :param url: url pointing to a website.
        :type url: string
        """
        self.channel_tag("link", quote(url, safe="/:"))

    def description(self, text: str, cdata: bool = False):
        """
        Set description.

        :param text: description.
        :type text: string
        :param cdata: whether or not rich html is included. Ex. ``<a>``, ``<p>``, ``<li>``, etc.
        :type cdata: bool
        """
        if cdata:
            self.channel_tag("description", f"<![CDATA[ {text} ]]>")
        else:
            self.channel_tag("description", text)

    def language(self, text: str):
        """
        Set show language.

        :param text: language from the `ISO 639 <https://www.loc.gov/standards/iso639-2/php/code_list.php>`_ specification.
        :type text: string
        """
        self.channel_tag("language", text)

    def copyright(self, text: str):
        """
        Set show copyright information.

        :param text: copyright information.
        :type text: string
        """
        self.channel_tag("copyright", _escape(text))

    def web_master(self, text: str):
        """
        Set the email address for person responsible for technical issues.

        Example: betty@herald.com (Betty Guernsey)

        :param text: email address w/ accompanying text.
        :type text: string
        """
        self.channel_tag("webMaster", text)

    def pub_date(self, date: str | datetime):
        """
        Set date of last publication.

        :param date: Either a string of date following the `RFC 2822 specification <https://datatracker.ietf.org/doc/html/rfc2822#section-3.3>`_ exactly, or datetime object with optional tzinfo (assumes utc).
        :type date: string or datetime object
        :param index: (optional) index of post; defaults to last created.
        """
        self.channel_tag("pubDate", self._date_format(date))

    def last_build_date(self, date: str | datetime):
        """
        Set date of last time content was changed.

        :param date: Either a string of date following the `RFC 2822 specification <https://datatracker.ietf.org/doc/html/rfc2822#section-3.3>`_ exactly, or datetime object with optional tzinfo (assumes utc).
        :type date: string or datetime object
        :param index: (optional) index of post; defaults to last created.
        """
        self.channel_tag("lastBuildDate", self._date_format(date))

    def category(self, text: str):
        """
        Set category of channel.

        :param category: category name.
        :type category: string
        """
        self.channel_tag("category", text)

    def generator(self, url: str):
        """
        Set url of rss generator website.

        :param url: url pointing to rss generator website.
        :type url: string
        """
        self.channel_tag("generator", quote(url, safe="/:"))

    def docs(self, url: str):
        """
        Set url that points to RSS specification.

        :param url: url pointing to the RSS specification.
        :type url: string
        """
        self.channel_tag("docs", quote(url, safe="/:"))

    def cloud(
        self, domain: str, port: int, path: str, registerProcedure: str, protocol: str
    ):
        """
        Declare a web service that supports the `RSSCloud API <https://www.rssboard.org/rsscloud-interface>`_. Allows notifications of changes

        :param domain: url of web service.
        :type domain: string
        :param port: port of web service.
        :type port: int
        :param path: page of web service.
        :type path: string
        :param registerProcedure: name of procedure the cloud shoud call on an update.
        :type registerProcedure: string
        :param protocol: type of web service ("XML-RPC", "soap", or "http-post" for REST).
        :type protocol: string
        """
        self.channel_tag(
            "cloud",
            domain=domain,
            port=str(port),
            path=path,
            registerProcedure=registerProcedure,
            protocol=protocol,
        )

    def ttl(self, num: int):
        """
        Set number of minutes a channel can be cached before refreshing from source

        :param num: number of minutes
        :type num: int
        """
        self.channel_tag("ttl", str(num))

    def image(self, url: str, title: str, link: str):
        """
        Set url that points to RSS specification.
        Set image that can be displayed with the channel.

        :param url: url pointing to a ``.gif``, ``.jpg``, or ``.png``.
        :type url: string
        :param title: name of the image (should be the same as the <title> channel tag).
        :type title: string
        :param link: url of the site (should be the same as the <link> channel tag).
        :type link: string
        """
        image_tag = self.channel_tag("image")
        self._tag(image_tag, "url", url)
        self._tag(image_tag, "title", title)
        self._tag(image_tag, "link", link)

    # TODO: rating
    # TODO: textInput

    def skip_hours(self, *hours: int):
        r"""
        Set hours of the day (GMT) where aggregators should skip updating the feed.

        :param \*hours: pass in number for hour, each 0-23.
        :type \*hours: int
        """
        hours_tag = self.channel_tag("skipHours")
        for hour in hours:
            self._tag(hours_tag, "hour", str(hour))

    def skip_days(self, *text: str):
        r"""
        Set hours of the day (GMT) where aggregators should skip updating the feed.
        Set days of the week where aggregators should skip updating the feed.

        :param \*text: pass in days of week, each \"Monday\", \"Tuesday\", etc.
        :type \*text: str
        """

        days_tag = self.channel_tag("skipDays")
        for day in text:
            self._tag(days_tag, "day", day)

    # item tags

    def item_title(self, title: str, index: int = -1):
        """
        Set title for post.

        :param title: post title.
        :type title: string
        :param index: (optional) index of post; defaults to last created.
        :type index: int
        """
        self.item_tag("title", title, index=index)

    def item_link(self, url: str, index: int = -1):
        """
        Set link to an external website, or item.

        :param url: url pointing to a webpage.
        :type url: string
        :param index: (optional) index of post; defaults to last created.
        :type index: int
        """
        self.item_tag("link", quote(url, safe="/:"), index=index)

    def item_description(self, text: str, cdata: bool = False, index: int = -1):
        """
        Set item description.

        :param text: description.
        :type text: string
        :param cdata: whether or not rich html is included. Ex. ``<a>``, ``<p>``, ``<li>``, etc.
        :type cdata: bool
        :param index: (optional) index of post; defaults to last created.
        :type index: int
        """
        if cdata:
            self.item_tag("description", f"<![CDATA[ {text} ]]>", index=index)
        else:
            self.item_tag("description", _escape(text), index=index)

    def item_author(self, text: str, index: int = -1):
        """
        Set email address of the author of the item.

        :param text: email address.
        :type text: string
        :param index: (optional) index of post; defaults to last created.
        :type index: int
        """
        self.item_tag("author", text, index=index)

    def item_enclosure(self, url: str, file_size: int, type: str, index: int = -1):
        """
        Describe a media object attatched to the item.

        :param url: url pointing to a mp3 file.
        :type url: string
        :param length: file size of file in bytes.
        :type length: int
        :param type: mime type of file (usually ``audio/mpeg``). Options ``audio/x-m4a``, ``audio/mpeg``, ``video/quicktime``, ``video/mp4``, ``video/x-m4v``, ``application/pdf``.

        :type type: string
        :param index: (optional) index of post; defaults to last created.
        :type index: int

        """
        self.item_tag(
            "enclosure",
            index=index,
            url=quote(url, safe="/:"),
            length=str(file_size),
            type=type,
        )

    def item_guid(self, text: str, index: int = -1):
        """
        Set guid (globally unique identifier) for an item.

        :param text: unique text.
        :type text: string
        :param index: (optional) index of post; defaults to last created.
        :type index: int
        """
        self.item_tag("guid", text, index=index)

    def item_date(self, date: str | datetime, index: int = -1):
        """
        Set date of the post's release.

        :param date: Either a string of date following the `RFC 2822 specification <https://datatracker.ietf.org/doc/html/rfc2822#section-3.3>`_ exactly, or datetime object with optional tzinfo (assumes utc).
        :type date: string or datetime object
        :param index: (optional) index of post; defaults to last created.
        :type index: int
        """
        self.item_tag("pubdate", self._date_format(date), index=index)

    def item_source(self, url: str, text: str, index: int = -1):
        """
        Set source of
        Set the url of the rss channel where the item originated from.

        :param url: url pointing to source.
        :type url: string
        :param text: name of source.
        :type text: string
        :param index: (optional) index of post; defaults to last created.
        :type index: int
        """
        self.item_tag("source", text, url=quote(url, safe="/:"), index=index)

    def item(self, **kwargs):
        """
        Add a new item, using optional keyword arguments to add tags. Each parameter is calling a specific item tag function with ``item_{keyword}`` format.

        :param title: (optional) item title.
        :type title: string
        :param link: (optional) item link.
        :type link: string
        :param description: (optional) ``(text, cdada)``.
        :type description: tuple[str, bool]
        :param enclosure: (optional) (url, file_size, type).
        :type enclosure: tuple[str, int, str]
        :param guid: (optional) item guid.
        :type guid: string
        :param date: (optional) item date.
        :type date: str | datetime
        """
        self.new_item()

        func_map = {
            "title": self.item_title,
            "link": self.item_link,
            "description": self.item_description,
            "author": self.item_author,
            "enclosure": self.item_enclosure,
            "guid": self.item_guid,
            "date": self.item_date,
            "source": self.item_source,
        }

        self._parse_kwargs(func_map, **kwargs)
