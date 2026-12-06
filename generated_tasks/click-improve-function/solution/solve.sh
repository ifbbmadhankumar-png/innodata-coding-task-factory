
#!/bin/bash
set -e

python - <<'PY'
from pathlib import Path

source = Path("/app/examples/aliases/aliases.py")
content = source.read_text(encoding="utf-8")

old_code = '''        parser = configparser.RawConfigParser()
        parser.read([filename])
        try:
            self.aliases.update(parser.items("aliases"))
        except configparser.NoSectionError:
            pass
'''

new_code = '''        parser = configparser.RawConfigParser()
        parser.read([filename])
        self.aliases.clear()
        if parser.has_section("aliases"):
            self.aliases.update(parser.items("aliases"))
'''

if old_code not in content:
    raise SystemExit("ERROR: Original read_config code was not found.")

source.write_text(content.replace(old_code, new_code, 1), encoding="utf-8")
print("Reference solution applied successfully.")
PY
