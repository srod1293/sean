import ast
from pathlib import Path

from repository_validator.engine import validate
from repository_validator.models import ValidationRequest


def test_validate_does_not_read_or_mutate_target(tmp_path: Path) -> None:
    target = tmp_path / "target.md"
    original = b"original bytes\n"
    target.write_bytes(original)
    target.chmod(0o000)
    try:
        result = validate(ValidationRequest(targets=(str(target),)))
        assert result.exit_code == 2
    finally:
        target.chmod(0o600)
    assert target.read_bytes() == original


PROHIBITED_MODULES = (
    "aiohttp",
    "httpx",
    "requests",
    "socket",
    "subprocess",
    "urllib.request",
)

PROHIBITED_CALLS = {
    "aiohttp.ClientSession",
    "httpx.Client",
    "httpx.AsyncClient",
    "httpx.get",
    "httpx.post",
    "os.popen",
    "os.system",
    "requests.delete",
    "requests.get",
    "requests.patch",
    "requests.post",
    "requests.put",
    "socket.create_connection",
    "socket.socket",
    "subprocess.Popen",
    "subprocess.call",
    "subprocess.check_call",
    "subprocess.check_output",
    "subprocess.run",
    "urllib.request.urlopen",
    "urllib.request.urlretrieve",
}


def _is_prohibited_module(module_name: str) -> bool:
    return any(
        module_name == prohibited or module_name.startswith(f"{prohibited}.")
        for prohibited in PROHIBITED_MODULES
    )


def _qualified_name(node: ast.AST) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        parent = _qualified_name(node.value)
        return f"{parent}.{node.attr}" if parent else None
    return None


def _prohibited_behaviors(source: str) -> tuple[str, ...]:
    violations: set[str] = set()
    aliases: dict[str, str] = {}
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                aliases[alias.asname or alias.name.split(".")[0]] = alias.name
                if _is_prohibited_module(alias.name):
                    violations.add(f"import:{alias.name}")
        elif isinstance(node, ast.ImportFrom):
            module_name = node.module or ""
            if _is_prohibited_module(module_name):
                violations.add(f"import-from:{module_name}")
            for alias in node.names:
                qualified_import = f"{module_name}.{alias.name}"
                aliases[alias.asname or alias.name] = qualified_import
                if qualified_import in PROHIBITED_CALLS:
                    violations.add(f"import-call:{qualified_import}")
        elif isinstance(node, ast.Call):
            call_name = _qualified_name(node.func)
            if call_name:
                root, separator, remainder = call_name.partition(".")
                if root in aliases:
                    call_name = aliases[root] + (separator + remainder if separator else "")
            if call_name in PROHIBITED_CALLS:
                violations.add(f"call:{call_name}")
    return tuple(sorted(violations))


def test_source_has_no_network_or_git_process_calls() -> None:
    harmless_prose = (
        "MESSAGE = 'Validation requests use no network or git process.'\n"
    )
    assert _prohibited_behaviors(harmless_prose) == ()
    assert _prohibited_behaviors("import requests\n") == ("import:requests",)
    assert "import-from:requests" in _prohibited_behaviors("from requests import get\n")
    assert _prohibited_behaviors("import subprocess\n") == ("import:subprocess",)
    assert "import-from:subprocess" in _prohibited_behaviors(
        "from subprocess import run\n"
    )
    assert _prohibited_behaviors("import os\nos.system('command')\n") == (
        "call:os.system",
    )
    assert "call:os.system" in _prohibited_behaviors(
        "from os import system\nsystem('command')\n"
    )
    assert "call:os.system" in _prohibited_behaviors(
        "from os import system as shell_exec\nshell_exec('command')\n"
    )
    assert "call:subprocess.run" in _prohibited_behaviors(
        "import subprocess as sp\nsp.run(['command'])\n"
    )
    assert "call:subprocess.run" in _prohibited_behaviors(
        "from subprocess import run\nrun(['command'])\n"
    )
    assert "call:requests.get" in _prohibited_behaviors(
        "from requests import get\nget('https://example.invalid')\n"
    )

    prohibited_imports = (
        "import requests\n",
        "from requests import get\n",
        "from requests import get as http_get\n",
        "import subprocess\n",
        "import subprocess as sp\n",
        "from subprocess import run\n",
        "from subprocess import run as process_run\n",
        "from os import system\n",
        "from os import system as shell_exec\n",
    )
    assert all(_prohibited_behaviors(source) for source in prohibited_imports)
    assert _prohibited_behaviors("import json\nfrom pathlib import Path\n") == ()

    package_root = Path(__file__).resolve().parents[2] / "src" / "repository_validator"
    violations = {
        str(path.relative_to(package_root)): _prohibited_behaviors(path.read_text(encoding="utf-8"))
        for path in sorted(package_root.rglob("*.py"))
    }
    assert all(not file_violations for file_violations in violations.values()), violations


def test_launcher_is_pass_through_only() -> None:
    launcher = Path(__file__).resolve().parents[4] / "scripts" / "validate-repository.ps1"
    source = launcher.read_text(encoding="utf-8").lower()
    assert "-3.11" in source
    assert "exit $exitcode" in source
    for prohibited in (
        "convertfrom-yaml",
        "git ",
        "invoke-webrequest",
        "rule-id",
        "severity",
    ):
        assert prohibited not in source
