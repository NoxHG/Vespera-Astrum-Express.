# VESPERA: Astrum Express — RPG por turnos 2D em Pygame

> **Documento de design e contexto do projeto (v0.4).** Foi escrito para ser lido por qualquer IA (ou pessoa) que entre no projeto sem ter visto as conversas anteriores. **O repositório já existe, mas os `.py` (`personagem.py`, `combate.py`, `inventario.py`, `menu.py`) estão vazios: foram criados só para o GitHub aceitar as pastas.** Tudo aqui é design acordado com o autor.

---

## 0. Instruções para IAs que forem trabalhar neste projeto

1. **Leia o README inteiro antes de escrever código.**
2. O autor tem nível **Python básico/intermediário** e está **aprendendo POO**. Código deve ser organizado em classes, **bem comentado, em português**, sem "mágica" avançada.
3. O autor é leigo em **Pygame**. Explique brevemente o que cada parte nova do Pygame faz.
4. O repositório **já existe** com uma estrutura de pastas própria (ver seção 16). **Respeite os nomes de pastas e arquivos existentes** e não reorganize sem perguntar.
5. Arte: **tudo com placeholders** (retângulos, círculos e textos coloridos). O autor usará sprites próprios depois. Todo placeholder deve ser trocável em **um único lugar** (ver seção 16).
6. **Siga a ordem de desenvolvimento** (seção 2). Não pule para o combate antes das janelas e sistemas.
7. Regras marcadas com ⚠️ são **interpretações não confirmadas** ou pontos **em aberto** (ver seção 17). Não trate como definitivas; pergunte ao autor.
8. Não copie nomes, personagens, textos ou arte de Honkai: Star Rail. Só as **mecânicas** são inspiradas nele. Personagens, mundo e arte são originais.
9. Quando terminar uma etapa, **atualize este README** (seção 18, changelog).

### 0.1 Fluxo de trabalho entre IAs

| IA | Papel |
|---|---|
| **Claude** | Planejamento, organização do design, manutenção deste README e escrita dos **prompts** para o ChatGPT. **Não escreve código do jogo.** |
| **ChatGPT** | Escreve **a maior parte do código**, a partir dos prompts preparados pelo Claude. |
| **Gemini** | Criação de **nomes** para tudo no jogo (personagens, inimigos, itens, lugares, habilidades, elementos etc.). |
| **Outras (ex.: Codex)** | Ferramentas pontuais (ex.: conceitos de UI no Figma). O autor revisa tudo. |

- O **autor decide tudo**. Este README é a **fonte da verdade**: se a saída de qualquer IA contrariar o README, o README vence. Em dúvida, pergunte ao autor.
- Nomes provisórios (ex.: os 7 elementos, que ainda são os do HSR) serão trocados pelos do Gemini. Guarde-os em **constantes/dicionários**, nunca espalhados pelo código.

---

## 1. Visão geral

- Jogo **2D** em **Pygame**, inspirado em *Honkai: Star Rail* (HSR): combate por turnos, equipe, pontos de ação, fraquezas elementais, quebra de barra, gacha, mundo dividido em planetas e áreas.
- **Sem fins comerciais.** Projeto de hobby, com repositório no GitHub.
- **Protótipo inicial:** 2 aliados e 2 inimigos. O escopo cresce depois.
- Os nomes de elementos podem ser iguais aos do HSR por enquanto e serão trocados depois.
- **Online** (amigos, UID visível a outros jogadores): **fica para depois**. Por enquanto só visual.

### Glossário (nomes do jogo → equivalente em HSR/Genshin)

| Termo do jogo | Significado |
|---|---|
| Desbravador | Protagonista (masculino ou feminino) |
| ND (Nível de Desbravamento) | Nível da conta (1 a 120) |
| Vigor | Toughness (barra de resistência) |
| Punição | Debuff |
| Rotação / Ciclo | Volta na ordem de turnos / 1,5 rotação |
| Fita Holográfica | Cone de Luz |
| Arma | Item que dá **buff extra** (não é o equipamento principal) |
| Mimesis | Constelação (12 por personagem) |
| Aurora Destinada | Item de ascensão da Mimesis |
| Acreção | Sobreposição/refinamento de **Armas** (até 7) |
| Espelhamento | Sobreposição de **Fitas Holográficas** (até 7) |
| Salto | Gacha |
| Nefosfera | Moeda comum do Salto (1 nefosfera = 1 salto) |
| Poeira Estelar | Moeda premium (160 = 1 nefosfera) |
| Astaroth | Deusa gigante do Salto, primeira entidade que o jogador encontra |
| Caminho | Classe/arquétipo do personagem (ex.: Destruição) |
| Astra Transit | Nome **provisório** do trem do jogo (conceito de arte anexado pelo autor; pode ser trocado pelo Gemini) |
| Especialidade | A "perícia" do personagem (gasta 1 ponto de perícia) |
| Ataque base | Ataque comum (recupera 1 ponto de perícia) |
| Jackpot | Sistema de "upgrade surpresa" de raridade no Salto (regras a definir) |

---

## 2. Ordem de desenvolvimento

1. **Tela de loading** (`main.py`)
2. **Primeiro mapa** (exploração 2D)
3. **Menu de pausa**, baseado no do HSR, com todas as suas opções
4. **Todas as janelas e sistemas** (inventário, perfil, gacha, HUD etc.)
5. **Combate por último**

Antes do combate, deve existir o menu inicial/loading e a exploração.

---

## 3. Tela de loading (`main.py`)

