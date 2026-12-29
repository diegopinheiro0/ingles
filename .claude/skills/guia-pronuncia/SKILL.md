---
name: guia-pronuncia
description: "Ative para MANTER e TREINAR o guia pessoal de pronúncia de inglês americano do Diego (planilha Guia_Ingles_Pronuncia.xlsx → PDF e página de treino): incluir palavras, falsos cognatos ou pares mínimos vindos de vídeo, post, imagem ou lista; corrigir pronúncia ou IPA; marcar como dominada; gerar o PDF; abrir o treino e ver o progresso. Gatilhos: 'adiciona no guia de inglês', 'coloca essas palavras na tabela de pronúncia', 'vi esse vídeo sobre pronúncia', 'quero treinar inglês', 'me testa', 'como está meu inglês?', 'atualiza o guia', 'gera o PDF do guia', 'falso cognato novo', 'essa pronúncia está certa no guia?', 'marca como dominada', ou quando anexar a planilha Guia_Ingles_Pronuncia. NÃO ative para: traduzir ou revisar texto em inglês (e-mail, ata, proposta), gramática ou vocabulário fora do guia, dúvida isolada de pronúncia sem pedido de incluir no guia (responder direto e oferecer incluir), planilhas de trabalho (planilhas), treino ou dieta (recomposicao-corporal)."
---

# Guia de pronúncia de inglês: manutenção

## Propósito

Manter o guia pessoal de pronúncia de inglês americano do Diego. O objetivo dele é **pronunciar
corretamente**; o guia cresce com conteúdo que ele encontra na internet. Toda inclusão segue a
mesma notação, traz IPA e fonte, e passa pela aprovação dele antes de entrar.

## Onde está o estado

- **Fonte única:** a planilha `Guia_Ingles_Pronuncia.xlsx`. O PDF é sempre gerado dela; nunca
  edite o PDF nem crie conteúdo que só exista no PDF.
- **Repositório:** https://github.com/diegopinheiro0/ingles (público, ramo `main`), com a planilha,
  o PDF, os scripts na raiz e um `CLAUDE.md`.
- **Nunca reconstruir o guia de memória** nem editar cópia antiga: a planilha tem centenas de
  linhas e a cópia velha apaga o que entrou depois.

| Ambiente | De onde ler | Como entregar |
|---|---|---|
| Sessão com o repositório `ingles` | `git pull` no `main` antes de começar | commit da planilha e do PDF juntos, push direto no `main` (autorizado pelo Diego); conferir com `git log origin/main -1` |
| Sessão que pode anexar repositório | anexar `diegopinheiro0/ingles` e seguir a linha acima | idem |
| Chat sem repositório | planilha anexada ou dos arquivos do projeto; sem ela, pedir | devolver planilha e PDF e pedir para substituir no projeto e no repositório (Add file → Upload files, mesmo nome) |

Os scripts estão em `scripts/` nesta skill e na raiz do repositório `ingles`; são os mesmos. Com o
repositório aberto, usar os da raiz.

## Estrutura da planilha

| Aba | Conteúdo |
|---|---|
| Como usar | Instruções para o Diego |
| Textos | Título, introduções, método, textos de prioridade (Chave → Texto) |
| Legenda | Notação: Símbolo, IPA, Como fazer, Exemplo, Erro comum |
| Seções | Ordem, Seção, Introdução |
| Grupos | Chave, Seção, Nome, Som, Erro comum, Atenção, Frase de treino, Prioridade (Alta/Média/Pontual), Fonte |
| Palavras | Grupo (chave), Subgrupo, Palavra, Pronúncia, IPA (EUA), Fonte, Status (treinar/dominada) |
| Pares mínimos | Contraste, Palavra A, Pronúncia A, Palavra B, Pronúncia B, Palavra C, Pronúncia C |
| Contrastes | Contraste, Dica |
| Falsos cognatos | Tabela, Palavra, Pronúncia, IPA (EUA), Parece, Significa, Para dizer o que parece, Frase, Status |
| Teste | Frase em português, Opção a, Opção b, Gabarito (a/b) |

