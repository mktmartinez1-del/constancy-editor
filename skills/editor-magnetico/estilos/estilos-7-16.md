# Estilos 7–16 (galeria) · códigos internos 18–27

Cores e fontes: `temas.json`. Amostras: `galeria/amostras/NN-*.mp4` (o boneco "VOCÊ" só marca onde a pessoa entra).
Aqui está o vocabulário de cada estilo. **Leia a ficha do estilo escolhido antes de escrever as cenas.**

## Os três modos (valem para TODOS os 16 estilos)

| A pessoa mandou | O que você faz |
|---|---|
| **Vídeo gravado falando** (corte de podcast, talking head, entrevista) | A pessoa é o fio do vídeo. O estilo entra como **B-roll em motion no meio da fala**: cenas `m` curtas (1,5–3 s) nos momentos-chave, tela dividida `p` e textos sobre o rosto `f`, seguindo o arco dinâmico de `movimentos.md`. Nunca tire a pessoa da tela por mais de ~3 s seguidos. |
| **Só o texto / copy** (sem vídeo) | Vídeo **100% motion** no estilo: todas as cenas `m`. Peça a narração (áudio dela) ou ofereça narrar com voz de IA se ela tiver; sem áudio, faça só texto + música. Onde o estilo usa pessoa, troque por objeto, ícone 3D ou tipografia. |
| **Texto + fotos** | 100% motion e as fotos dela entram nos lugares da pessoa (card de foto, moldura do estilo ou recorte sem fundo, se houver ferramenta de recorte). Use só as fotos que ela mandou. |

Em todos: uma ideia por tela, cada elemento no segundo exato da palavra, zonas seguras do `pipeline.md`.

---

## 7 · Noir Vermelho (18)
**Clima:** suspense, "o que ninguém te conta". **Fundo:** preto com textura de couro/grão + vinheta; na virada, cinza claro com spot radial branco no centro.
**Tipo:** sans bold vermelha `#e3121b` com glow (palavra-chave) + sans fina branca pequena logo abaixo ou "pendurada" na grande (`the more` em cima de `opportunities`).
**Elementos:** olho amendoado branco com íris vermelha que abre; feixe de luz vermelho caindo sobre um objeto (nota de dinheiro, ícone); "?" vazados gigantes ao fundo; asteriscos vazados pretos nos cantos (fase clara); orbes vermelhos em arco em volta da pessoa.
**Movimento:** palavras entram com fade + leve subida; cena clara faz palavra deslizar e "trocar" (opportu → opportunities). Rack focus entre cenas.
**Com vídeo:** pessoa em P&B com orbes vermelhos atrás nas falas fortes; B-roll do olho/feixe nas viradas.

## 8 · Colagem Roxa (19)
**Clima:** criativo, conceitual. **Fundo:** branco com grade fina ↔ roxo `#6A0DAD` com grade clara; papel creme às vezes.
**Tipo:** serifada itálica (Playfair) preta/roxa, com palavra gigante "fantasma" cinza-claro atrás; tarja roxa com caixa-alta branca ("JÁ SE PERGUNTOU?").
**Elementos:** objetos 3D/foto sem fundo (cérebro, olhos, máscaras de teatro, diamante sobre coluna grega, rei do xadrez, TV antiga); órbita tracejada com bolinhas pretas; estrelas brancas pontiagudas saindo dos cantos nas telas roxas; mockup de tela com gráfico.
**Movimento:** texto vertical girado 90° às vezes; objetos entram girando de leve; troca branco↔roxo com estouro das estrelas.
**Com vídeo:** pessoa recortada sobre o roxo com título serifado atrás; inserts brancos com objeto 3D.

