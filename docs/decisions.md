# Decisões de arquitetura / Architecture decisions

Propostas para revisão na #1 / Proposed for review in #1

## ADR-001 · Identidade / Identity

**PT-BR** — Provedores podem representar documentos remotos ou virtuais. Preserve a URI SAF opaca como identidade operacional, inclusive escapes. Ela pode perder a validade após alteração do documento ou revogação da concessão. Não a trate como identificador estável. Nome de exibição e posição na árvore não identificam o documento. Somente para o ExternalStorageProvider conhecido um mapeamento validado pode sugerir um caminho POSIX candidato. Isso não comprova equivalência nem acesso. Sem mapeamento confiável, mantenha apenas a URI.

**EN-US** — Providers may expose remote or virtual documents. Preserve the opaque SAF URI as operational identity, including escaping. Document changes or grant revocation may invalidate it. Do not assume stable identity. Display names and tree positions cannot identify the document. Only a validated mapping for the known ExternalStorageProvider may suggest a candidate POSIX path. This proves neither equivalence nor access. Keep only the URI when mapping is unreliable.

## ADR-002 · Autorização / Authorization

**PT-BR** — Conhecer uma URI não concede permissão. Abra o seletor somente por ação explícita do usuário. Verifique a árvore autorizada e a permissão para a operação, pois uma concessão pode expirar ou ser revogada. Falhe sem abrir o seletor se faltar permissão. Não colete telemetria nem registre URIs, identificadores de volumes, caminhos privados, hashes de chaves ou conteúdo real.

**EN-US** — Knowing a URI grants no permission. Open the picker only on explicit user action. Verify the authorized tree and operation permission because grants may expire or be revoked. Fail without a prompt if permission is missing. Collect no telemetry. Keep URIs, volume identifiers, private paths, key hashes and real content out of logs.

## ADR-003 · Seleção e falhas / Selection and failures

**PT-BR** — Use SAF para uma URI e POSIX para um caminho. Após recusa de leitura POSIX, permita fallback SAF apenas com árvore explicitamente autorizada e correspondência inequívoca dentro dela. Se houver zero ou várias correspondências, preserve a falha original. Nunca repita automaticamente uma escrita destrutiva, inclusive após interrupção com resultado incerto. Passe argumentos em lista, sem shell. Os futuros backends devem transferir bytes em blocos de tamanho limitado, sem carregar o arquivo inteiro ou decodificar texto. Drene stderr separadamente e verifique o código de saída antes de declarar sucesso.

**EN-US** — Use SAF for a URI and POSIX for a path. After a POSIX read denial, allow SAF fallback only for an unambiguous match within an explicitly authorized tree. Preserve the original failure on zero or multiple matches. Never automatically retry destructive writes, including after interruption with an uncertain outcome. Pass an argument list without a shell. Future backends must stream bounded binary chunks without buffering entire files or decoding text. Drain stderr separately and check exit status before reporting success.

| Categoria / Category | Critério / Criterion |
| --- | --- |
| Ausência / Missing | Documento comprovadamente ausente / Confirmed missing document |
| Permissão / Permission | Acesso negado ou concessão revogada / Access denied or grant revoked |
| Provedor indisponível / Provider unavailable | Provedor offline ou mídia desconectada / Offline provider or disconnected media |
| Subprocesso / Subprocess | Comando ausente, timeout ou falha sem causa identificável / Missing command, timeout or unexplained command failure |

Um código de saída genérico não comprova ausência. A tradução de erros depende da interface real de cada comando. / A generic exit code cannot establish absence. Error mapping depends on each actual command interface.

## Evidência histórica do PO / Historical evidence from the product owner

**PT-BR** — O PO relatou leitura POSIX negada e leitura SAF bem-sucedida. Em USB, 12/12 testes sintéticos passaram, cobrindo autorização e listagem, mkdir/create, escrita de 1 MiB, tamanho, SHA-256, igualdade binária, sobrescrita com truncamento e exclusão de arquivo e diretório. Autorização e leitura persistiram após reconexão USB. Esse relato não substitui nova execução nem demonstra persistência após reinicialização.

**EN-US** — The product owner reported a denied POSIX read and successful SAF read. On USB, 12/12 synthetic tests passed covering authorization and listing, mkdir/create, a 1 MiB write, size, SHA-256, binary equality, overwrite with truncation and file and directory deletion. Authorization and reading persisted after USB reconnection. This report cannot replace a fresh run or establish persistence across reboots.

## Integração USB / USB integration

**PT-BR** — A [homologação](samsung.md) exige dispositivo conectado, adesão explícita e autorização nova do PO para diretório exclusivo de teste. Sem esses requisitos, registre SKIP. Use apenas fixtures sintéticas e remova apenas objetos criados pela execução. Nunca enumere árvores pessoais, use autorizações antigas ou teste reinicialização sem aprovação específica.

**EN-US** — [Validation](samsung.md) requires a connected device, explicit opt-in and fresh product owner authorization for a dedicated test directory. Otherwise record SKIP. Use synthetic fixtures only and remove only objects created by that run. Never enumerate personal trees, use old grants or test reboots without specific approval.
