# AgenticSeek: بديل محلي وخاص لـ Manus.

<p align="center">
<img align="center" src="./media/agentic_seek_logo.png" width="300" height="300" alt="Agentic Seek Logo">
<p>

  [English](./README.md) | [中文](./README_CHS.md) | [繁體中文](./README_CHT.md) | [Français](./README_FR.md) | [日本語](./README_JP.md) | [Português (Brasil)](./README_PTBR.md) | [Español](./README_ES.md) | [Türkçe](./README_TR.md) | العربية

<div dir="rtl">

***بديل محلي بنسبة 100% لـ Manus AI**، مساعد ذكاء اصطناعي مُمكّن بالصوت يتصفح الويب بشكل مستقل، ويكتب الأكواد، ويخطط للمهام مع إبقاء جميع البيانات على جهازك. مصمّم خصيصًا لنماذج الاستدلال (reasoning models) المحلية، ويعمل بالكامل على عتادك، مما يضمن خصوصية كاملة وعدم اعتماد على السحابة.*

[![Visit AgenticSeek](https://img.shields.io/static/v1?label=Website&message=AgenticSeek&color=blue&style=flat-square)](https://fosowl.github.io/agenticSeek.html) ![License](https://img.shields.io/badge/license-GPL--3.0-green) [![Discord](https://img.shields.io/badge/Discord-Join%20Us-7289DA?logo=discord&logoColor=white)](https://discord.gg/8hGDaME3TC) [![Twitter](https://img.shields.io/twitter/url/https/twitter.com/fosowl.svg?style=social&label=Update%20%40Fosowl)](https://x.com/Martin993886460) [![GitHub stars](https://img.shields.io/github/stars/Fosowl/agenticSeek?style=social)](https://github.com/Fosowl/agenticSeek/stargazers)

### لماذا AgenticSeek؟

* 🔒 محلي وخاص بالكامل - كل شيء يعمل على جهازك — لا سحابة، لا مشاركة بيانات. تبقى ملفاتك ومحادثاتك وعمليات بحثك خاصةً بك.

* 🌐 تصفح ذكي للويب - يمكن لـ AgenticSeek تصفح الإنترنت بنفسه — البحث، القراءة، استخراج المعلومات، تعبئة النماذج الإلكترونية — كل ذلك دون تدخل يدوي.

* 💻 مساعد برمجة مستقل - تحتاج إلى كود؟ يمكنه كتابة، تصحيح، وتشغيل البرامج بلغة Python، C، Go، Java، وغيرها — كل ذلك دون إشراف.

* 🧠 اختيار ذكي للوكيل (agent) - تسأل، فيحدد الوكيل الأمثل للمهمة تلقائيًا. كأن لديك فريقًا من الخبراء جاهزًا للمساعدة.

* 📋 يخطط وينفذ المهام المعقدة - من تخطيط الرحلات إلى المشاريع المعقدة — يمكنه تقسيم المهام الكبيرة إلى خطوات وإنجازها باستخدام وكلاء ذكاء اصطناعي متعددين.

* 🎙️ مُمكّن بالصوت - صوت ونطق سريع ونظيف ومستقبلي مع تحويل الكلام إلى نص، مما يتيح لك التحدث معه وكأنه مساعدك الشخصي من فيلم خيال علمي. (قيد التطوير)

### **عرض توضيحي**

> *هل يمكنك البحث عن مشروع agenticSeek، والتعرف على المهارات المطلوبة، ثم فتح ملف CV_candidates.zip وإخباري من هو الأنسب للمشروع*

https://github.com/user-attachments/assets/b8ca60e9-7b3b-4533-840e-08f9ac426316

تنويه: هذا العرض التوضيحي، بما في ذلك جميع الملفات الظاهرة فيه (مثل: CV_candidates.zip)، خيالي بالكامل. نحن لسنا شركة، بل نبحث عن مساهمين في المصادر المفتوحة وليس مرشحين.


> 🙏 بدأ هذا المشروع كمشروع جانبي ولا يملك خارطة طريق ولا تمويل. لقد نما بشكل يتجاوز توقعاتي بكثير لينتهي به المطاف في قائمة GitHub Trending. نقدّر المساهمات، والملاحظات، والصبر تقديرًا عميقًا.

## المتطلبات المسبقة

قبل أن تبدأ، تأكد من تثبيت البرامج التالية:

*   **Git:** لنسخ المستودع. [تنزيل Git](https://git-scm.com/downloads)
*   **Python 3.10.x:** نوصي بشدة باستخدام إصدار Python 3.10.x. قد يؤدي استخدام إصدارات أخرى إلى أخطاء في التبعيات. [تنزيل Python 3.10](https://www.python.org/downloads/release/python-3100/) (اختر إصدارًا من 3.10.x).
*   **Docker Engine & Docker Compose:** لتشغيل الخدمات المدمجة مثل SearxNG.
    *   ثبّت Docker Desktop (الذي يتضمن Docker Compose V2): [Windows](https://docs.docker.com/desktop/install/windows-install/) | [Mac](https://docs.docker.com/desktop/install/mac-install/) | [Linux](https://docs.docker.com/desktop/install/linux-install/)
    *   أو بدلًا من ذلك، ثبّت Docker Engine و Docker Compose بشكل منفصل على Linux: [Docker Engine](https://docs.docker.com/engine/install/) | [Docker Compose](https://docs.docker.com/compose/install/) (تأكد من تثبيت Compose V2، مثل `sudo apt-get install docker-compose-plugin`).

### 1. **نسخ المستودع والإعداد**

```sh
git clone https://github.com/Fosowl/agenticSeek.git
cd agenticSeek
mv .env.example .env
```

### 2. تغيير محتوى ملف .env

```sh
SEARXNG_BASE_URL="http://searxng:8080" # القيمة تعتمد على مكان تشغيل الواجهة الخلفية — راجع ملاحظة SEARXNG أدناه
SEARXNG_PORT=8080
REDIS_BASE_URL="redis://redis:6379/0"
WORK_DIR="/Users/mlg/Documents/workspace_for_ai"
OLLAMA_PORT="11434"
LM_STUDIO_PORT="1234"
CUSTOM_ADDITIONAL_LLM_PORT="11435"
OPENAI_API_KEY='optional'
DEEPSEEK_API_KEY='optional'
OPENROUTER_API_KEY='optional'
TOGETHER_API_KEY='optional'
GOOGLE_API_KEY='optional'
ANTHROPIC_API_KEY='optional'
```

حدّث ملف `.env` بقيمك الخاصة حسب الحاجة:

- **SEARXNG_PORT**: منفذ **المضيف** (host) الذي ينشر عليه Docker خدمة SearXNG. إذا كان المنفذ `8080` مشغولًا بالفعل على جهازك، اضبط منفذًا آخر (مثل `8001`). داخل Docker، تستمع الحاوية (container) دائمًا على المنفذ `8080`، وهذا المتغير لا يغيّر ذلك أبدًا.
- **SEARXNG_BASE_URL**: العنوان الذي تستخدمه **الواجهة الخلفية** (backend) للوصول إلى SearXNG. يتم ضبطه هنا في `.env` (وليس في `config.ini`) ويعتمد فقط على مكان تشغيل الواجهة الخلفية:

| كيفية تشغيل AgenticSeek | `SEARXNG_BASE_URL` |
|---|---|
| واجهة الويب — الواجهة الخلفية في Docker (`./start_services.sh full`) | `http://searxng:8080` — دائمًا المنفذ `8080`، حتى لو غيرت `SEARXNG_PORT` |
| وضع CLI — الواجهة الخلفية على المضيف (`uv run cli.py`) | `http://localhost:8080` — إذا غيرت `SEARXNG_PORT`، استخدم ذلك المنفذ بدلًا منه (مثل `http://localhost:8001`). `http://searxng:...` **لا** يعمل هنا: اسم المضيف هذا موجود داخل Docker فقط |

> للتحقق من SearXNG في المتصفح، استخدم دائمًا منفذ المضيف: `http://localhost:<SEARXNG_PORT>`. بعد تغيير `.env`، أعد تشغيل الواجهة الخلفية، إذ لا يُقرأ الملف إلا عند بدء العملية.
- **REDIS_BASE_URL**: اتركه دون تغيير
- **WORK_DIR**: المسار إلى مجلد العمل على جهازك المحلي. سيتمكن AgenticSeek من قراءة هذه الملفات والتفاعل معها.
- **OLLAMA_PORT**: رقم المنفذ لخدمة Ollama.
- **LM_STUDIO_PORT**: رقم المنفذ لخدمة LM Studio.
- **CUSTOM_ADDITIONAL_LLM_PORT**: المنفذ لأي خدمة LLM مخصصة إضافية.
- **AGENTICSEEK_API_TOKEN** (اختياري): رمز الوصول (token) الذي يجب أن ترسله واجهة الويب إلى واجهة برمجة التطبيقات (API) في الواجهة الخلفية. إذا لم يتم ضبطه، تولده الواجهة الخلفية عند أول تشغيل وتعيد استخدامه.
- **AGENTICSEEK_ALLOWED_HOSTS** (اختياري): أسماء مضيفات/عناوين IP إضافية مفصولة بفواصل تجيب عليها الواجهة الخلفية (الافتراضي: `localhost`، `127.0.0.1` فقط). مطلوب فقط عند الوصول إلى الواجهة الخلفية عبر عنوان IP في الشبكة المحلية أو اسم مضيف، إلى جانب `REACT_APP_BACKEND_URL` (مثل `192.168.1.100`).
- **AGENTICSEEK_EXEC_UID** (Docker): تعمل أوامر الوكيل (agent) بمعرّف المستخدم (uid) هذا، وهو محدود الصلاحيات (unprivileged). يضبط `start_services.sh` هذا المعرف على مالك `WORK_DIR`. قد يحتاج مستخدمو Linux الذين يترقون من إصدار أقدم إلى تشغيل `sudo chown -R $(id -u) "$WORK_DIR"` مرة واحدة.

**مفاتيح API اختيارية تمامًا للمستخدمين الذين يختارون تشغيل LLM محليًا. وهو الغرض الأساسي من هذا المشروع. اتركها فارغة إذا كان لديك عتاد كافٍ**

### 3. **تشغيل Docker**

تأكد من تثبيت Docker وتشغيله على نظامك. يمكنك تشغيل Docker باستخدام الأوامر التالية:

- **على Linux/macOS:**
    افتح الطرفية وشغّل:
    ```sh
    sudo systemctl start docker
    ```
    أو شغّل Docker Desktop من قائمة التطبيقات إذا كان مثبتًا.

- **على Windows:**
    شغّل Docker Desktop من قائمة ابدأ.

يمكنك التحقق من تشغيل Docker بتنفيذ:
```sh
docker info
```
إذا رأيت معلومات حول تثبيت Docker لديك، فهو يعمل بشكل صحيح.

راجع جدول [مزودي الخدمة المحليين](#list-of-local-providers) أدناه للحصول على ملخص.

الخطوة التالية: [تشغيل AgenticSeek محليًا](#بدء-الخدمات-وتشغيلها)

*راجع قسم [استكشاف الأخطاء وإصلاحها](#استكشاف-الأخطاء-وإصلاحها) إذا كنت تواجه مشكلات.*
*إذا كان عتادك غير قادر على تشغيل LLM محليًا، راجع [الإعداد للتشغيل عبر API](#الإعداد-للتشغيل-عبر-api).*
*للشرح التفصيلي لـ `config.ini`، راجع [قسم الإعدادات](#الإعدادات).*

---

## الإعداد لتشغيل نموذج لغوي كبير (LLM) على جهازك المحلي

**متطلبات العتاد (hardware):**

لتشغيل نماذج LLM محليًا، ستحتاج إلى عتاد كافٍ. كحد أدنى، يلزم وجود وحدة معالجة رسومات (GPU) قادرة على تشغيل Magistral أو Qwen أو Deepseek بحجم 14B. راجع الأسئلة الشائعة للحصول على توصيات تفصيلية حول النماذج والأداء.

**إعداد مزوّدك المحلي (local provider)**

شغّل مزوّدك المحلي (على سبيل المثال باستخدام Ollama):

إلا إذا كنت ترغب في تشغيل AgenticSeek على المضيف (وضع CLI)، قم بتصدير أو تعيين عنوان الاستماع للمزوّد:

```sh
export OLLAMA_HOST=0.0.0.0:11434
```

ثم شغّل مزوّدك:

```sh
ollama serve
```

راجع أدناه قائمة المزوّدين المحليين المدعومين.

**تحديث ملف config.ini**

غيّر ملف config.ini لتعيين provider_name إلى مزوّد مدعوم وprovider_model إلى نموذج LLM مدعوم من قِبل مزوّدك. نوصي باستخدام نموذج استدلالي (reasoning model) مثل *Magistral* أو *Deepseek*.

راجع **الأسئلة الشائعة** في نهاية ملف README لمعرفة العتاد اللازم.

```sh
[MAIN]
is_local = True # ما إذا كنت تعمل محليًا أم مع مزوّد عن بُعد.
provider_name = ollama # أو lm-studio، openai، إلخ.
provider_model = deepseek-r1:14b # اختر نموذجًا يناسب عتادك
provider_server_address = 127.0.0.1:11434
agent_name = Jarvis # اسم ذكائك الاصطناعي
recover_last_session = True # ما إذا كان يجب استعادة الجلسة السابقة
save_session = True # ما إذا كان يجب تذكّر الجلسة الحالية
speak = False # تحويل النص إلى كلام
listen = False # تحويل الكلام إلى نص، لوضع CLI فقط، تجريبي
jarvis_personality = False # ما إذا كان يجب استخدام شخصية أقرب إلى "Jarvis" (تجريبي)
languages = en zh # قائمة اللغات، يستخدم تحويل النص إلى كلام اللغة الأولى في القائمة افتراضيًا
[BROWSER]
headless_browser = True # اتركه دون تغيير إلا عند استخدام CLI على المضيف.
stealth_mode = True # استخدم selenium غير المكتشف لتقليل اكتشاف المتصفح
import_user_profile = False # True: انسخ تسجيلات الدخول من متصفحك الخاص إلى متصفح الوكيل (أغلق ذلك المتصفح أولًا)
import_profile_name = Default # أيّ مجلد من مجلدات ملفات التعريف في متصفحك يُستورد
```

**تحذير**:

- لا يدعم تنسيق ملف `config.ini` التعليقات.
لا تنسخ إعدادات المثال وتلصقها مباشرة، لأن التعليقات ستسبب أخطاء. بدلًا من ذلك، عدّل ملف `config.ini` يدويًا بالإعدادات المطلوبة، مع استبعاد أي تعليقات.

- لا *تقم* بتعيين provider_name إلى `openai` إذا كنت تستخدم LM-studio لتشغيل نماذج LLM. عيّنه إلى `lm-studio`.

- بعض المزوّدين (مثل: lm-studio) يتطلبون وجود `http://` قبل عنوان IP. على سبيل المثال `http://127.0.0.1:1234`
- مزوّد openai هو عكس lm-studio: مع is_local = True، يضيف `http://` تلقائيًا ويحتاج إلى لاحقة `/v1`، مثل `127.0.0.1:1234/v1` (بدون `http://`).

**قائمة المزوّدين المحليين**

| المزوّد  | محلي؟ | الوصف                                               |
|-----------|--------|-----------------------------------------------------------|
| ollama    | نعم    | شغّل نماذج LLM محليًا بسهولة باستخدام ollama كمزوّد LLM |
| lm-studio  | نعم    | شغّل LLM محليًا باستخدام LM studio (عيّن `provider_name` إلى `lm-studio`)|
| openai    | نعم     |  استخدم أي واجهة API متوافقة مع OpenAI (llama.cpp، Strata، Colibri...)؛ مع is_local = True يجب أن ينتهي العنوان بـ /v1  |

الخطوة التالية: [بدء الخدمات وتشغيل AgenticSeek](#بدء-الخدمات-وتشغيلها)

*راجع قسم [استكشاف الأخطاء وإصلاحها](#استكشاف-الأخطاء-وإصلاحها) إذا كنت تواجه مشكلات.*
*إذا لم يكن عتادك قادرًا على تشغيل نماذج LLM محليًا، راجع [الإعداد للتشغيل عبر API](#الإعداد-للتشغيل-عبر-api).*
*للحصول على شرح تفصيلي لملف `config.ini`، راجع [قسم الإعدادات](#الإعدادات).*

## الإعداد للتشغيل عبر API

يستخدم هذا الإعداد مزوّدي نماذج LLM خارجيين قائمين على السحابة. ستحتاج إلى مفتاح API من الخدمة التي اخترتها.

**1. اختر مزوّد API واحصل على مفتاح API:**

راجع [قائمة مزوّدي API](#list-of-api-providers) أدناه. زُر مواقعهم للتسجيل والحصول على مفتاح API.

**2. عيّن مفتاح API الخاص بك كمتغير بيئة:**


*   **Linux/macOS:**
    افتح الطرفية (terminal) واستخدم أمر `export`. من الأفضل إضافة هذا الأمر إلى ملف تعريف shell الخاص بك (مثل `~/.bashrc`، `~/.zshrc`) لضمان استمراره.
    ```sh
    export PROVIDER_API_KEY="your_api_key_here"
    # استبدل PROVIDER_API_KEY باسم المتغير المحدد، مثل OPENAI_API_KEY، GOOGLE_API_KEY
    ```
    مثال لـ TogetherAI:
    ```sh
    export TOGETHER_API_KEY="xxxxxxxxxxxxxxxxxxxxxx"
    ```
*   **Windows:**
    *   **Command Prompt (مؤقت للجلسة الحالية):**
        ```cmd
        set PROVIDER_API_KEY=your_api_key_here
        ```
    *   **PowerShell (مؤقت للجلسة الحالية):**
        ```powershell
        $env:PROVIDER_API_KEY="your_api_key_here"
        ```
    *   **بشكل دائم:** ابحث عن "متغيرات البيئة" في شريط بحث Windows، انقر على "تحرير متغيرات بيئة النظام"، ثم انقر على زر "متغيرات البيئة...". أضف متغير مستخدم جديدًا بالاسم المناسب (مثل `OPENAI_API_KEY`) ومفتاحك كقيمة.

    *(راجع الأسئلة الشائعة: [كيف أعيّن مفاتيح API؟](#how-do-i-set-api-keys) لمزيد من التفاصيل).*


**3. تحديث `config.ini`:**
```ini
[MAIN]
is_local = False
provider_name = openai # أو google، deepseek، togetherAI، huggingface
provider_model = gpt-3.5-turbo # أو gemini-1.5-flash، deepseek-chat، mistralai/Mixtral-8x7B-Instruct-v0.1 إلخ.
provider_server_address = # عادةً ما يتم تجاهله أو يمكن تركه فارغًا عندما يكون is_local = False لمعظم واجهات API
# ... إعدادات أخرى ...
```
*تحذير:* تأكد من عدم وجود مسافات زائدة في قيم `config.ini`.

**قائمة مزوّدي API**

| المزوّد     | `provider_name` | محلي؟ | الوصف                                       | رابط مفتاح API (أمثلة)                     |
|--------------|-----------------|--------|---------------------------------------------------|---------------------------------------------|
| OpenAI       | `openai`        | لا     | استخدم نماذج ChatGPT عبر واجهة OpenAI API.              | [platform.openai.com/signup](https://platform.openai.com/signup) |
| Google Gemini| `google`        | لا     | استخدم نماذج Google Gemini عبر Google AI Studio.    | [aistudio.google.com/keys](https://aistudio.google.com/keys) |
| Deepseek     | `deepseek`      | لا     | استخدم نماذج Deepseek عبر واجهة API الخاصة بها.                | [platform.deepseek.com](https://platform.deepseek.com) |
| Hugging Face | `huggingface`   | لا     | استخدم نماذج من واجهة Hugging Face Inference API.       | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) |
| TogetherAI   | `togetherAI`    | لا     | استخدم نماذج مفتوحة المصدر متنوعة عبر واجهة TogetherAI API.| [api.together.ai/settings/api-keys](https://api.together.ai/settings/api-keys) |
| OpenRouter   | `openrouter`    | لا     | استخدم نماذج OpenRouter| [https://openrouter.ai/](https://openrouter.ai/) |
| TrustedRouter| `trustedrouter` | لا     | استخدم نماذج TrustedRouter| [https://trustedrouter.com/](https://trustedrouter.com/) |
| MartLLM| `martllm` | لا | استخدم نماذج MartLLM| [https://martllm.com/](https://martllm.com/) |
| MiniMax      | `minimax`       | لا     | استخدم نماذج MiniMax (مثل MiniMax-M3، MiniMax-M2.7).| [platform.minimax.io](https://platform.minimax.io/user-center/basic-information) |

*ملاحظة:*
*   نوصي بعدم استخدام `gpt-4o` أو نماذج OpenAI الأخرى للتصفح المعقد على الويب وتخطيط المهام، لأن تحسينات الموجّهات (prompts) الحالية موجّهة نحو نماذج مثل Deepseek.
*   قد تواجه مهام البرمجة/أوامر bash مشكلات مع Gemini، لأنه قد لا يتبع بصرامة موجّهات التنسيق المحسّنة لـ Deepseek.
*   قيمة `provider_server_address` في `config.ini` لا تُستخدم عادةً عندما يكون `is_local = False` لأن نقطة النهاية (endpoint) لواجهة API تكون عادةً مبرمجة مسبقًا في مكتبة المزوّد المعنية.

الخطوة التالية: [بدء الخدمات وتشغيل AgenticSeek](#بدء-الخدمات-وتشغيلها)

*راجع قسم **المشكلات المعروفة** إذا كنت تواجه مشكلات*

*راجع قسم **الإعدادات** لشرح تفصيلي لملف الإعدادات.*

---

## بدء الخدمات وتشغيلها

يتم تشغيل AgenticSeek بالكامل داخل حاويات Docker افتراضيًا.

**الخيار 1:** التشغيل عبر Docker واستخدام واجهة الويب:

ابدأ الخدمات المطلوبة. سيؤدي هذا إلى بدء جميع الخدمات المحددة في ملف docker-compose.yml، بما في ذلك:
    - searxng
    - redis (مطلوب لتشغيل searxng)
    - الواجهة الأمامية (frontend)
    - الواجهة الخلفية (backend) (في حال استخدام `full` عند استخدام واجهة الويب)

```sh
./start_services.sh full # MacOS
start start_services.cmd full # Window
```

**تحذير:** سيؤدي هذا الإجراء إلى تنزيل وتحميل جميع صور Docker، وقد يستغرق ذلك حتى 30 دقيقة. بعد بدء الخدمات، يرجى الانتظار حتى تعمل خدمة الواجهة الخلفية بالكامل (يجب أن ترى **backend: "GET /health HTTP/1.1" 200 OK** في السجل) قبل إرسال أي رسائل. قد تستغرق خدمات الواجهة الخلفية 5 دقائق للبدء في المرة الأولى.

انتقل إلى `http://localhost:3000/` وستجد واجهة الويب.

عند الفتح لأول مرة، تطلب واجهة الويب **رمز API (API token)**. احصل عليه عبر الأمر `docker compose logs backend | grep "API token"` أو `docker exec backend cat /opt/agent-runtime/api_token` (أو اضبط رمزك الخاص عبر المتغير `AGENTICSEEK_API_TOKEN` في ملف `.env`). الصقه مرة واحدة؛ سيتذكره المتصفح.

*استكشاف أخطاء بدء الخدمة:* إذا فشلت هذه السكربتات، تأكد من تشغيل محرك Docker (Docker Engine) وتثبيت Docker Compose (الإصدار V2، الأمر `docker compose`) بشكل صحيح. راجع المخرجات في الطرفية (terminal) للبحث عن رسائل الخطأ. راجع [الأسئلة الشائعة: مساعدة! أواجه خطأ عند تشغيل AgenticSeek أو سكربتاته.](#faq-troubleshooting)

**الخيار 2:** وضع سطر الأوامر (CLI):

للتشغيل عبر واجهة سطر الأوامر (CLI)، يجب تثبيت الحزمة على الجهاز المضيف (host):

```sh
./install.sh
./install.bat # windows
```

ثم يجب تغيير قيمة SEARXNG_BASE_URL في ملف `.env` الخاص بك (**ليس** `config.ini`) إلى العنوان المرتبط بالجهاز المضيف، لأن الواجهة الخلفية في وضع CLI تعمل على جهازك، خارج Docker:

```sh
SEARXNG_BASE_URL="http://localhost:8080"
```

> إذا قمت بتغيير `SEARXNG_PORT` في ملف `.env`، استخدم ذلك المنفذ هنا بدلًا من ذلك (مثلًا `http://localhost:8001`). أعد تشغيل `cli.py` بعد تعديل ملف `.env` — يتم قراءة القيمة عند بدء التشغيل.

ابدأ الخدمات المطلوبة. سيؤدي هذا إلى بدء بعض الخدمات من ملف docker-compose.yml، بما في ذلك:
    - searxng
    - redis (مطلوب لتشغيل searxng)
    - الواجهة الأمامية (frontend)

```sh
./start_services.sh # MacOS
start start_services.cmd # Window
```

التشغيل: استخدم `uv run`: الأمر `uv run python -m ensurepip` للتأكد من تمكين pip في uv.

استخدم واجهة سطر الأوامر: `uv run cli.py`


---

## الاستخدام

تأكد من أن الخدمات قيد التشغيل عبر الأمر `./start_services.sh full` وانتقل إلى `localhost:3000` للوصول إلى واجهة الويب.

لإرفاق ملفاتك الخاصة بالوكيل (agent) عبر واجهة الويب، انقر على أيقونة المشبك بجانب زر الإرسال واختر ملفًا واحدًا أو أكثر. عند إرسال الرسالة، يتم حفظ الملفات في `WORK_DIR/.user_uploads/` (لا يتم استبدال الملف الموجود أبدًا: يصبح الملف الثاني `report.pdf` باسم `report (1).pdf`؛ وتُستبدل الرموز `<` و `>` و `,` في الأسماء بـ `_`)، وتُضاف مساراتها إلى رسالتك، على سبيل المثال `review this document <files>.user_uploads/report.pdf</files>`. الحد الأقصى هو 50 ميغابايت لكل ملف.

يمكنك أيضًا استخدام خاصية تحويل الكلام إلى نص (speech to text) بإعداد `listen = True` في ملف الإعدادات. هذا الخيار متاح لوضع CLI فقط.

للخروج، ببساطة اكتب أو قل `goodbye`.

إليك بعض الأمثلة على الاستخدام:

> *اصنع لعبة الثعبان بلغة Python!*

> *ابحث في الويب عن أفضل المقاهي في رين، فرنسا، واحفظ قائمة بثلاثة منها مع عناوينها في ملف rennes_cafes.txt.*

> *اكتب برنامجًا بلغة Go لحساب المضروب (factorial) لعدد، واحفظه باسم factorial.go في مساحة عملك*

> *ابحث في مجلد summer_pictures عن جميع ملفات JPG، وأعد تسميتها بتاريخ اليوم، واحفظ قائمة بالملفات المُعاد تسميتها في ملف photos_list.txt*

> *ابحث عبر الإنترنت عن أفلام الخيال العلمي الشهيرة من عام 2024 واختر ثلاثة لمشاهدتها الليلة. احفظ القائمة في ملف movie_night.txt.*

> *ابحث في الويب عن أحدث مقالات أخبار الذكاء الاصطناعي من عام 2025، واختر ثلاثة منها، واكتب سكربت بلغة Python لاستخراج عناوينها وملخصاتها. احفظ السكربت باسم news_scraper.py والملخصات في ملف ai_news.txt داخل المسار /home/projects*

> *Friday، ابحث في الويب عن واجهة API مجانية لأسعار الأسهم، وسجّل فيها باستخدام البريد supersuper7434567@gmail.com ثم اكتب سكربت بلغة Python لجلب الأسعار اليومية لـ Tesla باستخدام الـ API، واحفظ النتائج في ملف stock_prices.csv*

*لاحظ أن قدرات ملء النماذج (form filling) لا تزال تجريبية وقد تفشل.*



بعد كتابة استفسارك، سيقوم AgenticSeek بتخصيص أفضل وكيل (agent) للمهمة.

نظرًا لأن هذا نموذج أولي مبكر، قد لا يقوم نظام توجيه الوكلاء (agent routing system) دائمًا بتخصيص الوكيل المناسب بناءً على استفسارك.

لذلك، يجب أن تكون صريحًا جدًا فيما تريده وفي الطريقة التي ينبغي أن يتّبعها الذكاء الاصطناعي. على سبيل المثال، إذا كنت تريد منه إجراء بحث في الويب، لا تقل:

`هل تعرف بعض الدول الجيدة للسفر المنفرد؟`

بل اسأل بدلًا من ذلك:

`أجرِ بحثًا في الويب وحدد أفضل الدول للسفر المنفرد`

---

## **إعداد تشغيل نموذج لغوي كبير (LLM) على خادمك الخاص**

إذا كان لديك حاسوب قوي أو خادم يمكنك استخدامه، لكنك ترغب في استخدامه من حاسوبك المحمول، فيمكنك تشغيل النموذج اللغوي الكبير على الجهاز البعيد باستخدام خادم قياسي للنماذج اللغوية الكبيرة (Ollama، أو أي خادم متوافق مع واجهة OpenAI مثل `llama-server` الخاص بـ llama.cpp) وتوجيه AgenticSeek إليه عبر الشبكة. لا حاجة لتشغيل أي كود خاص بـ AgenticSeek على الخادم.

على "الخادم" الذي سيقوم بتشغيل نموذج الذكاء الاصطناعي، احصل على عنوان IP:

```sh
ip a | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | cut -d/ -f1 # عنوان IP محلي
curl https://ipinfo.io/ip # عنوان IP عام
```

ملاحظة: بالنسبة لنظامي Windows أو macOS، استخدم ipconfig أو ifconfig على التوالي للعثور على عنوان IP.

**الخيار 1: Ollama (موصى به)**

على الخادم، ثبّت [Ollama](https://ollama.com/)، شغّله بحيث يقبل الاتصالات من شبكتك، ثم نزّل النموذج الخاص بك:

```sh
OLLAMA_HOST=0.0.0.0 ollama serve
ollama pull deepseek-r1:14b
```

على حاسوبك الشخصي، غيّر `config.ini`:

```ini
[MAIN]
is_local = False
provider_name = ollama
provider_model = deepseek-r1:14b
provider_server_address = x.x.x.x:11434
```

يجب أن تكون قيمة `is_local` هي `False` هنا: إذا كانت `True`، يبحث AgenticSeek عن Ollama على الجهاز الذي يعمل عليه ويتجاهل العنوان.

**الخيار 2: llama.cpp أو أي خادم آخر متوافق مع OpenAI**

على الخادم، شغّل [llama-server الخاص بـ llama.cpp](https://github.com/ggml-org/llama.cpp/tree/master/tools/server) باستخدام نموذج GGUF الخاص بك (يعمل LM-Studio، vLLM أو أي خادم آخر يعرض واجهة API متوافقة مع OpenAI بنفس الطريقة):

```sh
llama-server -m your-model.gguf --host 0.0.0.0 --port 8080
```

على حاسوبك الشخصي، استخدم مزوّد `lm-studio` — فهو يتعامل مع واجهة `/v1/chat/completions` المتوافقة مع OpenAI دون الحاجة إلى مفتاح API:

```ini
[MAIN]
is_local = False
provider_name = lm-studio
provider_model = your-model
provider_server_address = http://x.x.x.x:8080
```

**Strata**

يقدم [Strata](https://github.com/Niko1221/Strata) نماذج عائلة Qwen وDeepSeek عبر واجهة API متوافقة مع OpenAI. باستخدام طرفية Strata:

```sh
strata launch --family qwen --model q2_0 --yes --no-tui
```

أو من نسخة المصدر:

```sh
python -m serve.server --engine strata --config <config.json> --port 1234
```

الاسم الذي تضعه في `provider_model` هو ما يبلّغ عنه الخادم (في حالة ملف تهيئة JSON، حقل `model_name`)، لذا تحقق أولًا:

```sh
curl http://127.0.0.1:1234/v1/models
```

```ini
[MAIN]
is_local = True
provider_name = openai
provider_model = qwen3.8-flash-next-uncensored-iq4_xs
provider_server_address = 127.0.0.1:1234/v1
```

(يعمل `provider_name = lm-studio` أيضًا، مع `http://127.0.0.1:1234` وبدون `/v1`.) تملأ نماذج الاستدلال حقل `content` فقط بعد جولة التفكير الخاصة بها: إذا كانت الردود فارغة، امنح النموذج مساحة أكبر للإخراج أو اختر نموذجًا غير استدلالي.

**Colibri**

[Colibri](https://github.com/JustVugg/colibri) هو محرك مكتوب بلغة C بحتة مع نفس واجهة API المتوافقة مع OpenAI:

```sh
COLI_MODEL=/path/to/glm52_i4 coli serve --host 127.0.0.1 --port 8000 --model-id glm-5.2-colibri
```

`provider_model` هو `--model-id` الذي اخترته؛ وقاعدة العنوان هي نفسها الخاصة بـ Strata (`127.0.0.1:8000/v1` لمزوّد openai). إذا بدأت تشغيله باستخدام `COLI_API_KEY`، فاضبط المفتاح نفسه كـ `OPENAI_API_KEY` في ملف `.env` الخاص بك.

**إصدار قديم: خادم LLM مخصص لـ AgenticSeek (مُهمَل، deprecated)**

كانت الإصدارات السابقة تتضمن غلافًا مخصصًا مبنيًّا على Flask في `llm_server/`، يُستخدم مع `provider_name = server`. هذا الغلاف مُهمَل: فهو يتعامل مع طلب واحد في المرة الواحدة، ولا يدعم البثّ (streaming)، ولا يوفر مصادقة، والخوادم القياسية المذكورة أعلاه تقوم بكل ما كان يفعله. يبقى في المستودع فقط للإعدادات القائمة وقد يُزال في إصدار مستقبلي.

الخطوة التالية: [بدء الخدمات وتشغيل AgenticSeek](#بدء-الخدمات-وتشغيلها)

---

## تحويل الكلام إلى نص

تحذير: يعمل تحويل الكلام إلى نص حاليًا في وضع سطر الأوامر (CLI) فقط.

يرجى ملاحظة أن تحويل الكلام إلى نص يعمل حاليًا باللغة الإنجليزية فقط.

ميزة تحويل الكلام إلى نص معطّلة افتراضيًا. لتفعيلها، اضبط خيار الاستماع (listen) على True في ملف config.ini:

```
listen = True
```

عند التفعيل، تستمع ميزة تحويل الكلام إلى نص لكلمة محفّزة، وهي اسم الوكيل (agent)، قبل أن تبدأ بمعالجة مدخلاتك. يمكنك تخصيص اسم الوكيل بتحديث قيمة `agent_name` في ملف *config.ini*:

```
agent_name = Friday
```

للحصول على أفضل أداء في التعرّف، نوصي باستخدام اسم إنجليزي شائع مثل "John" أو "Emma" كاسم للوكيل.

بمجرد أن ترى بدء ظهور النص المكتوب (transcript)، قل اسم الوكيل بصوت عالٍ لإيقاظه (مثلًا، "Friday").

تحدّث باستفسارك بوضوح.

أنهِ طلبك بجملة تأكيد تُشير إلى النظام بالمتابعة. أمثلة على جمل التأكيد تشمل:
```
"do it", "go ahead", "execute", "run", "start", "thanks", "would ya", "please", "okay?", "proceed", "continue", "go on", "do that", "go it", "do you understand?"
```

## الإعدادات

مثال على الإعدادات:
```
[MAIN]
is_local = True
provider_name = ollama
provider_model = deepseek-r1:32b
provider_server_address = http://127.0.0.1:11434 # مثال لـ Ollama؛ استخدم http://127.0.0.1:1234 لـ LM-Studio
agent_name = Friday
recover_last_session = False
save_session = False
speak = False
listen = False

jarvis_personality = False
languages = en zh # قائمة باللغات الخاصة بتحويل النص إلى كلام (TTS) وربما التوجيه.
[BROWSER]
headless_browser = False
stealth_mode = False
```

**شرح إعدادات `config.ini`**:

*   **قسم `[MAIN]`:**
    *   `is_local`: `True` إذا كنت تستخدم مزوّد نموذج لغوي كبير (LLM) محليًا (Ollama، LM-Studio، خادم متوافق مع OpenAI محلي) أو خيار الخادم المستضاف ذاتيًا. `False` إذا كنت تستخدم واجهة برمجة تطبيقات (API) سحابية (OpenAI، Google، إلخ).
    *   `provider_name`: يحدد مزوّد النموذج اللغوي الكبير (LLM).
        *   الخيارات المحلية: `ollama`، `lm-studio`، `openai` (للخوادم المحلية المتوافقة مع OpenAI). الخيار `server` مُهمَل — راجع [إعداد تشغيل نموذج لغوي كبير (LLM) على خادمك الخاص](#إعداد-تشغيل-نموذج-لغوي-كبير-llm-على-خادمك-الخاص).
        *   خيارات واجهة برمجة التطبيقات (API): `openai`، `google`، `deepseek`، `huggingface`، `togetherAI`.
    *   `provider_model`: اسم أو معرّف النموذج المحدد للمزوّد المختار (مثلًا، `deepseekcoder:6.7b` لـ Ollama، `gpt-3.5-turbo` لواجهة برمجة تطبيقات OpenAI، `mistralai/Mixtral-8x7B-Instruct-v0.1` لـ TogetherAI).
    *   `provider_server_address`: عنوان مزوّد النموذج اللغوي الكبير (LLM) الخاص بك.
        *   للمزوّدين المحليين: مثلًا، `http://127.0.0.1:11434` لـ Ollama، `http://127.0.0.1:1234` لـ LM-Studio.
        *   لخادم نموذج لغوي كبير على جهاز آخر: مثلًا، `x.x.x.x:11434` لـ Ollama عن بُعد، `http://x.x.x.x:8080` لخادم متوافق مع OpenAI عن بُعد (راجع [إعداد تشغيل نموذج لغوي كبير (LLM) على خادمك الخاص](#إعداد-تشغيل-نموذج-لغوي-كبير-llm-على-خادمك-الخاص)).
        *   لواجهات برمجة التطبيقات السحابية (`is_local = False`): غالبًا ما يتم تجاهل هذا الحقل أو يمكن تركه فارغًا، إذ تتولى مكتبة العميل عادةً معالجة نقطة النهاية (endpoint).
    *   `agent_name`: اسم مساعد الذكاء الاصطناعي (مثلًا، Friday). يُستخدم ككلمة محفّزة لتحويل الكلام إلى نص إذا تم تفعيله.
    *   `recover_last_session`: `True` لمحاولة استعادة حالة الجلسة السابقة، `False` للبدء من جديد.
    *   `save_session`: `True` لحفظ حالة الجلسة الحالية لاستعادتها لاحقًا، `False` في حال العكس.
    *   `speak`: `True` لتفعيل مخرج الصوت من تحويل النص إلى كلام، `False` لتعطيله.
    *   `listen`: `True` لتفعيل إدخال الصوت من تحويل الكلام إلى نص (لوضع سطر الأوامر فقط)، `False` لتعطيله.
    *   `work_dir`: **حاسم:** المجلد الذي سيقوم فيه AgenticSeek بقراءة/كتابة الملفات. **تأكد من أن هذا المسار صالح وقابل للوصول في نظامك.**
    *   `jarvis_personality`: `True` لاستخدام موجه نظام (system prompt) أكثر تشابهًا مع "Jarvis" (تجريبي)، `False` للموجه القياسي.
    *   `languages`: قائمة مفصولة بفواصل للغات (مثلًا، `en, zh, fr`). تُستخدم لاختيار صوت تحويل النص إلى كلام (الافتراضي هو الأول) ويمكن أن تساعد مُوجِّه الطلبات (router) الخاص بالنموذج اللغوي الكبير. تجنّب استخدام عدد كبير جدًا من اللغات أو لغات متشابهة جدًا للحفاظ على كفاءة مُوجِّه الطلبات.
*   **قسم `[BROWSER]`:**
    *   `headless_browser`: `True` لتشغيل المتصفح الآلي بدون نافذة مرئية (يُنصح به لواجهة الويب أو الاستخدام غير التفاعلي). `False` لعرض نافذة المتصفح (مفيد لوضع سطر الأوامر أو تصحيح الأخطاء).
    *   `stealth_mode`: `True` لتفعيل تدابير تجعل اكتشاف أتمتة المتصفح أكثر صعوبة. قد يتطلب الأمر تثبيت إضافات متصفح يدويًا مثل anticaptcha.


    *   **`import_user_profile`**: `True` لنسخ جلسات تسجيل الدخول (ملفات تعريف الارتباط، localStorage، IndexedDB) من متصفحك الخاص إلى متصفح الوكيل عند بدء التشغيل التالي، بحيث يكون الوكيل مسجلًا الدخول في نفس الأماكن التي أنت مسجل فيها. يجب أن يكون المتصفح مغلقًا بالكامل أثناء الاستيراد، ويجب أن يشغّل الوكيل الملف التنفيذي نفسه للمتصفح. إذا لم يكن متصفحك اليومي Google Chrome، وجّه كلًا من `CHROME_EXECUTABLE_PATH` و `CHROME_USER_DATA_DIR` إليه (لـ Brave: `CHROME_EXECUTABLE_PATH="/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"`، `CHROME_USER_DATA_DIR="$HOME/Library/Application Support/BraveSoftware/Brave-Browser"`). الافتراضي `False`: فهذا يمنح الوكيل جلساتك المُصادَق عليها (البريد، البنك). المجلد `.browser_profile/` مُستثنى من git (gitignored)؛ تعامَل معه كسرّ.
    *   **`import_profile_name`**: أيّ مجلد من مجلدات ملفات التعريف في متصفحك تريد استيراده عند وجود أكثر من ملف تعريف (يظهر اسم المجلد في `chrome://version`). الافتراضي `Default`.

**ملاحظات حول استيراد الجلسة**:

- على المضيف فقط: يتطلب الاستيراد بيانات متصفحك الحقيقية، لذا يعمل في وضع سطر الأوامر أو `api.py` على المضيف. حافظ على `import_user_profile = False` عند تشغيل agenticSeek باستخدام Docker (`./start_services.sh full`).
- يتم تنفيذ الاستيراد مرة واحدة لكل ملف تعريف؛ يمنع المؤشر `.browser_profile/session_import.json` التكرار، وتغيير `import_profile_name` يبدأ استيرادًا جديدًا عند بدء التشغيل التالي. لإعادة التنفيذ يدويًا: `uv run python -m sources.browser_session_import "<profile-name>"` (صدّر متغيري `CHROME_*` في shell أولًا؛ هذا الأمر لا يقرأ `config.ini`).
- بعد استيراد جديد، ابدأ مرة واحدة مع `headless_browser = False`: تحتاج موافقة سلسلة المفاتيح (keychain) في macOS وفحوصات "جهاز جديد" إلى نافذة مرئية.
- يتم الاحتفاظ بملف تعريف الوكيل السابق في `.browser_profile/chrome_data.bak-<date>`؛ لا يتم حذف النسخ الاحتياطية تلقائيًا أبدًا.
- يشمل النسخ كلمات المرور المحفوظة (`Login Data`)، بيانات التعبئة التلقائية (`Web Data`) وملفات تعريف الارتباط، بحيث يمكن للوكيل التصرف نيابةً عنك على تلك المواقع. مع `is_local = False`، يتم أيضًا إرسال محتوى الصفحة الذي يقرأه إلى مزوّد نموذجك السحابي.
- لا تنتقل مفاتيح المرور (Passkeys) أبدًا؛ قد تطلب بعض المواقع الصارمة (بعض البنوك) إعادة تسجيل الدخول مرة واحدة داخل متصفح الوكيل. الجلسات التي لم يعد متصفحك قادرًا على فك تشفيرها لا تنتقل أيضًا.

يلخّص هذا القسم أنواع مزوّدي النماذج اللغوية الكبيرة (LLM) المدعومة. اضبطها في `config.ini`.

**المزوّدون المحليون (يعملون على عتادك الخاص):**

| اسم المزوّد في `config.ini` | `is_local` | الوصف                                                                 | قسم الإعداد                                                    |
|-------------------------------|------------|-----------------------------------------------------------------------------|------------------------------------------------------------------|
| `ollama`                      | `True`     | استخدم Ollama لتقديم النماذج اللغوية الكبيرة المحلية.                                             | [الإعداد لتشغيل نموذج لغوي كبير محليًا](#الإعداد-لتشغيل-نموذج-لغوي-كبير-llm-على-جهازك-المحلي) |
| `lm-studio`                   | `True`     | استخدم LM-Studio لتقديم النماذج اللغوية الكبيرة المحلية.                                          | [الإعداد لتشغيل نموذج لغوي كبير محليًا](#الإعداد-لتشغيل-نموذج-لغوي-كبير-llm-على-جهازك-المحلي) |
| `openai` (لخادم محلي)   | `True`     | الاتصال بخادم محلي يعرض واجهة برمجة تطبيقات متوافقة مع OpenAI (مثلًا، llama.cpp). | [الإعداد لتشغيل نموذج لغوي كبير محليًا](#الإعداد-لتشغيل-نموذج-لغوي-كبير-llm-على-جهازك-المحلي) |
| `server` (مُهمَل)         | `False`    | خادم LLM القديم المستضاف ذاتيًا الخاص بـ AgenticSeek. استخدم Ollama عن بُعد أو خادمًا متوافقًا مع OpenAI بدلًا من ذلك. | [إعداد تشغيل نموذج لغوي كبير (LLM) على خادمك الخاص](#إعداد-تشغيل-نموذج-لغوي-كبير-llm-على-خادمك-الخاص) |

**مزوّدو واجهات API (سحابية):**

| اسم المزوّد في `config.ini` | `is_local` | الوصف                                      | قسم الإعداد                                       |
|-------------------------------|------------|--------------------------------------------------|-----------------------------------------------------|
| `openai`                      | `False`    | استخدم واجهة برمجة تطبيقات OpenAI الرسمية (مثلًا، GPT-3.5، GPT-4). | [الإعداد للتشغيل عبر API](#الإعداد-للتشغيل-عبر-api) |
| `google`                      | `False`    | استخدم نماذج Gemini من Google عبر واجهة برمجة التطبيقات.              | [الإعداد للتشغيل عبر API](#الإعداد-للتشغيل-عبر-api) |
| `deepseek`                    | `False`    | استخدم واجهة برمجة تطبيقات Deepseek الرسمية.                     | [الإعداد للتشغيل عبر API](#الإعداد-للتشغيل-عبر-api) |
| `huggingface`                 | `False`    | استخدم واجهة برمجة تطبيقات الاستدلال من Hugging Face.                  | [الإعداد للتشغيل عبر API](#الإعداد-للتشغيل-عبر-api) |
| `togetherAI`                  | `False`    | استخدم واجهة برمجة تطبيقات TogetherAI لمختلف النماذج المفتوحة.    | [الإعداد للتشغيل عبر API](#الإعداد-للتشغيل-عبر-api) |

---

## نموذج الأمان

- تتطلب واجهة API في الواجهة الخلفية (backend) رمز وصول (token) (`AGENTICSEEK_API_TOKEN`، يتم توليده تلقائيًا إذا لم يكن محددًا). المسار `/health` وحده عام.
- تستجيب الواجهة الخلفية فقط لـ `localhost`/`127.0.0.1` ما لم تُضِف مضيفات في `AGENTICSEEK_ALLOWED_HOSTS`.
- في Docker، يُنفَّذ الكود الذي يشغّله الوكيل (agent) كمستخدم محدود الصلاحيات (unprivileged)، وتُزال مفاتيح API/الرموز/الأسرار من بيئته. لم تعد السكربتات المولّدة ترى مفاتيح API للمزوّد (provider) عبر متغيرات البيئة؛ مرّر مفتاحًا صراحةً إذا احتاج السكربت إلى واحد.
- تحتاج حاوية (container) الواجهة الخلفية إلى صلاحية `NET_ADMIN` (مُعيّنة في `docker-compose.yml`) لمنع كود الوكيل من الوصول إلى عنوان الاسترجاع (loopback)؛ وبدونها تطبع نقطة الدخول (entrypoint) تحذيرًا (WARNING) وقد يصل كود الوكيل إلى chromedriver/Chrome DevTools.
- لا يزال بإمكان ذلك الكود قراءة وكتابة كل شيء في `WORK_DIR` واستخدام الشبكة: لا تربط (mount) إلا المجلدات التي لا تمانع في كشفها.
- `safe_mode` (مُفعّل افتراضيًا) هو مرشّح أوامر (command filter) يعمل قدر الإمكان (best-effort)، وليس بيئة معزولة (sandbox).

## استكشاف الأخطاء وإصلاحها

إذا واجهت مشكلات، يقدّم هذا القسم إرشادات.

# مشكلات معروفة

## مشكلات ChromeDriver

**مثال على الخطأ:** `SessionNotCreatedException: Message: session not created: This version of ChromeDriver only supports Chrome version XXX`

### السبب الجذري
يحدث عدم توافق إصدار ChromeDriver عندما:
1. إصدار ChromeDriver المثبّت لديك لا يتطابق مع إصدار متصفح Chrome لديك
2. في بيئات Docker، قد يقوم `undetected_chromedriver` بتنزيل إصداره الخاص من ChromeDriver، متجاوزًا الملف الثنائي (binary) المربوط (mounted) في الحاوية

### خطوات الحل

#### 1. تحقق من إصدار Chrome الخاص بك
افتح Google Chrome → `Settings > About Chrome` للعثور على إصدارك (مثلًا، "Version 134.0.6998.88")

#### 2. نزّل إصدار ChromeDriver المتطابق

**لإصدارات Chrome 115 والأحدث:** استخدم [Chrome for Testing API](https://googlechromelabs.github.io/chrome-for-testing/)
- زُر لوحة توفّر Chrome for Testing
- ابحث عن إصدار Chrome الخاص بك أو أقرب تطابق متاح
- نزّل ChromeDriver لنظام التشغيل الخاص بك (Linux64 لبيئات Docker)

**لإصدارات Chrome الأقدم:** استخدم [روابط تنزيل ChromeDriver القديمة](https://chromedriver.chromium.org/downloads)

![نزّل ChromeDriver من Chrome for Testing](./media/chromedriver_readme.png)

#### 3. ثبّت ChromeDriver (اختر طريقة واحدة)

**الطريقة أ: جذر المشروع (موصى بها لـ Docker)**
```bash
# ضع ثنائي chromedriver المُنزّل في جذر مشروعك
cp path/to/downloaded/chromedriver ./chromedriver
chmod +x ./chromedriver  # اجعله قابلًا للتنفيذ على Linux/macOS
```

**الطريقة ب: مسار النظام PATH**
```bash
# Linux/macOS
sudo mv chromedriver /usr/local/bin/
sudo chmod +x /usr/local/bin/chromedriver

# Windows: ضع chromedriver.exe في مجلد موجود في PATH الخاص بك
```

#### 4. تحقّق من التثبيت
```bash
# اختبر إصدار ChromeDriver
./chromedriver --version
# أو إذا كان في PATH:
chromedriver --version
```

### ملاحظات خاصة بـ Docker

⚠️ **مهم لمستخدمي Docker:**
- قد لا يعمل أسلوب ربط وحدات تخزين Docker (volume mount) مع الوضع الخفي (`undetected_chromedriver`)
- **الحل**: ضع ChromeDriver في جذر المشروع كـ `./chromedriver`
- سيقوم التطبيق تلقائيًا باكتشاف هذا الثنائي واستخدامه
- يجب أن ترى: `"Using ChromeDriver from project root: ./chromedriver"` في السجلات

### نصائح لاستكشاف الأخطاء

1. **لا يزال لديك عدم تطابق في الإصدار؟**
   - تحقّق من أن ChromeDriver قابل للتنفيذ: `ls -la ./chromedriver`
   - تحقّق من إصدار ChromeDriver: `./chromedriver --version`
   - تأكد من تطابقه مع إصدار متصفح Chrome الخاص بك

2. **مشكلات في حاوية Docker؟**
   - تحقّق من سجلات الواجهة الخلفية: `docker logs backend`
   - ابحث عن الرسالة: `"Using ChromeDriver from project root"`
   - إذا لم تجدها، تحقّق من وجود الملف وقابليته للتنفيذ

3. **إصدارات Chrome for Testing**
   - استخدم تطابق الإصدار الدقيق عندما يكون ذلك ممكنًا
   - للإصدار 134.0.6998.88، استخدم ChromeDriver 134.0.6998.165 (أقرب إصدار متاح)
   - يجب أن تتطابق أرقام الإصدارات الرئيسية (134 = 134)

### مصفوفة توافق الإصدارات

| إصدار Chrome | إصدار ChromeDriver | الحالة |
|----------------|---------------------|---------|
| 134.0.6998.x   | 134.0.6998.165     | ✅ يعمل |
| 133.0.6943.x   | 133.0.6943.141     | ✅ يعمل |
| 132.0.6834.x   | 132.0.6834.159     | ✅ يعمل |

*للحصول على أحدث توافق، تحقّق من [لوحة Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/)*

`Exception: Failed to initialize browser: Message: session not created: This version of ChromeDriver only supports Chrome version 113
Current browser version is 134.0.6998.89 with binary path`

يحدث هذا إذا كان هناك عدم تطابق بين إصدار متصفحك وإصدار chromedriver.

انتقل إلى الرابط التالي لتنزيل أحدث إصدار:

https://developer.chrome.com/docs/chromedriver/downloads

إذا كنت تستخدم إصدار Chrome 115 أو أحدث، انتقل إلى:

https://googlechromelabs.github.io/chrome-for-testing/

ونزّل إصدار chromedriver المتطابق مع نظام التشغيل الخاص بك.

![نص بديل](./media/chromedriver_readme.png)

إذا كان هذا القسم غير مكتمل، يرجى رفع مشكلة (issue).

## فشل اتصال Ollama من الواجهة الخلفية (backend) في Docker

```
An error occurred: Provider ollama failed:
Ollama connection failed at http://host.docker.internal:11434. Check if the server is running.
```

تعرض الواجهة الأمامية (frontend) رسالة `Error: Unable to get a response.` وتُرجع الواجهة الخلفية (backend) استجابة HTTP 500 على `/query`.

*   **السبب:** عند تشغيل AgenticSeek في Docker، تصل الواجهة الخلفية إلى Ollama على مضيفك عبر `host.docker.internal`. في وضع Docker، يُستخدم **المنفذ** (port) الخاص بـ `provider_server_address` فقط؛ حيث يُستبدل الجزء الخاص بالمضيف بـ `DOCKER_INTERNAL_URL` من `.env`. لذا، فإن الفشل ليس خطأً مطبعيًا في الإعدادات، بل لأن Ollama على المضيف مرتبط بـ `127.0.0.1:11434` فقط ويرفض الاتصالات القادمة عبر جسر Docker.
*   **لا تغير** `provider_server_address = 127.0.0.1:11434` في `config.ini` — الجزء الخاص بالمضيف يُتجاهل داخل الحاوية (container).
*   **الحل:** اربط Ollama بجميع الواجهات (interfaces) عبر تعيين `OLLAMA_HOST=0.0.0.0:11434` على المضيف:

    تشغيل `ollama serve` يدويًا:
    ```bash
    OLLAMA_HOST=0.0.0.0:11434 ollama serve
    ```

    **الحل النهائي:**

    systemd (Linux):
    ```bash
    sudo systemctl edit ollama
    ```
    أضف:
    ```
    [Service]
    Environment="OLLAMA_HOST=0.0.0.0:11434"
    ```
    ثم:
    ```bash
    sudo systemctl daemon-reload
    sudo systemctl restart ollama
    ```

    macOS (تطبيق Ollama.app):
    ```bash
    launchctl setenv OLLAMA_HOST "0.0.0.0:11434"
    ```
    ثم أغلق تطبيق Ollama وأعد تشغيله.

*   تحقق من داخل حاوية الواجهة الخلفية (backend):
    ```bash
    docker compose exec backend curl -sS http://host.docker.internal:11434/api/tags
    ```
    يجب أن تحصل على قائمة JSON بالنماذج.

*   **تنبيه خاص بـ Linux:** لا يُحل اسم `host.docker.internal` داخل الحاوية إلا إذا قام docker-compose بتعيينه. تأكد من أن خدمة الواجهة الخلفية في `docker-compose.yml` تتضمن:
    ```yaml
    extra_hosts:
      - "host.docker.internal:host-gateway"
    ```
    على Docker Desktop (macOS / Windows)، يعمل هذا تلقائيًا.

*   **جدار الحماية (Firewall):** إذا كان `ufw` / `firewalld` نشطًا، اسمح لجسر Docker بالوصول إلى المنفذ 11434:
    ```bash
    sudo ufw allow from 172.16.0.0/12 to any port 11434
    ```

## مشكلات محوّلات الاتصال (connection adapters)

```
Exception: Provider lm-studio failed: HTTP request failed: No connection adapters were found for '127.0.0.1:1234/v1/chat/completions'` (Note: port may vary)
```

*   **السبب:** قيمة `provider_server_address` في `config.ini` الخاصة بـ `lm-studio` (أو خوادم محلية أخرى متوافقة مع OpenAI) تفتقر إلى بادئة `http://` أو تشير إلى منفذ خاطئ.
*   **الحل:**
    *   تأكد من أن العنوان يتضمن `http://`. عادةً ما يكون الافتراضي في LM-Studio هو `http://127.0.0.1:1234`.
    *   صحّح `config.ini`: `provider_server_address = http://127.0.0.1:1234` (أو منفذ خادم LM-Studio الفعلي لديك).

## خادم محلي متوافق مع OpenAI: "غير موجود (404)" أو "النموذج غير موجود"

```
Not found (404): OpenAI answered 404 at 127.0.0.1:1234 (HTTP 404): not found
```

*   **السبب:** وصل الطلب إلى الخادم، لكن لم يتطابق أي شيء مع مسار URL. مع `provider_name = openai` و `is_local = True`، يتم تمرير `provider_server_address` إلى عميل OpenAI دون تغيير (مع إضافة بادئة `http://` تلقائيًا): عنوان يفتقر إلى لاحقة `/v1` يرسل الطلبات إلى `/chat/completions`، وهو مسار لا تخدمه الخوادم المحلية (llama.cpp, Strata, Colibri...). معرّف نموذج غير معروف فعليًا يعطي لوحة مختلفة — "النموذج غير موجود" — عندما تذكر استجابة 404 من الخادم ذلك (`model not found`, `does not exist`...).
*   **الحل:**
    *   مع مزوّد `openai`: `provider_server_address = 127.0.0.1:1234/v1` — بدون `http://`، واللاحقة `/v1` إلزامية.
    *   مع مزوّد `lm-studio`: العكس تمامًا — `http://127.0.0.1:1234` مع البروتوكول وبدون `/v1`، لأن هذا المزوّد يضيف `/v1/chat/completions` بنفسه.
    *   تحقق من معرّف النموذج الدقيق: `curl http://127.0.0.1:1234/v1/models` وانسخ `id` من الإجابة حرفيًا (انتبه إلى الفرق بين `-` و `_` وحالة الأحرف).

## لم يتم توفير عنوان URL الأساسي لـ SearxNG

```
raise ValueError("SearxNG base URL must be provided either as an argument or via the SEARXNG_BASE_URL environment variable.")
ValueError: SearxNG base URL must be provided either as an argument or via the SEARXNG_BASE_URL environment variable.`
```

قد ينشأ هذا الخطأ إذا كنت تشغل وضع CLI باستخدام عنوان URL أساسي خاطئ لـ searxng.

يتم تعيين `SEARXNG_BASE_URL` في `.env` ويعتمد فقط على **مكان تشغيل الواجهة الخلفية**:

**الواجهة الخلفية على المضيف (وضع CLI)**: `SEARXNG_BASE_URL="http://localhost:8080"` — إذا غيّرت `SEARXNG_PORT`، استخدم ذلك المنفذ بدلًا منه (مثلًا `http://localhost:8001`). `http://searxng:...` **لا** يعمل هنا: اسم المضيف هذا لا يُحَل إلا داخل Docker.

**الواجهة الخلفية في Docker (واجهة الويب، ملف التعريف (profile) `full`)**: `SEARXNG_BASE_URL="http://searxng:8080"` — دائمًا المنفذ `8080`، حتى لو غيّرت `SEARXNG_PORT`؛ ذلك المتغير يعيد تعيين جانب المضيف فقط.

> **ملاحظة حول تعارض المنافذ**: إذا كان المنفذ `8080` مستخدمًا بالفعل على مضيفك، فعيِّن `SEARXNG_PORT` (مثلًا `8001`) في `.env`، ثم:
> - واجهة الويب (الواجهة الخلفية في Docker): احتفظ بـ `SEARXNG_BASE_URL="http://searxng:8080"` — المنفذ الداخلي في Docker لا يتغير.
> - وضع CLI (الواجهة الخلفية على المضيف): عيِّن `SEARXNG_BASE_URL="http://localhost:8001"` — يجب أن يتطابق مع `SEARXNG_PORT`.
> - الفحوصات عبر المتصفح: افتح `http://localhost:<SEARXNG_PORT>` — أي تطبيق يستجيب على المنفذ القديم `8080` هو تطبيق آخر، وليس SearXNG الخاص بـ AgenticSeek.
>
> بعد تغيير `.env`، أعد تشغيل الواجهة الخلفية (`api.py` أو `cli.py`) — لا يُقرأ الملف إلا عند بدء العملية.

## الأسئلة الشائعة

**س: ما العتاد الذي أحتاجه؟**

| حجم النموذج | وحدة معالجة الرسوميات (GPU) | ملاحظة |
|-----------|--------|-----------------------------------------------------------|
| 7B | 8GB من ذاكرة الفيديو (VRAM) | ⚠️ غير موصى به. الأداء ضعيف، مع حدوث هلوسات متكررة، ومن المرجح أن يفشل وكلاء التخطيط (planner agents). |
| 14B | 12 GB من ذاكرة الفيديو (VRAM) (مثل RTX 3060) | ✅ قابل للاستخدام للمهام البسيطة. قد يواجه صعوبة في مهام التصفح على الويب والتخطيط. |
| 32B | 24+ GB من ذاكرة الفيديو (VRAM) (مثل RTX 4090) | 🚀 ينجح في معظم المهام، وقد يظل يواجه صعوبة في تخطيط المهام. |
| 70B+ | 48+ GB من ذاكرة الفيديو (VRAM) | 💪 ممتاز. موصى به لحالات الاستخدام المتقدمة. |

**س: ماذا أفعل إذا ظهر لي خطأ؟**

تأكد من أن الخادم المحلي يعمل (`ollama serve`)، وأن ملف `config.ini` يتطابق مع مزوّدك (provider)، وأن التبعيات (dependencies) مثبتة. إذا لم تنجح أي من هذه الخطوات، لا تتردد في رفع مشكلة (issue).

**س: هل يمكنه حقًا التشغيل بنسبة 100% محليًا؟**

نعم، باستخدام Ollama أو lm-studio أو مزوّدي الخوادم (server providers)، يتم تشغيل جميع نماذج تحويل الكلام إلى نص (speech to text)، والنموذج اللغوي الكبير (LLM)، ونماذج تحويل النص إلى كلام (text to speech) محليًا. الخيارات غير المحلية (واجهات API من OpenAI أو غيرها) اختيارية.

**س: لماذا يجب أن أستخدم AgenticSeek بينما لدي Manus؟**

على عكس Manus، يعطي AgenticSeek أولوية للاستقلال عن الأنظمة الخارجية، مما يمنحك مزيدًا من التحكم والخصوصية ويتجنب تكلفة واجهات برمجة التطبيقات (API).

**س: من يقف وراء المشروع؟**

تم إنشاء المشروع من قِبلي، إلى جانب صديقين يعملان كمسؤولين عن الصيانة (maintainers) ومساهمين من مجتمع المصادر المفتوحة على GitHub. نحن مجرد مجموعة من الأفراد الشغوفين، ولسنا شركة ناشئة ولا نتبع أي منظمة.

أي حساب باسم AgenticSeek على منصة X بخلاف حسابي الشخصي (https://x.com/Martin993886460) هو حساب انتحال شخصية.

## المساهمة

نحن نبحث عن مطورين لتحسين AgenticSeek! تحقق من المشكلات المفتوحة (open issues) أو النقاشات.

[دليل المساهمة](./docs/CONTRIBUTING.md)

## الرعاة:

### Byteful

<a href="https://byteful.com/?utm_source=github&utm_medium=github-sponsor&utm_campaign=agenticseek_github_sponsorship"><img src="./media/banners/Byteful%20149x47.png" height="30" alt="Byteful"></a>

<a href="https://byteful.com/?utm_source=github&utm_medium=github-sponsor&utm_campaign=agenticseek_github_sponsorship"><img src="./media/banners/agenticSeek_Byteful_Wide.png" alt="Byteful: proud sponsor of agenticSeek. Use code AGENTICSEEK10 for 10% off."></a>

توفّر Byteful خوادم بروكسي (proxies) أخلاقية: سكنية، ومحمولة، ومن مزوّدي خدمة الإنترنت (ISP)، ومن مراكز البيانات، بالإضافة إلى أدوات استخراج البيانات (scraping) وأتمتة الذكاء الاصطناعي. استخدم الرمز `AGENTICSEEK10`: خصم 10% على البروكسي السكني.

راجع [دليل بروكسي Byteful](./docs/BYTEFUL_PROXIES.md) لمعرفة كيفية توجيه عمليات البحث على الويب والمتصفح في AgenticSeek عبر خوادم بروكسي Byteful.

### SerpAPI

<a href="https://serpapi.com/"><img src="./media/banners/sponsor_banner_serpapi.png" height="350" alt="SerpApi Banner" ></a>

هل ترغب في رفع قدرات AgenticSeek بميزات مثل البحث عن الرحلات الجوية، وتخطيط الرحلات، أو الحصول على أفضل صفقات التسوق؟ فكّر في إنشاء أداة مخصصة باستخدام SerpApi لفتح المزيد من القدرات المشابهة لـ Jarvis. مع SerpApi، يمكنك تسريع وكيلك (agent) للمهام المتخصصة مع بقائك متحكّمًا بالكامل.

راجع [Contributing.md](./docs/CONTRIBUTING.md) لمعرفة كيفية دمج الأدوات المخصصة!

## المسؤولون عن الصيانة:

 **النواة (الوكلاء، الأدوات، الأنظمة، Searxng، الواجهة الخلفية)**
 > [Fosowl](https://github.com/Fosowl) | بتوقيت باريس

 **الواجهة الأمامية**
 > [Tanvir Ahamed](https://github.com/nettanvirdev) لتصميم الواجهة الأمامية. 

## شكر خاص:

 > [tcsenpai](https://github.com/tcsenpai) و [plitc](https://github.com/plitc) للمساعدة في تحويل الواجهة الخلفية إلى حاويات Docker (dockerization)

 > [Tanvir Ahamed](https://github.com/nettanvirdev) لتصميم الواجهة الأمامية. 

[![Star History Chart](https://api.star-history.com/svg?repos=Fosowl/agenticSeek&type=Date)](https://www.star-history.com/#Fosowl/agenticSeek&Date)

</div>
