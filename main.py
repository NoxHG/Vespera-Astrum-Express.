
# main.py

import os
import sys
import math
import random
import inspect
import importlib
import pygame

from core.configuracoes import Configuracoes
from core.versao import URL_GITHUB

from UI.tela_configuracoes import TelaConfiguracoes
from UI.janela_versao import JanelaVersao


# ============================================================
# CONSTANTES
# ============================================================

NOME_JOGO = "VESPERA: Astrum Express"

LARGURA_DESIGN = 1920
ALTURA_DESIGN = 1080

MODO_DESENVOLVEDOR = True

FPS_PADRAO = 60

TEMPO_TRANSICAO = 1.8

COR_FUNDO_STUB = (8, 11, 25)
COR_TEXTO = (235, 231, 220)
COR_DESTAQUE = (222, 198, 151)

RESOLUCOES_INTERNAS = {
    "Baixo": (1280, 720),
    "Médio": (1600, 900),
    "Alto": (1920, 1080),
    "Muito Alto": (2560, 1440),
}

CAMINHO_MUSICA = os.path.join(
    "Assets",
    "BMUSIC",
    "loading.ogg"
)


# ============================================================
# FUNÇÕES AUXILIARES
# ============================================================

def obter_valor(configuracoes, chave, padrao=None):
    """Lê uma configuração sem assumir um formato específico."""

    for atributo in ("valores", "dados", "configuracoes"):
        dados = getattr(configuracoes, atributo, None)

        if isinstance(dados, dict) and chave in dados:
            return dados[chave]

    if isinstance(configuracoes, dict):
        return configuracoes.get(chave, padrao)

    return getattr(configuracoes, chave, padrao)


def salvar_configuracoes(configuracoes):
    """Tenta salvar as configurações sem interromper o jogo."""

    try:
        if hasattr(configuracoes, "salvar"):
            configuracoes.salvar()
    except Exception as erro:
        print("[Main] Erro ao salvar configurações:", erro)


def carregar_configuracoes():
    """Cria ou carrega as configurações."""

    try:
        configuracoes = Configuracoes()

        if hasattr(configuracoes, "carregar"):
            resultado = configuracoes.carregar()

            if resultado is not None:
                configuracoes = resultado

        return configuracoes

    except Exception as erro:
        print("[Main] Erro ao carregar configurações:", erro)

        try:
            return Configuracoes()
        except Exception:
            return {}


def obter_classe(modulo, nomes):
    """
    Procura uma classe dentro de um módulo.

    Isso permite que o main.py aceite alguns nomes alternativos
    para as classes dos arquivos anteriores.
    """

    for nome in nomes:
        classe = getattr(modulo, nome, None)

        if inspect.isclass(classe):
            return classe

    # Alternativa: procura uma classe que tenha os métodos
    # esperados de uma tela.
    for nome in dir(modulo):
        objeto = getattr(modulo, nome)

        if not inspect.isclass(objeto):
            continue

        if all(
            hasattr(objeto, metodo)
            for metodo in (
                "tratar_eventos",
                "atualizar",
                "desenhar",
            )
        ):
            return objeto

    return None


def criar_instancia_compativel(classe, argumentos):
    """
    Cria uma instância passando apenas os argumentos
    aceitos pelo construtor.
    """

    if classe is None:
        return None

    try:
        assinatura = inspect.signature(classe.__init__)

        parametros = assinatura.parameters

        argumentos_validos = {
            chave: valor
            for chave, valor in argumentos.items()
            if chave in parametros
        }

        return classe(**argumentos_validos)

    except Exception as erro:
        print(
            "[Main] Não foi possível criar",
            classe.__name__,
            erro,
        )

        try:
            return classe()
        except Exception:
            return None


def chamar_metodo(objeto, nomes, *argumentos):
    """Executa o primeiro método existente da lista."""

    if objeto is None:
        return None

    for nome in nomes:
        metodo = getattr(objeto, nome, None)

        if callable(metodo):
            try:
                return metodo(*argumentos)
            except Exception as erro:
                print(
                    f"[Main] Erro em {nome}:",
                    erro,
                )
                return None

    return None


def ler_estado(objeto, nomes, padrao=False):
    """Lê o primeiro atributo existente."""

    if objeto is None:
        return padrao

    for nome in nomes:
        if hasattr(objeto, nome):
            return getattr(objeto, nome)

    return padrao


