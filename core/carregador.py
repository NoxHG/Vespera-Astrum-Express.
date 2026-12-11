
# core/carregador.py
# Carregador incremental do VESPERA: Astrum Express.

import os
import json
import time
import importlib

from pathlib import Path


# ============================================================
# CONSTANTES
# ============================================================

PASTA_RAIZ = Path(__file__).resolve().parent.parent
PASTA_SAVES = PASTA_RAIZ / "Saves"

CAMINHO_SAVE = PASTA_SAVES / "save.json"
CAMINHO_CONFIGURACOES = PASTA_SAVES / "configuracoes.json"

MODO_DEMO_LOADING = True
TEMPO_MINIMO_POR_TAREFA = 0.08

# Cada fase recebe uma fração do progresso total.
NOMES_FASES = [
    "Save",
    "Configurações",
    "Sprites",
    "Interface",
    "Personagens",
    "Inventário",
    "Combate",
    "Cenários",
    "Mundo",
    "Planetas",
    "Efeitos",
    "Áudio",
    "Bibliotecas e módulos"
]


# ============================================================
# SAVE INICIAL
# ============================================================

SAVE_PADRAO = {
    "usuario": "Desbravador",
    "nick": "Viajante",
    "uid": "100000001",
    "nivel_conta": 1,
    "id_servidor": "Ainda não definido",
    "tempo_jogo": "0 horas",
    "data_inicio": None
}


def garantir_pasta_saves():
    """Cria a pasta Saves caso ela ainda não exista."""
    PASTA_SAVES.mkdir(parents=True, exist_ok=True)


def carregar_save():
    """
    Lê o save em JSON.

    Se não existir ou estiver corrompido, cria um save mínimo.
    """
    garantir_pasta_saves()

    if not CAMINHO_SAVE.exists():
        save = dict(SAVE_PADRAO)
        save["data_inicio"] = time.strftime("%Y-%m-%d")
        salvar_save(save)
        return save

    try:
        with open(CAMINHO_SAVE, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        if not isinstance(dados, dict):
            raise ValueError("O conteúdo do save não é um objeto JSON.")

        # Adiciona campos novos sem apagar os dados já existentes.
        resultado = dict(SAVE_PADRAO)
        resultado.update(dados)

        if not resultado.get("data_inicio"):
            resultado["data_inicio"] = time.strftime("%Y-%m-%d")

        return resultado

    except Exception as erro:
        print(f"[Carregador] Save inválido. Criando um novo: {erro}")

        save = dict(SAVE_PADRAO)
        save["data_inicio"] = time.strftime("%Y-%m-%d")
        salvar_save(save)

        return save


def salvar_save(dados):
    """Salva os dados da conta em JSON."""
    garantir_pasta_saves()

    try:
        with open(CAMINHO_SAVE, "w", encoding="utf-8") as arquivo:
            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )
    except Exception as erro:
        print(f"[Carregador] Não foi possível salvar: {erro}")


# ============================================================
# TAREFAS
# ============================================================

class TarefaCarregamento:
    def __init__(self, nome, funcao=None):
        self.nome = nome
        self.funcao = funcao


class FaseCarregamento:
    def __init__(self, nome, tarefas):
        self.nome = nome
        self.tarefas = tarefas
        self.indice_tarefa = 0

    @property
    def quantidade_tarefas(self):
        return len(self.tarefas)

    @property
    def concluida(self):
        return self.indice_tarefa >= self.quantidade_tarefas

    @property
    def progresso(self):
        if self.quantidade_tarefas == 0:
            return 1.0

        return self.indice_tarefa / self.quantidade_tarefas


# ============================================================
# CARREGADOR PRINCIPAL
# ============================================================

