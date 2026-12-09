# Vespera: Astrum Express - RPG por turnos 2D em Pygame

> **Documento de design e contexto do projeto.** Foi escrito para ser lido por qualquer IA (ou pessoa) que entre no projeto sem ter visto as conversas anteriores. **Nenhum código foi escrito ainda.** Tudo aqui é design acordado com o autor.

---

## 0. Instruções para IAs que forem trabalhar neste projeto

1. **Leia o README inteiro antes de escrever código.**
2. O autor tem nível **Python básico/intermediário** e está **aprendendo POO**. Código deve ser organizado em classes, **bem comentado, em português**, sem "mágica" avançada.
3. O autor é leigo em **Pygame**. Explique brevemente o que cada parte nova do Pygame faz.
4. Arte: **tudo com placeholders** (retângulos, círculos e textos coloridos). O autor usará sprites próprios depois. Todo placeholder deve ser trocável em **um único lugar** (ver seção 12).
5. **Siga a ordem de desenvolvimento** (seção 2). Não pule para o combate antes das janelas e sistemas.
6. Regras marcadas com ⚠️ são **interpretações não confirmadas** ou pontos **em aberto** (ver seção 13). Não trate como definitivas; pergunte ao autor.
7. Não copie nomes, personagens, textos ou arte de Honkai: Star Rail. Só as **mecânicas** são inspiradas nele. Personagens, mundo e arte são originais.
8. Quando terminar uma etapa, **atualize este README** (seção 14, changelog).

---

## 1. Visão geral

- Jogo **2D** em **Pygame**, inspirado em *Honkai: Star Rail* (HSR): combate por turnos, party, pontos de ação, fraquezas elementais, quebra de barra, mundo dividido em planetas e áreas.
- **Sem fins comerciais.** Projeto de hobby, com repositório no GitHub.
- **Protótipo inicial:** 2 aliados e 2 inimigos. O escopo cresce depois.
- Os nomes de elementos podem ser iguais aos do HSR por enquanto e serão trocados depois.

---

## 2. Ordem de desenvolvimento

1. **Tela de loading** (`main.py`)
2. **Primeiro mapa** (exploração 2D)
3. **Menu de pausa**, baseado no do HSR, com todas as suas opções
4. **Todas as janelas e sistemas** (inventário, detalhes, HUD etc.)
5. **Combate por último**

Antes do combate, deve existir o menu inicial/loading e a exploração.

---

## 3. Tela de loading (`main.py`)

- `main.py` abre uma **janela só com a tela de loading**: barra de progresso que sobe conforme o jogo carrega, e **animação no fundo** (como o HSR).
- Funciona como a "compilação de shaders" do HSR, mas **carregando os módulos/arquivos do jogo** por baixo da barra: inventário, combate, mapa, cenários, personagens, bibliotecas, módulos etc.
- Quando tudo carrega, o jogo inicia.
- **Ícones no canto superior direito, em coluna (3):**
  1. Informações da versão
  2. Configurações
  3. Símbolo do GitHub (abre o repositório do jogo)
- **Configurações:** inclui o **nível gráfico** (efeitos, partículas, iluminação/sombra). Iluminação e sombra seriam feitas com **sprites diferentes**, dando mais peso. ⚠️ Detalhes a decidir depois.
- Buffs de tempo real vindos do save **só começam a contar depois do fim da tela de loading**.

---

## 4. Mundo

- Mapas grandes, como **fases divididas em áreas**: planetas → áreas do planeta (igual ao HSR).
- O primeiro mapa é a segunda etapa do desenvolvimento.

---

## 5. Menu de pausa

- Baseado no menu de pausa do HSR, com todas as opções dele. ⚠️ Lista exata de opções ainda não definida.
- Contém o **inventário** (seção 6).

---

## 6. Inventário

