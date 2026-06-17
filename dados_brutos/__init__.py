from pathlib import Path

import pandas as pd


class DadosBruto:
    def __init__(
        self,
        arquivo_train="train.csv",
        arquivo_test="test.csv",
        arquivo_sample_submission="sample_submission.csv",
        pasta=None,
    ):
        self.pasta = Path(pasta).resolve() if pasta else Path(__file__).resolve().parent

        self.caminho_train = self.pasta / arquivo_train
        self.caminho_test = self.pasta / arquivo_test
        self.caminho_sample_submission = self.pasta / arquivo_sample_submission

        self.train = None
        self.test = None
        self.sample_submission = None

    def validar_arquivo(self, caminho):
        caminho = Path(caminho)

        if not caminho.exists():
            raise FileNotFoundError(f"Arquivo nao encontrado: {caminho}")

        return caminho

    def carregar_train(self):
        self.validar_arquivo(self.caminho_train)
        self.train = pd.read_csv(self.caminho_train)
        return self.train

    def carregar_test(self):
        self.validar_arquivo(self.caminho_test)
        self.test = pd.read_csv(self.caminho_test)
        return self.test

    def carregar_sample_submission(self):
        self.validar_arquivo(self.caminho_sample_submission)
        self.sample_submission = pd.read_csv(self.caminho_sample_submission)
        return self.sample_submission

    def carregar_todos(self):
        return {
            "train": self.carregar_train(),
            "test": self.carregar_test(),
            "sample_submission": self.carregar_sample_submission(),
        }

    def _obter_dados(self, nome):
        dados = getattr(self, nome)

        if dados is None:
            raise ValueError(
                f"Os dados de {nome} ainda nao foram carregados. "
                f"Chame carregar_{nome}() primeiro."
            )

        return dados

    def get_train(self):
        return self._obter_dados("train")

    def get_test(self):
        return self._obter_dados("test")

    def get_sample_submission(self):
        return self._obter_dados("sample_submission")

    def info_train(self):
        train = self.get_train()
        print(f"Train Shape: {train.shape}")
        return train.info()

    def info_test(self):
        test = self.get_test()
        print(f"Test Shape: {test.shape}")
        return test.info()

    def info_sample_submission(self):
        sample_submission = self.get_sample_submission()
        print(f"Sample Submission Shape: {sample_submission.shape}")
        return sample_submission.info()

    def info(self):
        return {
            "train": self.info_train(),
            "test": self.info_test(),
            "sample_submission": self.info_sample_submission(),
        }

    def head_train(self, linhas=5):
        return self.get_train().head(linhas)

    def head_test(self, linhas=5):
        return self.get_test().head(linhas)

    def head_sample_submission(self, linhas=5):
        return self.get_sample_submission().head(linhas)

    def head(self, linhas=5):
        return {
            "train": self.head_train(linhas),
            "test": self.head_test(linhas),
            "sample_submission": self.head_sample_submission(linhas),
        }
