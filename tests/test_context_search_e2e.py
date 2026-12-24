"""Native browser-agent selection and search over an actual local HTTP recipient."""
import json
import threading
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
import requests

from sources.agents.browser_agent import BrowserAgent
from sources.errors import AgenticSeekError

KEY = "synthetic-context-'\\-key"
ANSWER = {"results": [{"title": "Public page", "url": "https://example.org/page", "highlights": ["Focused", "passage"], "description": "Fallback"}]}


@pytest.fixture
def native(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("AGENT_RUNTIME_DIR", str(tmp_path / "runtime"))
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "workspace"))
    monkeypatch.setenv("WEB_SEARCH_PROVIDER", "context")
    monkeypatch.setenv("CONTEXT_DEV_API_KEY", KEY)
    monkeypatch.setenv("OPENAI_API_KEY", "synthetic-distinct-model-key")
    monkeypatch.setenv("SEARXNG_BASE_URL", "http://127.0.0.1:1")
    prompt = tmp_path / "prompt.txt"
    prompt.write_text("Synthetic public browser instructions.")
    state = {"answer": ANSWER, "status": 200, "received": [], "origins": [], "finish": threading.Event()}

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            state["received"].append((self.headers.get("Authorization"), json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
            if state.get("stall"):
                state["finish"].wait(0.2)
            self.send_response(state["status"])
            self.end_headers()
            data = state["answer"]
            try:
                self.wfile.write(data if isinstance(data, bytes) else json.dumps(data).encode())
            except BrokenPipeError:
                pass

        def log_message(self, format, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    send = requests.Session.send

    def routed(session, request, **kwargs):
        assert kwargs.get("timeout") == state.get("expected_timeout", 15)
        assert kwargs.get("allow_redirects") is False
        state["origins"].append(request.url)
        assert request.url == "https://api.context.dev/v1/search"
        request.url = f"http://127.0.0.1:{server.server_port}/search"
        kwargs["proxies"] = {}
        return send(session, request, **kwargs)

    monkeypatch.setattr(requests.Session, "send", routed)
    state["agent"] = lambda: BrowserAgent("native-proof", str(prompt), None)
    try:
        yield state
    finally:
        state["finish"].set()
        server.shutdown()
        server.server_close()
        thread.join(2)
        assert not thread.is_alive()


def test_native_browser_tool_maps_highlights_and_preserves_model_authority(native, capsys):
    agent = native["agent"]()
    assert agent.tools["web_search"].name == "ContextSearch"
    result = agent.tools["web_search"].execute(["public example"])
    assert "Focused passage" in result
    assert "https://example.org/page" in agent.extract_links(result)
    assert native["received"] == [(f"Bearer {KEY}", {"query": "public example", "index": {"id": "web", "highlights": {}}, "limit": 10})]
    assert "Context.dev" in capsys.readouterr().out


@pytest.mark.parametrize("highlights", [[], ["", "  "], None])
def test_native_browser_search_falls_back_to_description(native, highlights):
    native["answer"] = {"results": [{**ANSWER["results"][0], "highlights": highlights}]}
    assert "Fallback" in native["agent"]().tools["web_search"].execute(["public example"])


@pytest.mark.parametrize("status", [302, 401, 403, 402, 429, 500])
def test_native_browser_http_failures_are_static(native, status):
    native.update(status=status, answer={"error": KEY})
    with pytest.raises(AgenticSeekError) as failure:
        native["agent"]().tools["web_search"].execute(["public example"])
    diagnostic = "".join(traceback.format_exception(failure.value))
    assert KEY not in diagnostic and repr(KEY) not in diagnostic
    assert failure.value.__cause__ is None and failure.value.__context__ is None


@pytest.mark.parametrize("answer", [{}, {"results": None}, {"results": {}}, {"results": [None]}, {"results": [{}]}, b"not-json"])
def test_native_browser_malformed_search_fails_without_partial_success(native, answer):
    native["answer"] = answer
    with pytest.raises(AgenticSeekError):
        native["agent"]().tools["web_search"].execute(["public example"])


def test_native_browser_empty_search_does_not_invent_links(native):
    native["answer"] = {"results": []}
    with pytest.raises(AgenticSeekError):
        native["agent"]().tools["web_search"].execute(["public example"])


@pytest.mark.parametrize("key", ["", " ", "prefix-${UNSET}", "prefix-<MISSING:KEY>"])
def test_native_browser_disabled_or_partial_key_never_reaches_recipient(native, monkeypatch, key):
    monkeypatch.setenv("CONTEXT_DEV_API_KEY", key)
    with pytest.raises(AgenticSeekError):
        native["agent"]()
    assert native["received"] == []


def test_native_browser_does_not_borrow_model_key(native, monkeypatch):
    monkeypatch.delenv("CONTEXT_DEV_API_KEY")
    with pytest.raises(AgenticSeekError):
        native["agent"]()
    assert native["received"] == []


def test_native_browser_fresh_configuration_uses_rotated_key(native, monkeypatch):
    native["agent"]()
    monkeypatch.setenv("CONTEXT_DEV_API_KEY", "synthetic-rotated-context-key")
    native["agent"]().tools["web_search"].execute(["public example"])
    assert native["received"][0][0] == "Bearer synthetic-rotated-context-key"


def test_native_browser_default_stays_local_even_with_context_key(native, monkeypatch):
    monkeypatch.delenv("WEB_SEARCH_PROVIDER")
    assert native["agent"]().tools["web_search"].name == "searxSearch"
    assert native["received"] == []


def test_native_browser_unknown_selection_does_not_silently_fall_back(native, monkeypatch):
    monkeypatch.setenv("WEB_SEARCH_PROVIDER", "unknown")
    with pytest.raises(AgenticSeekError):
        native["agent"]()


def test_native_browser_request_timeout_is_static(native):
    tool = native["agent"]().tools["web_search"]
    tool.request_timeout = 0.05
    native.update(stall=True, expected_timeout=0.05)
    with pytest.raises(AgenticSeekError) as failure:
        tool.execute(["public example"])
    assert native["received"]
    assert failure.value.__cause__ is None and failure.value.__context__ is None


def test_native_browser_parser_keeps_multiline_highlights_in_one_result(native):
    native["answer"] = {"results": [{"title": "Public\npage", "url": "https://example.org/page", "highlights": ["First\n\nsection", "Second\nsection"], "description": "Fallback"}]}
    agent = native["agent"]()
    output = agent.tools["web_search"].execute(["public example"])
    assert agent.jsonify_search_results(output) == [{"title": "Public page", "snippet": "First section Second section", "link": "https://example.org/page"}]
