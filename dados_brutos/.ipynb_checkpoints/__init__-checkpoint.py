from pathlib import Path
import pandas as pd


class DadosBruto:

    def __init__(
        self,
        arquivo_train="train.csv",
        arquivo_test="test.csv"
    ):
        # Pasta onde está o __init__.py
        pasta = Path(__file__).resolve().parent

        self.caminho_train = pasta / arquivo_train
        self.caminho_test = pasta / arquivo_test

        if not self.caminho_train.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.caminho_train}"
            )

        if not self.caminho_test.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.caminho_test}"
            )

        # Carrega automaticamente
        self.train = pd.read_csv(self.caminho_train)
        self.test = pd.read_csv(self.caminho_test)

    def get_train(self):
        return self.train

    def get_test(self):
        return self.test

    def info(self):
        print(f"Train Shape: {self.train.shape}")
        print(f"Test Shape : {self.test.shape}")

    def head(self, linhas=5):
        print("=== TRAIN ===")
        print(self.train.head(linhas))

        print("\n=== TEST ===")
        print(self.test.head(linhas))