## 9 · Vitrine Dourada (20)
**Clima:** premium, calmo, indicação. **Fundo:** degradê marrom-escuro → dourado vindo do topo.
**Tipo:** palavra pequena em cima ("first", "it has") + palavra maior embaixo, sans média clara; serifada para títulos de abertura.
**Elementos:** janelas de navegador com cantos arredondados (barra clara com o nome do site) mostrando grade de imagens/ícones que rolam; losangos de linha dourada fina; ícone de aspas dourado; cards pequenos de vídeo que deslizam; botão contornado ("Brilliant").
**Movimento:** lento e suave; janela cresce a partir da barra; conteúdo rola dentro da janela.
**Com vídeo:** pessoa em card arredondado pequeno no centro; ideal para listas "3 sites / 5 apps".

## 10 · Verde Cinema (21)
**Clima:** reflexivo, comportamento. **Com vídeo é o modo principal**: a pessoa em cor natural com **legenda de uma palavra por vez** (use `max_palavras=1`), pequena, branca, no centro.
**B-roll:** tudo em **verde monocromático** escuro (`#03140b`→`#1f6b45`): luminária pendurada iluminando a palavra; cérebro com glow; silhueta de perfil; circuito com estrelas e a pessoa em PIP; mural com post-it amarelo e barbante vermelho; mockup de post do Instagram no fim.
**Movimento:** cortes secos curtos para o verde e volta; grão leve.
**Só texto:** só as cenas verdes, alternando objeto + palavra com glow.

## 11 · Fintech Neon (22)
**Clima:** dinheiro, dados, mercado. **Fundo:** preto com luz verde (ganho) ou vermelha (perda) vindo do alto.
**Tipo:** uma palavra branca no topo da cena (sans limpa); títulos condensados (Oswald) verde/vermelho com glow ("medo e ganância").
**Elementos:** cards de vidro com borda clara; gráfico que se desenha com ponto brilhante na ponta; bonecos 3D minimalistas (multidão comemorando/caindo); pilhas de moedas 3D; botões estilo app ("Comprar", "Lucro"); curvas cruzadas verde/vermelha.
**Movimento:** linhas desenhando, números contando, troca de cor do ambiente.
**Com vídeo:** pessoa em card de vidro; B-roll com gráficos nas falas de número.

## 12 · Documentário Quente (23)
**Clima:** trajetória, depoimento. **Com vídeo:** entrevista em tons quentes; legenda combo: frase pequena em cima + **palavra/número grande bold branco**, às vezes com **sublinhado vermelho à mão**.
**Transições:** vazamento de luz laranja e whip com desfoque.
**B-roll:** colagem em papel creme `#f5f0e3`: faixa cinza curva atravessando, aperto de mão + casa, mapa recortado com pin vermelho, nuvens, mapa-múndi cinza, número grande serifado (Didot/Playfair) que conta.
**Só texto:** só as colagens creme, com números e mapas.

## 13 · Palavra Gigante (24)
**Clima:** energia, vendas, gravação externa. **Com vídeo:** palavras-chave **gigantes** (League Gothic/condensada black) em degradê colorido (verde, amarelo, roxo, azul, vermelho) com glow, **atrás da pessoa** (cena `r` com recorte) ou por cima; palavras de ligação em serifada itálica pequena.
**Elementos:** fotos em moldura tracejada branca que pulam; checklist com ✕ vermelho ("sem visitas"); palavra riscada.
**Movimento:** pop com escala, uma palavra nova a cada 0,5–1 s.
**Só texto:** palavras gigantes sobre fundos de cor/foto da pessoa.

## 14 · Tour Cinematográfico (25)
**Clima:** mostrar lugar ou produto. A força está nas **imagens reais** (vídeos de apoio da pessoa: drone, travelling, ângulo baixo, grande-angular). Motion mínimo.
**Tipo:** sans bold caixa-alta branca, letras surgindo uma a uma com desfoque; frase pequena em cima da grande.
**Fim:** logo da pessoa sobre a imagem + chamada curta.
**Com vídeo:** cortes no ritmo da música, texto só no gancho e no fim.
**Só texto:** não recomendado (precisa de imagens). Se não houver vídeos, sugira outro estilo ou peça fotos e faça Ken Burns (zoom lento) nelas.

