from core.Funcoes import ExtrairDump, sobrescreverArquivo, encontrarArquivo, AlterarSenhasVotacao, AjustarLinkPageFlip, AlterarStatusSessao, ClonarBanco, ClonarTabela, GerarDump, LimtarImportacao, RegistrarFrequenciaDosVereadores
from core.Validacoes import arquivo_dump_valido, banco_nao_existe, bancos_iguais, bancos_nao_digitados, banco_nao_digitado, tabela_nao_existe, pasta_invalida, nao_tem_permissoes, ja_importou_uma_sessao, arquivo_existe, texto_nao_encontrado_no_arquivo
from core.configuracoes import Connection, WEBCAMARA_REG_NOME, WEBCAMARA_ARQ_NOME, WCM_IP, WCM_REG_NOME, WCM_ARQ_NOME, WCM_PORTA, NOVOWCM_IP, NOVOWCM_REG_NOME, NOVOWCM_ARQ_NOME, NOVOWCM_PORTA, NOVOWCM_LOGIN_CRIPTOGRAFADO, NOVOWCM_SENHA_CRIPTOGRAFADO
from utils import Style

atc = Style.alterar_cor
loading = Style.loading
centraliza = Style.centraliza
pause = Style.pause
alert = Style.alert
cls = Style.cls

def perguntarSistema():
    while True:
            cls()
            print(atc("", "BLACK", "SIM"))
            print(centraliza(" DEFINA O TIPO DE SISTEMA ", "="))
            print(atc("", "YELLOW", "SIM"))
            print(" - WebCamara  [1]", " ")
            print(" - AntigoWCM  [2]", " ")
            print(" - NovoWCM    [3]", " ")
            TIPOBANCO = input(atc("\n Qual seria o tipo de banco? (Numero): ", "BLUE", "SIM"))
            TIPOBANCO = str(TIPOBANCO).strip().lower()
            match TIPOBANCO:
                case "1":
                    print(atc("\n Banco WebCamara identificado.", "BLACK", "SIM"))
                    TIPOMIGRACAO = 'ImportacaoExportacao'
                    break
                case "2":
                    print(atc("\n Banco AntigoWCM identificado.", "BLACK", "SIM"))
                    TIPOMIGRACAO = 'ImportacaoExportacaoWcm'
                    break
                case "3":
                    print(atc("\n Banco NovoWCM identificado.", "BLACK", "SIM"))
                    TIPOMIGRACAO = 'ImportacaoExportacaoWcmNovo'
                    break
                case _:
                    alert("Insira um número válido!")
    return TIPOMIGRACAO 

def LIMITAR_IMPORTACAO_POR_GRUPO(TIPOMIGRACAO=None, ODB=None):
    if TIPOMIGRACAO:
        pass
    else:
       TIPOMIGRACAO = perguntarSistema()

    if not ODB:
        while True:
            DB = input(atc("\n Informe o nome do banco: ", "YELLOW", "SIM"))
            if banco_nao_digitado(DB):
                break
            if banco_nao_existe(DB):
                break
            else:
                LimtarImportacao(TIPOMIGRACAO, DB)
                print(atc('\n Query executada com sucesso!, limitado no grupo de usuário!',"GREEN","SIM"))
                pause()
                break
    else:
        LimtarImportacao(TIPOMIGRACAO, ODB)

