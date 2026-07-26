from __future__ import annotations

from html import escape
from typing import Any


def _status_badge(status: str) -> str:
    mapping = {
        "高": "bg-emerald-100 text-emerald-800",
        "中": "bg-amber-100 text-amber-800",
        "低": "bg-slate-100 text-slate-700",
    }
    return mapping.get(status, "bg-slate-100 text-slate-700")


def render_find_grad_labs_report(data: dict[str, Any]) -> str:
    prefs = data.get("student_profile", {})
    candidates = data.get("candidates", [])
    top_recommendations = data.get("top_recommendations", [])

    preference_items = "".join(
        f"<li><span class=\"font-semibold\">{escape(str(k))}:</span> {escape(str(v))}</li>"
        for k, v in prefs.items()
    )

    cards = []
    for candidate in candidates:
        tags_html = "".join(
            f'<li class=\"rounded-full bg-stone-100 px-3 py-1 text-sm text-slate-700\">{escape(str(tag))}</li>'
            for tag in candidate.get("tags", [])
        )
        cards.append(
            f"""
            <article class=\"rounded-2xl border border-stone-200 bg-white p-6 shadow-sm\">
              <div class=\"flex items-center justify-between gap-4\">
                <div>
                  <h3 class=\"text-xl font-semibold\">{escape(str(candidate.get('name', '候選教授')))}</h3>
                  <p class=\"mt-1 text-sm text-slate-600\">{escape(str(candidate.get('affiliation', '')))}</p>
                </div>
                <span class=\"rounded-full px-3 py-1 text-sm font-medium {_status_badge(candidate.get('evidence_strength', '中'))}\">{escape(str(candidate.get('fit_level', '值得確認')))}</span>
              </div>
              <p class=\"mt-4 text-slate-700\">{escape(str(candidate.get('summary', '')))}</p>
              <ul class=\"mt-4 flex flex-wrap gap-2\">{tags_html}</ul>
              <div class=\"mt-4 rounded-xl bg-stone-50 p-4 text-sm text-slate-600\">
                <p class=\"font-semibold\">證據與風險</p>
                <p class=\"mt-2\">{escape(str(candidate.get('evidence_notes', '')))}</p>
              </div>
            </article>
            """
        )

    recommendations = "".join(
        f"<li class=\"rounded-2xl border border-stone-200 bg-stone-50 p-4\"><strong>{escape(str(item.get('name', '')))}</strong>: {escape(str(item.get('reason', '')))}</li>"
        for item in top_recommendations
    )

    return f"""<!doctype html>
<html lang=\"zh-Hant\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>{escape(str(data.get('title', '研究所實驗室探索報告')))}</title>
  <script src=\"https://cdn.tailwindcss.com\"></script>
</head>
<body class=\"bg-stone-50 text-slate-900\">
  <main class=\"mx-auto max-w-6xl px-6 py-12\">
    <header class=\"mb-8 rounded-2xl border border-stone-200 bg-white p-8 shadow-sm\">
      <p class=\"text-sm font-semibold uppercase tracking-[0.2em] text-slate-500\">Graduate Lab Explorer</p>
      <h1 class=\"mt-2 text-3xl font-bold\">{escape(str(data.get('title', '研究所實驗室探索報告')))}</h1>
      <p class=\"mt-3 text-slate-600\">{escape(str(data.get('subtitle', '由腳本自動產生的研究所實驗室探索報告。')))}</p>
    </header>

    <section class=\"mb-8 grid gap-4 lg:grid-cols-[1.2fr_0.8fr]\">
      <div class=\"rounded-2xl border border-stone-200 bg-white p-6 shadow-sm\">
        <h2 class=\"text-xl font-semibold\">學生偏好摘要</h2>
        <ul class=\"mt-4 space-y-2 text-slate-700\">{preference_items}</ul>
      </div>
      <div class=\"rounded-2xl border border-stone-200 bg-white p-6 shadow-sm\">
        <h2 class=\"text-xl font-semibold\">整體策略</h2>
        <p class=\"mt-3 text-slate-700\">{escape(str(data.get('strategy', '優先確認官方來源與近五年研究活動。')))}</p>
      </div>
    </section>

    <section class=\"space-y-4\">
      <h2 class=\"text-2xl font-semibold\">候選教授卡片</h2>
      {''.join(cards)}
    </section>

    <section class=\"mt-8 rounded-2xl border border-stone-200 bg-white p-8 shadow-sm\">
      <h2 class=\"text-2xl font-semibold\">Top Recommendations</h2>
      <ul class=\"mt-4 space-y-3\">{recommendations}</ul>
    </section>
  </main>
</body>
</html>
"""


