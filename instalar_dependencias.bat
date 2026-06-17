@echo off
setlocal

echo Criando ambiente virtual .venv...
python -m venv .venv

if errorlevel 1 (
    echo Nao foi possivel criar o ambiente virtual com python.
    echo Verifique se o Python esta instalado e disponivel no PATH.
    pause
    exit /b 1
)

echo Ativando ambiente virtual...
call .venv\Scripts\activate.bat

echo Atualizando pip...
python -m pip install --upgrade pip

echo Instalando dependencias do projeto...
pip install pandas numpy matplotlib seaborn scikit-learn xgboost mlxtend jupyter notebook ipykernel

if errorlevel 1 (
    echo Ocorreu um erro ao instalar as dependencias.
    pause
    exit /b 1
)

echo Registrando kernel do Jupyter...
python -m ipykernel install --user --name c3_analise_dados --display-name "Python (c3_analise_dados)"

echo.
echo Dependencias instaladas com sucesso.
echo Use o kernel "Python (c3_analise_dados)" nos notebooks.
pause