### 3.1 Fluxo de abertura
1. **Splash:** janela **transparente e sem bordas** com a **logo/foto da empresa** do autor (fade in, exibe, fade out; clique pula).
   - ⚠️ Janela transparente em Pygame exige truque do SO (Windows: `ctypes` + chave de cor). Plano B: janela sem borda com fundo escuro.
2. O jogo abre em **tela cheia** na **tela de loading**.
3. Quando tudo carrega: aparece **"Clique para continuar"** (acionado exclusivamente pelo clique esquerdo do mouse na área da tela de loading fora dos ícones superiores).
4. **Animação de transição** (placeholder) → **segunda tela de loading** "exatamente como no HSR". ⚠️ Design da segunda tela **ainda não definido** (só um stub por enquanto).

### 3.2 Visual da tela de loading
- **Muito parecida com a do HSR**, mas com o **trem do autor** (conceito **"Astra Transit"**): trem de ficção científica **branco-creme com faixa azul-marinho e filetes dourados**, **rosa dos ventos** como emblema, janelas com luz quente e **trilha de brilhos dourados**.
- Mostra o **trem de lado** (sprite próprio depois; placeholder por enquanto), à frente do **cosmos**: nebulosas, planeta grande, **estrelas que piscam** de vez em quando e estrelas cadentes, "toda a majestade dos fenômenos do espaço".
- **Paleta (aprox.):** creme `#EADFCB`, dourado fosco `#B8956A`, cinza-lilás `#8E8A9E`, azul-marinho `#1F2A4A`, azul-noite `#0E1330`, roxo de nebulosa `#3A2E6B`, luz quente `#FFC98A`.
- **Barra de loading:** na parte de baixo, **fina, como a do HSR, nas mesmas cores**.
  - **Texto à esquerda, acima da barra:** fase atual (ex.: "Carregando personagens"). Fases possíveis: Save, Configurações, Sprites, Interface, Personagens, Inventário, Combate, Cenários, Mundo, Planetas, Efeitos, Áudio, Bibliotecas e módulos.
  - **Porcentagem à direita, com 1 casa decimal** (0,0% a 100,0%) **por fase de carregamento**. ⚠️ Interpretação: a porcentagem é da **fase atual** e a **barra** mostra o progresso **total**.
- O carregamento real acontece **por baixo da barra**: carrega módulos, save, configurações e sprites (inventário, combate, mapa, cenários, personagens, bibliotecas etc.).
- **Ao terminar:** no lugar da barra aparece um **retângulo preto semitransparente** com texto branco: "Clique para continuar".

### 3.3 Ícones do canto superior direito (coluna de 3)
1. **Versão:** abre a janelinha de **Detalhes da versão** (seção 3.5).
2. **Configurações:** abre o menu de configurações (seção 3.4).
3. **GitHub:** abre o repositório do jogo no navegador.

### 3.4 Menu de Configurações
- Deve ser **idêntico ao menu de configurações do HSR** até o autor criar outro layout.
- Abre com **fade**. As partes translúcidas mostram um **blur da tela de loading**.
- **Todas** as transições (abas, opções, janelinhas) são **rápidas e suaves**, incluindo a transição vertical ao trocar de abas e a abertura/fechamento dos menus suspensos. Rolagem suave quando houver muitas opções (ex.: Gráfico).
- **Janelinhas (dropdowns):** só abrem ao clicar no **botão do valor atual** da linha nas abas editáveis, aparecem embaixo dele (ou acima caso cheguem ao limite inferior) e **fecham ao clicar em outro lugar ou em outra opção**.
- **5 abas:** Gráfico, Áudio, Notificações, Conta, Detalhes.

**Gráfico**

| Opção | Valores |
|---|---|
| Preset de gráfico | Baixo, Médio, Alto, Muito Alto, Ultra (vira "Personalizado" ao mudar uma opção individual) |
| Resolução | Baixo, Médio, Alto, Muito Alto |
| FPS | 30, 60, 90, 120 |
| Partículas | Mínimo, Reduzidas, Baixas, Médias, Altas, Máxima |
| Reflexos | Desligado, Baixo, Médio, Alto |
| Qualidade de Reflexos | Baixo, Médio, Alto (apagada se Reflexos = Desligado) |
| Qualidade de Ambiente | Baixo, Médio, Alto |
| Qualidade de Efeitos Especiais | Baixo, Médio, Alto, Muito Alto |
| Blur | Desligado, Baixo, Médio, Alto |
| Nível de Blur | Reduzido, Normal, Alto (apagada se Blur = Desligado) |
| Bloom | Desligado, Baixo, Médio, Alto |
| Anti-Aliasing | FXAA, TAA |

- ⚠️ No pedido original, **Reflexos** não tinha "Desligado", mas a Qualidade de Reflexos dependia dele estar desligado. O planejador ajustou: Reflexos ganhou "Desligado" e a Qualidade perdeu. **Confirmar com o autor.**

**Áudio:** Volume Principal, Voz, Efeitos Sonoros e Música (sliders 0–100%); **Dublagem** (Inglês, Português, Japonês, Chinês; só guarda o valor, a dublagem será no fim do projeto); **Legendas** (Ligado/Desligado).

**Notificações** (Ligado/Desligado cada): Mensagens de Personagens, Conclusão de Pesquisa, Eventos.

**Conta** (só leitura, sem dropdowns): usuário, nick, **UID**, nível da conta, **ID** (do servidor, futuro), tempo de jogo.

**Detalhes** (só leitura, sem dropdowns): versão do jogo, informações do dispositivo, data de início (criação da conta).

- As configurações são salvas em arquivo (`Saves/configuracoes.json`, a pasta `Saves/` é nova).