Ordem no PDF = ordem das seções (coluna Ordem); grupos e palavras saem na ordem das linhas.

## Treino e progresso

Página de treino (cartões, ouvido com pares mínimos, falsos cognatos, progresso):
**https://claude.ai/artifact/JSdgtmk7S6CMgdkMjfbi3L** (privada do Diego; abre no celular). A palavra
volta depois de 1, 3 e 7 dias; 4 acertos seguidos = dominada; erro volta do zero.

| Pedido | O que fazer |
|---|---|
| "quero treinar", "me testa" | Mandar o link em uma linha. Se ele quiser treinar no chat: 10 palavras sem a pronúncia, ele fala em voz alta, mandar a resposta, ele diz quais errou |
| "como está meu inglês?" | Ler a coleção `prog` do banco da página (ferramenta de dados de artifacts), salvar em JSON e rodar `python scripts/sincronizar_treino.py Guia_Ingles_Pronuncia.xlsx progresso.json`: resume, aponta as mais difíceis e leva as dominadas para o Status. Responder com 3 linhas e uma sugestão de som para a semana |
| Entrou ou mudou palavra | `python scripts/gerar_treino.py Guia_Ingles_Pronuncia.xlsx treino.html` e publicar por cima do **mesmo** artifact. O progresso fica no banco e não se perde |

- O áudio é a voz americana do aparelho: serve para treinar o ouvido, não para decidir pronúncia
  (isso é o Cambridge US). O acerto é marcado por ele; o Claude não ouve a fala e não finge avaliar.
- Sem as ferramentas de artifact na sessão: dizer isso e mandar só o link.
- Não versionar `progresso.json` nem `treino.html`: o repositório é público.

## Notação

Leia `references/notacao.md` (no repositório: `NOTACAO.md`) **antes de escrever qualquer
pronúncia**: símbolos, o que é proibido e os erros que já aconteceram. Não escrever de cabeça; o
erro mais comum é trocar WÂRK (work) por "UÓR" e WÁK (walk) por "UÓK".