## 15 · Papel & 3D (26)
**Clima:** dor e solução, redes sociais, vendas. **Fundo:** papel cinza-claro `#ebeae6` com grade ↔ telas pretas com glow vermelho.
**Tipo:** sans bold vermelha `#d0111b` + sans pequena preta; colchetes de canto em volta do título.
**Elementos:** dinheiro 3D, celular com perfil do Instagram e balões de comentário, emojis 3D (🤑 👍), boneco 3D estilo animação com "?" , máscara branca, multidão em silhueta, arcos cinza grossos, código de barras, selo "1080P".
**Movimento:** objetos flutuando, círculo que se abre revelando a cena, "?" vermelhos pulsando.
**Com vídeo:** pessoa em card arredondado ou recortada; B-roll de objetos 3D.

## 16 · Podcast Noir (27)
**Clima:** cortes de podcast e entrevista (**o estilo padrão para podcast**). **Com vídeo:** fundo escuro com luz vermelha/roxa; legenda serifada fina elegante (`legenda: serifa`); palavras de impacto em sans bold caixa-alta vermelha com glow; **círculo vermelho** em volta do rosto em momentos fortes.
**B-roll:** fundo preto com grade escura e faixas diagonais vermelhas; cards de foto/vídeo arredondados; nome da pessoa em sans bold branca; "Qualidade" riscado → "Quantidade" com tarja vermelha; selo de seguidores estilo notificação (👤 1266); mosaico de imagens.
**Movimento:** faixas vermelhas cortando a tela na troca; zoom lento no rosto.
**Só texto:** só as cenas de grade + cards + tipografia.

## 17 · Letras Vermelhas (28)
**Clima:** direto, enérgico, "só letras"; funciona para qualquer fala para a câmera. **Sem fundo artificial:** o vídeo da pessoa fica na tela o tempo todo e só a tipografia muda.
**Tipo:** Montserrat ExtraBold/Black (`@import` do Google Fonts no CSS da cena). Vermelho `#e3121b` com textura rosada dentro das letras (manchas `#ff6b8a` em `radial-gradient` + `background-clip: text`) e branco puro com sombra suave.
**Bloco empilhado** (o coração do estilo): linha 1 pequena branca (≈64 px) → linha 2 **gigante vermelha** (até 200 px, minúscula; CAIXA ALTA nas palavras de ênfase) encavalada logo abaixo → linha 3 branca grossa (≈96 px) sobreposta à vermelha, alinhada à direita ou à esquerda. Cada palavra entra no segundo exato em que é falada.
**Palavra atrás da cabeça:** cena `r` com o trecho do vídeo **nítido** de fundo (`ffmpeg -ss A -t D -i fala.mp4 bg_<id>.mp4`), a palavra vermelha e o `recorte(...)` por cima. Linha 1 acima da palavra; linha 3 no colo.
**Uma palavra por vez:** fora dos blocos, palavras brancas (uma ou duas curtinhas) entram com pop no colo/peito, onde a roupa for escura; nada de legenda padrão (`inicio_legendas=999`).
**Movimento:** linha 2 entra deslizando de lado com desfoque de movimento e leve esticada (alternando o lado a cada bloco) e cresce devagar; linha 3 com pop; saída com desfoque rápido. Zoom de ênfase (`PUNCH`) nas palavras gigantes.
**Inserto:** 1 por vídeo no máximo: um documento/comprovante num quadro de filme 35 mm (perfurações) com carimbo vermelho inclinado batendo (ex.: "NÃO PRECISA").
**Exemplo completo:** `exemplos/estilo-28.py` (as palavras ficam numa camada própria, `compositions/kin.html`, por cima das cenas).
**Só texto:** palavras gigantes vermelhas e brancas sobre fundo escuro `#120607` ou sobre fotos da pessoa.
