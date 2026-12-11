
# UI/splash.py
# Janela inicial do VESPERA: Astrum Express.

import os
import sys
import time
import ctypes
import pygame

from UI.widgets import limitar
from core.sprites import carregar_sprite


# ============================================================
# CONSTANTES
# ============================================================

LARGURA_MAXIMA_LOGO = 700
ALTURA_MAXIMA_LOGO = 400

TEMPO_FADE_ENTRADA = 0.8
TEMPO_EXIBICAO = 1.8
TEMPO_FADE_SAIDA = 0.8

COR_CHAVE = (255, 0, 255)
COR_FUNDO_ALTERNATIVO = (12, 15, 30)

TITULO_JANELA = "VESPERA: Astrum Express"


# ============================================================
# TRANSPARÊNCIA NO WINDOWS
# ============================================================

def configurar_transparencia_windows(cor_chave):
    """
    Ativa transparência por cor-chave na janela do Pygame.

    Retorna uma função que permite alterar o alfa da janela.
    Se o processo não estiver no Windows, ou algo falhar,
    retorna None.
    """
    if sys.platform != "win32":
        return None

    try:
        user32 = ctypes.WinDLL("user32", use_last_error=True)

        # Obtém o identificador da janela criada pelo Pygame.
        informacoes = pygame.display.get_wm_info()
        hwnd = informacoes.get("window")

        if not hwnd:
            return None

        HWND = ctypes.c_void_p
        DWORD = ctypes.c_ulong
        BYTE = ctypes.c_ubyte
        BOOL = ctypes.c_int

        # SetWindowLongPtrW é a versão correta para Windows 64 bits.
        if ctypes.sizeof(ctypes.c_void_p) == 8:
            set_window_long = user32.SetWindowLongPtrW
        else:
            set_window_long = user32.SetWindowLongW

        set_window_long.argtypes = [HWND, ctypes.c_int, ctypes.c_ssize_t]
        set_window_long.restype = ctypes.c_ssize_t

        set_layered = user32.SetLayeredWindowAttributes
        set_layered.argtypes = [HWND, DWORD, BYTE, DWORD]
        set_layered.restype = BOOL

        set_pos = user32.SetWindowPos
        set_pos.argtypes = [
            HWND,
            HWND,
            ctypes.c_int,
            ctypes.c_int,
            ctypes.c_int,
            ctypes.c_int,
            UINT := ctypes.c_uint
        ]
        set_pos.restype = BOOL

        GWL_EXSTYLE = -20
        WS_EX_LAYERED = 0x00080000

        LWA_COLORKEY = 0x00000001
        LWA_ALPHA = 0x00000002

        estilo_atual = user32.GetWindowLongPtrW(
            HWND(hwnd),
            GWL_EXSTYLE
        )

        set_window_long(
            HWND(hwnd),
            GWL_EXSTYLE,
            estilo_atual | WS_EX_LAYERED
        )

        valor_cor = (
            cor_chave[0]
            | (cor_chave[1] << 8)
            | (cor_chave[2] << 16)
        )

        # Aplica a cor-chave. A cor escolhida fica transparente.
        sucesso = set_layered(
            HWND(hwnd),
            DWORD(valor_cor),
            BYTE(255),
            DWORD(LWA_COLORKEY | LWA_ALPHA)
        )

        if not sucesso:
            return None

        def alterar_alpha(alpha):
            alpha = int(limitar(alpha, 0, 255))

            set_layered(
                HWND(hwnd),
                DWORD(valor_cor),
                BYTE(alpha),
                DWORD(LWA_COLORKEY | LWA_ALPHA)
            )

        return alterar_alpha

    except Exception as erro:
        print(f"[Splash] Não foi possível ativar transparência: {erro}")
        return None


# ============================================================
# PREPARAÇÃO DA LOGO
# ============================================================

def preparar_logo():
    """Carrega a logo e mantém sua proporção original."""
    logo = carregar_sprite(
        "logo_empresa",
        (LARGURA_MAXIMA_LOGO, ALTURA_MAXIMA_LOGO)
    )

    largura, altura = logo.get_size()

    if largura <= 0 or altura <= 0:
        return logo

    escala = min(
        LARGURA_MAXIMA_LOGO / largura,
        ALTURA_MAXIMA_LOGO / altura,
        1.0
    )

    novo_tamanho = (
        max(1, int(largura * escala)),
        max(1, int(altura * escala))
    )

    return pygame.transform.smoothscale(
        logo,
        novo_tamanho
    )