- IPA no padrão Cambridge US, sem barras. Referência oficial: Cambridge Dictionary
  (https://dictionary.cambridge.org/pt/dicionario/ingles-portugues/<palavra>, pronúncia **US**).
  Fonte que divergir (post, vídeo, outro dicionário): vale o Cambridge US.
- **Script sem acesso ao site** (rede bloqueada, comum em sessão na nuvem): abrir a página da
  palavra com a ferramenta de leitura da web da sessão. Se nenhuma abrir, incluir a palavra só com ⚠
  "não conferida no Cambridge" e dizer isso na entrega. Consulta que falhou nunca conta como
  "sem divergência".

## Fluxo de uma rodada

1. **Receber o conteúdo.** Lista de palavras, link, transcrição, print ou descrição de vídeo.
   Registrar a fonte (ex.: "Vídeo @canal sobre -TION (out/2026)"). Link que não dá para abrir:
   pedir as palavras ou o print.
2. **Conferir no Cambridge US** cada palavra (`python scripts/cambridge.py palavra ...` ou o site)
   e **separar o que é novo.** Conferir na planilha o que já existe (mesma palavra, mesmo grupo).
   Palavra já cadastrada com pronúncia diferente da nova fonte: apontar a divergência e não
   sobrescrever sem aprovação.
3. **Classificar.** Para cada palavra, o grupo existente que explica o padrão. Criar grupo novo
   só quando o padrão não cabe em nenhum e vai render pelo menos 4 palavras; senão, encaixar
   no grupo mais próximo ou guardar para quando houver mais exemplos. Grupo novo precisa de
   todos os campos: Nome, Som, Erro comum (o erro de brasileiro), Atenção (exceções), Frase
   de treino que use palavras do grupo, Prioridade e Fonte.
4. **Preencher.** Pronúncia na notação, IPA, Subgrupo quando o grupo tiver divisão, Fonte,
   Status = treinar. Falsos cognatos: preencher as 8 colunas, e "Para dizer o que parece" é
   obrigatória.
5. **Mostrar para aprovação.** Tabela no chat: Palavra | Grupo | Pronúncia | IPA | Observação.
   Marcar com ⚠ o que tem dúvida. Não gravar antes do "ok" do Diego. Pedido pequeno e
   explícito ("marca X como dominada", "corrige a pronúncia de Y para Z") dispensa esta etapa.
6. **Gravar.** Montar um JSON com as linhas aprovadas e rodar:
   `python scripts/adicionar.py Guia_Ingles_Pronuncia.xlsx novos.json`
   Ele recusa duplicada e grupo inexistente sem gravar nada. Edição pontual (status, pronúncia, IPA):
   `python scripts/editar.py Guia_Ingles_Pronuncia.xlsx "work" Status=dominada`. Nunca recriar a planilha.
7. **Validar.** `python scripts/validar.py Guia_Ingles_Pronuncia.xlsx`. Erro: corrigir e rodar de
   novo. Aviso: revisar e citar na entrega o que ficou de propósito. Depois, conferir as palavras da rodada:
   `python scripts/cambridge.py --conferir Guia_Ingles_Pronuncia.xlsx palavra1 palavra2` (sem palavras,
   confere o guia inteiro, leva vários minutos: só quando ele pedir ou a notação mudar).
8. **Gerar o PDF.** `python scripts/gerar_pdf.py Guia_Ingles_Pronuncia.xlsx`. Precisa de
   openpyxl, reportlab e de uma fonte com IPA (DejaVu Sans; o script procura no sistema e na
   pasta do script).
9. **Entregar.** Planilha, PDF e página de treino atualizados ("Treino e progresso"), com resumo curto: quantas palavras e grupos
   entraram, em que seção e o que ficou sem conferir. Entregar conforme a tabela de "Onde está o
   estado".

## Regras de conteúdo

- Inglês **americano** sempre. Variante britânica só como observação na coluna Atenção.
- Frase de treino curta, natural, usando 3 ou mais palavras do grupo; contexto de trabalho é
  bem-vindo (fábrica, projeto, fornecedor).
- Erro comum = o erro típico do falante de português, escrito como ele soa ("eschool", "pípoli").
- Não apagar palavras nem grupos sem pedido explícito. "Dominada" é só Status.
- Nunca alterar a notação por conta própria. Mudança de notação é decisão do Diego, e aí
  Legenda, `references/notacao.md` e todas as linhas afetadas mudam juntas.

## Checklist antes de entregar

- [ ] `validar.py` sem erros; palavras da rodada conferidas no Cambridge US, ou marcadas ⚠.
- [ ] Toda palavra nova com IPA e fonte; nenhum "UÓ", ã/ĩ, í/ú na pronúncia.
- [ ] Tônica conferida nas palavras de 2 ou mais sílabas.
- [ ] Grupo novo com todos os campos e frase usando palavras do grupo.
- [ ] PDF regenerado da planilha final (não de uma versão intermediária).
- [ ] Página de treino republicada no mesmo link.
- [ ] Commit no `main` feito, ou instrução de substituir os arquivos (chat sem repositório).

# Histórico

- v1.3 (dez/2026): página de treino com repetição espaçada, ouvido e falsos cognatos; `gerar_treino.py` e
  `sincronizar_treino.py`; modo de treino no chat; PDF marca as dominadas com ✓.
- v1.2 (dez/2026): entrega por ambiente (com o repositório, grava direto no `main`); notação só em
  `references/notacao.md`; `cambridge.py` separa "sem acesso ao site" de "sem divergência" e confere só a
  rodada; `adicionar.py` recusa duplicada; `editar.py` para status e correções.

- v1.1 (out/2026): Cambridge US como referência oficial; som de law/thought/chocolate = á (ó só antes de R);
  scripts/cambridge.py; validar.py acusa ó sem R.
- v1.0 (out/2026): criação. Notação da v2 do guia (52 grupos, 385 palavras, 45 falsos cognatos).