### Layout
- **Barra superior:** 8 abas, cada uma é uma página.
- **Botão no canto superior direito:** fechar o inventário.
- **Área grande central:** conteúdo da aba selecionada.
- **Inferior esquerdo:** barra de **5 itens rápidos**.

### As 8 abas (nesta ordem)

| # | Aba | Conteúdo |
|---|-----|----------|
| 1 | Itens Preciosos | Recompensas, itens especiais ou raros de jornadas, eventos e marcos |
| 2 | Armas | Equipamento de combate |
| 3 | Relíquias | Peças de build (5 slots por personagem) |
| 4 | Artefatos | Peças de build (2 slots por personagem). Equivalem aos "ornamentos planares" do HSR |
| 5 | Materiais | Subir rastros, ascensão de personagem etc. |
| 6 | Consumíveis | Duas seções: **Comida** e **Itens de Buff** (ver abaixo) |
| 7 | Missões | Chaves, documentos, lembranças, itens de história/mundo/eventos |
| 8 | Itens de Utilidade | Ferramentas equipáveis e utilitários de exploração (bússola de tesouro, rede de captura etc.) |

**Build total por personagem:** 5 relíquias + 2 artefatos = **7 slots**.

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
- O botão de inventário no combate abre uma **versão reduzida**, com **só a aba Consumíveis**. As outras 7 abas só existem fora de combate.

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
- ⚠️ Esta é uma interpretação: um timer único, não um por stack.
- Exceção: modo "sem acúmulo", que reinicia o timer.

### Duração e expiração
| Tipo | Regra |
|---|---|
| Em turnos | Dura **só 1 combate**. Turnos que sobrarem são perdidos |
| Em tempo real | Dura até o timer acabar, dentro ou fora de combate |
| Tempo real só de exploração | O relógio **pausa** durante o combate |
| Tempo real de combate | O relógio **continua** durante o combate |
| Buff nos dois contextos | Roda dentro e fora de combate |
| Salvar/sair | O timer **não conta offline**. ⚠️ Interpretado como "congela e continua ao voltar" |
| Carregando o jogo | Timer congelado até o fim da tela de loading |

### Visual do buff na HUD
- Pequeno **quadrado preto** logo **abaixo da barra de vida** do personagem.
- **Símbolo branco** dentro, indicando qual buff é.
- **Buff de tempo real:** a **borda branca** do quadrado vai diminuindo até sumir. *A borda é o timer.*
- **Buff em turnos:** **número pequeno em um canto** com os turnos restantes. ⚠️ Interpretado: a borda fica cheia e fixa.
- **Stacks:** um **segundo número em outro canto** do ícone (ex.: turnos no inferior direito, stacks no superior direito). Posição exata a definir ao desenhar.
- Vale também para buffs aplicados **por personagens**, não só por itens.

### Visual do buff nos detalhes
- A descrição das habilidades mostra o bônus entre chaves, **em verde**, ao lado do valor base:
  `[...] o personagem efetua dano equivalente a 50% do ATQ de (nome) {+ X%}`
- O `{+ X%}` **só aparece enquanto o buff está ativo**.
- **Switch** nos detalhes: esquerda = **descrição normal**, direita = **descrição detalhada** (mesma descrição com mais detalhes: nomes de personagens e itens e seus buffs).
- ⚠️ Interpretado (não confirmado): no modo detalhado, cada `{+X%}` mostra a origem, ex.: `{+20% (Guia dos Turistas)}`.

---

## 8. Punições (debuffs)

- **Todo debuff se chama "punição"**, seja aplicado por inimigos nos aliados ou por aliados nos inimigos.
- Duram **somente em turnos**, nunca em tempo real.
- **Dano contínuo** (veneno, queimadura etc.): dano **1 vez por rotação**:
  - quem tem turno: no **início do próprio turno**;
  - quem está **stunnado** (sem turno): no **início da rotação**.
