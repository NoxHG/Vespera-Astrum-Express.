
# UI/janela_versao.py

import pygame

from UI.widgets import (
    criar_fonte,
    desenhar_texto,
    limitar,
    interpolar,
    ease_out_cubic,
)


# ============================================================
# CONSTANTES
# ============================================================

LARGURA_DESIGN = 1920
ALTURA_DESIGN = 1080

LARGURA_JANELA = 900
ALTURA_JANELA = 700

TEMPO_TRANSICAO = 0.22

COR_FUNDO = (12, 15, 29)
COR_PAINEL = (19, 22, 38, 242)
COR_BORDA = (105, 107, 126)
COR_TEXTO = (235, 231, 220)
COR_TEXTO_SECUNDARIO = (170, 172, 185)
COR_DESTAQUE = (222, 198, 151)
COR_LINHA = (75, 78, 96)
COR_HOVER = (65, 68, 87)

MARGEM_TEXTO = 42
ESPACAMENTO_LINHAS = 9


# ============================================================
# CLASSE DA JANELA
# ============================================================

class JanelaVersao:

    def __init__(
        self,
        fundo=None,
        notas=None,
        versao=None,
        ao_fechar=None,
    ):
        """
        fundo:
            Captura congelada da tela de loading.

        notas:
            Texto ou lista de textos com as notas da versão.
            Se None, tenta importar NOTAS_DA_VERSAO.

        versao:
            Versão exibida no cabeçalho.
            Se None, tenta importar VERSAO.

        ao_fechar:
            Função chamada quando a janela termina de fechar.
        """

        self.fundo = fundo
        self.ao_fechar = ao_fechar

        self.aberta = True
        self.fechando = False
        self.finalizada = False

        self.tempo_animacao = 0.0
        self.opacidade = 0

        self.scroll = 0.0
        self.alvo_scroll = 0.0

        self.arrastando_barra = False
        self.posicao_inicial_arrasto = 0

        self.versao = versao or self._carregar_versao()
        self.notas = notas if notas is not None else self._carregar_notas()

        self.fontes = {
            "titulo": criar_fonte(30, negrito=True),
            "versao": criar_fonte(19),
            "texto": criar_fonte(20),
            "pequena": criar_fonte(16),
        }

        self.retangulo = pygame.Rect(
            (LARGURA_DESIGN - LARGURA_JANELA) // 2,
            (ALTURA_DESIGN - ALTURA_JANELA) // 2,
            LARGURA_JANELA,
            ALTURA_JANELA,
        )

        self.area_texto = pygame.Rect(
            self.retangulo.x + MARGEM_TEXTO,
            self.retangulo.y + 145,
            self.retangulo.width - MARGEM_TEXTO * 2 - 20,
            self.retangulo.height - 205,
        )

        self.botao_fechar = pygame.Rect(
            self.retangulo.right - 65,
            self.retangulo.top + 22,
            42,
            42,
        )

        self.area_barra = pygame.Rect(
            self.area_texto.right + 8,
            self.area_texto.top,
            5,
            self.area_texto.height,
        )

        # Captura o fundo somente uma vez.
        if self.fundo is not None:
            try:
                self.fundo = pygame.transform.smoothscale(
                    self.fundo,
                    (LARGURA_DESIGN, ALTURA_DESIGN),
                )
            except Exception:
                self.fundo = None

        # Preparação do texto: não renderizar novamente
        # todas as linhas a cada quadro.
        self.linhas_renderizadas = []
        self.altura_conteudo = 0

        self._preparar_texto()

    # ========================================================
    # CARREGAMENTO DAS NOTAS
    # ========================================================

    def _carregar_versao(self):
        try:
            from core.versao import VERSAO
            return str(VERSAO)
        except Exception:
            return "Versão desconhecida"

    def _carregar_notas(self):
        try:
            from core.versao import NOTAS_DA_VERSAO
            return NOTAS_DA_VERSAO
        except Exception:
            return "Notas da versão ainda não disponíveis."

    def _normalizar_notas(self):
        """
        Aceita:
        - Uma string;
        - Uma lista ou tupla de strings;
        - Outros valores convertíveis em texto.
        """

        if isinstance(self.notas, str):
            return self.notas

        if isinstance(self.notas, (list, tuple)):
            partes = []

            for item in self.notas:
                partes.append(str(item))

            return "\n\n".join(partes)

        return str(self.notas)

    # ========================================================
    # QUEBRA AUTOMÁTICA DE LINHAS
    # ========================================================

    def _quebrar_linha(self, texto, fonte, largura_maxima):
        """
        Quebra uma linha usando font.size para medir
        o tamanho real do texto.
        """

        palavras = texto.split(" ")

        linhas = []
        linha_atual = ""

        for palavra in palavras:
            tentativa = (
                palavra
                if not linha_atual
                else linha_atual + " " + palavra
            )

            largura = fonte.size(tentativa)[0]

            if largura <= largura_maxima:
                linha_atual = tentativa
            else:
                if linha_atual:
                    linhas.append(linha_atual)

                # Palavra muito comprida: divide em partes.
                if fonte.size(palavra)[0] > largura_maxima:
                    parte_atual = ""

                    for caractere in palavra:
                        tentativa_parte = parte_atual + caractere

                        if fonte.size(tentativa_parte)[0] <= largura_maxima:
                            parte_atual = tentativa_parte
                        else:
                            if parte_atual:
                                linhas.append(parte_atual)

                            parte_atual = caractere

                    linha_atual = parte_atual

                else:
                    linha_atual = palavra

        if linha_atual:
            linhas.append(linha_atual)

        return linhas

    def _preparar_texto(self):
        texto = self._normalizar_notas()

        linhas = []
        fonte = self.fontes["texto"]

        for paragrafo in texto.splitlines():

            if not paragrafo.strip():
                linhas.append(None)
                continue

            linhas.extend(
                self._quebrar_linha(
                    paragrafo,
                    fonte,
                    self.area_texto.width,
                )
            )

        altura_linha = fonte.get_linesize()

        self.linhas_renderizadas.clear()

        y = 0

        for linha in linhas:
            if linha is None:
                self.linhas_renderizadas.append(
                    (None, y)
                )

                y += altura_linha // 2
                continue

            superficie_texto = fonte.render(
                linha,
                True,
                COR_TEXTO,
            )

            self.linhas_renderizadas.append(
                (superficie_texto, y)
            )

            y += altura_linha + ESPACAMENTO_LINHAS

        self.altura_conteudo = y

    # ========================================================
    # ROLAGEM
    # ========================================================

    def _limite_scroll(self):
        return max(
            0,
            self.altura_conteudo - self.area_texto.height,
        )

    def _altura_indicador(self):
        if self.altura_conteudo <= self.area_texto.height:
            return self.area_barra.height

        proporcao = (
            self.area_texto.height / self.altura_conteudo
        )

        return max(
            35,
            int(self.area_barra.height * proporcao),
        )

    def _retangulo_indicador(self):
        altura = self._altura_indicador()

        limite = self._limite_scroll()

        if limite <= 0:
            y = self.area_barra.top
        else:
            proporcao = self.scroll / limite

            y = self.area_barra.top + int(
                (self.area_barra.height - altura) * proporcao
            )

        return pygame.Rect(
            self.area_barra.x - 4,
            y,
            13,
            altura,
        )

    def _atualizar_scroll_pela_barra(self, mouse_y):
        altura = self._altura_indicador()

        area_util = (
            self.area_barra.height - altura
        )

        if area_util <= 0:
            return

        topo = limitar(
            mouse_y - altura // 2,
            self.area_barra.top,
            self.area_barra.bottom - altura,
        )

        proporcao = (
            topo - self.area_barra.top
        ) / area_util

        self.alvo_scroll = (
            proporcao * self._limite_scroll()
        )

    # ========================================================
    # FECHAMENTO
    # ========================================================

    def fechar(self):
        if self.fechando or self.finalizada:
            return

        self.arrastando_barra = False
        self.fechando = True
        self.tempo_animacao = 0.0

    # ========================================================
    # EVENTOS
    # ========================================================

    def tratar_eventos(self, eventos):
        if self.finalizada:
            return

        for evento in eventos:

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.fechar()

            if self.fechando:
                continue

            if evento.type == pygame.MOUSEBUTTONDOWN:

                if evento.button == 1:
                    self._tratar_clique(evento.pos)

                elif evento.button == 4:
                    self.alvo_scroll -= 65

                elif evento.button == 5:
                    self.alvo_scroll += 65

            elif evento.type == pygame.MOUSEWHEEL:
                if self.area_texto.collidepoint(
                    pygame.mouse.get_pos()
                ):
                    self.alvo_scroll -= evento.y * 65

            elif evento.type == pygame.MOUSEBUTTONUP:
                if evento.button == 1:
                    self.arrastando_barra = False

            elif evento.type == pygame.MOUSEMOTION:
                if self.arrastando_barra:
                    self._atualizar_scroll_pela_barra(
                        evento.pos[1]
                    )

        self.alvo_scroll = limitar(
            self.alvo_scroll,
            0,
            self._limite_scroll(),
        )

    def _tratar_clique(self, posicao):

        # Fechar pelo X.
        if self.botao_fechar.collidepoint(posicao):
            self.fechar()
            return

        # Fechar ao clicar fora da janela.
        if not self.retangulo.collidepoint(posicao):
            self.fechar()
            return

        # Arrastar a barra de rolagem.
        indicador = self._retangulo_indicador()

        if indicador.collidepoint(posicao):
            self.arrastando_barra = True
            self._atualizar_scroll_pela_barra(
                posicao[1]
            )
            return

        # Clique na área da barra: posiciona a rolagem.
        if self.area_barra.collidepoint(posicao):
            self._atualizar_scroll_pela_barra(
                posicao[1]
            )

    # ========================================================
    # ATUALIZAÇÃO
    # ========================================================

    def atualizar(self, dt):
        if self.finalizada:
            return

        self.tempo_animacao += dt

        progresso = limitar(
            self.tempo_animacao / TEMPO_TRANSICAO,
            0,
            1,
        )

        progresso_suave = ease_out_cubic(progresso)

        if self.fechando:
            self.opacidade = int(
                interpolar(
                    255,
                    0,
                    progresso_suave,
                )
            )

            if progresso >= 1:
                self.opacidade = 0
                self.fechando = False
                self.aberta = False
                self.finalizada = True

                if callable(self.ao_fechar):
                    self.ao_fechar()

            return

        self.opacidade = int(
            interpolar(
                0,
                255,
                progresso_suave,
            )
        )

        # Rolagem suave.
        diferenca = self.alvo_scroll - self.scroll

        self.scroll += diferenca * min(
            1,
            dt * 12,
        )

        self.scroll = limitar(
            self.scroll,
            0,
            self._limite_scroll(),
        )

    # ========================================================
    # DESENHO
    # ========================================================

    def desenhar(self, superficie):
        if self.finalizada:
            return

        if self.fundo is not None:
            superficie.blit(
                self.fundo,
                (0, 0),
            )
        else:
            superficie.fill(COR_FUNDO)

        # Escurecimento do fundo.
        camada_escura = pygame.Surface(
            superficie.get_size(),
            pygame.SRCALPHA,
        )

        camada_escura.fill((0, 0, 0, 145))

        superficie.blit(
            camada_escura,
            (0, 0),
        )

        self._desenhar_painel(superficie)
        self._desenhar_conteudo(superficie)
        self._desenhar_barra(superficie)

        # Fade da janela.
        if self.opacidade < 255:
            camada_fade = pygame.Surface(
                superficie.get_size(),
                pygame.SRCALPHA,
            )

            camada_fade.fill((
                0,
                0,
                0,
                255 - self.opacidade,
            ))

            superficie.blit(
                camada_fade,
                (0, 0),
            )

    # ========================================================
    # PAINEL
    # ========================================================

    def _desenhar_painel(self, superficie):

        painel = pygame.Surface(
            self.retangulo.size,
            pygame.SRCALPHA,
        )

        painel.fill(COR_PAINEL)

        pygame.draw.rect(
            painel,
            COR_BORDA,
            painel.get_rect(),
            width=1,
            border_radius=8,
        )

        superficie.blit(
            painel,
            self.retangulo.topleft,
        )

        # Título.
        desenhar_texto(
            superficie,
            "Detalhes da versão",
            self.fontes["titulo"],
            COR_TEXTO,
            (
                self.retangulo.x + MARGEM_TEXTO,
                self.retangulo.y + 30,
            ),
            "topleft",
        )

        # Número da versão.
        desenhar_texto(
            superficie,
            f"VESPERA: Astrum Express  •  {self.versao}",
            self.fontes["versao"],
            COR_DESTAQUE,
            (
                self.retangulo.x + MARGEM_TEXTO,
                self.retangulo.y + 82,
            ),
            "topleft",
        )

        # Botão de fechar.
        hover = self.botao_fechar.collidepoint(
            pygame.mouse.get_pos()
        )

        pygame.draw.rect(
            superficie,
            COR_HOVER if hover else (35, 38, 54),
            self.botao_fechar,
            border_radius=5,
        )

        desenhar_texto(
            superficie,
            "×",
            criar_fonte(32),
            COR_TEXTO,
            self.botao_fechar.center,
            "center",
        )

        pygame.draw.line(
            superficie,
            COR_LINHA,
            (
                self.retangulo.x + MARGEM_TEXTO,
                self.retangulo.y + 125,
            ),
            (
                self.retangulo.right - MARGEM_TEXTO,
                self.retangulo.y + 125,
            ),
            1,
        )

    # ========================================================
    # TEXTO DAS NOTAS
    # ========================================================

    def _desenhar_conteudo(self, superficie):

        superficie.set_clip(self.area_texto)

        for imagem, y in self.linhas_renderizadas:

            if imagem is None:
                continue

            posicao_y = (
                self.area_texto.y
                + y
                - self.scroll
            )

            if (
                posicao_y + imagem.get_height()
                < self.area_texto.top
                or posicao_y > self.area_texto.bottom
            ):
                continue

            superficie.blit(
                imagem,
                (
                    self.area_texto.x,
                    int(posicao_y),
                ),
            )

        superficie.set_clip(None)

    # ========================================================
    # BARRA DE ROLAGEM
    # ========================================================

    def _desenhar_barra(self, superficie):

        # Trilho.
        pygame.draw.rect(
            superficie,
            (48, 51, 67),
            self.area_barra,
            border_radius=3,
        )

        indicador = self._retangulo_indicador()

        hover = indicador.collidepoint(
            pygame.mouse.get_pos()
        )

        pygame.draw.rect(
            superficie,
            COR_DESTAQUE if hover else COR_TEXTO_SECUNDARIO,
            indicador,
            border_radius=4,
        )
