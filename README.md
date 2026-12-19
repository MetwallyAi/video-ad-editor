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

### لقطات التثبيت في Claude

<p align="center"><img src="_pkg/start-steps.png" alt="خطوات البدء" width="100%"></p>
<p align="center"><img src="_pkg/step-1-settings.jpg" alt="Settings" width="360"> <img src="_pkg/step-2-plugins.jpg" alt="Plugins" width="360"></p>
<p align="center"><img src="_pkg/step-3-add-marketplace.jpg" alt="Add marketplace" width="360"> <img src="_pkg/step-5-manage.jpg" alt="Manage marketplaces" width="360"></p>
<p align="center"><img src="_pkg/step-6-sync.jpg" alt="Sync automatically" width="360"></p>
<p align="center"><img src="_pkg/install.gif" alt="التثبيت داخل Claude Code" width="100%"></p>
<p align="center"><img src="_pkg/add-marketplace.gif" alt="إضافة الماركت بليس" width="320"></p>


## كيف تستخدمه

البلاجن يشتغل داخل **Claude Code** على الكمبيوتر، مش تطبيق جوال. بعد التثبيت، افتح Claude Code في المجلد اللي فيه الفيديو، واطلب منه بالعربي. أمثلة جاهزة للنسخ:

**ريل إعلاني من فيديو كلام:**
> حوّل فيديو `talk.mp4` إلى ريل عمودي إعلاني: قص السكتات، كابشن عربي كلمة بكلمة، نص خلف المتحدث، وموشن بسيط. استخدم بريست اليمن.

**مقطع بودكاست:**
> قص من هذا البودكاست أقوى 60 ثانية واعملها ريل عمودي بكابشن عربي متحرك.

**مراجعة منتج:**
> اعمل ريل مراجعة لهذا المنتج بتعليق صوتي وكابشن، وغلاف للريل.

**مونتاج على الإيقاع:**
> اعمل مونتاج لهذه اللقطات متزامن مع الإيقاع.

**فحص الكابشن قبل النشر:**
```bash
python3 tools/caption_lint.py captions.json
```

النتيجة: فيديو عمودي جاهز للنشر في إنستجرام وتيك توك، مع فحص الكابشن العربي قبل التسليم.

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