def PREENCHER_CONEXAO_BANCO(versaovotacao, sistemaconexao):
    CONEXOES_BANCO = {
        0: {
            # WebCamara
            "BD_WEBCAMARA": WEBCAMARA_REG_NOME,
            "BD_WEBCAMARA_ARQUIVOS": WEBCAMARA_ARQ_NOME,

            # WCM antigo
            "HOST_WCM": "",
            "PORT_WCM": "",
            "WCM_BD": "",
            "WCM_BD_ARQUIVOS": "",

            # Novo WCM
            "HOST_WCM_NOVO": "",
            "PORT_WCM_NOVO": "",
            "LOGIN_WCM_NOVO": "",
            "SENhA_WCM_NOVO": "",
            "WCM_NOVO_BD": "",
            "WCM_NOVO_BD_ARQUIVOS": ""
        },

        1: {
            # WebCamara
            "BD_WEBCAMARA": "",
            "BD_WEBCAMARA_ARQUIVOS": "",

            # WCM antigo
            "HOST_WCM": WCM_IP,
            "PORT_WCM": WCM_PORTA,
            "WCM_BD": WCM_REG_NOME,
            "WCM_BD_ARQUIVOS": WCM_ARQ_NOME,

            # Novo WCM
            "HOST_WCM_NOVO": "",
            "PORT_WCM_NOVO": "",
            "LOGIN_WCM_NOVO": "",
            "SENhA_WCM_NOVO": "",
            "WCM_NOVO_BD": "",
            "WCM_NOVO_BD_ARQUIVOS": ""
        },

        2: {
            # WebCamara
            "BD_WEBCAMARA": "",
            "BD_WEBCAMARA_ARQUIVOS": "",

            # WCM antigo
            "HOST_WCM": "",
            "PORT_WCM": "",
            "WCM_BD": "",
            "WCM_BD_ARQUIVOS": "",

            # Novo WCM
            "HOST_WCM_NOVO": NOVOWCM_IP,
            "PORT_WCM_NOVO": NOVOWCM_PORTA,
            "LOGIN_WCM_NOVO": NOVOWCM_LOGIN_CRIPTOGRAFADO,
            "SENhA_WCM_NOVO": NOVOWCM_SENHA_CRIPTOGRAFADO,
            "WCM_NOVO_BD": NOVOWCM_REG_NOME,
            "WCM_NOVO_BD_ARQUIVOS": NOVOWCM_ARQ_NOME
        }
    }

    caminho = encontrarArquivo(str(versaovotacao))
    
    if not arquivo_existe(caminho):
        return

    conexoes = CONEXOES_BANCO.get(sistemaconexao)

    if not conexoes:
        return

    for constante, valor in conexoes.items():
        sobrescreverArquivo(
            caminho,
            TEXTOAPAGADO=f"define('{constante}', '');",
            TEXTONOVO=f"define('{constante}', '{valor}');"
        )

    print(atc("\n Arquivo sobrescrito com sucesso! Conexão reescrita pro banco correto de homologação!","GREEN","SIM"))
    pause()

def ALTERAR_STATUS_SESSAO(ODB=None):
    if not ODB:
        while True:
            DB = input(atc("\n Informe o nome do banco: ", "YELLOW", "SIM"))
            if banco_nao_digitado(DB):
                break
            if banco_nao_existe(DB):
                break
            if not ja_importou_uma_sessao(str(DB)):
                break
            else:
                AlterarStatusSessao(DB)
                print(atc('\n Query executada com sucesso!, status da sessão alterado!',"GREEN","SIM"))
                pause()
                break
    else:
        AlterarStatusSessao(ODB)

def REDEFINIR_SENHA_VOTACAO(ODB=None):
    if not ODB:
        while True:
            DB = input(atc("\n Informe o nome do banco: ", "YELLOW", "SIM"))
            if banco_nao_digitado(DB):
                break
            if banco_nao_existe(DB):
                break
            if not ja_importou_uma_sessao(str(DB)):
                break
            else:
                AlterarSenhasVotacao(DB)
                print(atc('\n Query executada com sucesso!, Senhas alteradas para "123"!',"GREEN","SIM"))
                pause()
                break

def PREENCHER_REGISTRO_FREQUENCIA(ODB=None):
    if not ODB:
        while True:
            DB = input(atc("\n Informe o nome do banco: ", "YELLOW", "SIM"))
            if banco_nao_digitado(DB):
                break
            if banco_nao_existe(DB):
                break
            if not ja_importou_uma_sessao(str(DB)):
                break
            else:
                RegistrarFrequenciaDosVereadores(DB)
                print(atc('\n Query executada com sucesso!, Todos os vereadores estão presentes!',"GREEN","SIM"))
                pause()
                break
    else:
        RegistrarFrequenciaDosVereadores(ODB)


