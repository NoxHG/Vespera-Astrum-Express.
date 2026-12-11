
# UI/tela_loading.py
# Cena principal de carregamento do VESPERA: Astrum Express.

import math
import os
import random
import webbrowser
import pygame

from pathlib import Path

from core.sprites import carregar_sprite, SPRITES
from core.versao import VERSAO, URL_GITHUB
from UI.widgets import (
    criar_fonte,
    desenhar_texto,
    limitar,
    interpolar,
    ease_out_cubic
)


# ============================================================
# CONSTANTES GERAIS
# ============================================================

LARGURA_DESIGN = 1920
ALTURA_DESIGN = 1080

FPS_ANIMACAO = 60

# Paleta do projeto.
CREME = (234, 223, 203)
DOURADO = (184, 149, 106)
CINZA_LILAS = (142, 138, 158)
AZUL_MARINHO = (31, 42, 74)
AZUL_NOITE = (14, 19, 48)
ROXO_NEBULOSA = (58, 46, 107)
LUZ_JANELA = (255, 201, 138)

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)

# Interface.
COR_TRILHO_BARRA = (15, 19, 37, 190)
COR_PREENCHIMENTO_BARRA = (234, 223, 203)
COR_PAINEL_CONTINUAR = (0, 0, 0, 175)

MARGEM_INTERFACE = 90

LARGURA_BARRA = 1740
ALTURA_BARRA = 7

# Por padrão, a porcentagem exibida representa a fase atual.
PORCENTAGEM_POR_FASE = True

# Controle: os números podem ser ajustados conforme o controle.
BOTAO_X_XBOX = 2
BOTAO_X_PLAYSTATION = 0

# Animações.
VELOCIDADE_TREM_VERTICAL = 0.45
AMPLITUDE_TREM_VERTICAL = 7.0

VELOCIDADE_PARTICULAS = 150.0
QUANTIDADE_PARTICULAS = 180

VELOCIDADE_ESTRELAS = (5.0, 12.0, 22.0)
QUANTIDADE_ESTRELAS = (150, 110, 70)

TEMPO_MINIMO_ESTRELA_CADENTE = 3.0
TEMPO_MAXIMO_ESTRELA_CADENTE = 8.0


# ============================================================
# FUNÇÕES AUXILIARES
# ============================================================

def desenhar_gradiente(superficie, cor_superior, cor_inferior):
    """Desenha um gradiente vertical uma única vez."""
    largura, altura = superficie.get_size()

    for y in range(altura):
        proporcao = y / max(1, altura - 1)

        cor = (
            int(interpolar(cor_superior[0], cor_inferior[0], proporcao)),
            int(interpolar(cor_superior[1], cor_inferior[1], proporcao)),
            int(interpolar(cor_superior[2], cor_inferior[2], proporcao))
        )

        pygame.draw.line(
            superficie,
            cor,
            (0, y),
            (largura, y)
        )


def desenhar_nebulosa(superficie, centro, raio, cor, opacidade=18):
    """
    Desenha uma mancha de nebulosa com círculos transparentes.

    Isso é feito somente na criação do fundo, não em todos os quadros.
    """
    camada = pygame.Surface(
        superficie.get_size(),
        pygame.SRCALPHA
    )

    x, y = centro

    # Círculos grandes e transparentes criam uma aparência suave.
    passos = 22

    for indice in range(passos, 0, -1):
        proporcao = indice / passos
        raio_atual = max(1, int(raio * proporcao))

        alpha = int(
            opacidade * (1.0 - proporcao) ** 2
            + opacidade * 0.12
        )

        pygame.draw.circle(
            camada,
            (*cor, limitar(alpha, 0, 255)),
            (x, y),
            raio_atual
        )

    superficie.blit(camada, (0, 0))


def criar_superficie_transparente(tamanho):
    """Cria uma superfície preparada para receber transparência."""
    return pygame.Surface(tamanho, pygame.SRCALPHA)


# ============================================================
# ESTRELAS
# ============================================================