### 3.5 Detalhes da versão
- Janelinha **menor, no centro**, com o **mesmo layout das configurações** (translúcida + blur), botão de **fechar na diagonal superior direita** e um **texto longo com barra de rolagem** sobre a atualização da versão.

### 3.6 Outros
- O jogo roda em **tela cheia**. ⚠️ Tecla para alternar/sair: em modo desenvolvedor, F11 alterna e ESC fecha.
- Buffs de tempo real vindos do save **só começam a contar depois do fim da tela de loading**.

---

## 4. Mundo

- Mapas grandes, como **fases divididas em áreas**: planetas → áreas do planeta (igual ao HSR).
- O primeiro mapa é a segunda etapa do desenvolvimento.
- **Missões diárias (dailys):** ficam em **outra aba da UI do jogo** durante a jogatina normal (não no menu de pausa). ⚠️ Layout dessa aba ainda não definido.

---

## 5. Menu de pausa (conceito de UI feito pelo autor)

Abre e fecha com **ESC**. Também fecha **clicando fora** do painel.

### Layout
- **Área cinza à esquerda:** o **jogo congelado** (frame parado do momento da pausa).
- **Painel "celular" à direita:** fundo com **blur azul** do frame congelado.
- **Faixa lateral à direita, 3 ícones em coluna:**
  1. **Correio** (com bolinha vermelha quando há mensagem nova)
  2. **Configurações**
  3. **Calendário**

### Barra de status do "celular"
- **Relógio:** hora **real do PC**.
- **Bateria:** nível **real de energia do PC** (0 a 100), com a barrinha preenchida. ⚠️ Pode exigir biblioteca extra (ex.: `psutil`).
- **Sinal:** só **decorativo**.

### Cartão do jogador
- **Avatar** (quadrado arredondado), **nome do jogador** e barra de **XP de Desbravamento** (ex.: `1892 / 21300`).
- Quando a barra enche, o **ND sobe**. O ND aparece como **número verde na outra extremidade da barra**. **Máximo: 120.**
- O **EXP dos personagens é separado** do XP de Desbravamento.
- **Clicar no avatar abre o Perfil** (ver abaixo).

### Atalhos (grade 4×3)

| Atalho | Função |
|---|---|
| Equipe | Montar o **time de 4** |
| Personagens | Onde se faz a **build** e a gestão de cada personagem |
| Inventário | Abre o inventário (seção 6) |
| Missões | Lista de missões |
| Mapa | Mapa do mundo/área, **igual ao do HSR**, com uma **pegada mais única** |
| Salto | **Gacha** (seção 9) |
| Guia | Escolhe-se um personagem e ele **recomenda**: artefatos, bons atributos por peça, armas, nível e **Fitas Holográficas** |
| Loja | ⚠️ Não definida |
| Conquistas | Terá **layout próprio** (o autor vai desenhar) |
| Amigos | **Só visual por enquanto** (online fica para depois) |
| Arquivo | **Índice do jogo** (bestiário etc.) |
| Câmera | Tira **print da tela** |

### Correio e calendário
- **Correio:** mensagens de **personagens** e da **"empresa"** (o autor/jogo). Pode dar **recompensas** (estilo correio do Genshin).
- **Calendário:** só um calendário. As dailys ficam em **outro lugar** (seção 4).

### Rodapé
- Linha divisória e **UID** (ex.: `UID: 000000000`).

### Cor e tema
- A cor do celular é a **cor do celular dos desbravadores**:
  - **Desbravador masculino:** **marrom** (tom do HSR padrão).
  - **Desbravadora feminina:** **azul** (o do conceito).
- Haverá **opção de trocar de cor** ou usar um **wallpaper fixo**.
- Cartões dos atalhos em tom creme, painel em azul acinzentado (no conceito).
- ⚠️ Cada personagem terá uma cor de fundo própria (citado, uso exato não definido: provavelmente em Personagens/Guia).

### Perfil do jogador (abre ao clicar no avatar)
- Mudar **foto de perfil**, **nome**, **biografia** e **personagens de palco** (exibição).
- Fecha com **ESC** ou **clique fora**.

---

## 6. Inventário

### Layout
- **Barra superior:** **9 abas**, com **barra de rolagem** horizontal.
- **Botão no canto superior direito:** fechar o inventário.
- **Área grande central:** conteúdo da aba selecionada.
- **Inferior esquerdo:** barra de **5 itens rápidos**.

### As 9 abas (nesta ordem)

| # | Aba | Conteúdo |
|---|-----|----------|
| 1 | Itens Preciosos | Recompensas, itens especiais ou raros de jornadas, eventos e marcos |
| 2 | **Fitas Holográficas** | Equipamento principal do personagem (cones de luz) |
| 3 | Armas | Itens que dão **buff extra** |
| 4 | Relíquias | Peças de build (5 slots por personagem) |
| 5 | Artefatos | Peças de build (2 slots por personagem). Equivalem aos "ornamentos planares" do HSR |
| 6 | Materiais | Subir rastros, ascensão de personagem etc. |
| 7 | Consumíveis | Duas seções: **Comida** e **Itens de Buff** (ver abaixo) |
| 8 | Missões | Chaves, documentos, lembranças, itens de história/mundo/eventos |
| 9 | Itens de Utilidade | Ferramentas equipáveis e utilitários de exploração (bússola de tesouro, rede de captura etc.) |

**Build por personagem:** 5 relíquias + 2 artefatos = **7 slots**, mais a **Fita Holográfica** e **slots de Arma** (ver seção 10: as Armas funcionam como "chips" invisíveis). ⚠️ Quantidade de slots de Arma ainda não definida.

