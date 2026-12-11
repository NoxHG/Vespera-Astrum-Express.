# UI/tela_configuracoes.py
# Tela de configurações do VESPERA: Astrum Express.

import platform
import sys
import pygame

from UI.widgets import (
    criar_fonte,
    desenhar_texto,
    limitar,
    interpolar,
    ease_out_cubic,
)


# ============================================================
# CONSTANTES (ESTILO HSR / 1920x1080)
# ============================================================

LARGURA_DESIGN = 1920
ALTURA_DESIGN = 1080

COR_FUNDO = (10, 13, 26)
COR_PAINEL = (16, 20, 36, 95)         # Transparência alta nos espaços vazios para mostrar o blur.
COR_CONTEUDO = (21, 26, 46, 215)      # Menor transparência na lista de opções.
COR_LINHA = (88, 94, 122, 185)
COR_TEXTO = (238, 234, 224)
COR_TEXTO_SECUNDARIO = (162, 168, 190)
COR_DESTAQUE = (224, 198, 148)
COR_DESABILITADO = (105, 108, 124)
COR_HOVER = (66, 72, 98, 245)
COR_BOTAO = (36, 41, 62, 238)         # Opções com transparência reduzida.
COR_BOTAO_SELECIONADO = (58, 64, 92, 248)

TEMPO_TRANSICAO = 0.20

# Ocupa toda a tela de design (1920x1080).
RETANGULO_PAINEL = pygame.Rect(
    0, 0, LARGURA_DESIGN, ALTURA_DESIGN
)

RETANGULO_ABAS = pygame.Rect(
    75, 165, 360, 825
)

RETANGULO_CONTEUDO = pygame.Rect(
    485, 165, 1360, 825
)

ALTURA_LINHA = 78
ALTURA_DROPDOWN = 44

RESOLUCOES = {
    "Baixo": "1280×720",
    "Médio": "1600×900",
    "Alto": "1920×1080",
    "Muito Alto": "2560×1440",
}


# ============================================================
# OPÇÕES DAS CONFIGURAÇÕES
# ============================================================

OPCOES_GRAFICAS = {
    "preset_grafico": [
        "Baixo",
        "Médio",
        "Alto",
        "Muito Alto",
        "Ultra",
        "Personalizado",
    ],
    "resolucao": [
        "Baixo",
        "Médio",
        "Alto",
        "Muito Alto",
    ],
    "fps": ["30", "60", "90", "120"],
    "particulas": [
        "Mínimo",
        "Reduzidas",
        "Baixas",
        "Médias",
        "Altas",
        "Máxima",
    ],
    "reflexos": [
        "Desligado",
        "Baixo",
        "Médio",
        "Alto",
    ],
    "qualidade_reflexos": [
        "Baixo",
        "Médio",
        "Alto",
    ],
    "qualidade_ambiente": [
        "Baixo",
        "Médio",
        "Alto",
    ],
    "qualidade_efeitos": [
        "Baixo",
        "Médio",
        "Alto",
        "Muito Alto",
    ],
    "blur": [
        "Desligado",
        "Baixo",
        "Médio",
        "Alto",
    ],
    "nivel_blur": [
        "Reduzido",
        "Normal",
        "Alto",
    ],
    "bloom": [
        "Desligado",
        "Baixo",
        "Médio",
        "Alto",
    ],
    "anti_aliasing": [
        "FXAA",
        "TAA",
    ],
}

OPCOES_AUDIO = {
    "dublagem": [
        "Inglês",
        "Português",
        "Japonês",
        "Chinês",
    ],
    "legendas": [
        "Ligado",
        "Desligado",
    ],
}

# Chaves idênticas às de core/configuracoes.py.
OPCOES_NOTIFICACOES = {
    "notificacao_mensagens": [
        "Ligado",
        "Desligado",
    ],
    "notificacao_pesquisa": [
        "Ligado",
        "Desligado",
    ],
    "notificacao_eventos": [
        "Ligado",
        "Desligado",
    ],
}


# ============================================================
# PRESETS GRÁFICOS
# ============================================================

