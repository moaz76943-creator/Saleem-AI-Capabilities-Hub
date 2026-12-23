# لوحة الصدارة بالأرقام
مولّدة بـ scripts/leaderboard.py من benchmarks/simulation/results.jsonl والسجل. لا درجة بلا اختبار.

## محاكاة الريلزات (34 تجربة)
| التركيبة | درجة | رندر ث | ذاكرة MB |
|---|---|---|---|
| حركة=True مشهد=True تأخير هوك=0ث صمت=0ث | 55 | 34.06 | 164 |
| حركة=True مشهد=False تأخير هوك=0ث صمت=0ث | 55 | 26.49 | 165 |
| حركة=True مشهد=True تأخير هوك=1.5ث صمت=0ث | 47.5 | 38.33 | 164 |
| حركة=True مشهد=False تأخير هوك=1.5ث صمت=0ث | 47.5 | 44.19 | 165 |
| حركة=True مشهد=True تأخير هوك=0ث صمت=1.0ث | 40 | 34.46 | 164 |
| حركة=True مشهد=False تأخير هوك=0ث صمت=1.0ث | 40 | 29.31 | 165 |
| حركة=True مشهد=False تأخير هوك=0ث صمت=0ث | 35 | 14.31 | 164 |
| حركة=False مشهد=False تأخير هوك=0ث صمت=0ث | 35 | 10.79 | 164 |
| حركة=True مشهد=False تأخير هوك=0ث صمت=0ث | 35 | 10.19 | 164 |
| حركة=False مشهد=False تأخير هوك=0ث صمت=0ث | 35 | 18.8 | 165 |

الأسرع رندراً: r1-14 في 7.22ث (درجة 22.5) — السرعة وحدها لا تعني جودة.

## أفضل مختبر/معتمد بكل قسم (درجة اختبارنا)
| القسم | الأفضل | درجة | الحالة |
|---|---|---|---|
| agent-skills | agent-skills-spec | 88 | TESTED |
| animation | ffmpeg | 90 | TESTED |
| applications | language-data-audit | 88 | APPROVED |
| arabic-assets | libass | 80 | TESTED |
| audience-analytics | sqlite-utils | 84 | TESTED |
| backup-recovery | agent-handoff-resume | 86 | APPROVED |
| design | sharp | 86 | TESTED |
| design-styles | anime-js | 82 | TESTED |
| editing | ffmpeg | 90 | TESTED |
| engineering | agent-skills-spec | 88 | TESTED |
| hooks | ffmpeg | 90 | TESTED |
| images | language-data-audit | 88 | APPROVED |
| language | markitdown | 80 | TESTED |
| language-learning | language-data-audit | 88 | APPROVED |
| motion-graphics | manim | 85 | TESTED |
| productivity | agent-skills-spec | 88 | TESTED |
| quality-gates | language-data-audit | 88 | APPROVED |
| ready-templates | manim | 85 | TESTED |
| reels | ffmpeg | 90 | TESTED |
| reels-critique-repair | ffmpeg | 90 | TESTED |
| research | trafilatura | 84 | TESTED |
| sfx-clean | ffmpeg | 90 | TESTED |
| shared | agent-skills-spec | 88 | TESTED |
| simulation | ffmpeg | 90 | TESTED |
| top-discovery | ffmpeg | 90 | TESTED |
| transitions | ffmpeg | 90 | TESTED |
| video | ffmpeg | 90 | TESTED |
| video-reverse-engineering | ffmpeg | 90 | TESTED |
| viral-reels-makers | ffmpeg | 90 | TESTED |

أقسام بلا مختبر بعد لا تظهر — مرشحوها في domains/*/RANKING.md بلا درجات.