class Estrela:
    def __init__(self, largura, altura, camada, gerador):
        self.largura = largura
        self.altura = altura
        self.camada = camada

        self.x = gerador.uniform(0, largura)
        self.y = gerador.uniform(0, altura)

        self.tamanho = gerador.choice([1, 1, 1, 2, 2, 3])
        self.brilho_base = gerador.randint(90, 230)

        self.fase = gerador.uniform(0, math.tau)
        self.velocidade_piscada = gerador.uniform(0.5, 2.0)

        self.velocidade_vertical = gerador.uniform(-1.0, 1.0)

    def atualizar(self, dt):
        velocidade = VELOCIDADE_ESTRELAS[self.camada]

        # O movimento horizontal cria a sensação de profundidade.
        self.x -= velocidade * dt
        self.y += self.velocidade_vertical * dt

        self.fase += dt * self.velocidade_piscada

        if self.x < -5:
            self.x = self.largura + 5
            self.y = random.uniform(0, self.altura)

        if self.y < 0:
            self.y = self.altura

        elif self.y > self.altura:
            self.y = 0

    def desenhar(self, superficie, bloom=True):
        pulsacao = (
            0.68
            + 0.32 * math.sin(self.fase)
        )

        brilho = int(self.brilho_base * pulsacao)

        cor = (
            brilho,
            brilho,
            min(255, brilho + 12)
        )

        posicao = (int(self.x), int(self.y))

        pygame.draw.circle(
            superficie,
            cor,
            posicao,
            self.tamanho
        )

        # Estrelas maiores recebem um pequeno brilho em cruz.
        if bloom and self.tamanho >= 3:
            tamanho_cruz = 8

            pygame.draw.line(
                superficie,
                (145, 153, 205),
                (posicao[0] - tamanho_cruz, posicao[1]),
                (posicao[0] + tamanho_cruz, posicao[1]),
                1
            )

            pygame.draw.line(
                superficie,
                (145, 153, 205),
                (posicao[0], posicao[1] - tamanho_cruz),
                (posicao[0], posicao[1] + tamanho_cruz),
                1
            )


# ============================================================
# ESTRELA CADENTE
# ============================================================

class EstrelaCadente:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

        self.ativa = False
        self.x = 0.0
        self.y = 0.0

        self.velocidade_x = 0.0
        self.velocidade_y = 0.0

        self.tempo_vida = 0.0
        self.duracao = 0.8

    def iniciar(self):
        self.x = random.uniform(
            self.largura * 0.35,
            self.largura
        )

        self.y = random.uniform(
            0,
            self.altura * 0.55
        )

        self.velocidade_x = random.uniform(-900, -550)
        self.velocidade_y = random.uniform(300, 650)

        self.tempo_vida = 0.0
        self.duracao = random.uniform(0.45, 0.85)
        self.ativa = True

    def atualizar(self, dt):
        if not self.ativa:
            return

        self.tempo_vida += dt

        self.x += self.velocidade_x * dt
        self.y += self.velocidade_y * dt

        if self.tempo_vida >= self.duracao:
            self.ativa = False

    def desenhar(self, superficie):
        if not self.ativa:
            return

        progresso = self.tempo_vida / max(0.001, self.duracao)
        alpha = int(255 * (1 - progresso))

        comprimento = 90

        inicio = (
            int(self.x),
            int(self.y)
        )

        fim = (
            int(self.x - comprimento),
            int(self.y - comprimento * 0.48)
        )

        camada = pygame.Surface(
            superficie.get_size(),
            pygame.SRCALPHA
        )

        pygame.draw.line(
            camada,
            (255, 235, 205, alpha),
            inicio,
            fim,
            3
        )

        superficie.blit(camada, (0, 0))


# ============================================================
# PARTÍCULAS DOURADAS
# ============================================================

