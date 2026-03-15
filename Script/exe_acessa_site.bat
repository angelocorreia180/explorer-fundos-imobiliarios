@echo off
REM Vai até a pasta onde está o script
cd /d "C:\ProjetosGITHUB\explorer-fundos-imobiliarios\Script"

REM Verifica se o script existe
if exist acessa_site.py (
    echo Script acessa_site.py encontrado!
) else (
    echo ❌ Script NÃO encontrado. Verifique o caminho e o nome do arquivo.
    pause
    exit /b
)

REM Verifica se o Python está disponível
python --version || (
    echo Python não encontrado. Verifique se está instalado e no PATH.
    pause
    exit /b
)

REM Instala dependências (evita duplicações)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

REM Executa o script e salva log
"C:\Users\Pichau\AppData\Local\Programs\Python\Python313\python.exe" acessa_site.py > log_execucao.txt 2>&1

REM Mantém a janela aberta para ver mensagens ou erros
pause