# ============================================================
# GERENCIADOR PRINCIPAL
# ============================================================

class Jogo:

    def __init__(self):
        pygame.init()

        self.executando = True

        self.clock = pygame.time.Clock()

        self.configuracoes = carregar_configuracoes()

        self.tela_cheia = True

        self.tela = pygame.display.set_mode(
                (0, 0),
                pygame.FULLSCREEN
            )

        self.tamanho_monitor = self.tela.get_size()

        self.tamanho_monitor = self.tela.get_size()
        self.tela_cheia = True

        pygame.display.set_caption("VESPERA: Astrum Express")

        # Superfície fixa para preservar o layout.
        self.superficie_design = pygame.Surface(
            (LARGURA_DESIGN, ALTURA_DESIGN)
        )

        # Superfície intermediária que muda com a resolução.
        self.superficie_render = None

        self._atualizar_resolucao_interna()

        self.fonte_titulo = pygame.font.SysFont(
            "arial",
            34,
            bold=True
        )

        self.fonte_normal = pygame.font.SysFont(
            "arial",
            22
        )

        # Estados do fluxo.
        self.estado = "loading"

        self.splash = None
        self.carregador = None
        self.tela_loading = None

        self.tela_configuracoes = None
        self.janela_versao = None

        self.tempo_transicao = 0.0
        self.estrelas_warp = []

        self._criar_estrelas_warp()

        self._iniciar_musica()

        self._iniciar_carregamento()

    # ========================================================
    # RESOLUÇÃO
    # ========================================================

    def _atualizar_resolucao_interna(self):
        nome = obter_valor(
            self.configuracoes,
            "resolucao",
            "Alto"
        )

        tamanho = RESOLUCOES_INTERNAS.get(
            nome,
            RESOLUCOES_INTERNAS["Alto"]
        )

        self.superficie_render = pygame.Surface(tamanho)

    def _obter_fps(self):
        valor = obter_valor(
            self.configuracoes,
            "fps",
            "60"
        )

        try:
            return int(valor)
        except (ValueError, TypeError):
            return FPS_PADRAO

    # ========================================================
    # MÚSICA
    # ========================================================

    def _iniciar_musica(self):
        """
        A música é opcional.

        Se o arquivo não existir ou o mixer falhar,
        o jogo continua normalmente.
        """

        if not os.path.isfile(CAMINHO_MUSICA):
            return

        try:
            pygame.mixer.init()
            pygame.mixer.music.load(CAMINHO_MUSICA)
            pygame.mixer.music.set_volume(
                self._obter_volume_musica()
            )
            pygame.mixer.music.play(-1)

        except Exception as erro:
            print("[Main] Música indisponível:", erro)

    def _obter_volume_musica(self):
        principal = obter_valor(
            self.configuracoes,
            "volume_principal",
            100
        )

        musica = obter_valor(
            self.configuracoes,
            "volume_musica",
            100
        )

        try:
            return (
                max(0, min(100, int(principal)))
                / 100
                *
                max(0, min(100, int(musica)))
                / 100
            )
        except (ValueError, TypeError):
            return 1.0

    # ========================================================
    # CARREGADOR
    # ========================================================

    def _iniciar_carregamento(self):
        self.estado = "loading"

        try:
            modulo = importlib.import_module("core.carregador")

            classe = obter_classe(
            modulo,
            (
                "CarregadorIncremental",
                "Carregador",
                "CarregadorInicial",
                "GerenciadorCarregamento",
            )
        )

            self.carregador = criar_instancia_compativel(
                classe,
                {
                    "configuracoes": self.configuracoes,
                }
            )

            chamar_metodo(
                self.carregador,
                (
                    "iniciar",
                    "iniciar_carregamento",
                    "carregar",
                )
            )

        except Exception as erro:
            print("[Main] Carregador indisponível:", erro)

        self._iniciar_tela_loading()

    # ========================================================
    # TELA DE LOADING
    # ========================================================

    def _iniciar_tela_loading(self):
        try:
            modulo = importlib.import_module("UI.tela_loading")

            classe = obter_classe(
                modulo,
                (
                    "TelaLoading",
                    "LoadingScreen",
                )
            )

            self.tela_loading = criar_instancia_compativel(
                classe,
                {
                    "carregador": self.carregador,
                    "configuracoes": self.configuracoes,
                }
            )

            if self.tela_loading is not None:
                self._conectar_callbacks_loading()

        except Exception as erro:
            print("[Main] Erro na tela de loading:", erro)

    def _conectar_callbacks_loading(self):
        """Conecta os ícones da tela de loading ao main.py."""

        callbacks = {
            "ao_abrir_configuracoes": self.abrir_configuracoes,
            "abrir_configuracoes": self.abrir_configuracoes,
            "ao_abrir_versao": self.abrir_versao,
            "abrir_versao": self.abrir_versao,
            "ao_continuar": self.iniciar_transicao,
            "continuar": self.iniciar_transicao,
        }

        for nome, callback in callbacks.items():
            try:
                setattr(
                    self.tela_loading,
                    nome,
                    callback
                )
            except Exception:
                pass

    def _carregamento_concluido(self):
        if self.carregador is None:
            return True

        return bool(
            ler_estado(
                self.carregador,
                (
                    "concluido",
                    "concluida",
                    "finalizado",
                    "finalizada",
                    "terminado",
                    "terminada",
                ),
                False
            )
        )

    def _atualizar_loading(self, dt, eventos):
        if self.carregador is not None:
            chamar_metodo(
                self.carregador,
                ("atualizar", "update"),
                dt
            )

        if self.tela_loading is not None:
            eventos_design = self._converter_eventos_para_design(eventos)

            chamar_metodo(
                self.tela_loading,
                ("tratar_eventos",),
                eventos_design
            )

            chamar_metodo(
                self.tela_loading,
                ("atualizar",),
                dt
            )

        # Verifica se a própria tela recebeu o pedido
        # de continuar.
        solicitou = ler_estado(
            self.tela_loading,
            (
                "continuar_solicitado",
                "solicitou_continuar",
                "continuar",
            ),
            False
        )

        if solicitou and self._carregamento_concluido():
            self.iniciar_transicao()

        # Alternativa para telas sem callback de continuar.
        if self._carregamento_concluido():
            for evento in eventos:
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_x:
                        self.iniciar_transicao()

    def _desenhar_loading(self):
        if self.tela_loading is not None:
            chamar_metodo(
                self.tela_loading,
                ("desenhar",),
                self.superficie_design
            )
        else:
            self.superficie_design.fill(COR_FUNDO_STUB)

            texto = self.fonte_titulo.render(
                "Carregando VESPERA...",
                True,
                COR_TEXTO
            )

            self.superficie_design.blit(
                texto,
                texto.get_rect(
                    center=(LARGURA_DESIGN // 2, ALTURA_DESIGN // 2)
                )
            )

    # ========================================================
    # CAPTURA DO FUNDO PARA OS PAINÉIS
    # ========================================================

    def _capturar_fundo(self):
        """
        Captura o quadro atual.

        A captura fica congelada enquanto o painel está aberto.
        """

        try:
            fundo = self.superficie_design.copy()

            from UI.widgets import criar_blur

            intensidade = obter_valor(
                self.configuracoes,
                "nivel_blur",
                "Normal"
            )

            mapa_intensidade = {
                "Reduzido": 3,
                "Normal": 5,
                "Alto": 8,
            }

            valor = mapa_intensidade.get(
                intensidade,
                5
            )

            resultado = criar_blur(
                fundo,
                valor
            )

            if isinstance(resultado, pygame.Surface):
                return resultado

            return fundo

        except Exception:
            return self.superficie_design.copy()

    # ========================================================
    # CONFIGURAÇÕES
    # ========================================================

    def abrir_configuracoes(self):
        if self.tela_configuracoes is not None:
            return

        if self.janela_versao is not None:
            return

        fundo = self._capturar_fundo()

        self.tela_configuracoes = TelaConfiguracoes(
            configuracoes=self.configuracoes,
            fundo=fundo,
            ao_fechar=self._ao_fechar_configuracoes,
        )

    def _ao_fechar_configuracoes(self):
        self.tela_configuracoes = None

        salvar_configuracoes(self.configuracoes)

        self._atualizar_resolucao_interna()

        try:
            pygame.mixer.music.set_volume(
                self._obter_volume_musica()
            )
        except Exception:
            pass

    # ========================================================
    # JANELA DE VERSÃO
    # ========================================================

    def abrir_versao(self):
        if self.janela_versao is not None:
            return

        if self.tela_configuracoes is not None:
            return

        fundo = self._capturar_fundo()

        self.janela_versao = JanelaVersao(
            fundo=fundo,
            ao_fechar=self._ao_fechar_versao,
        )

    def _ao_fechar_versao(self):
        self.janela_versao = None

    # ========================================================
    # TRANSIÇÃO
    # ========================================================

    def _criar_estrelas_warp(self):
        self.estrelas_warp = []

        for _ in range(150):
            self.estrelas_warp.append({
                "x": random.uniform(0, LARGURA_DESIGN),
                "y": random.uniform(0, ALTURA_DESIGN),
                "velocidade": random.uniform(250, 950),
                "comprimento": random.uniform(8, 50),
            })

    def iniciar_transicao(self):
        if self.estado != "loading":
            return

        if not self._carregamento_concluido():
            return

        self.estado = "transicao"
        self.tempo_transicao = 0

    def _atualizar_transicao(self, dt):
        self.tempo_transicao += dt

        for estrela in self.estrelas_warp:
            estrela["x"] += estrela["velocidade"] * dt

            if estrela["x"] > LARGURA_DESIGN:
                estrela["x"] = 0
                estrela["y"] = random.uniform(
                    0,
                    ALTURA_DESIGN
                )

        if self.tempo_transicao >= TEMPO_TRANSICAO:
            self.estado = "segunda_loading"

    def _desenhar_transicao(self):
        progresso = min(
            1,
            self.tempo_transicao / TEMPO_TRANSICAO
        )

        self.superficie_design.fill((10, 13, 30))

        # Estrelas se alongam para simular o salto.
        for estrela in self.estrelas_warp:
            comprimento = (
                estrela["comprimento"]
                * (1 + progresso * 12)
            )

            x = estrela["x"]
            y = estrela["y"]

            pygame.draw.line(
                self.superficie_design,
                (220, 215, 200),
                (x, y),
                (x - comprimento, y),
                2
            )

        # Fade final.
        if progresso > 0.65:
            fade = (
                (progresso - 0.65) / 0.35
            )

            camada = pygame.Surface(
                (LARGURA_DESIGN, ALTURA_DESIGN),
                pygame.SRCALPHA
            )

            camada.fill((
                0,
                0,
                0,
                int(255 * fade)
            ))

            self.superficie_design.blit(
                camada,
                (0, 0)
            )

    # ========================================================
    # SEGUNDA TELA DE LOADING
    # ========================================================

    def _desenhar_segunda_loading(self):
        self.superficie_design.fill(COR_FUNDO_STUB)

        titulo = self.fonte_titulo.render(
            "Segunda tela de loading (a especificar)",
            True,
            COR_TEXTO
        )

        subtitulo = self.fonte_normal.render(
            "TODO: aguardando o design desta tela.",
            True,
            COR_DESTAQUE
        )

        self.superficie_design.blit(
            titulo,
            titulo.get_rect(
                center=(
                    LARGURA_DESIGN // 2,
                    ALTURA_DESIGN // 2 - 25
                )
            )
        )

        self.superficie_design.blit(
            subtitulo,
            subtitulo.get_rect(
                center=(
                    LARGURA_DESIGN // 2,
                    ALTURA_DESIGN // 2 + 30
                )
            )
        )

    # ========================================================
    # EVENTOS GERAIS
    # ========================================================

    def tratar_eventos(self, eventos):
        for evento in eventos:

            if evento.type == pygame.QUIT:
                self.encerrar()

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_F11:
                    self.alternar_tela_cheia()

                if (
                    evento.key == pygame.K_ESCAPE
                    and MODO_DESENVOLVEDOR
                    and self.tela_configuracoes is None
                    and self.janela_versao is None
                    and self.estado in (
                        "loading",
                        "segunda_loading",
                    )
                ):
                    self.encerrar()

        # Converte as posições do mouse para o espaço 1920x1080.
        eventos_interface = self._converter_eventos_para_design(eventos)

        # Painéis recebem os eventos convertidos.
        if self.tela_configuracoes is not None:
            self.tela_configuracoes.tratar_eventos(eventos_interface)
            return

        if self.janela_versao is not None:
            self.janela_versao.tratar_eventos(eventos_interface)
            return

        if self.estado == "loading" and self.tela_loading is not None:
            chamar_metodo(
                self.tela_loading,
                ("tratar_eventos",),
                eventos_interface
    )

    # ========================================================
    # TELA CHEIA
    # ========================================================

    def alternar_tela_cheia(self):
        self.tela_cheia = not self.tela_cheia

        if self.tela_cheia:
            self.tela = pygame.display.set_mode(
                (0, 0),
                pygame.FULLSCREEN
            )
        else:
            self.tela = pygame.display.set_mode(
                (1280, 720),
                pygame.RESIZABLE
            )

    # ========================================================
    # ATUALIZAÇÃO
    # ========================================================

    def atualizar(self, dt):

        if self.tela_configuracoes is not None:
            self.tela_configuracoes.atualizar(dt)

            if self.tela_configuracoes.finalizada:
                self._ao_fechar_configuracoes()

            return

        if self.janela_versao is not None:
            self.janela_versao.atualizar(dt)

            if self.janela_versao.finalizada:
                self._ao_fechar_versao()

            return

        if self.estado == "transicao":
            self._atualizar_transicao(dt)
            
        if self.estado == "loading":
            if self.tela_loading is not None:
                chamar_metodo(
                    self.tela_loading,
                    ("atualizar",),
                    dt
                )

    # ========================================================
    # DESENHO
    # ========================================================

    def desenhar(self):
        if self.estado == "loading":
            self._desenhar_loading()

        elif self.estado == "transicao":
            self._desenhar_transicao()

        elif self.estado == "segunda_loading":
            self._desenhar_segunda_loading()

        # Desenha os painéis sobre o loading congelado.
        if self.tela_configuracoes is not None:
            self.tela_configuracoes.desenhar(
                self.superficie_design
            )

        elif self.janela_versao is not None:
            self.janela_versao.desenhar(
                self.superficie_design
            )

        # Redimensionamento proporcional para caber na tela.
        largura_tela, altura_tela = self.tela.get_size()

        escala = min(
            largura_tela / LARGURA_DESIGN,
            altura_tela / ALTURA_DESIGN
        )

        novo_tamanho = (
            int(LARGURA_DESIGN * escala),
            int(ALTURA_DESIGN * escala)
        )

        imagem = pygame.transform.smoothscale(
            self.superficie_design,
            novo_tamanho
        )

        self.tela.fill((0, 0, 0))

        posicao = imagem.get_rect(
            center=self.tela.get_rect().center
        )

        self.tela.blit(imagem, posicao)

        pygame.display.flip()

    # ========================================================
    # ENCERRAMENTO
    # ========================================================

    def encerrar(self):
        salvar_configuracoes(self.configuracoes)

        self.executando = False

    # ========================================================
    # LOOP PRINCIPAL
    # ========================================================

    def executar(self):

        while self.executando:

            fps = self._obter_fps()

            # clock.tick limita o FPS e fornece o tempo
            # entre quadros em milissegundos.
            dt = self.clock.tick(fps) / 1000.0

            eventos = pygame.event.get()

            self.tratar_eventos(eventos)

            if not self.executando:
                break

            self.atualizar(dt)

            self.desenhar()
            
        
    def _restaurar_janela_principal(self):
        """Restaura a janela principal depois do splash."""

        if not pygame.display.get_init():
            pygame.display.init()

        self.tela = pygame.display.set_mode(
            self.tamanho_monitor,
            pygame.FULLSCREEN
        )

        pygame.display.set_caption(NOME_JOGO)

        self._atualizar_resolucao_interna()
        
    def _converter_eventos_para_design(self, eventos):
        largura_tela, altura_tela = self.tela.get_size()

        escala = min(
            largura_tela / LARGURA_DESIGN,
            altura_tela / ALTURA_DESIGN
        )

        largura_render = LARGURA_DESIGN * escala
        altura_render = ALTURA_DESIGN * escala

        deslocamento_x = (largura_tela - largura_render) / 2
        deslocamento_y = (altura_tela - altura_render) / 2

        eventos_convertidos = []

        for evento in eventos:
            if evento.type in (
                pygame.MOUSEBUTTONDOWN,
                pygame.MOUSEBUTTONUP,
                pygame.MOUSEMOTION
            ):
                dados = evento.dict.copy()

                x, y = evento.pos

                dados["pos"] = (
                    int((x - deslocamento_x) / escala),
                    int((y - deslocamento_y) / escala)
                )

                evento = pygame.event.Event(
                    evento.type,
                    dados
                )

            eventos_convertidos.append(evento)

        return eventos_convertidos


# ============================================================
# INICIALIZAÇÃO
# ============================================================

if __name__ == "__main__":
    jogo = Jogo()
    jogo.executar()
