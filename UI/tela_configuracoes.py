
import platform
import sys
import pygame

from UI.widgets import (
    criar_fonte,
    desenhar_texto,
    desenhar_painel,
    limitar,
    interpolar,
    ease_out_cubic,
    quebrar_texto,
)


# ============================================================
# CONSTANTES
# ============================================================

LARGURA_DESIGN = 1920
ALTURA_DESIGN = 1080

COR_FUNDO = (12, 15, 29)
COR_PAINEL = (19, 22, 38, 235)
COR_LINHA = (85, 88, 105)
COR_TEXTO = (235, 231, 220)
COR_TEXTO_SECUNDARIO = (160, 164, 180)
COR_DESTAQUE = (222, 198, 151)
COR_DESABILITADO = (100, 101, 111)
COR_HOVER = (65, 68, 87)
COR_BOTAO = (45, 49, 68)
COR_BOTAO_SELECIONADO = (74, 76, 96)

TEMPO_TRANSICAO = 0.22

RETANGULO_PAINEL = pygame.Rect(
    100, 65, 1720, 950
)

RETANGULO_CONTEUDO = pygame.Rect(
    530, 205, 1210, 745
)

RETANGULO_ABAS = pygame.Rect(
    145, 205, 330, 745
)

ALTURA_LINHA = 76
ALTURA_DROPDOWN = 42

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

OPCOES_NOTIFICACOES = {
    "notificacoes_mensagens": [
        "Ligado",
        "Desligado",
    ],
    "notificacoes_pesquisa": [
        "Ligado",
        "Desligado",
    ],
    "notificacoes_eventos": [
        "Ligado",
        "Desligado",
    ],
}


# ============================================================
# PRESETS GRÁFICOS
# ============================================================

