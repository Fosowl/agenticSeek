# Use Byteful proxies with AgenticSeek

[Byteful](https://byteful.com/?utm_source=github&utm_medium=github-sponsor&utm_campaign=agenticseek_github_sponsorship) sponsors AgenticSeek. Use the code `AGENTICSEEK10` to get 10% off residential proxies.

This guide shows how to send AgenticSeek traffic through Byteful proxies:

- **Web searches** (the SearxNG container). Search engines rate-limit or block cloud and datacenter IP addresses. A residential proxy lowers the number of blocked searches.
- **The browser agent** (Chrome). A proxy gives Chrome a different IP address.
- **Scripts that you or the agent run** in the workspace.

AgenticSeek has no proxy setting in `config.ini`. Each section below shows where to add the proxy.

## Step 1: get the proxy address

1. Create a Byteful account and add residential data to it.
2. Open **Residential Generator** in the [Byteful dashboard](https://dashboard.byteful.com) and generate a proxy, or build the address with the syntax below.

Byteful gives the address in this format:

```
residential.byteful.com:8000:{username}:{password}
```

Most tools expect a URL. The same address as a URL is:

```
http://{username}:{password}@residential.byteful.com:8000
```

Add options to the end of the username to control the IP address that you get:

| Option in the username | Result | Example username |
|---|---|---|
| no option | A new random IP address for each request | `myuser` |
| `_c_{country}` | An IP address from a country (ISO 3166 code) | `myuser_c_gb` |
| `_c_{country}_city_{city}` | An IP address from a city | `myuser_c_gb_city_london` |
| `_c_us_state_{state}` | An IP address from a US state | `myuser_c_us_state_florida` |
| `_asn_{number}` | An IP address from a network operator | `myuser_asn_7018` |
| `_s_{session_id}` | The same IP address for all requests with this session ID (sticky session) | `myuser_c_gb_s_a1b2c3` |
| `_ttl_{time}` | How long a sticky session keeps its IP address. Use it with `_s_`. Range: `1m` to `24h` | `myuser_c_gb_s_a1b2c3_ttl_30m` |

Use a sticky session when the agent visits many pages of one website in one task. The website then sees one IP address, so logins and cookies continue to work.

Percent-encode special characters in the username and the password when you use the URL form: `@` becomes `%40`, `:` becomes `%3A`, `#` becomes `%23`.

## Step 2: send web searches through Byteful

SearxNG does the web searches for AgenticSeek. SearxNG has one setting for outgoing proxies.

1. Open `searxng/settings.yml` and add `proxies` below `outgoing:`:

   ```yaml
   outgoing:
     request_timeout: 6.0
     proxies:
       all://:
         - http://myuser_c_gb:mypassword@residential.byteful.com:8000
   ```

2. Restart SearxNG:

   ```sh
   docker compose restart searxng
   ```

3. Check the result. This command must return JSON that contains results. Replace `8080` with your `SEARXNG_PORT` if you changed it in `.env`:

   ```sh
   curl -s -A "Mozilla/5.0" "http://localhost:8080/search?q=test&format=json" | head -c 300
   ```

If the command returns `"results": []`, SearxNG did not reach the search engines. The proxy rejected the credentials, or the proxy address has a typo. Check the username and the password. `docker compose logs searxng` shows the error of each search engine.

- `searxng/settings.yml` is part of the Git repository. Do not commit the file with your password in it.
- Each search calls many search engines, and all these calls use your residential data.

## Step 3: send the browser agent through Byteful (optional)

Chrome does not accept a username and a password in a proxy address. Run a local forwarder that adds the credentials for you. These steps use [pproxy](https://github.com/qwj/python-proxy).

1. Start the forwarder on the machine that runs Docker:

   ```sh
   pip install pproxy
   pproxy -l http://127.0.0.1:3128 -r "http://residential.byteful.com:8000#myuser_c_gb:mypassword"
   ```

   The credentials go after `#`. Do not percent-encode them here.

2. Check the forwarder. The command must show a Byteful IP address, not your own IP address:

   ```sh
   curl -x http://127.0.0.1:3128 https://api.ipify.org
   ```

3. Point Chrome at the forwarder. The step depends on how you run AgenticSeek.

   **Backend on your machine (CLI mode, `uv run cli.py`):** set the proxy settings of your operating system to `127.0.0.1` and port `3128` for HTTP and HTTPS. Chrome uses the proxy settings of the operating system.

   **Backend in Docker (web interface):** add these lines to the `environment:` list of the `backend` service in `docker-compose.yml`, then start the backend again with `docker compose --profile full up -d backend`:

   ```yaml
         - HTTP_PROXY=http://host.docker.internal:3128
         - HTTPS_PROXY=http://host.docker.internal:3128
         - NO_PROXY=localhost,127.0.0.1,searxng,redis,host.docker.internal,api.openai.com
   ```

- The backend reads these variables for all its HTTP requests, including the calls to the LLM provider. Add the host name of your provider to `NO_PROXY` (for example `openrouter.ai`) so that the LLM calls do not use the proxy. The example above exempts `api.openai.com`.
- `host.docker.internal` must be able to reach the forwarder. On Linux, a forwarder on `127.0.0.1` is not sufficient. Use `-l http://0.0.0.0:3128` there. All devices on your network can then use the forwarder and your Byteful data.
- Chrome also sends its own background requests through the proxy (for example to Google services). These requests use your residential data.

## Step 4: use Byteful in scripts

The agent runs Python code in your workspace. This script shows how to send a request through Byteful:

```python
import requests

proxy = "http://myuser_c_gb:mypassword@residential.byteful.com:8000"
response = requests.get(
    "https://api.ipify.org?format=json",
    proxies={"http": proxy, "https": proxy},
    timeout=30,
)
print(response.json())  # shows the Byteful IP address
```

## More information

The Byteful documentation lists all the options of the username: [Generating Residential Proxies](https://documentation.byteful.com/general/generating-residential-proxies) and [Proxy Authentication Types](https://documentation.byteful.com/general/proxy-authentication-types).