def render_investigate_grad_lab_report(data: dict[str, Any]) -> str:
    profile = data.get("profile", {})
    fit = data.get("fit_assessment", {})
    follow_up = data.get("follow_up_questions", [])

    return f"""<!doctype html>
<html lang=\"zh-Hant\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>{escape(data.get('title', '教授與實驗室調查報告'))}</title>
  <script src=\"https://cdn.tailwindcss.com\"></script>
</head>
<body class=\"bg-stone-50 text-slate-900\">
  <main class=\"mx-auto max-w-6xl px-6 py-12\">
    <header class=\"mb-8 rounded-2xl border border-stone-200 bg-white p-8 shadow-sm\">
      <p class=\"text-sm font-semibold uppercase tracking-[0.2em] text-slate-500\">Lab Investigation</p>
      <h1 class=\"mt-2 text-3xl font-bold\">{escape(data.get('title', '教授與實驗室調查報告'))}</h1>
      <p class=\"mt-3 text-slate-600\">{escape(data.get('subtitle', '由腳本依據官方與學術證據生成的教授與實驗室調查報告。'))}</p>
    </header>

    <section class=\"mb-6 rounded-2xl border border-stone-200 bg-white p-8 shadow-sm\">
      <h2 class=\"text-xl font-semibold\">教授基本資料</h2>
      <ul class=\"mt-4 space-y-2 text-slate-700\">
        <li><span class=\"font-semibold\">姓名:</span> {escape(profile.get('name', '未知'))}</li>
        <li><span class=\"font-semibold\">任職單位:</span> {escape(profile.get('affiliation', '未知'))}</li>
        <li><span class=\"font-semibold\">研究主題:</span> {escape(profile.get('research_topics', '未知'))}</li>
        <li><span class=\"font-semibold\">近五年重點:</span> {escape(profile.get('recent_focus', '未知'))}</li>
      </ul>
    </section>

    <section class=\"grid gap-4 md:grid-cols-2\">
      <div class=\"rounded-2xl border border-emerald-200 bg-emerald-50 p-6\">
        <h3 class=\"font-semibold text-emerald-700\">可能適合</h3>
        <ul class=\"mt-3 list-disc pl-5 text-sm text-emerald-900\">
          {''.join(f'<li>{escape(item)}</li>' for item in fit.get('likely_fit', []))}
        </ul>
      </div>
      <div class=\"rounded-2xl border border-amber-200 bg-amber-50 p-6\">
        <h3 class=\"font-semibold text-amber-700\">需要確認</h3>
        <ul class=\"mt-3 list-disc pl-5 text-sm text-amber-900\">
          {''.join(f'<li>{escape(item)}</li>' for item in fit.get('needs_confirmation', []))}
        </ul>
      </div>
    </section>

    <section class=\"mt-8 rounded-2xl border border-stone-200 bg-white p-8 shadow-sm\">
      <h2 class=\"text-xl font-semibold\">後續詢問問題</h2>
      <ul class=\"mt-4 list-disc pl-5 text-slate-700\">
        {''.join(f'<li>{escape(item)}</li>' for item in follow_up)}
      </ul>
    </section>
  </main>
</body>
</html>
"""
