# tools/

## claude-session-export.py

Sessões do Claude Code rodadas **localmente** (CLI ou app de desktop com ambiente
local) ficam só no disco daquela máquina, em:

```
~/.claude/projects/<caminho-de-trabalho-escapado>/<session-id>.jsonl
```

Esses arquivos **não sobem pra conta** e não são acessíveis de outra máquina nem
de uma sessão na nuvem. Não existe um botão de "sincronizar" — pra levar o
contexto pra outro lugar, você move o conteúdo na mão.

Este script acha a sessão certa e converte o `.jsonl` em Markdown legível.

```bash
# o que existe nesta máquina
python3 tools/claude-session-export.py --list

# só as sessões que mencionam um termo
python3 tools/claude-session-export.py --grep 'revit|dynamo'

# exporta (o id pode ser só o prefixo)
python3 tools/claude-session-export.py --export a1b2c3d4 -o conversa.md

# com as chamadas de ferramenta incluídas (fica bem maior)
python3 tools/claude-session-export.py --export a1b2c3d4 --tools -o conversa.md
```

### Antes de compartilhar o export

Um transcript carrega tudo que passou pela sessão: trechos de arquivo, saída de
comando, variáveis de ambiente, qualquer coisa que você colou. O script avisa no
stderr se detectar padrões óbvios de credencial, mas isso é uma rede de
segurança, não uma garantia — leia o arquivo antes de mandar pra qualquer lugar.

**Este repositório é público.** Não commite exports aqui. O `.gitignore` bloqueia
os nomes previsíveis (`*.transcript.md`, `tools/exports/`), mas a proteção real é
você não colar transcript num repo aberto.