### Aba Consumíveis
- **Comida:** tudo que é **comestível**. Pode curar e/ou dar buff. Ex.: prato que dá +430% de Crit por 1 min 30.
- **Itens de Buff:** tudo que **não é comestível** e dá buff: poções, cartas, chips e outros itens criativos.
- A divisão é *comestível vs. não comestível*, **não** *cura vs. buff*.

### Itens rápidos
- 5 slots que aceitam **Comida e Itens de Buff**.

### Estoque
- Todos os itens são **empilháveis**, limite de **999 por stack**.
- Cada uso consome **1 unidade**.

### Inventário dentro do combate
- O botão de inventário no combate abre uma **versão reduzida**, com **só a aba Consumíveis**. As outras abas só existem fora de combate.

---

## 7. Sistema de buffs

Cada item/habilidade de buff tem propriedades **independentes**:

| Propriedade | Opções |
|---|---|
| Unidade de duração | **Turnos** ou **tempo real** |
| Onde funciona | Exploração, combate ou os dois |
| Alvo | Um personagem, o time todo ou efeito global (ex.: EXP) |
| Modo de reuso | Ver tabela abaixo |

Exemplos:
- **Guia dos Turistas:** aumenta a velocidade de um personagem por 5 turnos.
- **Vontade Estelar:** aumenta o EXP ganho por 5 minutos.

### Modos de reuso (propriedade de cada item)

| Modo | Usar de novo com o buff ativo |
|---|---|
| Acúmulo ilimitado | Os efeitos empilham sem limite |
| Acúmulo limitado | Empilha até `max_stacks` vezes (definido pelo item) |
| Bloqueio até acabar | Cooldown igual à duração; só usa de novo quando o buff acabar |
| Sem acúmulo (renova) | Efeito não soma e a **duração volta ao início** |

### Regra de timer ao acumular
- Existe **um timer por buff**, que começa no primeiro uso.
- Ao acumular um novo stack, **o timer não reinicia**. Todos os stacks expiram juntos.
- ✅ Confirmado: um timer único, não um por stack.
- Exceção: modo "sem acúmulo", que reinicia o timer.

### Duração e expiração

| Tipo | Regra |
|---|---|
| Em turnos | Dura **só 1 combate**. Turnos que sobrarem são perdidos |
| Em tempo real | Dura até o timer acabar, dentro ou fora de combate |
| Tempo real só de exploração | O relógio **pausa** durante o combate |
| Tempo real de combate | O relógio **continua** durante o combate |
| Buff nos dois contextos | Roda dentro e fora de combate |
| Salvar/sair | O timer **não conta offline**. ✅ Congela e continua de onde parou ao voltar |
| Carregando o jogo | Timer congelado até o fim da tela de loading |

### Visual do buff na HUD
- Pequeno **quadrado preto** logo **abaixo da barra de vida** do personagem.
- **Símbolo branco** dentro, indicando qual buff é.
- **Buff de tempo real:** a **borda branca** do quadrado vai diminuindo até sumir. *A borda é o timer.*
- **Buff em turnos:** **número pequeno em um canto** com os turnos restantes. ✅ A borda fica cheia e fixa.
- **Stacks:** um **segundo número em outro canto** do ícone (ex.: turnos no inferior direito, stacks no superior direito). Posição exata a definir ao desenhar.
- Vale também para buffs aplicados **por personagens**, não só por itens.

### Visual do buff nos detalhes
- A descrição das habilidades mostra o bônus entre chaves, **em verde**, ao lado do valor base:
  `[...] o personagem efetua dano equivalente a 50% do ATQ de (nome) {+ X%}`
- O `{+ X%}` **só aparece enquanto o buff está ativo**.
- **Switch** nos detalhes: esquerda = **descrição normal**, direita = **descrição detalhada** (mesma descrição com mais detalhes: nomes de personagens e itens e seus buffs).
- ✅ Confirmado: no modo detalhado, cada `{+X%}` mostra a origem, ex.: `{+20% (Guia dos Turistas)}`.

---

## 8. Punições (debuffs)

- **Todo debuff se chama "punição"**, seja aplicado por inimigos nos aliados ou por aliados nos inimigos.
- Duram **somente em turnos**, nunca em tempo real.
- **Dano contínuo** (veneno, queimadura etc.): dano **1 vez por rotação**:
  - quem tem turno: no **início do próprio turno**;
  - quem está **stunnado** (sem turno): no **início da rotação**.
- **Feedback visual ao aplicar:** efeito animado sobre o personagem, estilo status do Pokémon (onda de `vvvvvv` que depois some), e **texto flutuante** acima da cabeça: `"(personagem) sofreu (punição)"`.
  - O texto aparece com **fade in**, fica visível por **1,6 segundo** (para ficar legível, sem contar os fades) e some com **fade out**.
- Não há ícone fixo na HUD. As punições ativas são vistas nos **Detalhes de combate** (aba "Punições").

---

## 9. Salto (gacha)

### Moedas
- **Nefosfera:** moeda comum. **1 nefosfera = 1 salto.** Salto de 10 = 10 nefosferas.
- **Poeira Estelar:** moeda premium. **160 poeiras = 1 nefosfera.** (Salto de 10 = 1.600 poeiras.)
- **Poeira Estelar** pode ser ganha **jogando** (dailys, missões etc.).
- **Nefosferas** só são obtidas de duas formas: **presentes da "empresa" (o autor)** via **Correio**, ou **missões de conexão** (como as missões lendárias do Genshin). Na história, o Desbravador poderá fazer **uma missão de conexão para cada personagem 6★ e 7★**.