- **Feedback visual ao aplicar:** efeito animado sobre o personagem, estilo status do Pokémon (onda de `vvvvvv` que depois some), e **texto flutuante** acima da cabeça: `"(personagem) sofreu (punição)"`.
  - O texto aparece com **fade in**, fica **1 segundo** e some com **fade out**. ⚠️ Não confirmado se o 1 s inclui os fades.
- Não há ícone fixo na HUD. As punições ativas são vistas nos **Detalhes de combate** (aba "Punições").

---

## 9. Detalhes de combate

Substitui o antigo "Detalhes de personagens". Mostra informações de aliados, inimigos, buffs e punições.

Layout (wireframe):
- **Coluna esquerda:** um slot **por entidade presente no round** (ex.: 5 aliados + 4 inimigos = 9 slots). **Inimigos iguais dividem um único slot.** Clicar seleciona.
- **Centro:** visual do personagem selecionado.
- **Painel direito, topo:** nome do personagem e, no canto superior direito, o **botão de sair**.
- **Painel direito, abas:** **Descrição**, **Buffs**, **Punições**.
- **Painel direito, abaixo das abas:** switch normal/detalhado.
- **Painel direito, corpo:** descrição ou lista de buffs/punições.
- **Faixa amarela inferior:** só decorativa. 💡 *Proposta em aberto:* mover os slots de entidades para essa faixa, em fileira horizontal.

---

## 10. HUD de combate (wireframe)

| Elemento | Posição |
|---|---|
| Ordem de turnos (janela de ações) | Coluna no **canto superior esquerdo**, 6 slots |
| Janela de personagens (time) | Inferior esquerdo, 5 cards |
| Botão Detalhes de combate | Pequeno, acima do time |
| Botão Inventário (versão reduzida) | Pequeno, acima do time |
| Pontos de ação | Triângulos no centro inferior (no wireframe, 7 alternando ▲▼) |
| Ataque base | Botão circular **grande**, canto inferior direito |
| Especialidade | Botão circular **menor**, acima do ataque base |

⚠️ Quantidade máxima de pontos de ação e o funcionamento de ganho/gasto ainda não foram definidos.

---

## 11. Regras de combate

### 11.1 Conceitos
- **Rotação:** uma volta completa na janela de ações (ordem de turnos).
- **Meia rotação:** `ceil(entidades_vivas / 2)` turnos (4 → 2, 9 → 5).
- **Ciclo:** 1 rotação + meia rotação.
- O número de entidades é **o dos vivos no momento da quebra** e **não muda depois** se alguém morrer.

### 11.2 Elementos
- **7 no início:** Físico, Fogo, Gelo, Vento, Raio, Quântico, Imaginário. Nomes provisórios (iguais ao HSR). A lista deve ser **expansível** com a progressão.
- Cada inimigo tem **de 2 a 4 fraquezas**. **Aliados também** têm vigor e fraquezas.

### 11.3 Vigor (equivalente à Toughness do HSR)
- Barra de resistência/defesa de aliados e inimigos.
- Funciona como defesa: **absorve parte do dano total**; o resto vai para o HP.

### 11.4 Cálculo do dano base
```
dano_total = dano_fixo + (% da build × dano_fixo)
```
- O `dano_fixo` da habilidade **sobe com o nível do personagem** (até o nível 120).
- O multiplicador do personagem **é** a % da build. Não existe outro.
- Exemplo: dano fixo 500, build 138,6% → `500 + 138,6% de 500 = 1193`.
- Outro exemplo: 260 + 84% de 260 = 478,4.

### 11.5 Divisão do dano entre vigor e HP

| Situação | Vigor perde | HP perde |
|---|---|---|
| Elemento **fora** da fraqueza | 50% do dano total | 50% do dano total |
| Elemento **na fraqueza** | 100% do dano total | 75% do dano total |
| Vigor **quebrado** (em 0) | — (sem barra) | 100% do dano total |

