# Guia de pronúncia de inglês (Diego)

Objetivo: pronunciar corretamente em **inglês americano**. O guia cresce com conteúdo que o Diego
encontra na internet. O fluxo completo está na skill `guia-pronuncia` deste repositório
(`.claude/skills/guia-pronuncia`): usar essa, não a cópia da conta (`anthropic-skills:guia-pronuncia`), que pode
estar antiga. Os scripts e o `NOTACAO.md` da skill são atalhos para os arquivos da raiz: editar só os da raiz.
Melhoria na skill: fazer no repositório `skills` e copiar para cá.

## Consulta de pronúncia

Referência oficial do guia: **Cambridge Dictionary** — https://dictionary.cambridge.org/pt/dicionario/ingles-portugues/
(página da palavra: `https://dictionary.cambridge.org/pt/dicionario/ingles-portugues/<palavra>`, ex.: `https://dictionary.cambridge.org/pt/dicionario/ingles-portugues/chocolate`). Usar sempre a pronúncia **US**
(ícone "US" na página). Consultar antes de incluir palavra nova e sempre que uma fonte
(post, vídeo) divergir do guia. Consulta rápida: `python cambridge.py palavra`. Se o script disser "NÃO CONFERIDO"
(rede bloqueada), abrir a página pela ferramenta de leitura da web; se nem assim abrir, dizer que não foi conferido.
Áudio em contexto real: Youglish (https://youglish.com, opção US).

## Regras

- `Guia_Ingles_Pronuncia.xlsx` é a fonte única. O PDF é sempre gerado dela; nunca editar o PDF.
- Antes de escrever qualquer pronúncia, ler `NOTACAO.md`: notação, o que é proibido e os erros
  que já aconteceram. Ex.: work = WÂRK (nunca "UÓR"), sem vogal nasal, i/ii e u/uu.
- Toda palavra nova leva IPA (Cambridge US, sem barras), grupo, fonte e Status = treinar.
- Mostrar a tabela das inclusões ao Diego e gravar só depois do "ok". Pedido pequeno e explícito
  (marcar como dominada, corrigir uma pronúncia) dispensa a aprovação.
- Não apagar palavras nem grupos sem pedido. Não mudar a notação por conta própria.

## Rodada de atualização

```bash
pip install -r requirements.txt
python adicionar.py Guia_Ingles_Pronuncia.xlsx novos.json   # formato no topo do script
python validar.py Guia_Ingles_Pronuncia.xlsx                # zero erros antes de seguir
python cambridge.py --conferir Guia_Ingles_Pronuncia.xlsx bread head   # só as palavras da rodada
python gerar_pdf.py Guia_Ingles_Pronuncia.xlsx
python editar.py Guia_Ingles_Pronuncia.xlsx "work" Status=dominada     # correção pontual ou status
python gerar_treino.py Guia_Ingles_Pronuncia.xlsx treino.html          # publicar por cima do mesmo artifact
```

Página de treino (privada do Diego): https://claude.ai/artifact/JSdgtmk7S6CMgdkMjfbi3L. O progresso fica no banco dela;
"como está meu inglês?" = ler a coleção `prog` e rodar `sincronizar_treino.py` (ver a skill). Mudou `treino_modelo.html`
ou a planilha: gerar e publicar de novo no mesmo link. Não versionar o progresso (repositório público).

Commit da planilha e do PDF juntos, com mensagem dizendo o que entrou e de qual fonte.
O Diego autorizou gravar direto no `main`.
