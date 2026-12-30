# Samsung · USB SAF

## PT-BR

1. Somente o PO deve executar este teste no Termux com Termux:API e os comandos SAF disponíveis. Conecte um USB de teste. Crie uma pasta nova, vazia e exclusiva chamada `TermuxSAF-Test` na raiz do USB. Não reutilize uma concessão anterior.
2. Na raiz do projeto, execute o comando abaixo uma única vez. Não exporte a variável. No seletor aberto por `termux-saf-managedir`, autorize apenas essa pasta. Se o USB não aparecer, cancele. Não selecione a raiz ou uma pasta pessoal.
3. O teste aceita apenas ExternalStorageProvider com volume no formato hexadecimal 4-4. O nome da pasta não comprova exclusividade. O PO deve confirmá-la antes da execução. O teste não lista concessões nem diretórios.
4. O teste cria um arquivo aleatório, confere os metadados, escreve 1 MiB sintético, lê e compara cada byte. Repete com 7 bytes para verificar truncamento. Por fim remove somente o arquivo confirmado, inclusive após erro de escrita ou leitura. O teste usa buffers pequenos de teste em memória.
5. Sem adesão, Android ou seleção, espere SKIP. Comandos ausentes no Android, URI incompatível, divergências ou erro de limpeza são falhas. Se a criação for incerta, a identidade não puder ser confirmada ou a limpeza falhar, inspecione manualmente apenas a pasta dedicada. Remova somente o artefato identificado. Não repita automaticamente. Revogue a concessão de teste ao finalizar.
6. Publique apenas versão, contagens e etapa da falha no PR. Omita URIs, identificadores, caminhos, logs brutos e dados reais. Não reinicie o dispositivo.

## EN-US

1. Only the product owner should run this in Termux with Termux:API and SAF commands available. Connect a test USB drive. Create a new, empty, dedicated folder named `TermuxSAF-Test` at its root. Never reuse a previous grant.
2. Run the command below once from the project root. Do not export the variable. In the picker opened by `termux-saf-managedir`, grant access only to that folder. Cancel if the USB drive is missing. Never select the root or a personal folder.
3. The test accepts only ExternalStorageProvider with a 4-4 hexadecimal volume format. The name alone cannot establish exclusivity. The owner must confirm it before running. No grants or directories are listed.
4. The test creates a randomly named file, checks metadata, writes 1 MiB of synthetic bytes and compares the entire readback. It repeats with 7 bytes to check truncation. It removes only the verified file, even on write or read failure. This test buffers the small fixtures in memory.
5. Expect SKIP without opt-in, Android or selection. Missing commands on Android, incompatible URIs, mismatches and cleanup errors are failures. If creation is uncertain, ownership cannot be verified or cleanup fails, manually inspect only the dedicated folder. Remove only the identified artifact. Do not retry automatically. Revoke the test grant afterward.
6. Report only versions, counts and failure stage in the PR. Omit URIs, identifiers, paths, raw logs and real data. Do not reboot.

```sh
TERMUXSAF_TEST_USB=PO-DEDICATED python3 -m unittest discover -s tests -p test_saf_usb.py -v
```

[Scripts oficiais / Official scripts](https://github.com/termux/termux-api-package/tree/master/scripts) · [SAFAPI.java](https://github.com/termux/termux-api/blob/master/app/src/main/java/com/termux/api/apis/SAFAPI.java)