- ⚠️ A linha "fora da fraqueza = 50/50" é a interpretação mais coerente com as respostas do autor. Confirmar.
- Exemplo (fora da fraqueza): 1200 HP, 1500 vigor, 2000 de dano → vigor 500, HP 200.
- Um **suporte especializado em quebra** pode somar uma % extra ao dano recebido por alvos quebrados.
- **Bônus de dano** (por % de ATQ do personagem + build) vale **sempre**, com ou sem vigor.
- Builds especiais poderão causar *one-tap* mesmo sem usar a fraqueza.

### 11.6 Quebra de vigor
- Acontece quando o vigor chega a 0 por **qualquer golpe** (não só de fraqueza).
- **Dano excedente** (o que passaria de 0) **soma ao dano de quebra**.
- No momento da quebra, é aplicado o **dano de quebra**, **100% no HP**:
  ```
  dano_de_quebra = (10% da vida MÁXIMA do alvo) × (% de quebra da build do atacante) + dano_excedente
  ```
- **Sem teto contra chefes.** Um chefe com 10¹³ de HP gera base de 10¹². O jogo precisa **formatar números grandes** na tela (ex.: 10T).
- Funciona igual para aliados quebrados por inimigos (10% da vida máxima do aliado × % de quebra do inimigo).

### 11.7 Stun

| Alvo | Duração | Vigor ao voltar |
|---|---|---|
| Aliado | Perde o turno por **1 rotação** | **100%** |
| Inimigo | Perde o turno por **1 ciclo** (1,5 rotação) | **100%**, ou **50%** com habilidade de suporte |

- O vigor de aliados **volta cheio ao fim do combate**.
- Quem está stunnado perde o turno (sua posição na barra de ordem não é pulada visualmente: ⚠️ comportamento visual a definir).

---

## 12. Convenção de placeholders e sprites

- Cada elemento visual (personagem, inimigo, ícone, botão, fundo) deve ser carregado por uma **função central** (ex.: `carregar_sprite(nome)`), que:
  - usa o arquivo em `assets/` se ele existir;
  - senão, desenha um **placeholder** (retângulo/círculo colorido com o nome escrito).
- **Para trocar por um sprite próprio:** colocar o PNG com o **mesmo nome** do placeholder na pasta de assets. Não precisa mexer no código.
- O guia final de nomes e tamanhos deve ser mantido atualizado nesta seção.

### Estrutura de pastas sugerida (proposta, ainda não criada)
```
projeto/
├── main.py                # tela de loading e início do jogo
├── README.md
├── assets/                # sprites, sons, fontes
├── core/                  # configurações, loader, utilidades
├── mundo/                 # mapas, áreas, exploração
├── ui/                    # inventário, pausa, detalhes, HUD
├── combate/               # turnos, vigor, buffs, punições
└── dados/                 # personagens, inimigos, itens
```

---

## 13. Pontos em aberto / não confirmados

**Design**
- Nome do jogo, lore, personagens e inimigos.
- Opções exatas do menu de pausa.
- Quantidade e regras dos **pontos de ação**.
- Detalhes das configurações gráficas.
- Slots de entidades nos Detalhes de combate na faixa inferior (proposta).
- Efeito dos stuns na barra de ordem de turnos (visual).
- **Persistência do HP dos aliados entre combates** (não confirmada).
- Sistema de nível, EXP, rastros e ascensão (citados, não detalhados).
- Gacha: citado no início como possibilidade, não decidido.
- Ordem de ação dentro de uma rotação (velocidade/barra de ação): não detalhada.

**Interpretações a validar**
- Um timer único por buff acumulado.
- Timer offline "congela" (não é perdido).
- Borda cheia/fixa em buffs por turnos.
- Origem do bônus no modo detalhado (`{+20% (Guia dos Turistas)}`).
- Tempo do texto flutuante inclui ou não os fades.
- Divisão 50/50 para golpes fora da fraqueza.

---

## 14. Changelog

- **v0.0 (design):** README criado com o design acumulado. Nenhum código escrito.
