
# ============================================================
# VESPERA: ASTRUM EXPRESS
# core/sprites.py
# ============================================================

import os
import pygame


# ============================================================
# CAMINHOS
# ============================================================

PASTA_SPRITES = os.path.join(
    "Assets",
    "Sprites"
)


# ============================================================
# DICIONÁRIO CENTRAL DE SPRITES
# ============================================================

SPRITES = {

    "logo_empresa":
        os.path.join(PASTA_SPRITES, "Geral", "Logo.png"),

    "trem":
        os.path.join(PASTA_SPRITES, "Loading Screen", "Astra Transit.png"),

    "icone_versao":
        os.path.join(PASTA_SPRITES, "Loading Screen", "Ícone · versão.png"),

    "icone_configuracoes":
        os.path.join(PASTA_SPRITES, "Loading Screen", "config_icon.png"),

    "icone_github":
        os.path.join(PASTA_SPRITES, "Loading Screen", "Ícone · github.png"),

    "icone_fechar":
        os.path.join(PASTA_SPRITES, "Configurations Screen", "Ícone · fechar.png"),

    "icone_audio":
        os.path.join(PASTA_SPRITES, "Configurations Screen", "Ícone · áudio.png"),

    "icone_grafico":
        os.path.join(PASTA_SPRITES, "Configurations Screen", "Ícone · gráfico.png"),

    "icone_notificacoes":
        os.path.join(PASTA_SPRITES, "Configurations Screen", "Ícone · notificações.png"),

    "icone_conta":
        os.path.join(PASTA_SPRITES, "Configurations Screen", "Ícone · conta.png"),

    "icone_detalhes":
        os.path.join(PASTA_SPRITES, "Configurations Screen", "Ícone · detalhes.png")
}


# ============================================================
# CORES DOS PLACEHOLDERS
# ============================================================

COR_PLACEHOLDER = (75, 76, 110)
COR_TEXTO_PLACEHOLDER = (255, 255, 255)


# ============================================================
# FONTE
# ============================================================

def obter_fonte(tamanho):

    return pygame.font.SysFont(
        "arial",
        tamanho,
        bold=True
    )


# ============================================================
# GERAR PLACEHOLDER
# ============================================================

def gerar_placeholder(chave, tamanho):

    largura, altura = tamanho

    superficie = pygame.Surface(
        (largura, altura),
        pygame.SRCALPHA
    )

    superficie.fill((0, 0, 0, 0))

    # Fundo colorido.
    pygame.draw.rect(
        superficie,
        COR_PLACEHOLDER,
        (0, 0, largura, altura),
        border_radius=12
    )

    # Contorno.
    pygame.draw.rect(
        superficie,
        (190, 180, 220),
        (0, 0, largura, altura),
        width=2,
        border_radius=12
    )

    # Nome da chave.
    fonte = obter_fonte(
        max(12, min(24, altura // 5))
    )

    texto = fonte.render(
        chave,
        True,
        COR_TEXTO_PLACEHOLDER
    )

    texto_rect = texto.get_rect(
        center=(largura // 2, altura // 2)
    )

    # Evita que o texto ultrapasse o placeholder.
    if texto_rect.width > largura - 12:

        texto = pygame.transform.smoothscale(
            texto,
            (
                largura - 12,
                texto.get_height()
            )
        )

        texto_rect = texto.get_rect(
            center=(largura // 2, altura // 2)
        )

    superficie.blit(texto, texto_rect)

    return superficie


# ============================================================
# CARREGAR SPRITE
# ============================================================

def carregar_sprite(
    chave,
    tamanho_padrao=(128, 128),
    converter=True
):

    caminho = SPRITES.get(chave)

    if caminho is None:

        print(
            f"[SPRITES] Chave desconhecida: {chave}"
        )

        return gerar_placeholder(
            chave,
            tamanho_padrao
        )

    # Tenta carregar o arquivo PNG.
    if os.path.exists(caminho):

        try:

            imagem = pygame.image.load(caminho)

            if converter:

                imagem = imagem.convert_alpha()

            return pygame.transform.smoothscale(
                imagem,
                tamanho_padrao
            )

        except Exception as erro:

            print(
                f"[SPRITES] Erro ao carregar {chave}:",
                erro
            )

    # Se não existir, cria placeholder.
    return gerar_placeholder(
        chave,
        tamanho_padrao
    )


# ============================================================
# CARREGAR TODOS OS SPRITES
# ============================================================

def carregar_todos_sprites():

    sprites_carregados = {}

    tamanhos = {

        "logo_empresa": (700, 400),
        "trem": (1500, 450),

        "icone_versao": (64, 64),
        "icone_configuracoes": (64, 64),
        "icone_github": (64, 64),

        "icone_fechar": (48, 48),

        "icone_audio": (48, 48),
        "icone_grafico": (48, 48),
        "icone_notificacoes": (48, 48),
        "icone_conta": (48, 48),
        "icone_detalhes": (48, 48)
    }

    for chave in SPRITES:

        tamanho = tamanhos.get(
            chave,
            (128, 128)
        )

        sprites_carregados[chave] = carregar_sprite(
            chave,
            tamanho
        )

    return sprites_carregados