def RESETAR_PAGEFLIP(ODB=None):
    if not ODB:
        while True:
            DB = input(atc("\n Informe o nome do banco: ", "YELLOW", "SIM"))
            if banco_nao_digitado(DB):
                break
            if banco_nao_existe(str(DB)):
                break
            else:
                AjustarLinkPageFlip(DB)
                print(atc('\n Query executada com sucesso!, Link do PageFlip setado pro ".32"!',"GREEN","SIM"))
                pause()
                break
    else:
        AjustarLinkPageFlip(ODB)


def PAINEL_VOTACAO(servidor):
    while True:
        cls()
        print(atc("", "CYAN", "SIM"))
        print()
        print(centraliza(" PAINEL VOTAÇÃO (DEFINA OQUE DESEJA) ", "="))
        print(atc("", "CYAN", "SIM"))
        print(centraliza("Redefinir conexão do banco            DIGITE...           [1]", " "))
        print(centraliza("Redefinir Config PageFlip             DIGITE...           [2]", " "))
        print(centraliza("Limitar importação                    DIGITE...           [3]", " "))
        print(atc('',"CYAN", 'NAO'))
        print(centraliza("Alterar status da sessão              DIGITE...           [4]", " "))
        print(centraliza("Redefinir senhas dos vereadores       DIGITE...           [5]", " "))
        print(centraliza("Preencher registro de frequencias     DIGITE...           [6]", " "))
        print(atc('',"YELLOW", 'NAO'))

        print(centraliza("Ajustar por completo                  DIGITE...           [7]", " "))
        print(atc("", "BLACK", "SIM"))
        print(centraliza("Voltar ao painel                      DIGITE...           [X]", " "))
        print(atc("", "CYAN", "SIM"))
        print(centraliza(f" [{servidor}] ", "="))
        print()
        resposta = input("> ")
        match str(resposta).strip().lower():
            case "1":
                versaovotacao = input(atc("\n Digite a versão do votação: ", "YELLOW", "SIM"))
                caminho = encontrarArquivo(str(versaovotacao))
                if arquivo_existe(caminho):
                    TIPOMIGRACAO = perguntarSistema()
                    match TIPOMIGRACAO:
                        case "ImportacaoExportacao":
                            PREENCHER_CONEXAO_BANCO(versaovotacao, 0)
                        case "ImportacaoExportacaoWcm":
                            PREENCHER_CONEXAO_BANCO(versaovotacao, 1)
                        case _:
                            PREENCHER_CONEXAO_BANCO(versaovotacao, 2)
            case "2":
                RESETAR_PAGEFLIP()
            case "3":
                LIMITAR_IMPORTACAO_POR_GRUPO()
            case "4":
                ALTERAR_STATUS_SESSAO()
            case "5":
                REDEFINIR_SENHA_VOTACAO()
            case "6":
                PREENCHER_REGISTRO_FREQUENCIA()
            case "7":
                DB = input(atc("\n Digite o nome do banco: ", "YELLOW", "SIM"))
                if banco_nao_digitado(str(DB)):
                    pass
                elif banco_nao_existe(str(DB)):
                    pass
                elif not ja_importou_uma_sessao(str(DB)):
                    pass
                else:
                    if "novowcm" in DB:
                        LIMITAR_IMPORTACAO_POR_GRUPO("ImportacaoExportacaoWcmNovo", DB)
                    elif "webcamara" in DB:
                        LIMITAR_IMPORTACAO_POR_GRUPO("ImportacaoExportacao", DB)
                    else:
                        LIMITAR_IMPORTACAO_POR_GRUPO(None, DB)
                    REDEFINIR_SENHA_VOTACAO(DB)
                    RESETAR_PAGEFLIP(DB)
                    ALTERAR_STATUS_SESSAO(DB)
                    print(atc('',"GREEN","SIM"))
                    print(" Todas as queries foram executadas com sucesso!\n")
                    print(atc(' [1] - Senhas redefinidas.',"GREEN","NAO"))
                    print(" [2] - Pageflip resetado.")
                    print(' [3] - Sessão "Em Andamento".')
                    print(' [4] - Bloqueada importação de outros tipos.')
                    pause()
            case "x":
                break
            case _:
                pass


