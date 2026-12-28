---
title: "Glossary"
layout: default
nav_order: 12
permalink: /glossary/
lang: en
direction: ltr
translation_url: /ar/glossary/
translation_status: pending
description: "Definitions of the astronomy and data terms used in the ESA prayer-times research."
---

# Glossary

This page defines terms used across the reports. The short definitions in the pop-up notes link back here. Arabic equivalents are editorial proposals for a later translation. They are not final translations.

{% for pair in site.data.glossary %}
{% assign key = pair[0] %}
{% assign entry = pair[1] %}
<h2 id="{{ key }}">{{ entry.term }}</h2>
<p><strong>Meaning in this project:</strong> {{ entry.definition }}</p>
<p><strong>Proposed Arabic equivalent:</strong> <span lang="ar" dir="rtl">{{ entry.arabic_proposal }}</span> <em>(draft)</em></p>
{% endfor %}
