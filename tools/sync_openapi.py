#!/usr/bin/env python3
"""Copies the OpenAPI documents of the login-server and the api-server into data/openapi/.

The servers describe their REST APIs themselves (springdoc). Two tests in bestia-behemoth write the documents:

    ./gradlew :login-server:test --tests net.bestia.login.scenario.OpenApiDocumentScenario
    ./gradlew :api-server:test --tests net.bestia.api.OpenApiDocumentTest

Both need Docker. Then:

    python3 tools/sync_openapi.py [path/to/bestia-behemoth]

The REST API pages render data/openapi/*.json with the `openapi` shortcode. `servers` is dropped: it names the
random port of the test run.
"""
import json
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent
OUT = DOCS / "data" / "openapi"

# data file name -> the document a test writes, relative to the bestia-behemoth checkout
DOCUMENTS = {
    "login": "servers/login-server/build/openapi/login.json",
    "web-client": "servers/api-server/build/openapi/web-client.json",
}


def main() -> None:
    game = Path(sys.argv[1]) if len(sys.argv) > 1 else DOCS.parent / "bestia-behemoth"
    OUT.mkdir(parents=True, exist_ok=True)
    for name, source in DOCUMENTS.items():
        path = game / source
        if not path.is_file():
            sys.exit(f"{path} is missing: run the test named in this script's docstring first")
        document = json.loads(path.read_text(encoding="utf-8"))
        document.pop("servers", None)
        target = OUT / f"{name}.json"
        target.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"{target.relative_to(DOCS)}: {len(document.get('paths', {}))} paths")


if __name__ == "__main__":
    main()