### O que sai
Personagens, **Fitas Holográficas** e **Armas**. Existem **banners específicos** para um personagem, uma Fita ou uma Arma em destaque.

### Raridades (3 a 7★)

| Estrelas | Cor/visual |
|---|---|
| 3★ | Comum, azul |
| 4★ | Roxo |
| 5★ | Vermelho |
| 6★ | Dourado |
| 7★ | Preto e branco, estética de **buraco negro** |

6★ e 7★ são **muito, muito raros**. O 5★ daqui equivale ao "5 estrelas" comum de outros jogos.

### Taxas base (por salto)

| Raridade | Chance |
|---|---|
| 7★ | 0,3% |
| 6★ | 1,5% |
| 5★ | 6% |
| 4★ | 25% |
| 3★ | restante |

### Garantias (pity)

| Raridade | Regra |
|---|---|
| **7★** | **Soft pity** a partir do salto **220**: a chance sobe **+0,10% por salto**. **Hard pity** (garantido) no salto **300** |
| **6★** | Garantido a cada **180** saltos |
| **5★** | Garantido a cada **100** saltos |
| **Salto de 10** | Garante pelo menos um **4★** (ou melhor), seja personagem, Fita ou Arma |

- ✅ Confirmado: a partir do salto 220, a chance do 7★ sobe **+0,10% por salto** (somado à chance base).

### 50/50 do 7★ (a "moeda")
Quando sai um 7★, ele é o **destaque do banner** ou outro item do pool. Se **perder**, o próximo 7★ é o destaque **garantido**.

| Banner | Chance de ganhar o destaque |
|---|---|
| Personagem | **65% / 35%** |
| Fita Holográfica | **75% / 25%** |
| Arma | **50% / 50%** |

- **Pity compartilhado entre banners** (para ser justo). **Personagens e Armas usam um único contador**; cada banner só muda a taxa da moeda (65/35 e 50/50).
- **Fitas Holográficas têm contador (pity) próprio e separado.** Banner de Fita: **75/25** de chance de ganhar o destaque, com as **mesmas regras** de pity (220/300, 6★ a cada 180, 5★ a cada 100, etc.). Todo o resto é igual aos outros banners.

### Reset dos contadores

| Quando sai | 7★ | 6★ | 5★ |
|---|---|---|---|
| **7★** | zera | **zera** | não zera |
| **6★** | não zera | zera | **zera** |
| **5★** | não zera | não zera | **zera** (✅ confirmado: só zera o próprio contador) |

### Jackpot (sistema de upgrade surpresa)
- Quando o jogador tem sorte, um 5★ pode virar 6★, ou um 6★ pode virar 7★.
- Animação: **5→6★:** brilho **vermelho** com **partícula amarela** que gira em volta e o transforma em 6★. **6→7★:** brilho **dourado** que distorce e fica **branco**.
- Assim o jogador percebe que ia tirar um 5★ (ou 6★) e tirou um melhor.
- 💡 **Proposta do autor (em avaliação, não definitiva):** ao **perder o 50/50 duas vezes**, o próximo 7★ teria **75% de chance de ser um Jackpot**.
  - ⚠️ Problema de lógica a resolver: como perder o 50/50 **garante** o destaque no próximo 7★, não dá para perder **duas vezes seguidas**. A regra precisaria contar derrotas **não consecutivas** (um contador de "azar" que persiste e zera ao ocorrer o Jackpot).
  - ⚠️ O Jackpot é um upgrade de raridade (5→6 e 6→7). Falta definir o que ele significa quando o item **já é 7★** (o máximo).
  - ⚠️ Regras finais de chance e condições serão definidas depois.

### Repetidos

| Item | Repetido vira | Limite |
|---|---|---|
| Personagem | **Aurora Destinada** (1 por repetido), que sobe a **Mimesis** | **12 Mimesis** por personagem |
| Arma | **Acreção** (melhora atributos) | até **7** (nível base 0, cada repetido +1) |
| Fita Holográfica | **Espelhamento** | até **7** (nível base 0, cada repetido +1) |

- **Animação de acreção (Arma):** a arma fica cercada por vários espelhos que passam rápido refletindo tudo. No fim eles se quebram e os fragmentos se misturam na arma.
- **Animação de espelhamento (Fita):** várias fitas de cinema antigas se desenrolam, viram partículas e se acumulam na Fita Holográfica.

### Animação do Salto (cena a cena)
Personagem da cena: **Astaroth**, deusa de **corpo enorme de gigante, com galáxias dentro**, primeira entidade que o jogador encontra (estilo Aeons do HSR).

1. O jogador usa nefosferas. A Astaroth **comprime** tudo na mão e forma uma **pequena estrela branca**.
2. **Sinais de raridade durante a compressão** (estrelas ao redor da cabeça dela):
   - **3★/4★:** só a animação normal, sem efeitos extras.
   - **5★:** as mãos brilham, segurando uma estrela.
   - **6★:** forma-se uma **constelação** acima da cabeça e as mãos brilham muito.
   - **7★:** as mãos se **distorcem**, surge uma **coroa/auréola** atrás da cabeça com a estética de buraco negro e sai um **brilho branco** das mãos.
3. Ela **joga a estrela no espaço**, onde ela **explode** (ou **implode**, no 7★/buraco negro).
4. A explosão vira **milhares de cartas** (nas cores da raridade, em 5★, 6★ e 7★), que **saem voando** e **passam pela tela** em movimento de **bumerangue**.
5. Vem a **tela de apresentação**, onde as cartas obtidas no salto são mostradas **uma a uma**.
- Haverá **botão de pular** a animação.

---

## 10. Equipe e personagens

