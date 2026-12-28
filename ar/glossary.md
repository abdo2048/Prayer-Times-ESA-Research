---
title: "مسرد المصطلحات"
layout: localized
permalink: /ar/glossary/
has_toc: false
lang: ar
direction: rtl
translation_url: /glossary/
translation_status: translated
description: "شرح المصطلحات الفلكية والمنهجية المستخدمة في دراسة مواقيت الصلاة."
nav_order: 12
---

# مسرد المصطلحات

يعرض هذا المسرد المصطلحات المستخدمة في تقارير الدراسة. وتستند الشروح المختصرة التي تظهر عند تمرير المؤشر على المصطلحات إلى التعريفات نفسها الواردة هنا.

{% for pair in site.data.glossary %}
{% assign key = pair[0] %}
{% assign entry = pair[1] %}
<h2 id="{{ key }}">{{ entry.term_ar }}</h2>
<p><strong>المصطلح بالإنجليزية:</strong> <span lang="en" dir="ltr">{{ entry.term }}</span></p>
<p>{{ entry.definition_ar }}</p>
{% endfor %}
