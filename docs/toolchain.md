# Sandbox toolchain

Status of the working environment (Unsloth Studio sandbox, Windows, bash 5.2):

| Tool | Version | Status | Invoke |
|------|---------|--------|--------|
| Python | 3.13 | installed | `python` |
| duckdb | 1.5.6 | installed, pinned `<2` for studio compatibility | `import duckdb` |
| zig (C/C++ compiler) | 0.17.1 | on PATH via sandbox `bin/zig` wrapper | `zig cc` / `zig c++` |
| git | 2.53 | installed | `git` |
| curl | - | installed | `curl` |
| Node.js | - | bootstrap on demand (below) | - |
| Azure CLI | - | install on demand: `pip install azure-cli` | `az` |

## zig (C/C++)

Installed via `pip install ziglang`; the sandbox wrapper sets
`ZIG_GLOBAL_CACHE_DIR` because zig cannot resolve its cache dir otherwise.

```bash
printf '#include <iostream>\nint main(){ std::cout << "hi\\n"; }\n' > t.cpp
zig c++ t.cpp -o t.exe && ./t.exe
```

## Node.js bootstrap

```bash
curl -L -o /tmp/node.zip https://nodejs.org/dist/v20.18.1/node-v20.18.1-win-x64.zip
unzip -q /tmp/node.zip -d /tmp/node
/tmp/node/node-v20.18.1-win-x64/node.exe --version
```

## Azure / Fabric

- **Azure:** `pip install azure-cli`, or lighter `azure-mgmt-*` SDKs / raw REST
  via curl for programmatic work.
- **Fabric:** no local runtime. Use the trial at `app.fabric.microsoft.com`
  and the notebooks under `fabric/notebooks/`; local practice uses duckdb
  (`fabric_tools/`), which mirrors the same medallion stages.