- **Equipe:** o time tem **4 slots**. A HUD de combate também tem **4 cards**. **Não há reservas** fora do combate.
- **Personagens (menu):** onde se faz **build** (relíquias, artefatos, Fita, Arma), nível, rastros e ascensão. Layout definido no conceito abaixo.
- **Nível do personagem:** vai até **120**.
- **Ascensão:** a cada **20 níveis**. O personagem sobe 20 níveis por ascensão e precisa de um **ND mínimo** para subir mais 20.
- **Mimesis:** 12 por personagem, desbloqueadas com Aurora Destinada.
- **HP dos combatentes persiste entre combates.** (O vigor dos aliados volta cheio ao fim do combate.)
- **Armas:** o slot de Arma serve para **equipar armas em um personagem**. As armas **não ficam visíveis** no personagem por enquanto: os atributos delas **melhoram a arma comum** que o personagem já usa. Podem virar **"chips"**, o que explica não aparecerem. A **troca de armas** é feita na página **Armas** da tela de Personagem.
- **Tela de Personagem (plano de mudanças):** segue o modelo do conceito abaixo, com alterações: o **personagem fica parado dentro da figura à esquerda**, e **ao trocar de opção do menu lateral o personagem muda de pose e a figura gira**, como nas animações do ZZZ. O menu lateral terá **todas as funções**: Detalhes, Armas, Relíquias, Mimesis, Fitas Holográficas etc.

### Tela de Personagem (conceito de UI, **rascunho com erros**)

> ⚠️ **Este conceito foi gerado por outra IA no Figma sem o autor pedir e contém erros que o autor vai corrigir.** Itens sabidamente errados ou inventados: **"Expresso Astral"**, **"Carta Astral"**, o **seletor de 6 círculos**, o **"Nível 60 / 70"** e a ausência de **Armas/Artefatos** no menu lateral. **Não implemente esses itens.** Use esta seção só como referência de layout geral até o autor enviar a versão corrigida.

Cabeçalho: ícone de estrela, **"EXPRESSO ASTRAL"** (sobretítulo), título **"Personagem"**, botão **Esc** e botão **X** (fechar) no canto superior direito. Rodapé: "EXPRESSO ASTRAL" à esquerda e **"ARQUIVO DE PERSONAGENS / 01"** à direita.

- **Esquerda (⚠️ errado):** diagrama da **"Carta Astral 01 / 06"** (constelação com órbitas e nós ao redor de uma estrela central). ⚠️ Função não definida (visual da Mimesis? destaque do personagem?).
- **Seletor de ficha (coluna de 6 círculos):** escolhe o personagem. O selecionado tem anel branco.
- **Menu lateral (6 páginas):** **Detalhes**, **Fita Holográfica**, **Talentos**, **Relíquias**, **Mimesis**, **Informações**.
- **Painel direito, cabeçalho:** `01 / PERSONAGEM`, **nome** (ex.: "Desbravador"), **Nível 60 / 70** e barra de **EXP**.
- **Abas do painel:** **Atributos** e **Especialidades**.

| Aba Atributos | Valor de exemplo |
|---|---|
| PV | 3.648 |
| ATQ | 1.782 |
| DEF | 1.026 |
| SPD | 104 |
| Chance Crit | 24,8% |
| Dano Crit | 86,4% |

| Aba Especialidades | Valor de exemplo |
|---|---|
| Tipo de dano | Físico |
| Caminho | Destruição |
| Função | Dano direto |

- Link **"Detalhes >"** abaixo da lista (abre mais atributos, ex.: % de quebra, % de dano). ⚠️ Conteúdo a definir.
- **Retrato do personagem** (quadro "Foto do personagem / Imagem a inserir") e botão **"Ascender"**.
- ⚠️ "Armas" faltava no menu lateral (agora confirmada como página). Onde ficam os **Artefatos** ainda precisa ser confirmado (provavelmente junto de Relíquias).
- ⚠️ "Nível 60 / 70" está errado (o autor vai corrigir).
- Sobre **Caminho** e **Função** (aba Especialidades): **decidir depois**.

### Nível de Desbravamento (ND)
- Vai de 1 a 120 e **libera conteúdo**.
- A cada 20 níveis de ND, os **monstros ficam mais fortes** (níveis de ascensão do mundo).
- **Cada ND exige mais XP** que o anterior.

---

## 11. Detalhes de combate

Substitui o antigo "Detalhes de personagens". Mostra informações de aliados, inimigos, buffs e punições.

> ⚠️ **O autor vai refazer a UI desta tela.** O wireframe abaixo é provisório.

Layout (wireframe):
- **Coluna esquerda:** um slot **por entidade presente no round** (ex.: 4 aliados + 4 inimigos = 8 slots). **Inimigos iguais dividem um único slot.** Clicar seleciona.
- **Centro:** visual do personagem selecionado.
- **Painel direito, topo:** nome do personagem e, no canto superior direito, o **botão de sair**.
- **Painel direito, abas:** **Descrição**, **Buffs**, **Punições**.
- **Painel direito, abaixo das abas:** switch normal/detalhado.
- **Painel direito, corpo:** descrição ou lista de buffs/punições.
- **Faixa amarela inferior:** só decorativa. 💡 *Proposta em aberto:* mover os slots de entidades para essa faixa, em fileira horizontal.

---

## 12. HUD de combate (wireframe)

