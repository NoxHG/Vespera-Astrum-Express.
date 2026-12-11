
# ============================================================
# VESPERA: ASTRUM EXPRESS
# core/configuracoes.py
# ============================================================

import json
import os
import copy


# ============================================================
# CAMINHOS
# ============================================================

CAMINHO_PASTA_SAVES = "Saves"
CAMINHO_CONFIGURACOES = os.path.join(
    CAMINHO_PASTA_SAVES,
    "configuracoes.json"
)


# ============================================================
# OPÇÕES DISPONÍVEIS
# ============================================================

OPCOES = {

    "resolucao": [
        "Baixo",
        "Médio",
        "Alto",
        "Muito Alto"
    ],

    "fps": [30, 60, 90, 120],

    "particulas": [
        "Mínimo",
        "Reduzidas",
        "Baixas",
        "Médias",
        "Altas",
        "Máxima"
    ],

    "reflexos": [
        "Desligado",
        "Baixo",
        "Médio",
        "Alto"
    ],

    "qualidade_reflexos": [
        "Baixo",
        "Médio",
        "Alto"
    ],

    "qualidade_ambiente": [
        "Baixo",
        "Médio",
        "Alto"
    ],

    "qualidade_efeitos": [
        "Baixo",
        "Médio",
        "Alto",
        "Muito Alto"
    ],

    "blur": [
        "Desligado",
        "Baixo",
        "Médio",
        "Alto"
    ],

    "nivel_blur": [
        "Reduzido",
        "Normal",
        "Alto"
    ],

    "bloom": [
        "Desligado",
        "Baixo",
        "Médio",
        "Alto"
    ],

    "anti_aliasing": [
        "FXAA",
        "TAA"
    ],

    "dublagem": [
        "Inglês",
        "Português",
        "Japonês",
        "Chinês"
    ],

    "legendas": [
        "Ligado",
        "Desligado"
    ]
}


# ============================================================
# PRESETS GRÁFICOS
# ============================================================

PRESETS_GRAFICOS = {

    "Baixo": {
        "resolucao": "Baixo",
        "fps": 30,
        "particulas": "Mínimo",
        "reflexos": "Desligado",
        "qualidade_reflexos": "Baixo",
        "qualidade_ambiente": "Baixo",
        "qualidade_efeitos": "Baixo",
        "blur": "Desligado",
        "nivel_blur": "Reduzido",
        "bloom": "Desligado",
        "anti_aliasing": "FXAA"
    },

    "Médio": {
        "resolucao": "Médio",
        "fps": 60,
        "particulas": "Baixas",
        "reflexos": "Baixo",
        "qualidade_reflexos": "Baixo",
        "qualidade_ambiente": "Médio",
        "qualidade_efeitos": "Médio",
        "blur": "Baixo",
        "nivel_blur": "Reduzido",
        "bloom": "Baixo",
        "anti_aliasing": "FXAA"
    },

    "Alto": {
        "resolucao": "Alto",
        "fps": 60,
        "particulas": "Médias",
        "reflexos": "Médio",
        "qualidade_reflexos": "Médio",
        "qualidade_ambiente": "Médio",
        "qualidade_efeitos": "Alto",
        "blur": "Médio",
        "nivel_blur": "Normal",
        "bloom": "Médio",
        "anti_aliasing": "TAA"
    },

    "Muito Alto": {
        "resolucao": "Muito Alto",
        "fps": 90,
        "particulas": "Altas",
        "reflexos": "Alto",
        "qualidade_reflexos": "Alto",
        "qualidade_ambiente": "Alto",
        "qualidade_efeitos": "Muito Alto",
        "blur": "Alto",
        "nivel_blur": "Alto",
        "bloom": "Alto",
        "anti_aliasing": "TAA"
    },

    "Ultra": {
        "resolucao": "Muito Alto",
        "fps": 120,
        "particulas": "Máxima",
        "reflexos": "Alto",
        "qualidade_reflexos": "Alto",
        "qualidade_ambiente": "Alto",
        "qualidade_efeitos": "Muito Alto",
        "blur": "Alto",
        "nivel_blur": "Alto",
        "bloom": "Alto",
        "anti_aliasing": "TAA"
    }
}


# ============================================================
# VALORES PADRÃO
# ============================================================

