
import pygame


# ============================================================
# CONSTANTES
# ============================================================

COR_TEXTO = (240, 235, 225)
COR_BOTAO = (45, 48, 68)
COR_BOTAO_HOVER = (67, 70, 96)
COR_DESTAQUE = (220, 199, 157)

TEMPO_PADRAO_ANIMACAO = 0.2


# ============================================================
# FUNÇÕES MATEMÁTICAS E DE ANIMAÇÃO
# ============================================================

def limitar(valor, minimo, maximo):
    """Mantém um valor dentro de um intervalo."""
    return max(minimo, min(valor, maximo))


def interpolar(inicio, fim, fator):
    """
    Interpola entre dois valores.

    Exemplo:
    interpolar(0, 100, 0.5) retorna 50.
    """
    fator = limitar(fator, 0.0, 1.0)
    return inicio + (fim - inicio) * fator


def ease_out_cubic(valor):
    """
    Curva de animação que começa rápida e termina suavemente.
    """
    valor = limitar(valor, 0.0, 1.0)
    return 1 - (1 - valor) ** 3


def ease_in_out_cubic(valor):
    """Curva suave tanto no início quanto no final."""
    valor = limitar(valor, 0.0, 1.0)

    if valor < 0.5:
        return 4 * valor ** 3

    return 1 - ((-2 * valor + 2) ** 3) / 2


# ============================================================
# FONTES E TEXTOS
# ============================================================

def criar_fonte(tamanho, negrito=False, italico=False):
    """
    Cria uma fonte que tenta suportar acentos em português.
    """
    pygame.font.init()

    fontes = [
        "Segoe UI",
        "Arial",
        "DejaVu Sans",
        "Liberation Sans"
    ]

    fonte = None

    for nome in fontes:
        try:
            fonte = pygame.font.SysFont(
                nome,
                tamanho,
                bold=negrito,
                italic=italico
            )

            if fonte:
                break

        except Exception:
            continue

    if fonte is None:
        fonte = pygame.font.Font(None, tamanho)

    return fonte


def desenhar_texto(
    superficie,
    texto,
    fonte,
    cor,
    posicao,
    alinhamento="topleft",
    sombra=False
):
    """
    Desenha um texto usando um ponto de alinhamento.

    Alinhamentos disponíveis:
    topleft, center, midleft, midright,
    bottomleft, bottomright, topright.
    """
    imagem = fonte.render(str(texto), True, cor)

    retangulo = imagem.get_rect()

    if hasattr(retangulo, alinhamento):
        setattr(retangulo, alinhamento, posicao)
    else:
        retangulo.topleft = posicao

    if sombra:
        sombra_img = fonte.render(str(texto), True, (0, 0, 0))
        sombra_rect = sombra_img.get_rect()
        setattr(sombra_rect, alinhamento, (posicao[0] + 2, posicao[1] + 2))
        superficie.blit(sombra_img, sombra_rect)

    superficie.blit(imagem, retangulo)

    return retangulo


def quebrar_texto(texto, fonte, largura_maxima):
    """
    Divide um texto em linhas que cabem na largura informada.
    Útil para notas de versão e descrições longas.
    """
    linhas = []

    for paragrafo in str(texto).split("\n"):
        palavras = paragrafo.split()

        if not palavras:
            linhas.append("")
            continue

        linha_atual = ""

        for palavra in palavras:
            teste = palavra if not linha_atual else linha_atual + " " + palavra

            if fonte.size(teste)[0] <= largura_maxima:
                linha_atual = teste
            else:
                if linha_atual:
                    linhas.append(linha_atual)

                linha_atual = palavra

        if linha_atual:
            linhas.append(linha_atual)

    return linhas


# ============================================================
# SUPERFÍCIES E EFEITOS
# ============================================================

def criar_superficie_transparente(tamanho):
    """Cria uma superfície que aceita transparência."""
    return pygame.Surface(tamanho, pygame.SRCALPHA)


def desenhar_painel(
    superficie,
    retangulo,
    cor=(15, 18, 35, 220),
    raio=8,
    borda=None
):
    """
    Desenha um painel com transparência e cantos arredondados.
    """
    painel = pygame.Surface(
        retangulo.size,
        pygame.SRCALPHA
    )

    pygame.draw.rect(
        painel,
        cor,
        painel.get_rect(),
        border_radius=raio
    )

    if borda:
        pygame.draw.rect(
            painel,
            borda,
            painel.get_rect(),
            width=1,
            border_radius=raio
        )

    superficie.blit(painel, retangulo.topleft)