| Elemento | Posição |
|---|---|
| Ordem de turnos (janela de ações) | Coluna no **canto superior esquerdo**, 6 slots |
| Janela de personagens (time) | Inferior esquerdo, **4 cards** |
| Botão Detalhes de combate | Pequeno, acima do time |
| Botão Inventário (versão reduzida) | Pequeno, acima do time |
| Pontos de perícia (ação) | **6 triângulos** no centro inferior, alternando ▲▼ (o wireframe tinha 7, mas agora o time é de 4 e o limite é 6) |
| Ataque base | Botão circular **grande**, canto inferior direito |
| Especialidade | Botão circular **menor**, acima do ataque base |

**Pontos de perícia (pontos de ação):**
- **Limite: 6.**
- A **Especialidade** (a perícia daqui) **gasta 1 ponto**.
- O **ataque base (comum)** **recupera 1 ponto**.
- ⚠️ Quantidade de pontos no início do combate ainda não definida.

---

## 13. Regras de combate

### 13.1 Conceitos
- **Rotação:** uma volta completa na janela de ações (ordem de turnos).
- **Meia rotação:** `ceil(entidades_vivas / 2)` turnos (4 → 2, 9 → 5).
- **Ciclo:** 1 rotação + meia rotação.
- **Ordem de ação:** definida pela **SPD** de cada personagem.
- O número de entidades é **o dos vivos no momento da quebra** e **não muda depois** se alguém morrer.

### 13.2 Elementos
- **7 no início:** Físico, Fogo, Gelo, Vento, Raio, Quântico, Imaginário. Nomes provisórios (iguais ao HSR). A lista deve ser **expansível** com a progressão.
- Cada inimigo tem **de 2 a 4 fraquezas**. **Aliados também** têm vigor e fraquezas.

### 13.3 Vigor (equivalente à Toughness do HSR)
- Barra de resistência/defesa de aliados e inimigos.
- Funciona como defesa: **absorve parte do dano total**; o resto vai para o HP.

### 13.4 Cálculo do dano base
```
dano_total = dano_fixo + (% da build × dano_fixo)
```
- O `dano_fixo` da habilidade **sobe com o nível do personagem** (até o nível 120).
- O multiplicador do personagem **é** a % da build. Não existe outro.
- Exemplo: dano fixo 500, build 138,6% → `500 + 138,6% de 500 = 1193`.
- Outro exemplo: 260 + 84% de 260 = 478,4.

### 13.5 Divisão do dano entre vigor e HP

| Situação | Vigor perde | HP perde |
|---|---|---|
| Elemento **fora** da fraqueza | 50% do dano total | 50% do dano total |
| Elemento **na fraqueza** | 100% do dano total | 75% do dano total |
| Vigor **quebrado** (em 0) | — (sem barra) | 100% do dano total |

- ✅ Confirmado: fora da fraqueza = 50/50.
- Exemplo (fora da fraqueza): 1200 HP, 1500 vigor, 2000 de dano → vigor 500, HP 200.
- Um **suporte especializado em quebra** pode somar uma % extra ao dano recebido por alvos quebrados.
- **Bônus de dano** (por % de ATQ do personagem + build) vale **sempre**, com ou sem vigor.
- Builds especiais poderão causar *one-tap* mesmo sem usar a fraqueza.

### 13.6 Quebra de vigor
- Acontece quando o vigor chega a 0 por **qualquer golpe** (não só de fraqueza).
- **Dano excedente** (o que passaria de 0) **soma ao dano de quebra**.
- No momento da quebra, é aplicado o **dano de quebra**, **100% no HP**:
  ```
  dano_de_quebra = (10% da vida MÁXIMA do alvo) × (% de quebra da build do atacante) + dano_excedente
  ```
- **Sem teto contra chefes.** Um chefe com 10¹³ de HP gera base de 10¹². O jogo precisa **formatar números grandes** na tela (ex.: 10T).
- Funciona igual para aliados quebrados por inimigos (10% da vida máxima do aliado × % de quebra do inimigo).

### 13.7 Stun

| Alvo | Duração | Vigor ao voltar |
|---|---|---|
| Aliado | Perde o turno por **1 rotação** | **100%** |
| Inimigo | Perde o turno por **1 ciclo** (1,5 rotação) | **100%**, ou **50%** com habilidade de suporte |

- O vigor de aliados **volta cheio ao fim do combate**.
- Quem está stunnado perde o turno. Na **barra de ordem de turnos**, o **cartão do personagem stunnado fica mais apagado**.

---

## 14. Perfil e conta

- **UID:** exibido no rodapé do menu (valor placeholder por enquanto).
- **Perfil:** foto, nome, biografia e personagens de palco.
- **Online/Amigos:** futuro. Não implementar agora, mas **não bloquear** a arquitetura (separar dados do jogador do resto).

---

## 15. Sugestões técnicas (não decididas)

- Ler a bateria real do PC provavelmente exige a biblioteca `psutil`.
- Salvar o jogo em **JSON** (buffs com timers, contadores de pity, inventário).
- Números grandes: usar `int` do Python e uma função para formatar (K, M, B, T).
- Animações do Salto como **sequência de cenas** (classes de cena com `update()` e `draw()`).

---

## 16. Convenção de placeholders e sprites

- Cada elemento visual (personagem, inimigo, ícone, botão, fundo) deve ser carregado por uma **função central** (ex.: `carregar_sprite(nome)`), que:
  - usa o arquivo em `assets/` se ele existir;
  - senão, desenha um **placeholder** (retângulo/círculo colorido com o nome escrito).
- **Para trocar por um sprite próprio:** colocar o PNG com o **mesmo nome** do placeholder na pasta de assets. Não precisa mexer no código.
- O guia final de nomes e tamanhos deve ser mantido atualizado nesta seção.

