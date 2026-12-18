<div dir="rtl">

<p align="center"><img src="assets/hero.svg" alt="Metwally Ai — Video Ad Editor" width="100%"></p>

# Metwally Ai — محرّر إعلانات الفيديو

**متولي الوصابي (Metwally Ai)** — مطوّر ذكاء اصطناعي وبرمجيات ومصمم جرافيك من صنعاء، اليمن.

تتكلم للكاميرا… وتستلم ريل عمودي جاهز للنشر: قصّ السكتات، كابشن عربي كلمة بكلمة يمشي مع صوتك، نص خلف المتحدث، موشن جرافيك، مؤثرات صوتية، وفحص نهائي آلي قبل التسليم.

<p align="center"><img src="assets/features.svg" alt="من كلامك إلى ريل جاهز" width="100%"></p>

## المهارات

| المهارة | ماذا تفعل |
|---|---|
| `video-ad-editor` | ريلات كلام عمودية: قصّ، كابشن، نص خلف الرأس، قصّ ناعم للشعر |
| `motion-video` | فيديوهات موشن وشرح ثلاثي الأبعاد |
| `podcast-video` | مقاطع بودكاست بكابشن وحركة |
| `montage-video` | مونتاج متزامن مع الإيقاع |
| `review-video` | ريلات مراجعة منتجات بتعليق صوتي |
| `thumbnail-video` | أغلفة وصور مصغّرة |

## الجديد من Metwally Ai

- **فحص الكابشن العربي** `tools/caption_lint.py`: يتحقق من توقيت الكلمات، التداخل، الكلمات الطويلة على الشاشة، ونسبة العربية — قبل التسليم.
- **بريستات يمنية** `presets/yemen.json`: ألوان وخطوط وكلمات مفتاحية تناسب المحتوى اليمني والخليجي.
- هوية بصرية جديدة بصور Metwally Ai في `assets/`.

```bash
python3 tools/caption_lint.py captions.json
python3 -m pytest tools/test_caption_lint.py -q
```

## التثبيت

```bash
claude plugin marketplace add MetwallyAi/video-ad-editor
claude plugin install metwally-video@metwally-plugins
```

## عن Metwally Ai

- الموقع: https://metwally-portfolio.vercel.app
- منصة وتطبيق Sawwi — سوّي: https://sawwi-ai.online · https://play.google.com/store/apps/details?id=com.sawwi.app
- GitHub: https://github.com/MetwallyAi
- LinkedIn: https://www.linkedin.com/in/metwally-ai-271161407
- Instagram: https://www.instagram.com/m_7_1_1_w
- شهادة AI FOR GULF — أساسيات كلود للعمل: https://credsverse.com/credentials/fc749beb-c833-461e-a033-2aa75abd9e26?preview=1

## الرخصة

MIT — انظر ملف [LICENSE](LICENSE).

</div>