PRESETS_GRAFICOS = {
    "Baixo": {
        "resolucao": "Baixo",
        "fps": "30",
        "particulas": "Mínimo",
        "reflexos": "Desligado",
        "qualidade_reflexos": "Baixo",
        "qualidade_ambiente": "Baixo",
        "qualidade_efeitos": "Baixo",
        "blur": "Desligado",
        "nivel_blur": "Reduzido",
        "bloom": "Desligado",
        "anti_aliasing": "FXAA",
    },
    "Médio": {
        "resolucao": "Médio",
        "fps": "60",
        "particulas": "Baixas",
        "reflexos": "Baixo",
        "qualidade_reflexos": "Baixo",
        "qualidade_ambiente": "Médio",
        "qualidade_efeitos": "Médio",
        "blur": "Baixo",
        "nivel_blur": "Reduzido",
        "bloom": "Baixo",
        "anti_aliasing": "FXAA",
    },
    "Alto": {
        "resolucao": "Alto",
        "fps": "60",
        "particulas": "Médias",
        "reflexos": "Médio",
        "qualidade_reflexos": "Médio",
        "qualidade_ambiente": "Médio",
        "qualidade_efeitos": "Alto",
        "blur": "Médio",
        "nivel_blur": "Normal",
        "bloom": "Médio",
        "anti_aliasing": "TAA",
    },
    "Muito Alto": {
        "resolucao": "Muito Alto",
        "fps": "90",
        "particulas": "Altas",
        "reflexos": "Alto",
        "qualidade_reflexos": "Alto",
        "qualidade_ambiente": "Alto",
        "qualidade_efeitos": "Muito Alto",
        "blur": "Alto",
        "nivel_blur": "Alto",
        "bloom": "Alto",
        "anti_aliasing": "TAA",
    },
    "Ultra": {
        "resolucao": "Muito Alto",
        "fps": "120",
        "particulas": "Máxima",
        "reflexos": "Alto",
        "qualidade_reflexos": "Alto",
        "qualidade_ambiente": "Alto",
        "qualidade_efeitos": "Muito Alto",
        "blur": "Alto",
        "nivel_blur": "Alto",
        "bloom": "Alto",
        "anti_aliasing": "TAA",
    },
}


# ============================================================
# DEFINIÇÃO DAS ABAS
# ============================================================

ABAS = [
    "Gráfico",
    "Áudio",
    "Notificações",
    "Conta",
    "Detalhes",
]

NOMES_OPCOES = {
    "preset_grafico": "Preset de gráfico",
    "resolucao": "Resolução",
    "fps": "FPS",
    "particulas": "Partículas",
    "reflexos": "Reflexos",
    "qualidade_reflexos": "Qualidade de Reflexos",
    "qualidade_ambiente": "Qualidade de Ambiente",
    "qualidade_efeitos": "Qualidade de Efeitos Especiais",
    "blur": "Blur",
    "nivel_blur": "Nível de Blur",
    "bloom": "Bloom",
    "anti_aliasing": "Anti-Aliasing",

    "volume_principal": "Volume Principal",
    "volume_voz": "Voz",
    "volume_efeitos": "Efeitos Sonoros",
    "volume_musica": "Música",
    "dublagem": "Dublagem",
    "legendas": "Legendas",

    "notificacao_mensagens": "Notificações de Mensagens de Personagens",
    "notificacao_pesquisa": "Notificações de Conclusão de Pesquisa",
    "notificacao_eventos": "Notificações de Eventos",
}


# ============================================================
# CLASSE PRINCIPAL
# ============================================================

