# Central de Certidões

Página única para emitir e autenticar certidões de regularidade de empresas.

Digite o nome ou o CNPJ da empresa. A página preenche estado e cidade e mostra um botão para cada site oficial. Cada clique já copia o CNPJ (só números), então no site é só colar com **Ctrl + V**, resolver o "não sou robô" e salvar o PDF.

## Como acessar

- **Online:** pelo endereço do GitHub Pages deste repositório. Não precisa de login.
- **Sem internet para a página:** baixe o arquivo `index.html` e abra com dois cliques no Chrome. Os sites dos órgãos continuam precisando de internet.

## O que tem

**Certidões principais:** Cartão CNPJ, CND Federal, CND Estadual (27 estados), CND Municipal, FGTS, CND Trabalhista, CGU e TCU.

**Outros documentos:** Junta Comercial, CEIS, CNEP, SICAF, Alvará JUCEMG, AFE Anvisa, CCMEI e CAGEF.

**Empresas:** uma lista de empresas já cadastradas, com cidade e estado conforme a Receita Federal. Qualquer outro CNPJ também pode ser usado.

**Cidades:** lista oficial do IBGE. A cidade só aceita municípios do estado escolhido.

## Como colaborar com novas cidades e empresas

1. Quando uma cidade não tiver link, o botão da certidão municipal faz uma busca no Google.
2. Achou o site certo da prefeitura? Cole o endereço no campo do cartão e clique em **Salvar link**.
3. Empresa nova ou endereço mudado? Corrija estado e cidade e clique em **Salvar na lista**.
4. Essas alterações ficam salvas **só no seu computador**. Para compartilhar, vá ao fim da página, abra **Compartilhar alterações com colegas** e clique em **Copiar minhas alterações**.
5. Envie o texto copiado para quem mantém a Central. Ele também pode ser importado direto por um colega, no campo **Importar** da mesma seção.

Quem mantém a Central inclui as contribuições de tempos em tempos no arquivo oficial. Assim, todo mundo recebe as novidades.

## Para quem mantém

Os dados ficam na pasta `fonte/`:

| Arquivo | O que é |
|---|---|
| `template.html` | A página, com os links dos órgãos, das prefeituras (`PREF`) e das Juntas (`JUNTAS`) |
| `fornecedores.json` | Lista de empresas: `[cnpj, razão social, nome fantasia, outro nome, cidade, UF]` |
| `municipios-ibge.json` | Municípios por estado (IBGE) |
| `montar.py` | Junta tudo no `index.html` |

Depois de mudar algo em `fonte/`, rode `python fonte/montar.py` e publique o `index.html` novo.

Para incluir uma prefeitura, acrescente uma linha em `PREF` no `template.html`, com a cidade em maiúsculas e sem acento:

```js
"CIDADE/UF":{e:"link para emitir"},
"CIDADE/UF":{e:"link para emitir", a:"link para autenticar", aviso:"texto de ajuda opcional"},
```