def criar_blur(superficie, intensidade=4):
    """
    Cria um blur econômico:
    reduz a imagem e depois amplia novamente.

    Quanto maior a intensidade, mais forte o efeito.
    O resultado deve ser guardado em cache, não recalculado
    a cada quadro.
    """
    largura, altura = superficie.get_size()

    intensidade = limitar(int(intensidade), 1, 12)

    escala = max(1, intensidade)

    tamanho_reduzido = (
        max(1, largura // escala),
        max(1, altura // escala)
    )

    reduzida = pygame.transform.smoothscale(
        superficie,
        tamanho_reduzido
    )

    return pygame.transform.smoothscale(
        reduzida,
        (largura, altura)
    )


def aplicar_escurecimento(superficie, intensidade=120):
    """Aplica uma camada preta semitransparente."""
    camada = pygame.Surface(
        superficie.get_size(),
        pygame.SRCALPHA
    )

    camada.fill((0, 0, 0, limitar(intensidade, 0, 255)))
    superficie.blit(camada, (0, 0))


# ============================================================
# BOTÃO SIMPLES
# ============================================================

class Botao:
    def __init__(
        self,
        retangulo,
        texto,
        fonte=None,
        cor=COR_BOTAO,
        cor_hover=COR_BOTAO_HOVER,
        cor_texto=COR_TEXTO
    ):
        self.rect = pygame.Rect(retangulo)
        self.texto = texto

        self.fonte = fonte or criar_fonte(22)

        self.cor = cor
        self.cor_hover = cor_hover
        self.cor_texto = cor_texto

        self.hover = False
        self.ativo = True

    def tratar_eventos(self, eventos):
        """Retorna True quando o botão é clicado."""
        if not self.ativo:
            return False

        clicado = False

        for evento in eventos:
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1 and self.rect.collidepoint(evento.pos):
                    clicado = True

        return clicado

    def atualizar(self, dt):
        """Atualiza o estado de hover."""
        self.hover = self.rect.collidepoint(
            pygame.mouse.get_pos()
        )

    def desenhar(self, superficie):
        if not self.ativo:
            cor = (35, 36, 45)
        elif self.hover:
            cor = self.cor_hover
        else:
            cor = self.cor

        pygame.draw.rect(
            superficie,
            cor,
            self.rect,
            border_radius=6
        )

        desenhar_texto(
            superficie,
            self.texto,
            self.fonte,
            self.cor_texto,
            self.rect.center,
            "center"
        )


# ============================================================
# SLIDER
# ============================================================

class Slider:
    """
    Slider horizontal com suporte a clique e arraste.

    O valor é mantido entre minimo e maximo.
    """

    def __init__(
        self,
        retangulo,
        minimo=0,
        maximo=100,
        valor=50
    ):
        self.rect = pygame.Rect(retangulo)

        self.minimo = minimo
        self.maximo = maximo

        self.valor = limitar(valor, minimo, maximo)

        self.arrastando = False
        self.raio = 8

    def _atualizar_valor(self, mouse_x):
        """Converte a posição horizontal em um valor."""
        largura = max(1, self.rect.width)

        proporcao = (
            mouse_x - self.rect.left
        ) / largura

        proporcao = limitar(proporcao, 0, 1)

        self.valor = self.minimo + (
            self.maximo - self.minimo
        ) * proporcao

        self.valor = round(self.valor)

    def tratar_eventos(self, eventos):
        alterado = False

        for evento in eventos:

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1 and self.rect.inflate(
                    0, 20
                ).collidepoint(evento.pos):

                    self.arrastando = True
                    self._atualizar_valor(evento.pos[0])
                    alterado = True

            elif evento.type == pygame.MOUSEBUTTONUP:
                if evento.button == 1:
                    self.arrastando = False

            elif evento.type == pygame.MOUSEMOTION:
                if self.arrastando:
                    self._atualizar_valor(evento.pos[0])
                    alterado = True

        return alterado

    def desenhar(self, superficie):
        pygame.draw.line(
            superficie,
            (65, 68, 82),
            (self.rect.left, self.rect.centery),
            (self.rect.right, self.rect.centery),
            4
        )

        proporcao = (
            (self.valor - self.minimo)
            / max(1, self.maximo - self.minimo)
        )

        posicao_x = self.rect.left + int(
            self.rect.width * proporcao
        )

        pygame.draw.line(
            superficie,
            COR_DESTAQUE,
            (self.rect.left, self.rect.centery),
            (posicao_x, self.rect.centery),
            4
        )

        pygame.draw.circle(
            superficie,
            COR_TEXTO,
            (posicao_x, self.rect.centery),
            self.raio
        )


# ============================================================
# ÁREA DE ROLAGEM
# ============================================================

class AreaRolavel:
    """
    Controla uma área com rolagem vertical suave.

    A tela que utiliza esta classe deve desenhar seu conteúdo
    dentro da superfície interna retornada por criar_area().
    """

    def __init__(
        self,
        retangulo,
        altura_conteudo,
        velocidade=500
    ):
        self.rect = pygame.Rect(retangulo)

        self.altura_conteudo = altura_conteudo
        self.velocidade = velocidade

        self.posicao = 0.0
        self.alvo = 0.0

        self.arrastando = False
        self.ultimo_mouse_y = 0

    @property
    def limite(self):
        return max(
            0,
            self.altura_conteudo - self.rect.height
        )

    def definir_altura_conteudo(self, altura):
        self.altura_conteudo = max(
            self.rect.height,
            altura
        )

        self.alvo = limitar(
            self.alvo,
            0,
            self.limite
        )

    def tratar_eventos(self, eventos):
        for evento in eventos:

            if evento.type == pygame.MOUSEWHEEL:
                if self.rect.collidepoint(
                    pygame.mouse.get_pos()
                ):
                    self.alvo -= evento.y * 45

            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1:
                    barra = self.retangulo_barra()

                    if barra and barra.collidepoint(evento.pos):
                        self.arrastando = True
                        self.ultimo_mouse_y = evento.pos[1]

            elif evento.type == pygame.MOUSEBUTTONUP:
                if evento.button == 1:
                    self.arrastando = False

            elif evento.type == pygame.MOUSEMOTION:
                if self.arrastando:
                    deslocamento = (
                        evento.pos[1] - self.ultimo_mouse_y
                    )

                    self.ultimo_mouse_y = evento.pos[1]

                    if self.rect.height > 0:
                        proporcao = (
                            self.limite
                            / self.rect.height
                        )

                        self.alvo += deslocamento * proporcao

        self.alvo = limitar(
            self.alvo,
            0,
            self.limite
        )

    def atualizar(self, dt):
        """
        Aproxima a posição atual do alvo.
        Isso cria a sensação de inércia.
        """
        diferenca = self.alvo - self.posicao

        fator = min(1.0, dt * 12)

        self.posicao += diferenca * fator

    def retangulo_barra(self):
        if self.limite <= 0:
            return None

        altura = max(
            25,
            int(
                self.rect.height
                * self.rect.height
                / self.altura_conteudo
            )
        )

        proporcao = self.posicao / self.limite

        y = self.rect.top + int(
            (self.rect.height - altura) * proporcao
        )

        return pygame.Rect(
            self.rect.right - 5,
            y,
            3,
            altura
        )

    def criar_area(self):
        """
        Retorna uma superfície transparente com a altura total
        do conteúdo. A tela deve desenhar nela.
        """
        return pygame.Surface(
            (self.rect.width, self.altura_conteudo),
            pygame.SRCALPHA
        )

    def desenhar(self, superficie, conteudo):
        """
        Recorta a parte visível do conteúdo e desenha na tela.
        """
        area = pygame.Rect(
            0,
            int(self.posicao),
            self.rect.width,
            self.rect.height
        )

        superficie.blit(
            conteudo,
            self.rect.topleft,
            area
        )

        barra = self.retangulo_barra()

        if barra:
            pygame.draw.rect(
                superficie,
                (95, 98, 115),
                barra,
                border_radius=3
            )


# ============================================================
# ANIMAÇÃO DE FADE
# ============================================================

class Fade:
    """Controla uma transição de opacidade."""

    def __init__(self, duracao=0.25, inicio=0, fim=255):
        self.duracao = max(0.001, duracao)

        self.inicio = inicio
        self.fim = fim

        self.tempo = 0
        self.finalizado = False

        self.valor = inicio

    def reiniciar(self, inicio=0, fim=255):
        self.inicio = inicio
        self.fim = fim

        self.tempo = 0
        self.valor = inicio

        self.finalizado = False

    def atualizar(self, dt):
        if self.finalizado:
            return self.valor

        self.tempo += dt

        progresso = limitar(
            self.tempo / self.duracao,
            0,
            1
        )

        progresso = ease_in_out_cubic(progresso)

        self.valor = interpolar(
            self.inicio,
            self.fim,
            progresso
        )

        if self.tempo >= self.duracao:
            self.valor = self.fim
            self.finalizado = True

        return self.valor

    def desenhar(self, superficie, cor=(0, 0, 0)):
        camada = pygame.Surface(
            superficie.get_size(),
            pygame.SRCALPHA
        )

        camada.fill((
            cor[0],
            cor[1],
            cor[2],
            int(limitar(self.valor, 0, 255))
        ))

        superficie.blit(camada, (0, 0))