### Estrutura de pastas **existente** (repositório `VESPERA`)
```
VESPERA/
├── Assets/
│   ├── BMUSIC/                  # músicas
│   ├── SFX/                     # efeitos sonoros
│   ├── Sprites/
│   │   ├── Character Screen/
│   │   ├── Configurations Screen/
│   │   ├── Geral/               # ex.: "Mensagens não lidas.png"
│   │   ├── Loading Screen/
│   │   ├── Menu Screen/         # ícones do menu de pausa
│   │   └── Planet 1/
│   └── VFX/
├── Conceito/                    # conceitos/arte de referência
├── Entidades/
│   └── personagem.py
├── Eventos/
│   └── combate.py
└── UI/
    ├── inventario.py
    └── menu.py
```
- **`main.py`** fica **na raiz do projeto, fora de todas as pastas**.
- Os 4 arquivos `.py` das pastas estão **vazios** (criados só para o GitHub aceitar as pastas).
- Pastas que **faltam** para o que o README descreve (sugestão, não criar sem perguntar): `gacha/` (Salto), `mundo/` (mapas/exploração), `core/` (loader, save, configurações).
- ⚠️ Os nomes de arquivos têm **espaços, acentos e "·"** (ex.: `Ícone · mail.png`, `Inventário.png`). Funciona, mas pode dar problema em alguns sistemas. O carregador de sprites deve **isolar esses nomes em um só lugar** (um dicionário), para ser fácil renomear depois.

### Sprites do Menu Screen que já existem
`Amigos`, `Arquivo`, `ATALHOS`, `Bateria`, `Câmera`, `Conquistas`, `Equipe`, `Guia`, `Ícone · configuracoes`, `Ícone · events`, `Ícone · mail`, `Inventário`, `Loja`, `Mapa`, `Missões`, `Personagens`, `Salto` (todos `.png`). Em `Geral`: `Mensagens não lidas.png`.

---

## 17. Pontos em aberto / não confirmados

**Deixados para depois (decisão do autor)**
- Gráficos/configurações gráficas, **nomes** (Gemini), **lore** e **multiplayer/online**.
- Caminho e Função (aba Especialidades), conteúdo do link "Detalhes >".

**Design**
- Pontos de perícia: quantidade **inicial** no começo do combate.
- Loja do menu de pausa (função).
- Layout da aba de **dailys**.
- Slots de Arma: **quantos** por personagem.
- Onde equipar **Artefatos** na tela de Personagem.
- **Tela de Personagem:** esperar o conceito corrigido do autor (ver seção 10).
- **Detalhes de combate:** o autor vai refazer a UI (seção 11).
- **Jackpot:** regras finais (ver seção 9: contagem de derrotas do 50/50 e o que acontece em itens já 7★).
- Sistema de **rastros**, EXP e materiais em detalhe.
- Tecla/forma de sair da **tela cheia** fora do modo desenvolvedor e arquivo da logo da empresa (splash).
- **Segunda tela de loading** (pós "Clique para continuar"): design "exatamente como o HSR" ainda não especificado.
- Confirmar o ajuste de **Reflexos / Qualidade de Reflexos** (seção 3.4) e se a porcentagem da barra é por fase.
- Cores exatas da barra de loading (pedido: "mesmas do HSR"): ajustar com referência visual.

**Confirmado nesta versão (v0.3)**
- Um timer único por buff acumulado; timer congela ao sair do jogo.
- Buff em turnos: borda cheia e fixa. Modo detalhado mostra a origem do bônus.
- Texto flutuante de punição: 1,6 s.
- Fora da fraqueza = 50/50. Soft pity +0,10% por salto desde o 220.
- Pity: Personagens + Armas num contador; Fitas em contador próprio (75/25).
- Reset: sair 5★ zera só o contador do 5★.

---

## 18. Changelog

- **v0.4.1 (UI / Loading e Configurações):**
  - Restrito o acionamento de **"Clique para continuar"** na tela de loading apenas ao clique esquerdo do mouse (removendo disparos por teclas ou botões de controle).
  - Corrigida a navegação e o bloqueio de interações editáveis nas abas **Conta** e **Detalhes** da tela de configurações, com proteção contra falhas na coleta de informações do sistema.
  - Adicionada animação de transição vertical nas linhas das abas **Conta** e **Detalhes** e animação suave de fechamento nos menus suspensos (dropdowns).
- **v0.0 (design):** README criado com o design acumulado. Nenhum código escrito.
- **v0.4 (design):** loading detalhado (fluxo splash → loading → continuar → transição), conceito do trem **Astra Transit**, menu de configurações (5 abas e todas as opções) e janela de detalhes da versão. Prompt para o ChatGPT criado (`PROMPT_tela_de_loading.md`).
- **v0.3 (design):** adicionado o fluxo de trabalho entre IAs (Claude planeja, ChatGPT codifica, Gemini nomeia), tela cheia e splash transparente com a logo da empresa, pontos de perícia (limite 6), ordem por SPD, HP persistente, regras de Armas (slots/chips), Fitas com pity próprio, nefosferas (correio e missões de conexão), proposta de Jackpot e plano de mudanças da tela de Personagem.
- **v0.2 (design):** nome do jogo **VESPERA: Astrum Express**, estrutura de pastas real do repositório, sprites existentes do menu e rascunho da **tela de Personagem** (marcado como errado/provisório). `main.py` na raiz; `.py` das pastas vazios.
- **v0.1 (design):** adicionados menu de pausa (conceito do autor), perfil, ND, equipe de 4, inventário de 9 abas (Fitas Holográficas), moedas (Nefosfera e Poeira Estelar), Salto completo (raridades, taxas, pity, jackpot, repetidos, animação da Astaroth) e glossário. Nenhum código escrito.