class ParticulaDourada:
    def __init__(self, largura, altura, gerador):
        self.largura = largura
        self.altura = altura
        self.gerador = gerador

        self.reiniciar(
            gerador.uniform(0, largura),
            gerador.uniform(0, altura)
        )

    def reiniciar(self, x=None, y=None):
        self.x = (
            self.gerador.uniform(0, self.largura)
            if x is None else x
        )

        self.y = (
            self.gerador.uniform(640, 820)
            if y is None else y
        )

        self.velocidade = self.gerador.uniform(
            VELOCIDADE_PARTICULAS * 0.45,
            VELOCIDADE_PARTICULAS * 1.7
        )

        self.tamanho = self.gerador.choice([1, 1, 2, 2, 3])
        self.fase = self.gerador.uniform(0, math.tau)

    def atualizar(self, dt):
        # As partículas fluem para trás, criando sensação de movimento.
        self.x -= self.velocidade * dt
        self.y += math.sin(self.fase) * 5 * dt

        self.fase += dt * 2.0

        if self.x < -10:
            self.reiniciar(
                self.largura + random.uniform(0, 80),
                random.uniform(650, 825)
            )

    def desenhar(self, superficie):
        brilho = 0.65 + 0.35 * math.sin(self.fase)
        intensidade = int(180 * brilho)

        cor = (
            intensidade,
            int(intensidade * 0.78),
            int(intensidade * 0.43)
        )

        pygame.draw.circle(
            superficie,
            cor,
            (int(self.x), int(self.y)),
            self.tamanho
        )


# ============================================================
# PLANETA
# ============================================================

def criar_planeta():
    """
    Cria um planeta grande com atmosfera.

    A superfície é gerada uma única vez e depois reutilizada.
    """
    tamanho = 850
    centro = tamanho // 2

    planeta = criar_superficie_transparente((tamanho, tamanho))

    # Atmosfera externa.
    for raio in range(390, 350, -2):
        alpha = int((390 - raio) * 1.3)

        pygame.draw.circle(
            planeta,
            (100, 111, 205, limitar(alpha, 0, 60)),
            (centro, centro),
            raio,
            width=3
        )

    # Corpo do planeta.
    pygame.draw.circle(
        planeta,
        (49, 48, 105),
        (centro, centro),
        350
    )

    # Faixas decorativas sutis.
    pygame.draw.arc(
        planeta,
        (95, 91, 157),
        (centro - 340, centro - 270, 680, 540),
        math.radians(195),
        math.radians(345),
        12
    )

    pygame.draw.arc(
        planeta,
        (30, 40, 85),
        (centro - 340, centro - 120, 680, 400),
        math.radians(190),
        math.radians(340),
        18
    )

    # Sombreamento na parte inferior direita.
    sombra = criar_superficie_transparente((tamanho, tamanho))

    pygame.draw.ellipse(
        sombra,
        (3, 5, 22, 105),
        (centro - 40, centro - 15, 450, 480)
    )

    planeta.blit(sombra, (0, 0))

    # Luz na borda superior esquerda.
    pygame.draw.arc(
        planeta,
        (130, 139, 218),
        (centro - 355, centro - 355, 710, 710),
        math.radians(195),
        math.radians(285),
        7
    )

    return planeta


# ============================================================
# TREM ASTRA TRANSIT
# ============================================================

