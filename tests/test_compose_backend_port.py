import json
import os
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ComposeBackendPortTest(unittest.TestCase):
    def compose_services(self, **settings):
        env = {
            key: value
            for key, value in os.environ.items()
            if key not in {"BACKEND_PORT", "REACT_APP_BACKEND_URL"}
        }
        env.update(WORK_DIR=str(ROOT), **settings)
        result = subprocess.run(
            [
                "docker", "compose", "--env-file", os.devnull,
                "--profile", "full", "config", "--format", "json",
            ],
            cwd=ROOT,
            env=env,
            capture_output=True,
            check=True,
            text=True,
        )
        return json.loads(result.stdout)["services"]

    @classmethod
    def setUpClass(cls):
        try:
            subprocess.run(
                ["docker", "compose", "version"],
                capture_output=True,
                check=True,
            )
        except (OSError, subprocess.CalledProcessError) as error:
            raise unittest.SkipTest("Docker Compose v2 is required") from error

    def assert_backend_port(self, services, port):
        backend = services["backend"]
        self.assertEqual(backend["environment"]["BACKEND_PORT"], str(port))
        self.assertEqual(backend["ports"][0]["published"], str(port))
        self.assertEqual(backend["ports"][0]["target"], port)
        self.assertEqual(backend["ports"][0]["host_ip"], "127.0.0.1")

    def test_default_backend_url(self):
        services = self.compose_services()
        self.assert_backend_port(services, 7777)
        self.assertEqual(
            services["frontend"]["environment"]["REACT_APP_BACKEND_URL"],
            "http://localhost:7777",
        )

    def test_frontend_follows_custom_backend_port(self):
        services = self.compose_services(BACKEND_PORT="8877")
        self.assert_backend_port(services, 8877)
        self.assertEqual(
            services["frontend"]["environment"]["REACT_APP_BACKEND_URL"],
            "http://localhost:8877",
        )

    def test_explicit_frontend_url_overrides_generated_url(self):
        backend_url = "https://assistant.example"
        services = self.compose_services(
            BACKEND_PORT="8877",
            REACT_APP_BACKEND_URL=backend_url,
        )
        self.assert_backend_port(services, 8877)
        self.assertEqual(
            services["frontend"]["environment"]["REACT_APP_BACKEND_URL"],
            backend_url,
        )