# Estes valores podem ser ajustados livremente.
# As opções são armazenadas mesmo quando ainda não possuem
# efeito gráfico real.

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
        "qualidade_ambiente": "Baixo",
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
        "anti_aliasing": "FXAA",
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

    "notificacoes_mensagens": "Notificações de Mensagens de Personagens",
    "notificacoes_pesquisa": "Notificações de Conclusão de Pesquisa",
    "notificacoes_eventos": "Notificações de Eventos",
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
        """
        configuracoes:
            Objeto Configuracoes criado em core/configuracoes.py.

        fundo:
            Captura congelada da tela de loading.
            Preferencialmente, já deve estar desfocada.

        dados_save:
            Dicionário com informações da conta.

        ao_fechar:
            Função opcional chamada quando a tela termina de fechar.
        """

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
            "titulo": criar_fonte(38, negrito=True),
            "aba": criar_fonte(24),
            "opcao": criar_fonte(21),
            "valor": criar_fonte(19),
            "pequena": criar_fonte(16),
            "info": criar_fonte(19),
        }

        self.retangulos_abas = {}
        self.retangulos_linhas = {}
        self.retangulos_valores = {}

        self._criar_retangulos_abas()

        # Cria a superfície de fundo uma única vez.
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
        """
        Obtém o dicionário interno do objeto Configuracoes.

        Aceita alguns nomes de atributos para facilitar
        a integração com versões diferentes da classe.
        """
        for nome in ("valores", "dados", "configuracoes"):
            dados = getattr(
                self.configuracoes,
                nome,
                None
            )

            if isinstance(dados, dict):
                return dados

        if isinstance(self.configuracoes, dict):
            return self.configuracoes

        return vars(self.configuracoes)

    def _obter_valor(self, chave, padrao=None):
        dados = self._obter_dados_configuracao()

        if chave in dados:
            return dados[chave]

        return getattr(
            self.configuracoes,
            chave,
            padrao
        )

    def _alterar_valor(self, chave, valor):
        """
        Atualiza uma opção usando o método da classe
        Configuracoes, quando disponível.
        """
        try:
            if hasattr(self.configuracoes, "alterar"):
                self.configuracoes.alterar(
                    chave,
                    valor
                )
            elif isinstance(self.configuracoes, dict):
                self.configuracoes[chave] = valor
            else:
                setattr(
                    self.configuracoes,
                    chave,
                    valor
                )

        except Exception as erro:
            print(
                f"[Configurações] Não foi possível alterar "
                f"{chave}: {erro}"
            )

    def _salvar_configuracoes(self):
        """Salva as configurações sem deixar a tela travar."""
        try:
            if hasattr(self.configuracoes, "salvar"):
                self.configuracoes.salvar()
        except Exception as erro:
            print(
                f"[Configurações] Erro ao salvar: {erro}"
            )

    # ========================================================
    # ABAS
    # ========================================================

    def _criar_retangulos_abas(self):
        for indice, nome in enumerate(ABAS):
            self.retangulos_abas[nome] = pygame.Rect(
                RETANGULO_ABAS.x,
                RETANGULO_ABAS.y + indice * 82,
                RETANGULO_ABAS.width,
                64
            )

    def _selecionar_aba(self, nome):
        if nome not in ABAS:
            return

        if nome == self.aba_atual:
            return

        self.aba_anterior = self.aba_atual
        self.aba_atual = nome

        self.scroll = 0
        self.alvo_scroll = 0

        self.dropdown_aberto = None
        self.dropdown_animacao = 0
        self.dropdown_alvo = 0

        self.deslocamento_aba = 35
        self.alvo_deslocamento_aba = 0

    # ========================================================
    # FECHAMENTO
    # ========================================================

    def fechar(self):
        if self.fechando or self.finalizada:
            return

        self.dropdown_aberto = None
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
            return (
                self._obter_valor("reflexos", "Desligado")
                == "Desligado"
            )

        if chave == "nivel_blur":
            return (
                self._obter_valor("blur", "Desligado")
                == "Desligado"
            )

        return False

    # ========================================================
    # PRESETS
    # ========================================================

    def _aplicar_preset(self, nome):
        if nome not in PRESETS_GRAFICOS:
            return

        # Usa o método próprio da classe, se existir.
        if hasattr(self.configuracoes, "aplicar_preset"):
            try:
                self.configuracoes.aplicar_preset(nome)
                return
            except Exception as erro:
                print(
                    "[Configurações] Erro ao aplicar preset:",
                    erro
                )

        # Alternativa: aplica cada valor individualmente.
        for chave, valor in PRESETS_GRAFICOS[nome].items():
            self._alterar_valor(chave, valor)

        self._alterar_valor("preset_grafico", nome)

    # ========================================================
    # DROPDOWNS
    # ========================================================

    def _abrir_dropdown(self, chave):
        if self._opcao_desabilitada(chave):
            return

        if self.dropdown_aberto == chave:
            self.dropdown_aberto = None
            self.dropdown_alvo = 0
            return

        self.dropdown_aberto = chave
        self.dropdown_animacao = 0
        self.dropdown_alvo = 1

    def _escolher_valor(self, chave, valor):
        if chave == "preset_grafico":
            self._aplicar_preset(valor)

        else:
            self._alterar_valor(chave, valor)

            # Alterar uma opção gráfica individual
            # transforma o preset em Personalizado.
            if chave in OPCOES_GRAFICAS and chave != "preset_grafico":
                self._alterar_valor(
                    "preset_grafico",
                    "Personalizado"
                )

        # Atualiza as dependências.
        if chave == "reflexos" and valor == "Desligado":
            self.dropdown_aberto = None

        if chave == "blur" and valor == "Desligado":
            self.dropdown_aberto = None

        self.dropdown_aberto = None
        self.dropdown_alvo = 0

    def _obter_retangulo_dropdown(self, chave):
        linha = self.retangulos_linhas.get(chave)

        if linha is None:
            return None

        botao = self.retangulos_valores.get(chave)

        if botao is None:
            return None

        opcoes = self._obter_lista_valores(chave)

        altura = len(opcoes) * ALTURA_DROPDOWN

        y = botao.bottom + 5

        # Se não houver espaço abaixo, abre para cima.
        if y + altura > RETANGULO_CONTEUDO.bottom:
            y = botao.top - altura - 5

        return pygame.Rect(
            botao.x,
            y,
            botao.width,
            altura
        )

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

        proporcao = (
            mouse_x - retangulo.left
        ) / max(1, retangulo.width)

        proporcao = limitar(proporcao, 0, 1)

        valor = round(proporcao * 100)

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
                    self._atualizar_slider(
                        self.slider_arrastando,
                        evento.pos[0]
                    )

            elif evento.type == pygame.MOUSEWHEEL:
                if RETANGULO_CONTEUDO.collidepoint(
                    pygame.mouse.get_pos()
                ):
                    self.alvo_scroll -= evento.y * 65

                    self.alvo_scroll = limitar(
                        self.alvo_scroll,
                        0,
                        self._obter_limite_scroll()
                    )

    def _tratar_clique(self, posicao):
        # Botão de fechar.
        botao_fechar = pygame.Rect(
            RETANGULO_PAINEL.right - 75,
            RETANGULO_PAINEL.top + 25,
            45,
            45
        )

        if botao_fechar.collidepoint(posicao):
            self.fechar()
            return

        # Seleção das abas.
        for nome, retangulo in self.retangulos_abas.items():
            if retangulo.collidepoint(posicao):
                self._selecionar_aba(nome)
                return

        # Clique fora do painel fecha dropdown.
        if (
            not RETANGULO_PAINEL.collidepoint(posicao)
            and self.dropdown_aberto
        ):
            self.dropdown_aberto = None
            self.dropdown_alvo = 0
            return

        # Clique em dropdown aberto.
        if self.dropdown_aberto:
            chave = self.dropdown_aberto
            retangulo = self._obter_retangulo_dropdown(chave)

            if retangulo and retangulo.collidepoint(posicao):
                opcoes = self._obter_lista_valores(chave)

                indice = (
                    posicao[1] - retangulo.top
                ) // ALTURA_DROPDOWN

                if 0 <= indice < len(opcoes):
                    self._escolher_valor(
                        chave,
                        opcoes[indice]
                    )

                return

            # Clicar fora da lista fecha o dropdown.
            self.dropdown_aberto = None
            self.dropdown_alvo = 0

        # Opções da aba atual.
        for chave, retangulo in self.retangulos_valores.items():

            if not retangulo.collidepoint(posicao):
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
            progresso = limitar(
                self.tempo_animacao / TEMPO_TRANSICAO,
                0,
                1
            )

            progresso = ease_out_cubic(progresso)

            self.opacidade = int(
                interpolar(255, 0, progresso)
            )

            if progresso >= 1:
                self.opacidade = 0
                self.fechando = False
                self.aberta = False
                self.finalizada = True

                if callable(self.ao_fechar):
                    self.ao_fechar()

            return

        progresso = limitar(
            self.tempo_animacao / TEMPO_TRANSICAO,
            0,
            1
        )

        self.opacidade = int(
            interpolar(0, 255, ease_out_cubic(progresso))
        )

        # Transição da aba.
        diferenca = (
            self.alvo_deslocamento_aba
            - self.deslocamento_aba
        )

        self.deslocamento_aba += diferenca * min(1, dt * 12)

        # Rolagem suave.
        diferenca_scroll = self.alvo_scroll - self.scroll

        self.scroll += diferenca_scroll * min(1, dt * 12)

        # Animação do dropdown.
        diferenca_dropdown = (
            self.dropdown_alvo - self.dropdown_animacao
        )

        self.dropdown_animacao += (
            diferenca_dropdown * min(1, dt * 14)
        )

    # ========================================================
    # ROLAGEM
    # ========================================================

    def _obter_limite_scroll(self):
        quantidade = len(self._obter_opcoes_aba())

        altura_total = quantidade * ALTURA_LINHA

        return max(
            0,
            altura_total - RETANGULO_CONTEUDO.height
        )

    # ========================================================
    # INFORMAÇÕES DO DISPOSITIVO
    # ========================================================

    def _obter_informacoes_dispositivo(self):
        informacoes = []

        try:
            sistema = platform.system()
            versao_sistema = platform.release()

            informacoes.append(
                ("Sistema operacional", f"{sistema} {versao_sistema}")
            )
        except Exception:
            informacoes.append(
                ("Sistema operacional", "Indisponível")
            )

        try:
            processador = platform.processor() or "Desconhecido"

            informacoes.append(
                ("Processador", processador)
            )
        except Exception:
            informacoes.append(
                ("Processador", "Indisponível")
            )

        try:
            import psutil

            memoria = psutil.virtual_memory().total
            memoria_gb = memoria / (1024 ** 3)

            informacoes.append(
                ("Memória RAM", f"{memoria_gb:.1f} GB")
            )

        except Exception:
            informacoes.append(
                ("Memória RAM", "psutil não instalado")
            )

        informacoes.append(
            ("Python", platform.python_version())
        )

        informacoes.append(
            ("Pygame", pygame.version.ver)
        )

        try:
            resolucao = pygame.display.get_desktop_sizes()[0]

            informacoes.append(
                (
                    "Resolução do monitor",
                    f"{resolucao[0]}×{resolucao[1]}"
                )
            )

        except Exception:
            informacoes.append(
                ("Resolução do monitor", "Indisponível")
            )

        return informacoes

    # ========================================================
    # DESENHO DO PAINEL
    # ========================================================

    def desenhar(self, superficie):
        if self.finalizada:
            return

        if self.fundo is not None:
            superficie.blit(self.fundo, (0, 0))
        else:
            superficie.fill(COR_FUNDO)

        # Camada escura sobre o fundo.
        camada = pygame.Surface(
            superficie.get_size(),
            pygame.SRCALPHA
        )

        camada.fill((0, 0, 0, 125))
        superficie.blit(camada, (0, 0))

        # Painel principal.
        painel = pygame.Surface(
            RETANGULO_PAINEL.size,
            pygame.SRCALPHA
        )

        painel.fill(COR_PAINEL)

        pygame.draw.rect(
            painel,
            (105, 107, 126, 160),
            painel.get_rect(),
            width=1,
            border_radius=8
        )

        superficie.blit(
            painel,
            RETANGULO_PAINEL.topleft
        )

        self._desenhar_cabecalho(superficie)
        self._desenhar_abas(superficie)

        if self.aba_atual in ("Conta", "Detalhes"):
            self._desenhar_informacoes(superficie)
        else:
            self._desenhar_opcoes(superficie)

        self._desenhar_dropdown(superficie)

        # Fade da tela inteira.
        if self.opacidade < 255:
            camada_fade = pygame.Surface(
                superficie.get_size(),
                pygame.SRCALPHA
            )

            camada_fade.fill((
                0,
                0,
                0,
                255 - self.opacidade
            ))

            superficie.blit(camada_fade, (0, 0))

    # ========================================================
    # CABEÇALHO
    # ========================================================

    def _desenhar_cabecalho(self, superficie):
        desenhar_texto(
            superficie,
            "Configurações",
            self.fontes["titulo"],
            COR_TEXTO,
            (RETANGULO_PAINEL.x + 45, RETANGULO_PAINEL.y + 35),
            "topleft"
        )

        desenhar_texto(
            superficie,
            self.aba_atual,
            self.fontes["aba"],
            COR_TEXTO_SECUNDARIO,
            (RETANGULO_CONTEUDO.x, 145),
            "topleft"
        )

        # Botão X.
        botao = pygame.Rect(
            RETANGULO_PAINEL.right - 75,
            RETANGULO_PAINEL.top + 25,
            45,
            45
        )

        hover = botao.collidepoint(
            pygame.mouse.get_pos()
        )

        pygame.draw.rect(
            superficie,
            COR_HOVER if hover else (35, 38, 54),
            botao,
            border_radius=6
        )

        desenhar_texto(
            superficie,
            "×",
            criar_fonte(34),
            COR_TEXTO,
            botao.center,
            "center"
        )

    # ========================================================
    # DESENHO DAS ABAS
    # ========================================================

    def _desenhar_abas(self, superficie):
        for nome, retangulo in self.retangulos_abas.items():

            selecionada = nome == self.aba_atual

            hover = retangulo.collidepoint(
                pygame.mouse.get_pos()
            )

            cor = (
                COR_BOTAO_SELECIONADO
                if selecionada
                else COR_HOVER if hover
                else (27, 30, 45)
            )

            pygame.draw.rect(
                superficie,
                cor,
                retangulo,
                border_radius=5
            )

            if selecionada:
                indicador = pygame.Rect(
                    retangulo.left,
                    retangulo.top + 8,
                    4,
                    retangulo.height - 16
                )

                pygame.draw.rect(
                    superficie,
                    COR_DESTAQUE,
                    indicador,
                    border_radius=2
                )

            desenhar_texto(
                superficie,
                nome,
                self.fontes["aba"],
                COR_TEXTO if selecionada else COR_TEXTO_SECUNDARIO,
                (
                    retangulo.x + 25,
                    retangulo.centery
                ),
                "midleft"
            )

    # ========================================================
    # DESENHO DAS OPÇÕES
    # ========================================================

    def _desenhar_opcoes(self, superficie):
        opcoes = self._obter_opcoes_aba()

        self.retangulos_linhas.clear()
        self.retangulos_valores.clear()

        # Limita o desenho à área de conteúdo.
        superficie.set_clip(RETANGULO_CONTEUDO)

        for indice, chave in enumerate(opcoes):

            y = (
                RETANGULO_CONTEUDO.y
                + indice * ALTURA_LINHA
                - self.scroll
                + self.deslocamento_aba
            )

            linha = pygame.Rect(
                RETANGULO_CONTEUDO.x,
                int(y),
                RETANGULO_CONTEUDO.width,
                ALTURA_LINHA
            )

            if not linha.colliderect(RETANGULO_CONTEUDO):
                continue

            self.retangulos_linhas[chave] = linha

            desabilitada = self._opcao_desabilitada(chave)

            hover = linha.collidepoint(
                pygame.mouse.get_pos()
            )

            if hover and not desabilitada:
                pygame.draw.rect(
                    superficie,
                    (38, 41, 58),
                    linha
                )

            desenhar_texto(
                superficie,
                NOMES_OPCOES[chave],
                self.fontes["opcao"],
                COR_DESABILITADO if desabilitada else COR_TEXTO,
                (linha.x + 15, linha.centery),
                "midleft"
            )

            if self._eh_slider(chave):
                self._desenhar_slider(
                    superficie,
                    chave,
                    linha,
                    desabilitada
                )
            else:
                self._desenhar_botao_valor(
                    superficie,
                    chave,
                    linha,
                    desabilitada
                )

            pygame.draw.line(
                superficie,
                COR_LINHA,
                (linha.left, linha.bottom),
                (linha.right, linha.bottom),
                1
            )

        superficie.set_clip(None)

        # Barra de rolagem fina.
        self._desenhar_barra_rolagem(superficie, opcoes)

    def _desenhar_botao_valor(
        self,
        superficie,
        chave,
        linha,
        desabilitada
    ):
        botao = pygame.Rect(
            linha.right - 260,
            linha.y + 12,
            245,
            48
        )

        self.retangulos_valores[chave] = botao

        hover = botao.collidepoint(
            pygame.mouse.get_pos()
        )

        cor = (
            (35, 36, 45)
            if desabilitada
            else COR_HOVER if hover
            else COR_BOTAO
        )

        pygame.draw.rect(
            superficie,
            cor,
            botao,
            border_radius=4
        )

        valor = self._obter_valor(chave, "")

        desenhar_texto(
            superficie,
            valor,
            self.fontes["valor"],
            COR_DESABILITADO if desabilitada else COR_TEXTO,
            (botao.x + 15, botao.centery),
            "midleft"
        )

        if not desabilitada:
            desenhar_texto(
                superficie,
                "⌄",
                self.fontes["valor"],
                COR_TEXTO_SECUNDARIO,
                (botao.right - 20, botao.centery),
                "center"
            )

    def _desenhar_slider(
        self,
        superficie,
        chave,
        linha,
        desabilitada
    ):
        retangulo = pygame.Rect(
            linha.right - 300,
            linha.centery - 2,
            220,
            4
        )

        self.retangulos_valores[chave] = retangulo

        valor = limitar(
            int(self._obter_valor(chave, 100)),
            0,
            100
        )

        pygame.draw.line(
            superficie,
            (70, 73, 89),
            retangulo.midleft,
            retangulo.midright,
            4
        )

        largura = int(
            retangulo.width * valor / 100
        )

        pygame.draw.line(
            superficie,
            COR_DESTAQUE,
            retangulo.midleft,
            (retangulo.left + largura, retangulo.centery),
            4
        )

        pygame.draw.circle(
            superficie,
            COR_DESABILITADO if desabilitada else COR_TEXTO,
            (retangulo.left + largura, retangulo.centery),
            9
        )

        desenhar_texto(
            superficie,
            f"{valor}%",
            self.fontes["valor"],
            COR_TEXTO,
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
            35,
            int(
                RETANGULO_CONTEUDO.height
                * RETANGULO_CONTEUDO.height
                / altura_total
            )
        )

        limite = max(
            1,
            altura_total - RETANGULO_CONTEUDO.height
        )

        proporcao = self.scroll / limite

        y = RETANGULO_CONTEUDO.top + int(
            (RETANGULO_CONTEUDO.height - altura) * proporcao
        )

        barra = pygame.Rect(
            RETANGULO_CONTEUDO.right - 5,
            y,
            3,
            altura
        )

        pygame.draw.rect(
            superficie,
            (105, 108, 126),
            barra,
            border_radius=2
        )

    # ========================================================
    # DROPDOWN VISUAL
    # ========================================================

    def _desenhar_dropdown(self, superficie):
        chave = self.dropdown_aberto

        if chave is None:
            return

        if self.dropdown_animacao <= 0.01:
            return

        retangulo = self._obter_retangulo_dropdown(chave)

        if retangulo is None:
            return

        opcoes = self._obter_lista_valores(chave)

        altura = int(
            retangulo.height * self.dropdown_animacao
        )

        painel = pygame.Rect(
            retangulo.x,
            retangulo.y,
            retangulo.width,
            altura
        )

        pygame.draw.rect(
            superficie,
            (29, 32, 48),
            painel,
            border_radius=5
        )

        pygame.draw.rect(
            superficie,
            (105, 108, 126),
            painel,
            width=1,
            border_radius=5
        )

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
                pygame.draw.rect(
                    superficie,
                    COR_HOVER,
                    linha
                )

            selecionada = (
                str(self._obter_valor(chave, ""))
                == str(opcao)
            )

            desenhar_texto(
                superficie,
                opcao,
                self.fontes["valor"],
                COR_DESTAQUE if selecionada else COR_TEXTO,
                (linha.x + 15, linha.centery),
                "midleft"
            )

        superficie.set_clip(None)

    # ========================================================
    # CONTA E DETALHES
    # ========================================================

    def _desenhar_informacoes(self, superficie):
        superficie.set_clip(RETANGULO_CONTEUDO)

        if self.aba_atual == "Conta":
            informacoes = [
                (
                    "Seu usuário",
                    self.dados_save.get("usuario", "Jogador")
                ),
                (
                    "Seu nick",
                    self.dados_save.get("nick", "Desbravador")
                ),
                (
                    "Seu UID",
                    self.dados_save.get("uid", "000000000")
                ),
                (
                    "Nível da conta",
                    self.dados_save.get("nivel_conta", "1")
                ),
                (
                    "ID",
                    self.dados_save.get("id_servidor", "Ainda não definido")
                ),
                (
                    "Tempo de jogo",
                    self.dados_save.get("tempo_jogo", "0 horas")
                ),
            ]

        else:
            informacoes = [
                (
                    "Versão do jogo",
                    self._obter_versao()
                )
            ]

            informacoes.extend(
                self._obter_informacoes_dispositivo()
            )

            informacoes.append(
                (
                    "Data de início",
                    self.dados_save.get(
                        "data_inicio",
                        "Não disponível"
                    )
                )
            )

        for indice, (nome, valor) in enumerate(informacoes):
            y = (
                RETANGULO_CONTEUDO.y
                + indice * ALTURA_LINHA
                - self.scroll
            )

            linha = pygame.Rect(
                RETANGULO_CONTEUDO.x,
                int(y),
                RETANGULO_CONTEUDO.width,
                ALTURA_LINHA
            )

            if not linha.colliderect(RETANGULO_CONTEUDO):
                continue

            desenhar_texto(
                superficie,
                nome,
                self.fontes["opcao"],
                COR_TEXTO,
                (linha.x + 15, linha.centery),
                "midleft"
            )

            desenhar_texto(
                superficie,
                str(valor),
                self.fontes["valor"],
                COR_TEXTO_SECUNDARIO,
                (linha.right - 15, linha.centery),
                "midright"
            )

            pygame.draw.line(
                superficie,
                COR_LINHA,
                (linha.left, linha.bottom),
                (linha.right, linha.bottom),
                1
            )

        superficie.set_clip(None)

    def _obter_versao(self):
        try:
            from core.versao import VERSAO
            return VERSAO
        except Exception:
            return "Indisponível"