def desenhar_trem_placeholder():
    """
    Desenha um trem futurista de lado.

    Não desenha trilhos: o trem flutua e deixa uma trilha
    de partículas douradas abaixo dele.
    """
    largura = 1450
    altura = 410

    trem = criar_superficie_transparente((largura, altura))

    # Sombra suave sob o trem.
    sombra = criar_superficie_transparente((largura, altura))

    pygame.draw.ellipse(
        sombra,
        (0, 0, 0, 75),
        (120, 285, 1190, 75)
    )

    trem.blit(sombra, (0, 0))

    # Parte inferior e estrutura principal.
    pygame.draw.polygon(
        trem,
        AZUL_MARINHO,
        [
            (75, 235),
            (1250, 235),
            (1350, 260),
            (1280, 300),
            (160, 300),
            (85, 270)
        ]
    )

    # Vagões traseiros.
    limites_vagoes = [
        (100, 130, 240),
        (345, 120, 240),
        (590, 120, 240),
        (835, 120, 230)
    ]

    for x, y, comprimento in limites_vagoes:
        pygame.draw.polygon(
            trem,
            CREME,
            [
                (x, y + 80),
                (x + 24, y + 28),
                (x + comprimento - 25, y + 28),
                (x + comprimento, y + 80),
                (x + comprimento - 12, y + 165),
                (x + 20, y + 165)
            ]
        )

        # Faixa azul-marinho.
        pygame.draw.polygon(
            trem,
            AZUL_MARINHO,
            [
                (x + 10, y + 112),
                (x + comprimento - 10, y + 112),
                (x + comprimento - 16, y + 137),
                (x + 15, y + 137)
            ]
        )

        # Filete dourado.
        pygame.draw.line(
            trem,
            DOURADO,
            (x + 18, y + 145),
            (x + comprimento - 20, y + 145),
            3
        )

        # Janelas quentes.
        for janela_x in range(x + 38, x + comprimento - 25, 45):
            pygame.draw.rect(
                trem,
                LUZ_JANELA,
                (janela_x, y + 54, 29, 34),
                border_radius=5
            )

            pygame.draw.rect(
                trem,
                (255, 230, 185),
                (janela_x + 3, y + 57, 7, 28),
                border_radius=2
            )

    # Locomotiva dianteira.
    pygame.draw.polygon(
        trem,
        CREME,
        [
            (1050, 215),
            (1080, 120),
            (1140, 70),
            (1270, 65),
            (1360, 125),
            (1405, 205),
            (1380, 250),
            (1090, 250)
        ]
    )

    # Nariz azul-marinho.
    pygame.draw.polygon(
        trem,
        AZUL_MARINHO,
        [
            (1280, 225),
            (1405, 205),
            (1380, 250),
            (1320, 280),
            (1100, 280),
            (1090, 250)
        ]
    )

    # Faixa dourada na frente.
    pygame.draw.line(
        trem,
        DOURADO,
        (1095, 230),
        (1390, 211),
        5
    )

    # Janelas da cabine.
    pygame.draw.polygon(
        trem,
        (255, 202, 139),
        [
            (1155, 96),
            (1265, 90),
            (1330, 142),
            (1165, 145)
        ]
    )

    pygame.draw.line(
        trem,
        (255, 231, 193),
        (1170, 105),
        (1280, 103),
        4
    )

    # Farol frontal.
    pygame.draw.circle(
        trem,
        (255, 230, 180),
        (1390, 203),
        13
    )

    pygame.draw.circle(
        trem,
        (255, 185, 90),
        (1390, 203),
        7
    )

    # Emblema inspirado em rosa dos ventos.
    centro_emblema = (1215, 185)

    pygame.draw.circle(
        trem,
        DOURADO,
        centro_emblema,
        24,
        3
    )

    pygame.draw.polygon(
        trem,
        DOURADO,
        [
            (1215, 157),
            (1222, 183),
            (1215, 213),
            (1208, 183)
        ]
    )

    pygame.draw.polygon(
        trem,
        CREME,
        [
            (1188, 185),
            (1215, 178),
            (1242, 185),
            (1215, 192)
        ]
    )

    # Pequenos detalhes nas laterais.
    for x in (180, 420, 660, 900):
        pygame.draw.circle(
            trem,
            DOURADO,
            (x, 273),
            5
        )

    return trem


def carregar_trem():
    """
    Carrega o PNG se ele existir.

    Se não existir, desenha o placeholder vetorial.
    """
    caminho = SPRITES.get("trem")

    if caminho and Path(caminho).is_file():
        try:
            imagem = pygame.image.load(str(caminho)).convert_alpha()

            return pygame.transform.smoothscale(
                imagem,
                (1450, 410)
            )

        except Exception as erro:
            print(f"[Loading] Falha ao carregar trem: {erro}")

    return desenhar_trem_placeholder()


# ============================================================
# TELA DE LOADING
# ============================================================