def CLONAR_DB():
    while True:
        cls()
        print()
        print(centraliza(" CLONAGEM / RESTAURAÇÃO DE BANCO ", "="))
        print(atc("", "BLACK", "SIM"))
        print(centraliza(" Esse processo deleta e recria um banco novo do zero", " "))
        print(centraliza(" baseado na formatação e estrutura do banco destino ", " "))
        print(atc(centraliza(" ORIGEM = Banco base      DESTINO = Banco restaurado", " "), "GREEN", "NAO"))
        print()
        BANCO_ORIGEM = input(atc("\n Nome do banco [ORIGEM]: ", "YELLOW", "SIM")).strip().lower()
        BANCO_DESTINO = input(atc(" Nome do banco [DESTINO]: ", "YELLOW", "SIM")).strip().lower()
        if bancos_nao_digitados(BANCO_ORIGEM, BANCO_DESTINO):
            painel()     
        elif bancos_iguais(BANCO_ORIGEM, BANCO_DESTINO):
            painel()
        elif banco_nao_existe(BANCO_ORIGEM):
            painel()
        elif nao_tem_permissoes([
            'DROP',
            'CREATE',
            'SELECT',
            'INSERT',
            'ALTER',
            'INDEX',
            'TRIGGER',
            'EVENT',
            'CREATE VIEW',
            'SHOW VIEW']):
            painel()
        else:
            print()
            loading(" Iniciando clonagem e restauração do banco")
            ClonarBanco(BANCO_ORIGEM, BANCO_DESTINO)
            break



def CLONAR_TABELA():
    while True:
        cls()
        print(atc("", "BLUE", "SIM"))
        print(centraliza(" CLONAGEM DE TABELA DE BANCO ", "="))
        print(atc("", "BLACK", "SIM"))
        print(centraliza(" Esse processo cria uma nova tabela com os dados e ", " "))
        print(centraliza(" formatação do banco selecionado. (No caso da tabela ", " "))
        print(centraliza(" já existir, ela será deletada e depois recriada) ", " "))
        print(atc(centraliza(" ORIGEM = Banco base      DESTINO = Banco restaurado", " "), "GREEN", "NAO"))
        print("\n")
        BANCO_ORIGEM  = input(atc(" Nome do banco [ORIGEM]: ", "BLUE", "SIM")).strip().lower()
        BANCO_DESTINO = input(atc(" Nome do banco [DESTINO]: ", "BLUE", "SIM")).strip().lower()
        NOME_TABELA   = input(atc(" Nome da tabela do banco [ORIGEM]: ", "GREEN", "SIM")).strip().lower()
        if bancos_nao_digitados(BANCO_ORIGEM, BANCO_DESTINO):
            painel()
        if bancos_iguais(BANCO_ORIGEM, BANCO_DESTINO):
            painel()
        elif banco_nao_existe(BANCO_ORIGEM) or banco_nao_existe(BANCO_DESTINO):
            painel()
        elif tabela_nao_existe(BANCO_ORIGEM, NOME_TABELA):
            painel()    
        elif nao_tem_permissoes(['DROP', 'CREATE', 'INSERT', 'SELECT']):
            painel()
        else:
            print()
            loading(" Iniciando clonagem da tabela do banco origem")
            ClonarTabela(BANCO_ORIGEM, BANCO_DESTINO, NOME_TABELA)
            break