VALORES_PADRAO = {

    # Gráfico
    "preset_grafico": "Alto",
    **PRESETS_GRAFICOS["Alto"],

    # Áudio
    "volume_principal": 100,
    "volume_voz": 100,
    "volume_efeitos": 100,
    "volume_musica": 80,

    "dublagem": "Português",
    "legendas": "Ligado",

    # Notificações
    "notificacao_mensagens": "Ligado",
    "notificacao_pesquisa": "Ligado",
    "notificacao_eventos": "Ligado"
}


# ============================================================
# CLASSE CONFIGURAÇÕES
# ============================================================

class Configuracoes:

    def __init__(self):

        # Uma cópia independente dos valores padrão.
        self.valores = copy.deepcopy(VALORES_PADRAO)

        self.carregar()


    # --------------------------------------------------------
    # CARREGAR CONFIGURAÇÕES
    # --------------------------------------------------------

    def carregar(self):

        try:

            os.makedirs(
                CAMINHO_PASTA_SAVES,
                exist_ok=True
            )

            if not os.path.exists(CAMINHO_CONFIGURACOES):

                self.salvar()
                return

            with open(
                CAMINHO_CONFIGURACOES,
                "r",
                encoding="utf-8"
            ) as arquivo:

                dados = json.load(arquivo)

            if not isinstance(dados, dict):
                raise ValueError("Formato de configuração inválido.")

            # Mantém os padrões para opções novas.
            for chave, valor in VALORES_PADRAO.items():

                recebido = dados.get(chave, valor)

                # Validação básica para impedir valores inválidos.
                if chave in OPCOES:

                    if recebido not in OPCOES[chave]:
                        recebido = valor

                elif chave.startswith("volume_"):

                    try:
                        recebido = max(
                            0,
                            min(100, int(recebido))
                        )
                    except (ValueError, TypeError):
                        recebido = valor

                self.valores[chave] = recebido

            # Corrige presets inexistentes.
            if self.valores["preset_grafico"] not in (
                list(PRESETS_GRAFICOS.keys()) + ["Personalizado"]
            ):
                self.valores["preset_grafico"] = "Personalizado"

        except Exception as erro:

            print(
                "[CONFIGURAÇÕES] Erro ao carregar:",
                erro
            )

            # Recupera os valores padrão.
            self.valores = copy.deepcopy(VALORES_PADRAO)

            self.salvar()


    # --------------------------------------------------------
    # SALVAR CONFIGURAÇÕES
    # --------------------------------------------------------

    def salvar(self):

        try:

            os.makedirs(
                CAMINHO_PASTA_SAVES,
                exist_ok=True
            )

            with open(
                CAMINHO_CONFIGURACOES,
                "w",
                encoding="utf-8"
            ) as arquivo:

                json.dump(
                    self.valores,
                    arquivo,
                    indent=4,
                    ensure_ascii=False
                )

        except Exception as erro:

            print(
                "[CONFIGURAÇÕES] Erro ao salvar:",
                erro
            )


    # --------------------------------------------------------
    # ALTERAR UMA CONFIGURAÇÃO
    # --------------------------------------------------------

    def alterar(self, chave, valor):

        if chave not in self.valores:
            return False

        if chave in OPCOES:

            if valor not in OPCOES[chave]:
                return False

        elif chave.startswith("volume_"):

            try:
                valor = max(
                    0,
                    min(100, int(valor))
                )
            except (ValueError, TypeError):
                return False

        self.valores[chave] = valor

        # Qualquer alteração gráfica individual
        # transforma o preset em Personalizado.
        if chave in PRESETS_GRAFICOS["Alto"]:

            self.valores["preset_grafico"] = "Personalizado"

        return True


    # --------------------------------------------------------
    # APLICAR PRESET
    # --------------------------------------------------------

    def aplicar_preset(self, nome):

        if nome not in PRESETS_GRAFICOS:
            return False

        self.valores.update(
            copy.deepcopy(PRESETS_GRAFICOS[nome])
        )

        self.valores["preset_grafico"] = nome

        return True


    # --------------------------------------------------------
    # OBTER VALOR
    # --------------------------------------------------------

    def obter(self, chave):

        return self.valores.get(chave)


    # --------------------------------------------------------
    # VOLUME FINAL
    # --------------------------------------------------------

    def obter_volume_final(self, categoria):

        principal = self.valores["volume_principal"] / 100

        if categoria == "voz":
            individual = self.valores["volume_voz"]

        elif categoria == "efeitos":
            individual = self.valores["volume_efeitos"]

        elif categoria == "musica":
            individual = self.valores["volume_musica"]

        else:
            return 0

        return principal * (individual / 100)