class TelaLoading:
    def __init__(
        self,
        carregador=None,
        configuracoes=None,
        ao_abrir_configuracoes=None,
        ao_abrir_versao=None,
        ao_continuar=None
    ):
        self.carregador = carregador
        self.configuracoes = configuracoes

        # Callbacks: o main.py conectará as outras telas depois.
        self.ao_abrir_configuracoes = ao_abrir_configuracoes
        self.ao_abrir_versao = ao_abrir_versao
        self.ao_continuar = ao_continuar

        self.gerador = random.Random(2026)

        self.tempo = 0.0
        self.tempo_estrela_cadente = 0.0
        self.proximo_intervalo_cadente = self.gerador.uniform(
            TEMPO_MINIMO_ESTRELA_CADENTE,
            TEMPO_MAXIMO_ESTRELA_CADENTE
        )

        self.progresso_visual = 0.0
        self.continuar_pulsacao = 0.0

        self.concluido = False
        self.continuou = False

        self.controles = []
        self.controle_conectado = False
        self.nome_controle = ""

        self.relogio_interno = 0.0

        self.fonte_pequena = criar_fonte(20)
        self.fonte_media = criar_fonte(25)
        self.fonte_grande = criar_fonte(32)
        self.fonte_porcentagem = criar_fonte(22)

        self.fundo = self._criar_fundo()
        self.planeta = criar_planeta()
        self.trem = carregar_trem()

        self.estrelas = self._criar_estrelas()

        self.estrela_cadente = EstrelaCadente(
            LARGURA_DESIGN,
            ALTURA_DESIGN
        )

        self.particulas = [
            ParticulaDourada(
                LARGURA_DESIGN,
                ALTURA_DESIGN,
                self.gerador
            )
            for _ in range(QUANTIDADE_PARTICULAS)
        ]

        self.icones = self._criar_icones()

        self._inicializar_controles()

    # --------------------------------------------------------
    # Criação dos elementos
    # --------------------------------------------------------

    def _criar_fundo(self):
        """Gera o cosmos e guarda tudo em uma superfície."""
        fundo = pygame.Surface(
            (LARGURA_DESIGN, ALTURA_DESIGN)
        )

        desenhar_gradiente(
            fundo,
            (11, 15, 42),
            (25, 19, 58)
        )

        # Nebulosas distribuídas pelo cenário.
        desenhar_nebulosa(
            fundo,
            (350, 240),
            420,
            (68, 51, 135),
            22
        )

        desenhar_nebulosa(
            fundo,
            (870, 170),
            350,
            (48, 65, 137),
            18
        )

        desenhar_nebulosa(
            fundo,
            (1450, 510),
            520,
            (76, 43, 125),
            20
        )

        desenhar_nebulosa(
            fundo,
            (520, 820),
            360,
            (38, 57, 119),
            16
        )

        # Pequenas nuvens de poeira cósmica.
        for _ in range(55):
            x = self.gerador.randint(0, LARGURA_DESIGN - 1)
            y = self.gerador.randint(0, ALTURA_DESIGN - 1)

            cor = self.gerador.choice([
                (65, 68, 140),
                (73, 52, 127),
                (45, 70, 125)
            ])

            pygame.draw.circle(
                fundo,
                cor,
                (x, y),
                self.gerador.randint(1, 4)
            )

        return fundo.convert()

    def _criar_estrelas(self):
        estrelas = []

        for camada, quantidade in enumerate(QUANTIDADE_ESTRELAS):
            for _ in range(quantidade):
                estrelas.append(
                    Estrela(
                        LARGURA_DESIGN,
                        ALTURA_DESIGN,
                        camada,
                        self.gerador
                    )
                )

        return estrelas

    def _criar_icones(self):
        """Define as áreas clicáveis no canto superior direito."""
        x = 1780
        y_inicial = 80
        espacamento = 100

        return {
            "versao": pygame.Rect(x, y_inicial, 76, 76),
            "configuracoes": pygame.Rect(
                x,
                y_inicial + espacamento,
                76,
                76
            ),
            "github": pygame.Rect(
                x,
                y_inicial + espacamento * 2,
                76,
                76
            )
        }

    # --------------------------------------------------------
    # Controle
    # --------------------------------------------------------

    def _inicializar_controles(self):
        try:
            pygame.joystick.init()

            for indice in range(pygame.joystick.get_count()):
                controle = pygame.joystick.Joystick(indice)
                controle.init()
                self.controles.append(controle)

            self._atualizar_estado_controle()

        except Exception as erro:
            print(f"[Loading] Controle não disponível: {erro}")

    def _atualizar_estado_controle(self):
        self.controles = [
            controle
            for controle in self.controles
            if controle.get_init()
        ]

        self.controle_conectado = len(self.controles) > 0

        if self.controle_conectado:
            self.nome_controle = self.controles[0].get_name()
        else:
            self.nome_controle = ""

    def _botao_x_atual(self):
        nome = self.nome_controle.lower()

        if "xbox" in nome or "xinput" in nome:
            return BOTAO_X_XBOX

        return BOTAO_X_PLAYSTATION

    def _tratar_conexao_controle(self, evento):
        try:
            if evento.type == pygame.JOYDEVICEADDED:
                controle = pygame.joystick.Joystick(
                    evento.device_index
                )

                controle.init()
                self.controles.append(controle)

            elif evento.type == pygame.JOYDEVICEREMOVED:
                identificador = evento.instance_id

                self.controles = [
                    controle
                    for controle in self.controles
                    if controle.get_instance_id() != identificador
                ]

            self._atualizar_estado_controle()

        except Exception as erro:
            print(f"[Loading] Falha ao atualizar controle: {erro}")

    # --------------------------------------------------------
    # Interação
    # --------------------------------------------------------

    def _clicar_icone(self, nome):
        if nome == "versao":
            if self.ao_abrir_versao:
                self.ao_abrir_versao()

        elif nome == "configuracoes":
            if self.ao_abrir_configuracoes:
                self.ao_abrir_configuracoes()

        elif nome == "github":
            try:
                webbrowser.open(URL_GITHUB)
            except Exception as erro:
                print(
                    f"[Loading] Não foi possível abrir o GitHub: {erro}"
            )

    def _continuar(self):
        if self.continuou:
            return

        self.continuou = True

        if self.ao_continuar:
            self.ao_continuar()

    def tratar_eventos(self, eventos):
        for evento in eventos:
            if evento.type in (
                pygame.JOYDEVICEADDED,
                pygame.JOYDEVICEREMOVED
            ):
                self._tratar_conexao_controle(evento)
                continue

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1:
                    for nome, retangulo in self.icones.items():
                        if retangulo.collidepoint(evento.pos):
                            self._clicar_icone(nome)
                            break
                    else:
                        if self.concluido:
                            self._continuar()

            elif evento.type == pygame.KEYDOWN:
                if self.concluido:
                    # Com controle conectado, o botão X é a indicação
                    # principal. Teclado continua aceito como alternativa.
                    if not self.controle_conectado:
                        self._continuar()

            elif evento.type == pygame.JOYBUTTONDOWN:
                if self.concluido:
                    botao_x = self._botao_x_atual()

                    if evento.button == botao_x:
                        self._continuar()

    # --------------------------------------------------------
    # Atualização
    # --------------------------------------------------------

    def atualizar(self, dt):
        dt = limitar(dt, 0.0, 0.05)

        self.tempo += dt
        self.relogio_interno += dt

        # O carregador continua trabalhando mesmo se outro painel
        # estiver aberto sobre esta cena.
        if self.carregador and not self.carregador.concluido:
            self.carregador.atualizar(dt)

        alvo = 1.0

        if self.carregador:
            alvo = self.carregador.progresso_total

        self.progresso_visual = interpolar(
            self.progresso_visual,
            alvo,
            min(1.0, dt * 3.5)
        )

        if self.carregador and self.carregador.concluido:
            if self.progresso_visual >= 0.995:
                self.progresso_visual = 1.0
                self.concluido = True

        # Estrelas.
        for estrela in self.estrelas:
            estrela.atualizar(dt)

        # Partículas.
        for particula in self.particulas:
            particula.atualizar(dt)

        # Estrela cadente.
        self.tempo_estrela_cadente += dt

        if (
            not self.estrela_cadente.ativa
            and self.tempo_estrela_cadente >= self.proximo_intervalo_cadente
        ):
            self.estrela_cadente.iniciar()
            self.tempo_estrela_cadente = 0.0

            self.proximo_intervalo_cadente = self.gerador.uniform(
                TEMPO_MINIMO_ESTRELA_CADENTE,
                TEMPO_MAXIMO_ESTRELA_CADENTE
            )

        self.estrela_cadente.atualizar(dt)

        self.continuar_pulsacao += dt * 2.2

    # --------------------------------------------------------
    # Elementos visuais
    # --------------------------------------------------------

    def _desenhar_planeta(self, superficie):
        # O planeta fica parcialmente fora do canto superior direito.
        superficie.blit(
            self.planeta,
            (1370, -370)
        )

    def _desenhar_estrelas(self, superficie):
        for estrela in self.estrelas:
            estrela.desenhar(superficie, bloom=True)

        self.estrela_cadente.desenhar(superficie)

    def _desenhar_particulas(self, superficie):
        for particula in self.particulas:
            particula.desenhar(superficie)

    def _desenhar_trem(self, superficie):
        deslocamento = math.sin(
            self.tempo * VELOCIDADE_TREM_VERTICAL
        ) * AMPLITUDE_TREM_VERTICAL

        posicao = (
            230,
            int(360 + deslocamento)
        )

        superficie.blit(
            self.trem,
            posicao
        )

    def _desenhar_icone(self, superficie, nome, simbolo):
        retangulo = self.icones[nome]

        passando_mouse = retangulo.collidepoint(
            pygame.mouse.get_pos()
        )

        escala = 1.06 if passando_mouse else 1.0

        largura = int(retangulo.width * escala)
        altura = int(retangulo.height * escala)

        desenho = pygame.Rect(
            0,
            0,
            largura,
            altura
        )

        desenho.center = retangulo.center

        camada = criar_superficie_transparente(
            (largura, altura)
        )

        cor_fundo = (
            (66, 70, 105, 235)
            if passando_mouse
            else (16, 22, 47, 205)
        )

        pygame.draw.circle(
            camada,
            cor_fundo,
            (largura // 2, altura // 2),
            largura // 2
        )

        pygame.draw.circle(
            camada,
            (*DOURADO, 220),
            (largura // 2, altura // 2),
            largura // 2,
            2
        )

        fonte = criar_fonte(27, negrito=True)

        desenhar_texto(
            camada,
            simbolo,
            fonte,
            CREME,
            (largura // 2, altura // 2),
            "center"
        )

        superficie.blit(camada, desenho.topleft)

        # Nome da função aparece como dica visual no hover.
        if passando_mouse:
            nomes = {
                "versao": "Versão",
                "configuracoes": "Configurações",
                "github": "GitHub"
            }

            fonte_dica = criar_fonte(17)

            texto = fonte_dica.render(
                nomes[nome],
                True,
                CREME
            )

            fundo_texto = pygame.Surface(
                (texto.get_width() + 18, texto.get_height() + 10),
                pygame.SRCALPHA
            )

            fundo_texto.fill((5, 8, 24, 210))

            posicao_dica = (
                retangulo.left - fundo_texto.get_width() - 12,
                retangulo.centery - fundo_texto.get_height() // 2
            )

            superficie.blit(fundo_texto, posicao_dica)
            superficie.blit(
                texto,
                (posicao_dica[0] + 9, posicao_dica[1] + 5)
            )

    def _desenhar_icones(self, superficie):
        self._desenhar_icone(superficie, "versao", "V")
        self._desenhar_icone(superficie, "configuracoes", "⚙")
        self._desenhar_icone(superficie, "github", "GH")

    # --------------------------------------------------------
    # Barra de progresso
    # --------------------------------------------------------

    def _obter_porcentagem_exibida(self):
        if not self.carregador:
            return self.progresso_visual * 100

        if PORCENTAGEM_POR_FASE:
            return self.carregador.obter_porcentagem_fase()

        return self.carregador.obter_porcentagem_total()

    def _obter_nome_fase(self):
        if not self.carregador:
            return "Preparando universo"

        return self.carregador.nome_fase_atual

    def _desenhar_barra_progresso(self, superficie):
        x = MARGEM_INTERFACE
        y = 1015

        largura = LARGURA_BARRA
        altura = ALTURA_BARRA

        # Trilha escura semitransparente.
        trilho = criar_superficie_transparente(
            (largura, altura)
        )

        trilho.fill(COR_TRILHO_BARRA)

        superficie.blit(
            trilho,
            (x, y)
        )

        # Preenchimento total suavizado.
        largura_preenchida = int(
            largura * limitar(self.progresso_visual, 0.0, 1.0)
        )

        if largura_preenchida > 0:
            pygame.draw.rect(
                superficie,
                COR_PREENCHIMENTO_BARRA,
                (x, y, largura_preenchida, altura),
                border_radius=3
            )

        # Fase atual.
        nome_fase = self._obter_nome_fase()

        desenhar_texto(
            superficie,
            nome_fase,
            self.fonte_media,
            CREME,
            (x, y - 28),
            "bottomleft"
        )

        porcentagem = self._obter_porcentagem_exibida()

        desenhar_texto(
            superficie,
            f"{porcentagem:.1f}%",
            self.fonte_porcentagem,
            CREME,
            (x + largura, y - 28),
            "bottomright"
        )

        # Erros discretos, mas visíveis, sem fechar o jogo.
        if self.carregador and self.carregador.mensagem_erro:
            fonte_erro = criar_fonte(16)

            desenhar_texto(
                superficie,
                "Algumas tarefas não puderam ser concluídas. Consulte o console.",
                fonte_erro,
                (230, 115, 115),
                (x, y - 58),
                "bottomleft"
            )

    # --------------------------------------------------------
    # Clique para continuar
    # --------------------------------------------------------

    def _desenhar_continuar(self, superficie):
        painel = criar_superficie_transparente(
            (LARGURA_DESIGN, 100)
        )

        painel.fill(COR_PAINEL_CONTINUAR)

        # Painel próximo à parte inferior.
        superficie.blit(
            painel,
            (0, 850)
        )

        pulsacao = (
            0.80
            + 0.20 * math.sin(self.continuar_pulsacao)
        )

        cor = (
            int(CREME[0] * pulsacao),
            int(CREME[1] * pulsacao),
            int(CREME[2] * pulsacao)
        )

        if self.controle_conectado:
            texto = "Aperte X para continuar"
        else:
            texto = "Clique para continuar"

        desenhar_texto(
            superficie,
            texto,
            self.fonte_grande,
            cor,
            (LARGURA_DESIGN // 2, 900),
            "center"
        )

    # --------------------------------------------------------
    # Desenho principal
    # --------------------------------------------------------

    def desenhar(self, superficie):
        """
        Desenha a cena inteira na superfície de design 1920x1080.

        O main.py fica responsável por escalar essa superfície
        para o tamanho da janela.
        """
        superficie.blit(self.fundo, (0, 0))

        self._desenhar_planeta(superficie)
        self._desenhar_estrelas(superficie)
        self._desenhar_particulas(superficie)
        self._desenhar_trem(superficie)

        self._desenhar_icones(superficie)

        if self.concluido:
            self._desenhar_continuar(superficie)
        else:
            self._desenhar_barra_progresso(superficie)

    # --------------------------------------------------------
    # Integração com painéis
    # --------------------------------------------------------

    def capturar_fundo(self):
        """
        Devolve uma cópia do quadro atual.

        O menu de configurações e a janela de versão podem usar
        essa cópia para criar o blur sem recalculá-lo a cada quadro.
        """
        copia = pygame.Surface(
            (LARGURA_DESIGN, ALTURA_DESIGN)
        )

        self.desenhar(copia)

        return copia

    def definir_callbacks(
        self,
        ao_abrir_configuracoes=None,
        ao_abrir_versao=None,
        ao_continuar=None
    ):
        """Permite conectar as outras telas depois."""
        self.ao_abrir_configuracoes = ao_abrir_configuracoes
        self.ao_abrir_versao = ao_abrir_versao
        self.ao_continuar = ao_continuar
