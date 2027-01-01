# feedwriter documentation

This library has two main classes:

- `Feed`: contains only functions to create a rss feed and add elements
- `PodcastFeed`: has specific functions to create elements for podcast players.

## `PodcastFeed` Class

The `PodcastFeed` class is the child class to `Feed`, and inherits all of the functionality found in `Feed`.

To get started with creating a podcast RSS feed, go to the [Podcast tags guide](podcast_tags_guide.md) page where you will find which tags are required, recommended and situational for podcast players. When you need more information about a function, you can click on the link on the [podcast tags guide](podcast_tags_guide.md) page and it will take you to the [PodcastFeed API reference](podcastfeed_class.md).

## `Feed` Class

The `Feed` class is relatively simple, and with that only has one page (currently) of documentation, and it is the :doc:`Feed`.

## Table of Contents

```{toctree}
:maxdepth: 2
:caption: Contents:

feed_class.md

podcastfeed_class.md
podcast_tags_guide.md
```
