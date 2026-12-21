# feedwriter

[![tests](https://github.com/alexbsmith5/feedwriter/actions/workflows/tests.yaml/badge.svg)](https://github.com/alexbsmith5/feedwriter/actions/workflows/tests.yaml)
[![PyPI Version](https://img.shields.io/pypi/v/feedwriter)](https://pypi.org/project/feedwriter/)
![PyPI Python Version](https://img.shields.io/pypi/pyversions/feedwriter)

A Python library to generate podcast RSS feeds.

## Supported Clients

This library has functions which are supported on the following podcast players:

- [Apple Podcasts](https://www.apple.com/apple-podcasts/) and players that pull their feeds from the Apple Podcasts Directory.
  - [Overcast](https://overcast.fm/)
  - [Castro](https://castro.fm/)
- [PSP Certified players](https://podstandards.org/)
  - [Pocket Casts](https://pocketcasts.com/)
  - [Podcast Guru](https://podcastguru.io/)
  - [Many more](https://podstandards.org/) (scroll down to "Podcast Players" section)

## Documentation

Documentation is found [on the wiki](https://github.com/alexbsmith5/feedwriter/wiki).

For podcast feeds, start with the [quickstart guide](#quickstart). To find the functions for specific tags, and which are required, recommended, or situational, go to the [Podcast Tags page](https://github.com/alexbsmith5/feedwriter/wiki/Podcast_Tags).

## Quickstart

Install `feedwriter` from [pypi](https://pypi.org/project/feedwriter/).

```bash
pip install feedwriter
```

Below is a code snippet with a simple example of how to use the library to create a podcast feed.

```python
# import class from library
from feedwriter import PodcastFeed

# create PodcastFeed object
feed = PodcastFeed()

# add title of show
feed.title("Example")

# create post with title and guid
feed.item(title="Lorem ipsum", guid="1234")

# create empty post and add tags later
feed.new_item()
feed.item_title("Lorem ipsum dolor")
feed.item_duration(1800)

# write object to file
feed.write("feed.xml")
```