class TelaConfiguracoes:

    def __init__(
        self,
        configuracoes,
        fundo=None,
        dados_save=None,
        ao_fechar=None,
    ):
        self.configuracoes = configuracoes
        self.fundo = fundo
        self.dados_save = dados_save or {}
        self.ao_fechar = ao_fechar

        self.aberta = True
        self.fechando = False
        self.finalizada = False

        self.tempo_animacao = 0.0
        self.opacidade = 0

        self.aba_atual = "Gráfico"
        self.aba_anterior = "Gráfico"

        self.deslocamento_aba = 0.0
        self.alvo_deslocamento_aba = 0.0

        self.scroll = 0.0
        self.alvo_scroll = 0.0

        self.dropdown_aberto = None
        self.dropdown_animacao = 0.0
        self.dropdown_alvo = 0.0

        self.mouse_pressionado = False
        self.slider_arrastando = None

        self.fontes = {
            "titulo": criar_fonte(36, negrito=True),
            "aba": criar_fonte(23, negrito=True),
            "opcao": criar_fonte(21),
            "valor": criar_fonte(19, negrito=True),
            "pequena": criar_fonte(16),
            "info": criar_fonte(19),
        }

        self.retangulos_abas = {}
        self.retangulos_linhas = {}
        self.retangulos_valores = {}

        self._criar_retangulos_abas()

        if self.fundo is not None:
            try:
                self.fundo = pygame.transform.smoothscale(
                    self.fundo,
                    (LARGURA_DESIGN, ALTURA_DESIGN)
                )
            except Exception:
                self.fundo = None

    # ========================================================
    # ACESSO ÀS CONFIGURAÇÕES
    # ========================================================

    def _obter_dados_configuracao(self):
        for nome in ("valores", "dados", "configuracoes"):
            dados = getattr(self.configuracoes, nome, None)
            if isinstance(dados, dict):
                return dados

        if isinstance(self.configuracoes, dict):
            return self.configuracoes

        return vars(self.configuracoes)

    def _obter_valor(self, chave, padrao=None):
        dados = self._obter_dados_configuracao()
        if chave in dados:
            return dados[chave]
        return getattr(self.configuracoes, chave, padrao)

    def _alterar_valor(self, chave, valor):
        try:
            if hasattr(self.configuracoes, "alterar"):
                alterado = self.configuracoes.alterar(chave, valor)
                if alterado:
                    return

            dados = self._obter_dados_configuracao()
            if isinstance(dados, dict):
                dados[chave] = valor
        except Exception as erro:
            print(f"[Configurações] Não foi possível alterar {chave}: {erro}")

    def _salvar_configuracoes(self):
        try:
            if hasattr(self.configuracoes, "salvar"):
                self.configuracoes.salvar()
        except Exception as erro:
            print(f"[Configurações] Erro ao salvar: {erro}")

    # ========================================================
    # ABAS
    # ========================================================

    def _criar_retangulos_abas(self):
        for indice, nome in enumerate(ABAS):
            self.retangulos_abas[nome] = pygame.Rect(
                RETANGULO_ABAS.x,
                RETANGULO_ABAS.y + indice * 84,
                RETANGULO_ABAS.width,
                66
            )

    def _selecionar_aba(self, nome):
        if nome not in ABAS or nome == self.aba_atual:
            return

        self.aba_anterior = self.aba_atual
        self.aba_atual = nome

        self.scroll = 0
        self.alvo_scroll = 0

        self.dropdown_aberto = None
        self.dropdown_animacao = 0.0
        self.dropdown_alvo = 0.0

        self.slider_arrastando = None
        self.retangulos_valores.clear()
        self.retangulos_linhas.clear()

        self.deslocamento_aba = 28
        self.alvo_deslocamento_aba = 0

    # ========================================================
    # FECHAMENTO
    # ========================================================

    def fechar(self):
        """Fecha apenas o menu de configurações sem encerrar o jogo."""
        if self.fechando or self.finalizada:
            return

        self.dropdown_aberto = None
        self.dropdown_animacao = 0.0
        self.dropdown_alvo = 0
        self.slider_arrastando = None
        self.fechando = True
        self.tempo_animacao = 0.0

        self._salvar_configuracoes()

    # ========================================================
    # LISTA DE OPÇÕES DA ABA
    # ========================================================

    def _obter_opcoes_aba(self):
        if self.aba_atual == "Gráfico":
            return list(OPCOES_GRAFICAS.keys())

        if self.aba_atual == "Áudio":
            return [
                "volume_principal",
                "volume_voz",
                "volume_efeitos",
                "volume_musica",
                "dublagem",
                "legendas",
            ]

        if self.aba_atual == "Notificações":
            return list(OPCOES_NOTIFICACOES.keys())

        return []

    def _opcao_desabilitada(self, chave):
        if chave == "qualidade_reflexos":
            return self._obter_valor("reflexos", "Desligado") == "Desligado"

        if chave == "nivel_blur":
            return self._obter_valor("blur", "Desligado") == "Desligado"

        return False

    # ========================================================
    # PRESETS
    # ========================================================

    def _aplicar_preset(self, nome):
        if nome not in PRESETS_GRAFICOS:
            return

        if hasattr(self.configuracoes, "aplicar_preset"):
            try:
                self.configuracoes.aplicar_preset(nome)
                return
            except Exception as erro:
                print("[Configurações] Erro ao aplicar preset:", erro)

        for chave, valor in PRESETS_GRAFICOS[nome].items():
            self._alterar_valor(chave, valor)

        self._alterar_valor("preset_grafico", nome)

    # ========================================================
    # DROPDOWNS
    # ========================================================

    def _abrir_dropdown(self, chave):
        if self._opcao_desabilitada(chave):
            return

        if self.dropdown_aberto == chave and self.dropdown_alvo == 1:
            self.dropdown_alvo = 0
            return

        self.dropdown_aberto = chave
        self.dropdown_animacao = 0.0
        self.dropdown_alvo = 1

    def _escolher_valor(self, chave, valor):
        if chave == "preset_grafico":
            self._aplicar_preset(valor)
        else:
            self._alterar_valor(chave, valor)
            if chave in OPCOES_GRAFICAS and chave != "preset_grafico":
                self._alterar_valor("preset_grafico", "Personalizado")

        self.dropdown_alvo = 0

    def _obter_retangulo_dropdown(self, chave):
        botao = self.retangulos_valores.get(chave)
        if botao is None:
            return None

        opcoes = self._obter_lista_valores(chave)
        altura = len(opcoes) * ALTURA_DROPDOWN
        y = botao.bottom + 4

        if y + altura > RETANGULO_CONTEUDO.bottom:
            y = botao.top - altura - 4

        return pygame.Rect(botao.x, y, botao.width, altura)

    def _obter_lista_valores(self, chave):
        if chave in OPCOES_GRAFICAS:
            return OPCOES_GRAFICAS[chave]
        if chave in OPCOES_AUDIO:
            return OPCOES_AUDIO[chave]
        if chave in OPCOES_NOTIFICACOES:
            return OPCOES_NOTIFICACOES[chave]
        return []

    # ========================================================
    # SLIDERS DE ÁUDIO
    # ========================================================

    def _atualizar_slider(self, chave, mouse_x):
        retangulo = self.retangulos_valores.get(chave)
        if retangulo is None:
            return

        proporcao = (mouse_x - retangulo.left) / max(1, retangulo.width)
        proporcao = limitar(proporcao, 0.0, 1.0)
        valor = int(round(proporcao * 100))

        self._alterar_valor(chave, valor)

    def _eh_slider(self, chave):
        return chave in (
            "volume_principal",
            "volume_voz",
            "volume_efeitos",
            "volume_musica",
        )

    # ========================================================
    # EVENTOS
    # ========================================================

    def tratar_eventos(self, eventos):
        if self.finalizada:
            return

        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    if self.dropdown_aberto is not None and self.dropdown_alvo == 1:
                        self.dropdown_alvo = 0
                    else:
                        self.fechar()
                    continue

            if self.fechando:
                continue

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1:
                    self._tratar_clique(evento.pos)

            elif evento.type == pygame.MOUSEBUTTONUP:
                if evento.button == 1:
                    self.slider_arrastando = None

            elif evento.type == pygame.MOUSEMOTION:
                if self.slider_arrastando:
                    self._atualizar_slider(self.slider_arrastando, evento.pos[0])

            elif evento.type == pygame.MOUSEWHEEL:
                if RETANGULO_CONTEUDO.collidepoint(pygame.mouse.get_pos()):
                    self.alvo_scroll -= evento.y * 65
                    self.alvo_scroll = limitar(
                        self.alvo_scroll,
                        0,
                        self._obter_limite_scroll()
                    )

    def _tratar_clique(self, posicao):
        botao_fechar = pygame.Rect(
            RETANGULO_PAINEL.right - 95,
            42,
            52,
            52
        )

        if botao_fechar.collidepoint(posicao):
            self.fechar()
            return

        # Troca de abas funciona em qualquer aba, incluindo Conta e Detalhes.
        for nome, retangulo in self.retangulos_abas.items():
            if retangulo.collidepoint(posicao):
                self._selecionar_aba(nome)
                return

        if self.dropdown_aberto is not None and self.dropdown_alvo == 1:
            chave = self.dropdown_aberto
            retangulo = self._obter_retangulo_dropdown(chave)

            if retangulo and retangulo.collidepoint(posicao):
                opcoes = self._obter_lista_valores(chave)
                indice = (posicao[1] - retangulo.top) // ALTURA_DROPDOWN
                if 0 <= indice < len(opcoes):
                    self._escolher_valor(chave, opcoes[indice])
                return

            self.dropdown_alvo = 0

        if self.aba_atual not in ("Gráfico", "Áudio", "Notificações"):
            return

        opcoes_validas = set(self._obter_opcoes_aba())

        for chave, retangulo in self.retangulos_valores.items():
            if chave not in opcoes_validas:
                continue

            area_clique = retangulo.inflate(0, 28) if self._eh_slider(chave) else retangulo
            if not area_clique.collidepoint(posicao):
                continue

            if self._opcao_desabilitada(chave):
                return

            if self._eh_slider(chave):
                self.slider_arrastando = chave
                self._atualizar_slider(chave, posicao[0])
                return

            self._abrir_dropdown(chave)
            return

    # ========================================================
    # ATUALIZAÇÃO
    # ========================================================

    def atualizar(self, dt):
        if self.finalizada:
            return

        self.tempo_animacao += dt

        if self.fechando:
            progresso = limitar(self.tempo_animacao / TEMPO_TRANSICAO, 0, 1)
            progresso = ease_out_cubic(progresso)
            self.opacidade = int(interpolar(255, 0, progresso))

            if progresso >= 1:
                self.opacidade = 0
                self.fechando = False
                self.aberta = False
                self.finalizada = True

                if callable(self.ao_fechar):
                    self.ao_fechar()

            return

        progresso = limitar(self.tempo_animacao / TEMPO_TRANSICAO, 0, 1)
        self.opacidade = int(interpolar(0, 255, ease_out_cubic(progresso)))

        diferenca = self.alvo_deslocamento_aba - self.deslocamento_aba
        self.deslocamento_aba += diferenca * min(1, dt * 14)

        diferenca_scroll = self.alvo_scroll - self.scroll
        self.scroll += diferenca_scroll * min(1, dt * 14)

        diferenca_dropdown = self.dropdown_alvo - self.dropdown_animacao
        self.dropdown_animacao += diferenca_dropdown * min(1, dt * 16)

        if self.dropdown_alvo == 0 and self.dropdown_animacao <= 0.02:
            self.dropdown_animacao = 0.0
            self.dropdown_aberto = None

    # ========================================================
    # ROLAGEM
    # ========================================================

    def _obter_limite_scroll(self):
        quantidade = len(self._obter_opcoes_aba())
        altura_total = quantidade * ALTURA_LINHA
        return max(0, altura_total - RETANGULO_CONTEUDO.height)

    # ========================================================
    # INFORMAÇÕES DO DISPOSITIVO
    # ========================================================

    def _obter_informacoes_dispositivo(self):
        informacoes = []

        try:
            sistema = platform.system() or "Desconhecido"
            versao_sistema = platform.release() or ""
            informacoes.append(("Sistema operacional", f"{sistema} {versao_sistema}".strip()))
        except Exception:
            informacoes.append(("Sistema operacional", "Indisponível"))

        try:
            processador = platform.processor() or "Desconhecido"
            informacoes.append(("Processador", processador))
        except Exception:
            informacoes.append(("Processador", "Indisponível"))

        try:
            import psutil
            memoria = psutil.virtual_memory().total
            memoria_gb = memoria / (1024 ** 3)
            informacoes.append(("Memória RAM", f"{memoria_gb:.1f} GB"))
        except Exception:
            informacoes.append(("Memória RAM", "Indisponível"))

        try:
            informacoes.append(("Python", platform.python_version()))
        except Exception:
            informacoes.append(("Python", "Indisponível"))

        try:
            informacoes.append(("Pygame", pygame.version.ver))
        except Exception:
            informacoes.append(("Pygame", "Indisponível"))

        try:
            tamanhos = pygame.display.get_desktop_sizes()
            if tamanhos:
                resolucao = tamanhos[0]
                informacoes.append(("Resolução do monitor", f"{resolucao[0]}×{resolucao[1]}"))
            else:
                informacoes.append(("Resolução do monitor", "Indisponível"))
        except Exception:
            informacoes.append(("Resolução do monitor", "Indisponível"))

        return informacoes

    # ========================================================
    # DESENHO DO PAINEL (TELA CHEIA / ESTILO HSR)
    # ========================================================

    def desenhar(self, superficie):
        if self.finalizada:
            return

        if self.fundo is not None:
            superficie.blit(self.fundo, (0, 0))
        else:
            superficie.fill(COR_FUNDO)

        # Camada translúcida para deixar o blur do fundo visível nos espaços vazios.
        camada_base = pygame.Surface(superficie.get_size(), pygame.SRCALPHA)
        camada_base.fill((8, 11, 22, 85))
        superficie.blit(camada_base, (0, 0))

        painel = pygame.Surface(RETANGULO_PAINEL.size, pygame.SRCALPHA)
        painel.fill(COR_PAINEL)
        superficie.blit(painel, RETANGULO_PAINEL.topleft)

        # Área de conteúdo com menor transparência para destacar as opções.
        area_conteudo = pygame.Surface(RETANGULO_CONTEUDO.size, pygame.SRCALPHA)
        area_conteudo.fill(COR_CONTEUDO)
        pygame.draw.rect(
            area_conteudo,
            COR_LINHA,
            area_conteudo.get_rect(),
            width=1,
            border_radius=6
        )
        superficie.blit(area_conteudo, RETANGULO_CONTEUDO.topleft)

        self._desenhar_cabecalho(superficie)
        self._desenhar_abas(superficie)

        if self.aba_atual in ("Conta", "Detalhes"):
            self._desenhar_informacoes(superficie)
        else:
            self._desenhar_opcoes(superficie)

        self._desenhar_dropdown(superficie)

        if self.opacidade < 255:
            camada_fade = pygame.Surface(superficie.get_size(), pygame.SRCALPHA)
            camada_fade.fill((0, 0, 0, 255 - self.opacidade))
            superficie.blit(camada_fade, (0, 0))

    # ========================================================
    # CABEÇALHO (ESTILO HSR)
    # ========================================================

    def _desenhar_cabecalho(self, superficie):
        pygame.draw.rect(
            superficie,
            COR_DESTAQUE,
            pygame.Rect(75, 46, 6, 42),
            border_radius=3
        )

        desenhar_texto(
            superficie,
            "CONFIGURAÇÕES",
            self.fontes["titulo"],
            COR_TEXTO,
            (96, 44),
            "topleft"
        )

        # Espaçamento ajustado para não sobrepor o título principal.
        desenhar_texto(
            superficie,
            f"/  {self.aba_atual.upper()}",
            self.fontes["aba"],
            COR_DESTAQUE,
            (435, 56),
            "topleft"
        )

        pygame.draw.line(
            superficie,
            COR_LINHA,
            (75, 118),
            (LARGURA_DESIGN - 75, 118),
            2
        )

        botao = pygame.Rect(
            RETANGULO_PAINEL.right - 95,
            42,
            52,
            52
        )

        hover = botao.collidepoint(pygame.mouse.get_pos())

        camada_botao = pygame.Surface(botao.size, pygame.SRCALPHA)
        camada_botao.fill(COR_HOVER if hover else COR_BOTAO)
        pygame.draw.rect(
            camada_botao,
            COR_DESTAQUE if hover else COR_LINHA,
            camada_botao.get_rect(),
            width=1,
            border_radius=6
        )
        superficie.blit(camada_botao, botao.topleft)

        desenhar_texto(
            superficie,
            "×",
            criar_fonte(34),
            COR_DESTAQUE if hover else COR_TEXTO,
            botao.center,
            "center"
        )

    # ========================================================
    # DESENHO DAS ABAS
    # ========================================================

    def _desenhar_abas(self, superficie):
        for nome, retangulo in self.retangulos_abas.items():
            selecionada = nome == self.aba_atual
            hover = retangulo.collidepoint(pygame.mouse.get_pos())

            camada = pygame.Surface(retangulo.size, pygame.SRCALPHA)
            camada.fill(
                COR_BOTAO_SELECIONADO if selecionada
                else COR_HOVER if hover
                else (24, 29, 50, 210)
            )
            pygame.draw.rect(
                camada,
                COR_DESTAQUE if selecionada else COR_LINHA,
                camada.get_rect(),
                width=1,
                border_radius=6
            )
            superficie.blit(camada, retangulo.topleft)

            if selecionada:
                pygame.draw.rect(
                    superficie,
                    COR_DESTAQUE,
                    pygame.Rect(retangulo.left, retangulo.top + 8, 6, retangulo.height - 16),
                    border_radius=3
                )

            desenhar_texto(
                superficie,
                nome,
                self.fontes["aba"],
                COR_DESTAQUE if selecionada else COR_TEXTO if hover else COR_TEXTO_SECUNDARIO,
                (retangulo.x + 28, retangulo.centery),
                "midleft"
            )

    # ========================================================
    # DESENHO DAS OPÇÕES
    # ========================================================

    def _desenhar_opcoes(self, superficie):
        opcoes = self._obter_opcoes_aba()

        self.retangulos_linhas.clear()
        self.retangulos_valores.clear()

        superficie.set_clip(RETANGULO_CONTEUDO)

        for indice, chave in enumerate(opcoes):
            y = (
                RETANGULO_CONTEUDO.y
                + 12
                + indice * ALTURA_LINHA
                - self.scroll
                + self.deslocamento_aba
            )

            linha = pygame.Rect(
                RETANGULO_CONTEUDO.x + 16,
                int(y),
                RETANGULO_CONTEUDO.width - 32,
                ALTURA_LINHA - 6
            )

            if not linha.colliderect(RETANGULO_CONTEUDO):
                continue

            self.retangulos_linhas[chave] = linha

            desabilitada = self._opcao_desabilitada(chave)
            hover = linha.collidepoint(pygame.mouse.get_pos())

            if hover and not desabilitada:
                camada_linha = pygame.Surface(linha.size, pygame.SRCALPHA)
                camada_linha.fill((40, 46, 72, 200))
                superficie.blit(camada_linha, linha.topleft)

            desenhar_texto(
                superficie,
                NOMES_OPCOES.get(chave, chave),
                self.fontes["opcao"],
                COR_DESABILITADO if desabilitada else COR_TEXTO,
                (linha.x + 20, linha.centery),
                "midleft"
            )

            if self._eh_slider(chave):
                self._desenhar_slider(superficie, chave, linha, desabilitada)
            else:
                self._desenhar_botao_valor(superficie, chave, linha, desabilitada)

            pygame.draw.line(
                superficie,
                COR_LINHA,
                (linha.left, linha.bottom + 2),
                (linha.right, linha.bottom + 2),
                1
            )

        superficie.set_clip(None)
        self._desenhar_barra_rolagem(superficie, opcoes)

    def _desenhar_botao_valor(self, superficie, chave, linha, desabilitada):
        botao = pygame.Rect(
            linha.right - 290,
            linha.y + 12,
            270,
            48
        )

        self.retangulos_valores[chave] = botao

        hover = botao.collidepoint(pygame.mouse.get_pos())

        camada = pygame.Surface(botao.size, pygame.SRCALPHA)
        camada.fill(
            (28, 31, 46, 220) if desabilitada
            else COR_HOVER if hover
            else COR_BOTAO
        )
        pygame.draw.rect(
            camada,
            COR_DESTAQUE if hover and not desabilitada else COR_LINHA,
            camada.get_rect(),
            width=1,
            border_radius=5
        )
        superficie.blit(camada, botao.topleft)

        valor = str(self._obter_valor(chave, ""))

        # Texto centralizado no botão, sem ícone ausente.
        desenhar_texto(
            superficie,
            valor,
            self.fontes["valor"],
            COR_DESABILITADO if desabilitada else COR_TEXTO,
            botao.center,
            "center"
        )

    def _desenhar_slider(self, superficie, chave, linha, desabilitada):
        retangulo = pygame.Rect(
            linha.right - 340,
            linha.centery - 3,
            250,
            6
        )

        self.retangulos_valores[chave] = retangulo

        valor = int(limitar(int(self._obter_valor(chave, 100)), 0, 100))

        pygame.draw.line(
            superficie,
            (68, 74, 98),
            retangulo.midleft,
            retangulo.midright,
            6
        )

        largura = int(retangulo.width * valor / 100)

        pygame.draw.line(
            superficie,
            COR_DESTAQUE,
            retangulo.midleft,
            (retangulo.left + largura, retangulo.centery),
            6
        )

        pygame.draw.circle(
            superficie,
            COR_DESABILITADO if desabilitada else COR_TEXTO,
            (retangulo.left + largura, retangulo.centery),
            11
        )

        desenhar_texto(
            superficie,
            f"{valor}%",
            self.fontes["valor"],
            COR_DESTAQUE,
            (retangulo.right + 18, retangulo.centery),
            "midleft"
        )

    # ========================================================
    # BARRA DE ROLAGEM
    # ========================================================

    def _desenhar_barra_rolagem(self, superficie, opcoes):
        altura_total = len(opcoes) * ALTURA_LINHA
        if altura_total <= RETANGULO_CONTEUDO.height:
            return

        altura = max(
            38,
            int(RETANGULO_CONTEUDO.height * RETANGULO_CONTEUDO.height / altura_total)
        )
        limite = max(1, altura_total - RETANGULO_CONTEUDO.height)
        proporcao = self.scroll / limite

        y = RETANGULO_CONTEUDO.top + int((RETANGULO_CONTEUDO.height - altura) * proporcao)

        barra = pygame.Rect(RETANGULO_CONTEUDO.right - 10, y, 4, altura)
        pygame.draw.rect(superficie, COR_DESTAQUE, barra, border_radius=2)

    # ========================================================
    # DROPDOWN VISUAL
    # ========================================================

    def _desenhar_dropdown(self, superficie):
        chave = self.dropdown_aberto
        if chave is None or self.dropdown_animacao <= 0.01:
            return

        retangulo = self._obter_retangulo_dropdown(chave)
        if retangulo is None:
            return

        opcoes = self._obter_lista_valores(chave)
        altura = max(1, int(retangulo.height * self.dropdown_animacao))

        painel = pygame.Rect(retangulo.x, retangulo.y, retangulo.width, altura)

        camada = pygame.Surface(painel.size, pygame.SRCALPHA)
        camada.fill((22, 26, 44, 250))
        pygame.draw.rect(camada, COR_DESTAQUE, camada.get_rect(), width=1, border_radius=5)
        superficie.blit(camada, painel.topleft)

        superficie.set_clip(painel)
        mouse = pygame.mouse.get_pos()

        for indice, opcao in enumerate(opcoes):
            linha = pygame.Rect(
                retangulo.x,
                retangulo.y + indice * ALTURA_DROPDOWN,
                retangulo.width,
                ALTURA_DROPDOWN
            )

            if linha.collidepoint(mouse):
                camada_item = pygame.Surface(linha.size, pygame.SRCALPHA)
                camada_item.fill(COR_HOVER)
                superficie.blit(camada_item, linha.topleft)

            selecionada = str(self._obter_valor(chave, "")) == str(opcao)

            desenhar_texto(
                superficie,
                opcao,
                self.fontes["valor"],
                COR_DESTAQUE if selecionada else COR_TEXTO,
                linha.center,
                "center"
            )

        superficie.set_clip(None)

    # ========================================================
    # CONTA E DETALHES
    # ========================================================

    def _desenhar_informacoes(self, superficie):
        self.retangulos_linhas.clear()
        self.retangulos_valores.clear()
        superficie.set_clip(RETANGULO_CONTEUDO)

        try:
            dados = self.dados_save if isinstance(self.dados_save, dict) else {}

            if self.aba_atual == "Conta":
                informacoes = [
                    ("Seu usuário", dados.get("usuario", "Jogador")),
                    ("Seu nick", dados.get("nick", "Desbravador")),
                    ("Seu UID", dados.get("uid", "000000000")),
                    ("Nível da conta", dados.get("nivel_conta", "1")),
                    ("ID", dados.get("id_servidor", "Ainda não definido")),
                    ("Tempo de jogo", dados.get("tempo_jogo", "0 horas")),
                ]
            else:
                informacoes = [("Versão do jogo", self._obter_versao())]
                informacoes.extend(self._obter_informacoes_dispositivo())
                informacoes.append(("Data de início", dados.get("data_inicio", "Não disponível")))

            for indice, (nome, valor) in enumerate(informacoes):
                y = (
                    RETANGULO_CONTEUDO.y
                    + 12
                    + indice * ALTURA_LINHA
                    - self.scroll
                    + self.deslocamento_aba
                )
                linha = pygame.Rect(
                    RETANGULO_CONTEUDO.x + 16,
                    int(y),
                    RETANGULO_CONTEUDO.width - 32,
                    ALTURA_LINHA - 6
                )

                if not linha.colliderect(RETANGULO_CONTEUDO):
                    continue

                desenhar_texto(
                    superficie,
                    nome,
                    self.fontes["opcao"],
                    COR_TEXTO,
                    (linha.x + 20, linha.centery),
                    "midleft"
                )

                desenhar_texto(
                    superficie,
                    str(valor),
                    self.fontes["valor"],
                    COR_DESTAQUE,
                    (linha.right - 20, linha.centery),
                    "midright"
                )

                pygame.draw.line(
                    superficie,
                    COR_LINHA,
                    (linha.left, linha.bottom + 2),
                    (linha.right, linha.bottom + 2),
                    1
                )
        except Exception as erro:
            print(f"[Configurações] Erro ao desenhar {self.aba_atual}: {erro}")
        finally:
            superficie.set_clip(None)

    def _obter_versao(self):
        try:
            from core.versao import VERSAO
            return VERSAO
        except Exception:
            return "Indisponível"