def GERAR_ARQUIVO_DUMP():
    while True:
        cls()
        print(atc("", "BLUE", "SIM"))
        print(centraliza(" GERAÇÃO DE ARQUIVO .SQL COM BANCO DO SERVIDOR ", "="))
        print(atc("", "BLACK", "SIM"))
        print(centraliza(" Informe o nome do banco que deseja gerar o dump e o ", " "))
        print(centraliza(" local que deseja gerar o dump", " "))
        # print(centraliza(" já existir, ela será deletada e depois recriada) ", " "))
        print("\n")
        DB = input(atc(" Nome do banco [DUMP]: ", "BLUE", "SIM")).strip().lower()
        # print("")
        PASTA = input(atc(" Caminho da pasta: ", "YELLOW", "SIM")).strip().lower()
        if banco_nao_digitado(DB):
            painel()
        elif pasta_invalida(PASTA):
            painel()
        elif banco_nao_existe(DB):
            painel()
        elif nao_tem_permissoes(['SELECT','SHOW VIEW','TRIGGER','EVENT']):
            painel()
        else:
            print()
            loading(" Iniciando geração do arquivo dump na pasta")
            GerarDump(DB, PASTA)
            break

def COLETAR_DUMP():
    while True:
        cls()
        print(atc("", "BLUE", "SIM"))
        print(centraliza(" COLETA DE DUMP LOCAL PARA CLONAGEM ", "="))
        print(atc("", "BLACK", "SIM"))
        print(centraliza(" Informe o nome do banco que deseja criar no servidor ", " "))
        print(centraliza(" e o local que será coletado e lido o arquivo dump", " "))
        print("\n")
        DB = input(atc(" Nome do banco gerado [SERVIDOR]: ", "BLUE", "SIM")).strip().lower()
        CAMINHO_DUMP = input(atc(" Caminho pasta do arquivo [DUMP]: ", "YELLOW", "SIM")).strip().lower()
        # print("")
        if banco_nao_digitado(DB):
            painel()
        elif not arquivo_dump_valido(CAMINHO_DUMP):
            painel()
        elif nao_tem_permissoes([
            'DROP',
            'CREATE',
            'SELECT',
            'INSERT',
            'ALTER',
            'INDEX',
            'TRIGGER',
            'EVENT',
            'CREATE VIEW',
            'SHOW VIEW']):
            painel()
        else:
            print()
            loading(" Iniciando clonagem do arquivo dump no servidor")
            ExtrairDump(CAMINHO_DUMP, DB)
            break


def painel(servidor=str(Connection["host"])):
    while True:
        cls()
        print(atc("", "BLUE", "SIM"))
        print()
        print(centraliza(" PAINEL DB (DEFINA OQUE DESEJA) ", "="))
        print()
        print(atc("", "BLUE", "SIM"))
        print(centraliza("Clonar um banco a partir de outro        DIGITE...           [1]", " "))
        print(centraliza("Clonar uma tabela de outro banco         DIGITE...           [2]", " "))
        print(atc(centraliza("Gerar um arquivo dump de um banco        DIGITE...           [3]", " "), "BLACK", "SIM"))
        print(atc(centraliza("Extrair um arquivo dump e gerar banco    DIGITE...           [4]", " "), "BLACK", "SIM"))
        print(atc("", "YELLOW", "NAO"))
        print(centraliza("Acessar painel Votação                   DIGITE...           [5]", " "))
        print(atc("", "BLACK", "SIM"))
        print(centraliza("Fechar painel                            DIGITE...           [X]", " "))
        print(atc("", "BLUE", "SIM"))
        print()
        print(centraliza(f" [{servidor}] ", "="))
        print()
        resposta = input("> ")
        match str(resposta).strip().lower():
            case "x":
                break
            case "1":
                CLONAR_DB()
            case "2":
                CLONAR_TABELA()
            case "3":
                GERAR_ARQUIVO_DUMP()
            case "4":
                COLETAR_DUMP()
            case "5":
                PAINEL_VOTACAO(servidor=str(Connection["host"]))
            case _:
                pass


painel()


