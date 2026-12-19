---
layout: page
title: Corrections
permalink: /corrections/
description: "What we got wrong, what is right, and how we fix it."
---

# Corrections

When we get something wrong, we say so. The page is fixed and carries a notice at the top that says what it first said and what is right. Since December 18, 2026, if the error also went out on X, Bluesky or Mastodon, the correction goes there too.

If the main claim of a piece turns out to be false, we retract it. The piece stays up, marked as retracted, with the reason. We don't delete mistakes.

News that comes out after we publish isn't a correction. It goes in a later piece.

Found an error? Send a DM on X to [@itsalreadywhen](https://x.com/itsalreadywhen).

## The record

{% for c in site.data.corrections %}
**{% if c.kind == "retraction" %}Retraction{% else %}Correction{% endif %}, {{ c.date }}.** [{{ c.title }}]({{ c.url | relative_url }})<br>
{{ c.text }}

{% endfor %}
