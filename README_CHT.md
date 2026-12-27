# AgenticSeek：私有、本機的 Manus 替代方案

<p align="center">
<img align="center" src="./media/agentic_seek_logo.png" width="300" height="300" alt="Agentic Seek Logo">
<p>

  English | [中文](./README_CHS.md) | [繁體中文](./README_CHT.md) | [Français](./README_FR.md) | [日本語](./README_JP.md) | [Português (Brasil)](./README_PTBR.md) | [Español](./README_ES.md) | [Türkçe](./README_TR.md) | [العربية](./README_AR.md)

*一個**100%本機執行的 Manus AI 替代品**，支援語音的 AI 助手，可自主瀏覽網頁、撰寫程式碼、規劃任務，所有資料僅儲存在你的裝置上。專為本機推論模型設計，完全在你的硬體上執行，確保隱私無憂，無需雲端依賴。*

[![造訪 AgenticSeek](https://img.shields.io/static/v1?label=Website&message=AgenticSeek&color=blue&style=flat-square)](https://fosowl.github.io/agenticSeek.html) ![License](https://img.shields.io/badge/license-GPL--3.0-green) [![Discord](https://img.shields.io/badge/Discord-Join%20Us-7289DA?logo=discord&logoColor=white)](https://discord.gg/8hGDaME3TC) [![Twitter](https://img.shields.io/twitter/url/https/twitter.com/fosowl.svg?style=social&label=Update%20%40Fosowl)](https://x.com/Martin993886460) [![GitHub stars](https://img.shields.io/github/stars/Fosowl/agenticSeek?style=social)](https://github.com/Fosowl/agenticSeek/stargazers)

### 為什麼選擇 AgenticSeek？

* 🔒 完全本機 & 私有 —— 所有內容都在你的電腦上執行，無雲端、無資料共享。你的檔案、對話和搜尋都保持私密。

* 🌐 智慧網頁瀏覽 —— AgenticSeek 可自主瀏覽網際網路：搜尋、閱讀、提取資訊、填寫網頁表單，全程免手動。

* 💻 自動化程式設計助手 —— 需要程式碼？它能編寫、除錯並執行 Python、C、Go、Java 等程式，無需監督。

* 🧠 智慧代理選擇 —— 你提問，它自動判斷最合適的代理來完成任務。就像有一支專家團隊隨時待命。

* 📋 規劃並執行複雜任務 —— 從旅行規劃到複雜專案，可將大任務拆分為步驟，呼叫多個 AI 代理協作完成。

* 🎙️ 語音支援 —— 乾淨、快速、未來感的語音與語音轉文字功能，讓你像科幻電影中的 AI 一樣與它對話。（開發中）

### **示範**

> *你能搜尋 agenticSeek 專案，了解需要哪些技能，然後開啟 CV_candidates.zip 並告訴我哪些最匹配該專案嗎？*

https://github.com/user-attachments/assets/b8ca60e9-7b3b-4533-840e-08f9ac426316

免責聲明：本示範及出現的所有檔案（如 CV_candidates.zip）均為虛構。我們不是公司，只尋求開源貢獻者而非候選人。

> 🛠⚠️️ **專案正在積極開發中**

> 🙏 本專案起初只是一個副業，沒有路線圖也沒有資金支援。它意外地登上了 GitHub Trending。非常感謝大家的貢獻、回饋與耐心。

## 前置條件

開始前，請確保已安裝以下軟體：

*   **Git:** 用於複製儲存庫。[下載 Git](https://git-scm.com/downloads)
*   **Python 3.10.x:** 強烈推薦使用 Python 3.10.x 版本。使用其他版本可能導致依賴錯誤。[下載 Python 3.10](https://www.python.org/downloads/release/python-3100/)（選擇 3.10.x 版本）。
*   **Docker Engine & Docker Compose:** 用於執行捆綁服務如 SearxNG。
    *   安裝 Docker Desktop（包含 Docker Compose V2）：[Windows](https://docs.docker.com/desktop/install/windows-install/) | [Mac](https://docs.docker.com/desktop/install/mac-install/) | [Linux](https://docs.docker.com/desktop/install/linux-install/)
    *   或者在 Linux 上分別安裝 Docker Engine 和 Docker Compose：[Docker Engine](https://docs.docker.com/engine/install/) | [Docker Compose](https://docs.docker.com/compose/install/)（確保安裝 Compose V2，例如 `sudo apt-get install docker-compose-plugin`）。

### 1. **複製儲存庫並設定**

```sh
git clone https://github.com/Fosowl/agenticSeek.git
cd agenticSeek
mv .env.example .env
```

### 2. 修改 .env 檔案內容

```sh
SEARXNG_BASE_URL="http://searxng:8080" # 此值取決於後端在哪裡運行 — 請參閱下方的 SEARXNG 說明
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

根據需要更新 `.env` 文件：

- **SEARXNG_PORT**: Docker 對外發布 SearXNG 所用的**主機**埠號。如果您機器上的埠號 `8080` 已被佔用，請設定為其他埠號（例如 `8001`）。在 Docker 內部，容器始終監聽 `8080` — 這個變數永遠不會改變這一點。
- **SEARXNG_BASE_URL**: **後端**用來連接 SearXNG 的地址。它在 `.env` 中設定（而不是在 `config.ini` 中），且只取決於後端在哪裡執行：

| AgenticSeek 的執行方式 | `SEARXNG_BASE_URL` |
|---|---|
| Web 介面 — 後端在 Docker 中執行（`./start_services.sh full`） | `http://searxng:8080` — 始終是埠號 `8080`，即使您更改了 `SEARXNG_PORT` |
| CLI 模式 — 後端在主機上執行（`uv run cli.py`） | `http://localhost:8080` — 如果您更改了 `SEARXNG_PORT`，請改用該埠號（例如 `http://localhost:8001`）。`http://searxng:...` 在這裡**不**適用：該主機名只存在於 Docker 內部 |

> 若要在瀏覽器中檢查 SearXNG，請始終使用主機埠號：`http://localhost:<SEARXNG_PORT>`。更改 `.env` 後，請重啟後端 — 該文件只在進程啟動時讀取。
- **REDIS_BASE_URL**: 保持不變 
- **WORK_DIR**: 本地工作目錄路徑。AgenticSeek 可讀取和操作這些文件。
- **OLLAMA_PORT**: Ollama 服務連接埠號。
- **LM_STUDIO_PORT**: LM Studio 服務連接埠號。
- **CUSTOM_ADDITIONAL_LLM_PORT**: 任何額外自定義 LLM 服務的連接埠。
- **AGENTICSEEK_API_TOKEN**（選用）：Web 介面存取後端 API 時必須攜帶的令牌。未設定時，後端會在首次啟動時自動生成並在之後重複使用。
- **AGENTICSEEK_ALLOWED_HOSTS**（選用）：後端額外接受的主機名/IP，逗號分隔（預設僅 `localhost`、`127.0.0.1`）。僅當您透過區域網路 IP 或主機名存取後端時需要，並配合 `REACT_APP_BACKEND_URL` 使用（例如 `192.168.1.100`）。
- **AGENTICSEEK_EXEC_UID**（Docker）：代理命令以該非特權 uid 執行。`start_services.sh` 會將其設為 `WORK_DIR` 的擁有者。從舊版本升級的 Linux 使用者可能需要執行一次 `sudo chown -R $(id -u) "$WORK_DIR"`。

**API 金鑰對於選擇本機執行 LLM 的使用者完全選用，這也是本專案的主要目的。如果硬體足夠，請留空。**

### 3. **啟動 Docker**

確保 Docker 已安裝並在系統上執行。可以使用以下命令啟動 Docker：

- **Linux/macOS:**  
    開啟終端機機執行：
    ```sh
    sudo systemctl start docker
    ```
    或者如果已安裝，從應用程式菜單啟動 Docker Desktop。

- **Windows:**  
    從開始菜單啟動 Docker Desktop。

可以通過執行以下命令驗證 Docker 是否執行：
```sh
docker info
```
如果看到 Docker 安裝資訊，則表示執行正常。

請參閱下面的[本機供應商清單](#本機供應商清單)了解摘要。

下一步：[本機執行 AgenticSeek](#啟動服務並執行)

*如果遇到問題，請參閱[疑難排解](#疑難排解)部分。*
*如果硬體無法本機執行 LLM，請參閱[使用 API 執行設定](#使用-api-執行設定)。*
*有關詳細 `config.ini` 說明，請參閱[設定部分](#設定)。*

---

## 在您的機器上本機執行 LLM 的設定

**硬體要求：**

要本機執行 LLM，您需要足夠的硬體。至少需要能夠執行 Magistral、Qwen 或 Deepseek 14B 的 GPU。有關詳細的模型/效能建議，請參閱 FAQ。

**設定您的本機供應商**  

啟動您的本機供應商，例如使用 ollama：

```sh
ollama serve
```

請參閱下面的本地支援供應商列表。

**更新 config.ini**

更改 config.ini 文件，將 provider_name 設定為支援的供應商，provider_model 設定為您的供應商支援的 LLM。我們推薦推理模型，如 *Magistral* 或 *Deepseek*。

有關所需硬體，請參閱 README 末尾的 **FAQ**。

```sh
[MAIN]
is_local = True # 無論您是本地運行還是使用遠程提供商。
provider_name = ollama # 或 lm-studio、openai 等。
provider_model = deepseek-r1:14b # 選擇適合您硬件的模型
provider_server_address = 127.0.0.1:11434
agent_name = Jarvis # 您的 AI 名稱
recover_last_session = True # 是否恢復上一個會話
save_session = True # 是否記住當前會話
speak = False # 文字轉語音
listen = False # 語音轉文本，僅限 CLI，實驗性
jarvis_personality = False # 是否使用更"Jarvis"風格的性格（實驗性）
languages = en zh # 語言列表，文字轉語音將默認使用列表中的第一種語言
[BROWSER]
headless_browser = True # 除非在主機上使用 CLI，否則保持不變。
stealth_mode = True # 使用不可檢測的 selenium 減少瀏覽器檢測
import_user_profile = False # True：把你本人瀏覽器的登入狀態複製到代理瀏覽器（匯入前請完全退出該瀏覽器）
import_profile_name = Default # 要匯入的瀏覽器設定檔目錄名
```

**警告**：

- `config.ini` 文件格式不支援註釋。
不要直接複製黏貼範例設定，因為註釋會導致錯誤。相反，手動修改 `config.ini` 文件，使用您所需的設定，排除任何註釋。

- 如果使用 LM-studio 執行 LLM，請*不要*將 provider_name 設定為 `openai`。將其設定為 `lm-studio`。

- 某些供應商（例如：lm-studio）要求您在 IP 前加上 `http://`。例如 `http://127.0.0.1:1234`

### 本機供應商清單

| 供應商  | 本地？ | 描述                                               |
|-----------|--------|-----------------------------------------------------------|
| ollama    | 是    | 使用 ollama 作為 LLM 供應商輕鬆本機執行 LLM |
| lm-studio  | 是    | 使用 LM studio 本機執行 LLM（將 `provider_name` 設定為 `lm-studio`）|
| openai    | 是     |  使用 openai 兼容 API（例如：llama.cpp 伺服器）  |

下一步：[啟動服務並執行 AgenticSeek](#啟動服務並執行)  

*如果遇到問題，請參閱[疑難排解](#疑難排解)部分。*
*如果硬體無法本機執行 LLM，請參閱[使用 API 執行設定](#使用-api-執行設定)。*
*有關詳細 `config.ini` 說明，請參閱[設定部分](#設定)。*

## 使用 API 執行設定

此設定使用外部、雲端 LLM 供應商。您需要從所選服務獲取 API 金鑰。

**1. 選擇 API 供應商並獲取 API 金鑰：**

請參閱下面的[API 供應商清單](#api-供應商清單)。造訪他們的網站註冊並獲取 API 金鑰。

**2. 將您的 API 金鑰設定為環境變數：**

*   **Linux/macOS:**
    開啟終端機機並使用 `export` 命令。最好將其添加到 shell 的設定檔中（例如 `~/.bashrc`、`~/.zshrc`）以保持持久性。
    ```sh
    export PROVIDER_API_KEY="your_api_key_here" 
    # 將 PROVIDER_API_KEY 替換為特定的變量名，例如 OPENAI_API_KEY、GOOGLE_API_KEY
    ```
    TogetherAI 範例：
    ```sh
    export TOGETHER_API_KEY="xxxxxxxxxxxxxxxxxxxxxx"
    ```
*   **Windows:**
    *   **命令提示字元（當前會話臨時）：**
        ```cmd
        set PROVIDER_API_KEY=your_api_key_here
        ```
    *   **PowerShell（當前會話臨時）：**
        ```powershell
        $env:PROVIDER_API_KEY="your_api_key_here"
        ```
    *   **永久性：** 在 Windows 搜尋欄中搜尋"環境變數"，按一下"編輯系統環境變數"，然後按一下"環境變數……"按鈕。新增一個新的使用者變數，使用適當的名稱（例如 `OPENAI_API_KEY`）和您的金鑰作為值。

    *(有關更多詳細資訊，請參閱 FAQ：[如何設定 API 金鑰？](#faq))。*


**3. 更新 `config.ini`：**
```ini
[MAIN]
is_local = False
provider_name = openai # 或 google、deepseek、togetherAI、huggingface
provider_model = gpt-3.5-turbo # 或 gemini-1.5-flash、deepseek-chat、mistralai/Mixtral-8x7B-Instruct-v0.1 等。
provider_server_address = # 當 is_local = False 時，對於大多數 API 通常被忽略或可以留空
# ... 其他設置 ...
```
*警告：* 確保 `config.ini` 值中沒有尾隨空格。

### API 供應商清單

| 供應商     | `provider_name` | 本地？ | 描述                                       | API 金鑰連結（範例）                     |
|--------------|-----------------|--------|---------------------------------------------------|---------------------------------------------|
| OpenAI       | `openai`        | 否     | 通過 OpenAI 的 API 使用 ChatGPT 模型。              | [platform.openai.com/signup](https://platform.openai.com/signup) |
| Google Gemini| `google`        | 否     | 通過 Google AI Studio 使用 Google Gemini 模型。    | [aistudio.google.com/keys](https://aistudio.google.com/keys) |
| Deepseek     | `deepseek`      | 否     | 通過他們的 API 使用 Deepseek 模型。                | [platform.deepseek.com](https://platform.deepseek.com) |
| Hugging Face | `huggingface`   | 否     | 使用 Hugging Face Inference API 中的模型。       | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) |
| TogetherAI   | `togetherAI`    | 否     | 通過 TogetherAI API 使用各種開源模型。| [api.together.ai/settings/api-keys](https://api.together.ai/settings/api-keys) |
| OpenRouter   | `openrouter`    | No     | 通過 OpenRouter 使用各種開源模型| [https://openrouter.ai/](https://openrouter.ai/) |

*注意：*
*   我們不建議將 `gpt-4o` 或其他 OpenAI 模型用於複雜的網頁瀏覽和任務規劃，因為當前的提示優化針對 Deepseek 等模型。
*   編碼/bash 任務可能會遇到 Gemini 的問題，因為它可能不嚴格遵循針對 Deepseek 優化的格式化提示。
*   當 `is_local = False` 時，`config.ini` 中的 `provider_server_address` 通常不使用，因為 API 端點通常在相應供應商的庫中硬編碼。

下一步：[啟動服務並執行 AgenticSeek](#啟動服務並執行)

*如果遇到問題，請參閱**已知問題**部分*

*有關詳細設定檔說明，請參閱**設定**部分。*

---

## 啟動服務並執行

預設情況下，AgenticSeek 完全在 Docker 中執行。

**選項 1:** 在 Docker 中執行，使用 Web 介面：

啟動所需服務。這將啟動 docker-compose.yml 中的所有服務，包括：
    - searxng
    - redis（searxng 所需）
    - frontend
    - backend（如果使用 Web 介面時使用 `full`）

```sh
./start_services.sh full # MacOS
start start_services.cmd full # Windows
```

**警告：** 此步驟將下載並載入所有 Docker 映像檔，可能需要長達 30 分鐘。啟動服務後，請等待後端服務完全執行（您應該在日誌中看到 **backend: "GET /health HTTP/1.1" 200 OK**）後再發送任何訊息。首次執行時，後端服務可能需要 5 分鐘才能啟動。

前往 `http://localhost:3000/`，您應該會看到 Web 介面。

首次開啟時，Web 介面會要求輸入 **API 權杖**。可透過 `docker compose logs backend | grep "API token"` 或 `docker exec backend cat /opt/agent-runtime/api_token` 取得（也可在 `.env` 中用 `AGENTICSEEK_API_TOKEN` 設定自己的令牌）。只需貼上一次，瀏覽器會記住它。

*服務啟動疑難排解：* 如果這些腳本失敗，請確保 Docker Engine 正在執行並且 Docker Compose（V2，`docker compose`）已正確安裝。檢查終端機機輸出中的錯誤訊息。請參閱 [FAQ：幫助！執行 AgenticSeek 或其腳本時出現錯誤。](#faq)

**選項 2:** CLI 模式：

要使用 CLI 介面執行，您必須在主機上安裝軟體包：

```sh
./install.sh
./install.bat # windows
```

然後您必須將 `.env` 文件（**不是** `config.ini`）中的 SEARXNG_BASE_URL 更改為主機對應的地址，因為在 CLI 模式下後端在您的機器上執行，位於 Docker 之外：

```sh
SEARXNG_BASE_URL="http://localhost:8080"
```

> 如果您在 `.env` 中更改了 `SEARXNG_PORT`，這裡請改用該埠號（例如 `http://localhost:8001`）。編輯 `.env` 後請重啟 `cli.py` — 該值在啟動時讀取。

啟動所需服務。這將啟動 docker-compose.yml 中的一些服務，包括：
    - searxng
    - redis（searxng 所需）
    - frontend

```sh
./start_services.sh # MacOS
start start_services.cmd # Windows
```

執行：uv run: `uv run python -m ensurepip` 以確保 uv 已啟用 pip。

使用 CLI：`uv run cli.py`

---

## 使用方法

確保服務已通過 `./start_services.sh full` 啟動並執行，然後前往 `localhost:3000` 使用 Web 介面。

您也可以通過設定 `listen = True` 來使用語音轉文字。僅限 CLI 模式。

要退出，只需說/輸入 `goodbye`。

以下是一些使用範例：

> *用 python 寫一個貪吃蛇遊戲！*

> *搜尋法國雷恩的最佳咖啡館，並將三家及其地址保存到 rennes_cafes.txt。*

> *寫一個 Go 程式計算階乘，保存為 factorial.go 到你的工作區*

> *在 summer_pictures 資料夾中查找所有 JPG 文件，用今天日期重命名，並將重命名文件列表保存到 photos_list.txt*

> *在線搜尋 2024 年熱門科幻電影，挑選三部今晚觀看，保存到 movie_night.txt。*

> *搜尋 2025 年最新 AI 新聞文章，選三篇，寫 Python 腳本抓取標題和摘要，腳本保存為 news_scraper.py，摘要保存到 ai_news.txt（/home/projects）*

> *周五，搜尋免費股票價格 API，用 supersuper7434567@gmail.com 註冊，然後寫 Python 腳本每日獲取特斯拉股價，結果保存到 stock_prices.csv*

*請注意，表單填寫功能仍為實驗性，可能失敗。*

輸入查詢後，AgenticSeek 將分配最佳代理執行任務。

由於這是早期原型，代理路由系統可能無法總是根據您的查詢分配正確的代理。

因此，您應該非常明確地表達您想要什麼以及 AI 可能如何進行，例如如果您希望它進行網頁搜尋，不要說：

`你知道哪些適合獨自旅行的國家嗎？`

而應說：

`進行網頁搜索，找出最適合獨自旅行的國家`

---

## **在自己的伺服器上執行 LLM 的設定**  

如果您有功能強大的計算機或可以使用的伺服器，但想從筆記本電腦使用它，您可以選擇使用我們的自定義 llm 伺服器在遠程伺服器上執行 LLM。

在將執行 AI 模型的"伺服器"上，獲取 IP 地址

```sh
ip a | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | cut -d/ -f1 # 本地 IP
curl https://ipinfo.io/ip # 公共 IP
```

注意：對於 Windows 或 macOS，分別使用 ipconfig 或 ifconfig 查找 IP 地址。

複製儲存庫並進入 `server/` 資料夾。

```sh
git clone --depth 1 https://github.com/Fosowl/agenticSeek.git
cd agenticSeek/llm_server/
```

安裝伺服器特定要求：

```sh
pip3 install -r requirements.txt
```

執行伺服器腳本。

```sh
python3 app.py --provider ollama --port 3333
```

您可以選擇使用 `ollama` 和 `llamacpp` 作為 LLM 服務。

現在在您的個人計算機上：

更改 `config.ini` 文件，將 `provider_name` 設定為 `server`，`provider_model` 設定為 `deepseek-r1:xxb`。
將 `provider_server_address` 設定為將執行模型的機器的 IP 地址。

```sh
[MAIN]
is_local = False
provider_name = server
provider_model = deepseek-r1:70b
provider_server_address = http://x.x.x.x:3333
```

下一步：[啟動服務並執行 AgenticSeek](#啟動服務並執行)  

---

## 語音轉文字

警告：目前語音轉文字僅適用於 CLI 模式。

請注意，目前語音轉文字僅適用於英語。

語音轉文字功能預設禁用。要啟用它，請在 config.ini 文件中將 listen 選項設定為 True：

```
listen = True
```

啟用後，語音轉文字功能會監聽觸發關鍵字，即代理的名稱，然後開始處理您的輸入。您可以通過更新 *config.ini* 文件中的 `agent_name` 值來自定義代理的名稱：

```
agent_name = Friday
```

為了獲得最佳識別效果，我們建議使用常見的英文名稱，如 "John" 或 "Emma" 作為代理名稱。

一旦您看到轉錄開始出現，請大聲說出代理的名稱以喚醒它（例如，"Friday"）。

清晰地說出您的查詢。

用確認短語結束您的請求，以指示系統繼續。確認短語的範例包括：
```
"do it", "go ahead", "execute", "run", "start", "thanks", "would ya", "please", "okay?", "proceed", "continue", "go on", "do that", "go it", "do you understand?"
```

## 設定

設定範例：
```
[MAIN]
is_local = True
provider_name = ollama
provider_model = deepseek-r1:32b
provider_server_address = http://127.0.0.1:11434 # Ollama 示例；LM-Studio 使用 http://127.0.0.1:1234
agent_name = Friday
recover_last_session = False
save_session = False
speak = False
listen = False

jarvis_personality = False
languages = en zh # TTS 和潛在路由的語言列表。
[BROWSER]
headless_browser = False
stealth_mode = False
```

**`config.ini` 設定說明**：

*   **`[MAIN]` 部分：**
    *   `is_local`: 如果使用本地 LLM 供應商（Ollama、LM-Studio、本地 OpenAI 兼容伺服器）或自託管伺服器選項，則為 `True`。如果使用雲端 API（OpenAI、Google 等），則為 `False`。
    *   `provider_name`: 指定 LLM 供應商。
        *   本地選項：`ollama`、`lm-studio`、`openai`（用於本地 OpenAI 兼容伺服器）、`server`（用於自託管伺服器設定）。
        *   API 選項：`openai`、`google`、`deepseek`、`huggingface`、`togetherAI`。
    *   `provider_model`: 所選供應商的特定模型名稱或 ID（例如，Ollama 的 `deepseekcoder:6.7b`，OpenAI API 的 `gpt-3.5-turbo`，TogetherAI 的 `mistralai/Mixtral-8x7B-Instruct-v0.1`）。
    *   `provider_server_address`: 您的 LLM 供應商的地址。
        *   對於本機供應商：例如，Ollama 的 `http://127.0.0.1:11434`，LM-Studio 的 `http://127.0.0.1:1234`。
        *   對於 `server` 供應商類型：您的自託管 LLM 伺服器的地址（例如 `http://your_server_ip:3333`）。
        *   對於雲 API（`is_local = False`）：這通常被忽略或可以留空，因為 API 端點通常由客戶端庫處理。
    *   `agent_name`: AI 助手的名稱（例如 Friday）。如果啟用，用作語音轉文字的觸發詞。
    *   `recover_last_session`: `True` 嘗試恢復上一個會話的狀態，`False` 重新開始。
    *   `save_session`: `True` 保存當前會話的狀態以供潛在恢復，`False` 否則。
    *   `speak`: `True` 啟用文字轉語音語音輸出，`False` 禁用。
    *   `listen`: `True` 啟用語音轉文字語音輸入（僅限 CLI 模式），`False` 禁用。
    *   `work_dir`: **關鍵：** AgenticSeek 將讀取/寫入文件的目錄。**確保此路徑在您的系統上有效且可訪問。**
    *   `jarvis_personality`: `True` 使用更"Jarvis-like"的系統提示（實驗性），`False` 使用標準提示。
    *   `languages`: 逗號分隔的語言列表（例如 `en, zh, fr`）。用於 TTS 語音選擇（預設為第一個），並可以協助 LLM 路由器。為避免路由器效率低下，避免使用過多或非常相似的語言。
*   **`[BROWSER]` 部分：**
    *   `headless_browser`: `True` 在沒有可見窗口的情況下執行自動化瀏覽器（推薦用於 Web 介面或非交互式使用）。`False` 顯示瀏覽器窗口（對於 CLI 模式或除錯有用）。
    *   `stealth_mode`: `True` 啟用使瀏覽器自動化更難檢測的措施。可能需要手動安裝瀏覽器擴展，如 anticaptcha。

    *   **`import_user_profile`**：`True` 表示在下次啟動時，把你本人瀏覽器的登入狀態（cookie、localStorage、IndexedDB）複製到代理瀏覽器，使代理在已登入的網站上保持登入。匯入時該瀏覽器必須完全退出，且代理須執行同款瀏覽器核心。若日常瀏覽器不是 Google Chrome，請將 `CHROME_EXECUTABLE_PATH` 和 `CHROME_USER_DATA_DIR` 同時指向它（Brave 範例：`CHROME_EXECUTABLE_PATH="/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"`、`CHROME_USER_DATA_DIR="$HOME/Library/Application Support/BraveSoftware/Brave-Browser"`）。預設 `False`：此選項會把你的已登入工作階段（信箱、銀行等）交給代理。`.browser_profile/` 已被 gitignore，請視為機密。
    *   **`import_profile_name`**：你有多個瀏覽器設定檔目錄時，指定要匯入哪個（`chrome://version` 會顯示目錄名）。預設 `Default`。

**工作階段匯入說明**：

- 僅限主機：匯入需要你真實的瀏覽器資料，適用於 CLI 模式或主機上的 `api.py`。使用 Docker（`./start_services.sh full`）執行時請保持 `import_user_profile = False`。
- 匯入按設定檔目錄只執行一次；`.browser_profile/session_import.json` 標記會阻止重複匯入；修改 `import_profile_name` 後下次啟動會重新匯入。手動重新匯入：`uv run python -m sources.browser_session_import "<設定檔目錄名>"`（請先在 shell 中 export 兩個 `CHROME_*` 變數；此命令不讀取 `config.ini`）。
- 匯入後請先以 `headless_browser = False` 啟動一次：macOS 鑰匙圈確認和「新裝置」驗證需要可見視窗。
- 原代理瀏覽器設定檔會保留在 `.browser_profile/chrome_data.bak-<日期>`；備份不會被自動刪除。
- 複製內容包含已儲存的密碼（`Login Data`）、自動填寫資料（`Web Data`）和 cookie，代理可以以你的身分在這些網站上操作。當 `is_local = False` 時，代理讀取的頁面內容也會傳送給你的雲端模型供應商。
- 通行金鑰（passkey）無法遷移；少數嚴格網站（如部分銀行）可能要求在代理瀏覽器中重新登入一次。你本人瀏覽器已無法解密的舊工作階段同樣不會遷移。

本節總結了支援的 LLM 供應商類型。在 `config.ini` 中設定它們。

**本機供應商（在您自己的硬體上執行）：**

| config.ini 中的供應商名稱 | `is_local` | 描述                                                                 | 設定部分                                                    |
|-------------------------------|------------|-----------------------------------------------------------------------------|------------------------------------------------------------------|
| `ollama`                      | `True`     | 使用 Ollama 輕鬆提供本地 LLM。                                             | [在您的機器上本機執行 LLM 的設定](#在您的機器上本機執行-llm-的設定) |
| `lm-studio`                   | `True`     | 使用 LM-Studio 提供本地 LLM。                                          | [在您的機器上本機執行 LLM 的設定](#在您的機器上本機執行-llm-的設定) |
| `openai`（用於本地伺服器）   | `True`     | 連接到暴露 OpenAI 兼容 API 的本地伺服器（例如，llama.cpp）。 | [在您的機器上本機執行 LLM 的設定](#在您的機器上本機執行-llm-的設定) |
| `server`                      | `False`    | 連接到在另一台機器上執行的 AgenticSeek 自託管 LLM 伺服器。 | [在自己的伺服器上執行 LLM 的設定](#在自己的伺服器上執行-llm-的設定) |

**API 供應商（基於雲）：**

| config.ini 中的供應商名稱 | `is_local` | 描述                                      | 設定部分                                       |
|-------------------------------|------------|--------------------------------------------------|-----------------------------------------------------|
| `openai`                      | `False`    | 使用 OpenAI 的官方 API（例如，GPT-3.5、GPT-4）。 | [使用 API 執行設定](#使用-api-執行設定) |
| `google`                      | `False`    | 通過 API 使用 Google 的 Gemini 模型。              | [使用 API 執行設定](#使用-api-執行設定) |
| `deepseek`                    | `False`    | 使用 Deepseek 的官方 API。                     | [使用 API 執行設定](#使用-api-執行設定) |
| `huggingface`                 | `False`    | 使用 Hugging Face Inference API。                  | [使用 API 執行設定](#使用-api-執行設定) |
| `togetherAI`                  | `False`    | 使用 TogetherAI 的 API 獲取各種開放模型。    | [使用 API 執行設定](#使用-api-執行設定) |

---
## 安全模型

- 後端 API 需要令牌（`AGENTICSEEK_API_TOKEN`，未設定時自動生成）。只有 `/health` 是公開的。
- 除非在 `AGENTICSEEK_ALLOWED_HOSTS` 中添加主機，後端只回應 `localhost`/`127.0.0.1`。
- 在 Docker 中，代理執行的程式碼以非特權使用者執行，且 API 金鑰/令牌/機密會從其環境變數中移除。生成的腳本不再能透過環境變數看到供應商 API 金鑰；如腳本需要，請明確傳入。
- 後端容器需要 `NET_ADMIN` 權限（已在 `docker-compose.yml` 中設定）以阻止代理程式碼存取回環位址；缺少時入口腳本會印出 WARNING，代理程式碼可能存取 chromedriver/Chrome DevTools。
- 這些程式碼仍可讀寫 `WORK_DIR` 中的所有內容並存取網路：只掛載您願意暴露的資料夾。
- `safe_mode`（預設開啟）只是盡力而為的命令過濾，不是沙箱。

## 疑難排解

如果遇到問題，本節提供指導。

# 已知問題

## ChromeDriver 問題

**錯誤範例：** `SessionNotCreatedException: Message: session not created: This version of ChromeDriver only supports Chrome version XXX`

### 根本原因
ChromeDriver 版本不兼容發生在：
1. 您安裝的 ChromeDriver 版本與 Chrome 瀏覽器版本不匹配
2. 在 Docker 環境中，`undetected_chromedriver` 可能會下載自己的 ChromeDriver 版本，繞過掛載的二進位檔案

### 解決步驟

#### 1. 檢查您的 Chrome 版本
開啟 Google Chrome → `設置 > 關於 Chrome` 查找您的版本（例如，"版本 134.0.6998.88"）

#### 2. 下載匹配的 ChromeDriver

**對於 Chrome 115 及更新版本：** 使用 [Chrome for Testing API](https://googlechromelabs.github.io/chrome-for-testing/)
- 訪問 Chrome for Testing 可用性儀表板
- 找到您的 Chrome 版本或最接近的可用匹配
- 為您的作業系統下載 ChromeDriver（Docker 環境使用 Linux64）

**對於舊版 Chrome：** 使用 [舊版 ChromeDriver 下載](https://chromedriver.chromium.org/downloads)

![從 Chrome for Testing 下載 ChromeDriver](./media/chromedriver_readme.png)

#### 3. 安裝 ChromeDriver（選擇一種方法）

**方法 A：專案根目錄（Docker 推薦）**
```bash
# 將下載的 chromedriver 二進制文件放在項目根目錄
cp path/to/downloaded/chromedriver ./chromedriver
chmod +x ./chromedriver  # 在 Linux/macOS 上使其可執行
```

**方法 B：系統 PATH**
```bash
# Linux/macOS
sudo mv chromedriver /usr/local/bin/
sudo chmod +x /usr/local/bin/chromedriver

# Windows：將 chromedriver.exe 放在 PATH 中的文件夾中
```

#### 4. 驗證安裝
```bash
# 測試 ChromeDriver 版本
./chromedriver --version
# 或者在 PATH 中：
chromedriver --version
```

### Docker 特定說明

⚠️ **Docker 使用者重要：**
- Docker 卷掛載方法可能不適用於隱身模式（`undetected_chromedriver`）
- **解決方案：** 將 ChromeDriver 放在專案根目錄中作為 `./chromedriver`
- 應用程式將自動檢測並使用此二進位檔案
- 您應該在日誌中看到：`"Using ChromeDriver from project root: ./chromedriver"`

### 疑難排解提示

1. **仍然遇到版本不匹配？**
   - 驗證 ChromeDriver 是否可執行：`ls -la ./chromedriver`
   - 檢查 ChromeDriver 版本：`./chromedriver --version`
   - 確保它與您的 Chrome 瀏覽器版本匹配

2. **Docker 容器問題？**
   - 檢查後端日誌：`docker logs backend`
   - 查找訊息：`"Using ChromeDriver from project root"`
   - 如果未找到，請驗證文件是否存在且可執行

3. **Chrome for Testing 版本**
   - 盡可能使用完全匹配的版本
   - 對於版本 134.0.6998.88，使用 ChromeDriver 134.0.6998.165（最接近的可用版本）
   - 主要版本號必須匹配（134 = 134）

### 版本相容性矩陣

| Chrome 版本 | ChromeDriver 版本 | 狀態 |
|----------------|---------------------|---------|
| 134.0.6998.x   | 134.0.6998.165     | ✅ 可用 |
| 133.0.6943.x   | 133.0.6943.141     | ✅ 可用 |
| 132.0.6834.x   | 132.0.6834.159     | ✅ 可用 |

*有關最新相容性，請查看 [Chrome for Testing 儀表板](https://googlechromelabs.github.io/chrome-for-testing/)*

`Exception: Failed to initialize browser: Message: session not created: This version of ChromeDriver only supports Chrome version 113
Current browser version is 134.0.6998.89 with binary path`

如果您的瀏覽器和 chromedriver 版本不匹配，會發生這種情況。

您需要導航到下載最新版本：

https://developer.chrome.com/docs/chromedriver/downloads

如果您使用 Chrome 版本 115 或更新版本，請前往：

https://googlechromelabs.github.io/chrome-for-testing/

並下載與您的作業系統匹配的 chromedriver 版本。

![alt text](./media/chromedriver_readme.png)

如果此部分不完整，請提出問題。

##  連線配接器問題

```
Exception: Provider lm-studio failed: HTTP request failed: No connection adapters were found for '127.0.0.1:1234/v1/chat/completions'`（注意：端口可能不同）
```

*   **原因：** `config.ini` 中 `lm-studio`（或其他類似的本地 OpenAI 兼容伺服器）的 `provider_server_address` 缺少 `http://` 前綴或指向錯誤的連接埠。
*   **解決方案：**
    *   確保地址包含 `http://`。LM-Studio 通常預設為 `http://127.0.0.1:1234`。
    *   正確的 `config.ini`：`provider_server_address = http://127.0.0.1:1234`（或您的實際 LM-Studio 伺服器連接埠）。

## SearxNG 基本 URL 未提供

```
raise ValueError("SearxNG base URL must be provided either as an argument or via the SEARXNG_BASE_URL environment variable.")
ValueError: SearxNG base URL must be provided either as an argument or via the SEARXNG_BASE_URL environment variable.`
```

如果您使用錯誤的 searxng 基本 URL 執行 CLI 模式，可能會出現這種情況。

`SEARXNG_BASE_URL` 在 `.env` 中設定，且只取決於**後端在哪裡執行**：

**後端在主機上執行（CLI 模式）**：`SEARXNG_BASE_URL="http://localhost:8080"` — 如果您更改了 `SEARXNG_PORT`，請改用該埠號（例如 `http://localhost:8001`）。`http://searxng:...` 在這裡**不**適用：該主機名只在 Docker 內部解析。

**後端在 Docker 中執行（Web 介面，`full` 設定）**：`SEARXNG_BASE_URL="http://searxng:8080"` — 始終是埠號 `8080`，即使您更改了 `SEARXNG_PORT`；該變數只重新映射主機端的埠號。

> **連接埠衝突說明**：如果您主機上的埠號 `8080` 已被佔用，請在 `.env` 中設定 `SEARXNG_PORT`（例如 `8001`），然後：
> - Web 介面（後端在 Docker 中）：保持 `SEARXNG_BASE_URL="http://searxng:8080"` — Docker 內部埠號不會改變。
> - CLI 模式（後端在主機上）：設定 `SEARXNG_BASE_URL="http://localhost:8001"` — 它必須與 `SEARXNG_PORT` 一致。
> - 瀏覽器檢查：開啟 `http://localhost:<SEARXNG_PORT>` — 在舊埠號 `8080` 上回應的是其他應用程式，而不是 AgenticSeek 的 SearXNG。
>
> 更改 `.env` 後，請重啟後端（`api.py` 或 `cli.py`）— 該文件只在進程啟動時讀取。

## FAQ

**問：我需要什麼硬體？**  

| 模型大小  | GPU  | 評論                                               |
|-----------|--------|-----------------------------------------------------------|
| 7B        | 8GB 顯存 | ⚠️ 不推薦。效能差，頻繁出現幻覺，規劃代理可能會失敗。 |
| 14B        | 12 GB VRAM（例如 RTX 3060） | ✅ 可用於簡單任務。可能在網頁瀏覽和規劃任務方面有困難。 |
| 32B        | 24+ GB VRAM（例如 RTX 4090） | 🚀 大多數任務成功，可能仍然在任務規劃方面有困難 |
| 70B+        | 48+ GB 顯存 | 💪 優秀。推薦用於高級用例。 |

**問：我遇到錯誤該怎麼辦？**  

確保本地正在執行（`ollama serve`），您的 `config.ini` 與您的供應商匹配，並且依賴項已安裝。如果都不起作用，請隨時提出問題。

**問：它真的可以 100% 本機執行嗎？**  

是的，使用 Ollama、lm-studio 或伺服器供應商，所有語音轉文字、LLM 和文字轉語音模型都在本機執行。非本機選項（OpenAI 或其他 API）是選用的。

**問：當我有 Manus 時，為什麼應該使用 AgenticSeek？**

與 Manus 不同，AgenticSeek 優先考慮獨立於外部系統，給您更多控制、隱私和避免 API 成本。

**問：誰是這個專案的幕後推手？**

這個專案是由我創建的，還有兩個朋友作為維護者和 GitHub 上開源社區的貢獻者。我們只是一群充滿熱情的個人，不是初創公司，也不隸屬於任何組織。

X 上除了我的個人帳戶（https://x.com/Martin993886460）之外的任何 AgenticSeek 帳戶都是冒充的。

## 貢獻

我們正在尋找開發人員來改進 AgenticSeek！查看開放的問題或討論。

[貢獻指南](./docs/CONTRIBUTING.md)

## 贊助商：

想要通過航班搜尋、旅行規劃或搶購最佳購物優惠等功能來提升 AgenticSeek 的能力？考慮使用 SerpApi 製作自定義工具，以解鎖更多 Jarvis 般的功能。使用 SerpApi，您可以為專業任務加速您的代理，同時保持完全控制。

<a href="https://serpapi.com/"><img src="./media/banners/sponsor_banner_serpapi.png" height="350" alt="SerpApi Banner" ></a>

查看 [Contributing.md](./docs/CONTRIBUTING.md) 了解如何集成自定義工具！

## 維護者：

 > [Fosowl](https://github.com/Fosowl) | 巴黎時間 

## 特別感謝：

 > [tcsenpai](https://github.com/tcsenpai) 和 [plitc](https://github.com/plitc) 協助後端 Docker 化

[![Star History Chart](https://api.star-history.com/svg?repos=Fosowl/agenticSeek&type=Date)](https://www.star-history.com/#Fosowl/agenticSeek&Date)