def criar_logo_com_chave_de_cor(logo):
    """
    Converte os pixels visíveis da logo para uma superfície
    com fundo de cor-chave.

    A máscara evita misturar a cor-chave com as bordas da logo.
    """
    resultado = pygame.Surface(
        logo.get_size(),
        pygame.SRCALPHA
    )

    resultado.fill((*COR_CHAVE, 255))

    # A máscara identifica quais pixels da logo são visíveis.
    mascara = pygame.mask.from_surface(logo)

    # A superfície é preenchida apenas nas regiões da máscara.
    logo_opaca = mascara.to_surface(
        setcolor=(255, 255, 255, 255),
        unsetcolor=(*COR_CHAVE, 255)
    )

    # Preserva as cores originais nos pixels que pertencem à máscara.
    resultado.blit(logo, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    resultado.blit(logo_opaca, (0, 0))

    # Reaplica a logo original para recuperar suas cores.
    resultado.blit(logo, (0, 0))

    return resultado


# ============================================================
# SPLASH
# ============================================================

class Splash:
    def __init__(self):
        self.relogio = pygame.time.Clock()
        self.rodando = True

        self.janela = None
        self.logo = None
        self.alterar_alpha_windows = None
        self.transparencia_ativa = False

        self.tempo = 0.0
        self.duracao_total = (
            TEMPO_FADE_ENTRADA
            + TEMPO_EXIBICAO
            + TEMPO_FADE_SAIDA
        )

    def abrir(self):
        """Cria a janela inicial."""
        pygame.display.init()
        pygame.font.init()

        self.logo = preparar_logo()

        largura = self.logo.get_width() + 40
        altura = self.logo.get_height() + 40

        largura = max(1, largura)
        altura = max(1, altura)

        try:
            self.janela = pygame.display.set_mode(
                (largura, altura),
                pygame.NOFRAME
            )

            pygame.display.set_caption(TITULO_JANELA)

            self.alterar_alpha_windows = configurar_transparencia_windows(
                COR_CHAVE
            )

            self.transparencia_ativa = (
                self.alterar_alpha_windows is not None
            )

            if self.transparencia_ativa:
                self.janela.fill(COR_CHAVE)
            else:
                self.janela.fill(COR_FUNDO_ALTERNATIVO)

            # Centraliza a janela no monitor.
            if sys.platform == "win32":
                self._centralizar_janela_windows(largura, altura)

            return True

        except Exception as erro:
            print(f"[Splash] Erro ao abrir janela: {erro}")
            return False

    def _centralizar_janela_windows(self, largura, altura):
        """Centraliza a janela no Windows usando a API nativa."""
        try:
            user32 = ctypes.WinDLL("user32", use_last_error=True)
            hwnd = pygame.display.get_wm_info().get("window")

            if not hwnd:
                return

            user32.GetSystemMetrics.argtypes = [ctypes.c_int]
            user32.GetSystemMetrics.restype = ctypes.c_int

            largura_tela = user32.GetSystemMetrics(0)
            altura_tela = user32.GetSystemMetrics(1)

            x = (largura_tela - largura) // 2
            y = (altura_tela - altura) // 2

            user32.SetWindowPos.argtypes = [
                ctypes.c_void_p,
                ctypes.c_void_p,
                ctypes.c_int,
                ctypes.c_int,
                ctypes.c_int,
                ctypes.c_int,
                ctypes.c_uint
            ]

            user32.SetWindowPos(
                ctypes.c_void_p(hwnd),
                None,
                x,
                y,
                largura,
                altura,
                0x0004
            )

        except Exception as erro:
            print(f"[Splash] Centralização não disponível: {erro}")

    def tratar_eventos(self):
        """Qualquer tecla ou clique pula o splash."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando = False

            elif evento.type in (
                pygame.KEYDOWN,
                pygame.MOUSEBUTTONDOWN
            ):
                self.rodando = False

    def calcular_alpha(self):
        """Calcula a transparência de acordo com o tempo."""
        if self.tempo < TEMPO_FADE_ENTRADA:
            progresso = self.tempo / TEMPO_FADE_ENTRADA
            return int(255 * progresso)

        inicio_fade_saida = (
            TEMPO_FADE_ENTRADA + TEMPO_EXIBICAO
        )

        if self.tempo < inicio_fade_saida:
            return 255

        progresso = (
            self.tempo - inicio_fade_saida
        ) / TEMPO_FADE_SAIDA

        return int(255 * (1.0 - limitar(progresso, 0, 1)))

    def desenhar(self):
        if self.transparencia_ativa:
            self.janela.fill(COR_CHAVE)
        else:
            self.janela.fill(COR_FUNDO_ALTERNATIVO)

        retangulo = self.logo.get_rect(
            center=self.janela.get_rect().center
        )

        self.janela.blit(self.logo, retangulo)

        alpha = self.calcular_alpha()

        if self.transparencia_ativa:
            # O Windows controla o alfa da janela inteira.
            self.alterar_alpha_windows(alpha)
        else:
            # Alternativa: desenha uma camada escura transparente.
            camada = pygame.Surface(
                self.janela.get_size(),
                pygame.SRCALPHA
            )

            camada.fill((0, 0, 0, 255 - alpha))
            self.janela.blit(camada, (0, 0))

        pygame.display.flip()

    def executar(self):
        """Executa o ciclo completo do splash."""
        if not self.abrir():
            return

        try:
            while self.rodando and self.tempo < self.duracao_total:
                dt = self.relogio.tick(60) / 1000.0

                self.tratar_eventos()
                self.tempo += dt
                self.desenhar()

        except Exception as erro:
            print(f"[Splash] Erro durante execução: {erro}")

        finally:
            # Não desligue o display global do Pygame.
            # O main.py será responsável por restaurar a janela principal.
            pass


def executar_splash():
    """Função simples para chamar o splash."""
    try:
        splash = Splash()
        splash.executar()
    except Exception as erro:
        print(f"[Splash] Falha ignorada: {erro}")