class CarregadorIncremental:
    def __init__(self, configuracoes=None):
        self.configuracoes = configuracoes
        self.save = None
        self.sprites = {}

        self.fases = self._criar_fases()
        self.indice_fase = 0

        self.tempo_tarefa = 0.0
        self.concluido = False

        self.erros = []
        self.mensagem_erro = ""

        self._tarefas_executadas = 0
        self._total_tarefas = sum(
            fase.quantidade_tarefas
            for fase in self.fases
        )

    # --------------------------------------------------------
    # Montagem das fases
    # --------------------------------------------------------

    def _criar_fases(self):
        """Cria todas as fases e suas pequenas tarefas."""

        return [
            FaseCarregamento(
                "Carregando save",
                [
                    TarefaCarregamento(
                        "Verificando pasta Saves",
                        garantir_pasta_saves
                    ),
                    TarefaCarregamento(
                        "Carregando dados da conta",
                        self._tarefa_carregar_save
                    )
                ]
            ),

            FaseCarregamento(
                "Carregando configurações",
                [
                    TarefaCarregamento(
                        "Preparando configurações",
                        self._tarefa_carregar_configuracoes
                    )
                ]
            ),

            FaseCarregamento(
                "Carregando sprites",
                [
                    TarefaCarregamento(
                        "Preparando placeholders",
                        self._tarefa_carregar_sprites
                    )
                ]
            ),

            FaseCarregamento(
                "Carregando interface",
                [
                    TarefaCarregamento(
                        "Verificando UI",
                        self._tarefa_importar_ui
                    )
                ]
            ),

            FaseCarregamento(
                "Carregando personagens",
                [
                    TarefaCarregamento("Preparando personagens"),
                    TarefaCarregamento("Preparando dados de personagem")
                ]
            ),

            FaseCarregamento(
                "Carregando inventário",
                [
                    TarefaCarregamento("Preparando inventário"),
                    TarefaCarregamento("Preparando categorias")
                ]
            ),

            FaseCarregamento(
                "Carregando combate",
                [
                    TarefaCarregamento("Preparando sistema de combate"),
                    TarefaCarregamento("Preparando regras de turno")
                ]
            ),

            FaseCarregamento(
                "Carregando cenários",
                [
                    TarefaCarregamento("Preparando cenários")
                ]
            ),

            FaseCarregamento(
                "Carregando mundo",
                [
                    TarefaCarregamento("Preparando estrutura do mundo")
                ]
            ),

            FaseCarregamento(
                "Carregando planetas",
                [
                    TarefaCarregamento("Preparando dados dos planetas")
                ]
            ),

            FaseCarregamento(
                "Carregando efeitos",
                [
                    TarefaCarregamento("Preparando efeitos visuais")
                ]
            ),

            FaseCarregamento(
                "Carregando áudio",
                [
                    TarefaCarregamento("Verificando arquivos de áudio")
                ]
            ),

            FaseCarregamento(
                "Carregando bibliotecas e módulos",
                [
                    TarefaCarregamento(
                        "Verificando módulos existentes",
                        self._tarefa_importar_modulos
                    ),
                    TarefaCarregamento("Finalizando carregamento")
                ]
            )
        ]

    # --------------------------------------------------------
    # Tarefas reais
    # --------------------------------------------------------

    def _tarefa_carregar_save(self):
        self.save = carregar_save()

    def _tarefa_carregar_configuracoes(self):
        """
        Usa a instância recebida pelo main.py, se houver.

        Se não houver, tenta criar uma instância da classe
        Configuracoes da primeira parte do projeto.
        """
        if self.configuracoes is not None:
            return

        try:
            modulo = importlib.import_module("core.configuracoes")
            classe = getattr(modulo, "Configuracoes", None)

            if classe is not None:
                self.configuracoes = classe()

        except Exception as erro:
            raise RuntimeError(
                f"Falha ao preparar configurações: {erro}"
            )

    def _tarefa_carregar_sprites(self):
        try:
            modulo = importlib.import_module("core.sprites")

            funcao = getattr(
                modulo,
                "carregar_todos_sprites",
                None
            )

            if funcao is not None:
                resultado = funcao()

                if isinstance(resultado, dict):
                    self.sprites = resultado

        except Exception as erro:
            raise RuntimeError(
                f"Falha ao preparar sprites: {erro}"
            )

    def _tarefa_importar_ui(self):
        """
        Importa os módulos de interface que já existem.

        Os módulos menu.py e inventario.py devem continuar
        vazios nesta etapa, conforme o README.
        """
        modulos = [
            "UI.menu",
            "UI.inventario"
        ]

        for nome in modulos:
            importlib.import_module(nome)

    def _tarefa_importar_modulos(self):
        """
        Verifica os módulos de entidades e eventos.

        Eles continuam vazios; aqui apenas confirmamos que
        os arquivos existem e podem ser importados.
        """
        modulos = [
            "Entidades.personagem",
            "Eventos.combate"
        ]

        for nome in modulos:
            importlib.import_module(nome)

    # --------------------------------------------------------
    # Atualização incremental
    # --------------------------------------------------------

    @property
    def fase_atual(self):
        if self.concluido or not self.fases:
            return None

        return self.fases[self.indice_fase]

    @property
    def nome_fase_atual(self):
        fase = self.fase_atual

        if fase is None:
            return "Carregamento concluído"

        return fase.nome

    @property
    def progresso_fase(self):
        fase = self.fase_atual

        if fase is None:
            return 1.0

        return fase.progresso

    @property
    def progresso_total(self):
        if self.concluido:
            return 1.0

        if self._total_tarefas <= 0:
            return 1.0

        return self._tarefas_executadas / self._total_tarefas

    def atualizar(self, dt):
        """
        Executa no máximo uma tarefa por intervalo.

        O main.py deve chamar este método em todos os quadros.
        """
        if self.concluido:
            return

        self.tempo_tarefa += dt

        if (
            MODO_DEMO_LOADING
            and self.tempo_tarefa < TEMPO_MINIMO_POR_TAREFA
        ):
            return

        self.tempo_tarefa = 0.0

        fase = self.fase_atual

        if fase is None:
            self.concluido = True
            return

        if fase.concluida:
            self.indice_fase += 1

            if self.indice_fase >= len(self.fases):
                self.concluido = True

            return

        tarefa = fase.tarefas[fase.indice_tarefa]

        try:
            if tarefa.funcao is not None:
                tarefa.funcao()

        except Exception as erro:
            mensagem = (
                f"{fase.nome} / {tarefa.nome}: {erro}"
            )

            self.erros.append(mensagem)
            self.mensagem_erro = mensagem

            print(f"[Carregador] {mensagem}")

        fase.indice_tarefa += 1
        self._tarefas_executadas += 1

    def obter_porcentagem_fase(self):
        return self.progresso_fase * 100

    def obter_porcentagem_total(self):
        return self.progresso_total * 100
