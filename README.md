# TermuxSAF

[PT-BR](#pt-br) · [EN-US](#en-us) · [MIT](LICENSE)

## PT-BR

O TermuxSAF será uma biblioteca Python e CLI para acesso POSIX e SAF autorizado no Android via Termux:API. A versão de desenvolvimento permite importar o pacote. Backends, CLI e operações de arquivos ficam para etapas futuras.

Sem dependências Python externas em execução. Propomos Python 3.11 como mínimo para usar `tomllib` nos testes de metadados sem instalar bibliotecas. A validação inicial usou Python 3.14.4 no Ubuntu. A compatibilidade com 3.11 e Termux ainda precisa de validação.

Consulte as [decisões e evidências](docs/decisions.md) e os [limites de atuação](AGENTS.md). Os comandos abaixo executam testes sintéticos e geram um wheel local com pip e setuptools ≥77 já disponíveis. Sem adesão explícita, a integração USB retorna SKIP. Veja a [homologação no Samsung](docs/samsung.md).

## EN-US

TermuxSAF will provide a Python library and CLI for POSIX and authorized Android SAF access through Termux:API. The development package supports import. Backends, CLI and file operations are planned for later milestones.

There are no external Python runtime dependencies. The proposed Python 3.11 minimum provides `tomllib` for metadata tests without extra packages. Initial validation used Python 3.14.4 on Ubuntu. Python 3.11 and Termux compatibility remain unverified.

See the [decisions and evidence](docs/decisions.md) and [contribution boundaries](AGENTS.md). These commands run synthetic tests and build a local wheel using existing pip and setuptools ≥77. USB integration skips without explicit opt-in. See [Samsung validation](docs/samsung.md).

## Testes e build / Tests and build

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -v
PIP_CONFIG_FILE=/dev/null python3 -m pip wheel --no-index --no-deps --no-build-isolation -w dist .
```
