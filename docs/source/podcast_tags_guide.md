# Podcast Tags Guide

The information about the show and episodes of a podcast is transmitted with RSS feeds which use XML. The information in an XML document is found and created in it's tags. For podcast players, there are tags that are required, recommended and situational. For the required tags, they must be present to pass each players feed validation process. For recommended and situational tags, they are not necessarily required, but they can be important depending on the situation.

## Required Tags

The following tags must be present in order to pass validation. If these tags are missing, the show will fail validation, and not be added to the podcast player's catalog.

### Channel Tags

The following commands specified below must be called to be validated.

- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.link_feed`
- {py:meth}`~feedwriter.feed.Feed.title`
- {py:meth}`~feedwriter.feed.Feed.description`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.image`
- {py:meth}`~feedwriter.feed.Feed.language`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.category`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.explicit`
- {py:meth}`~feedwriter.feed.Feed.link`

### Episode Tags

For every single post they must contain the following tags to be validated.

To add the tags, the following commands can be run by themselves, defaulting to the last created post or passing the index. Another option is to run the {py:meth}`~feedwriter.feed.Feed.new_item` function and pass in the corresponding kwargs.

- {py:meth}`~feedwriter.feed.Feed.item_title`
- {py:meth}`~feedwriter.feed.Feed.item_enclosure`
- {py:meth}`~feedwriter.feed.Feed.item_guid`

## Recommended Tags

While these tags are not required to pass feed validation, they can provide helpful information to users.

### Channel Tags

- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.guid`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.author`

### Episode Tags

- {py:meth}`~feedwriter.feed.Feed.item_date`
- {py:meth}`~feedwriter.feed.Feed.item_description`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_duration`
- {py:meth}`~feedwriter.feed.Feed.item_link`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_image`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_explicit`

## Situational Tags

Just like recommended tags, these tags are not necessarily required but they can be useful in certain situations.

### Channel Tags

- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.itunes_title`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.type`
- {py:meth}`~feedwriter.feed.Feed.copyright`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.feed_url_new`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.block`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.complete`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.verify`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.funding`
- {py:meth}`~feedwriter.feed.Feed.generator`

### Episode Tags

- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_itunes_title`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_episode`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_season`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_type`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_chapters`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_transcript`
- {py:meth}`~feedwriter.podcast_feed.PodcastFeed.item_block`
