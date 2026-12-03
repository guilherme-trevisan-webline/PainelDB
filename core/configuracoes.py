
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=".env")

Connection = {
    "host": os.getenv("HOST"),
    "port": int(os.getenv("PORT")),
    "user": os.getenv("USER"),
    "password": os.getenv("PASSWORD"),
    "charset": "utf8"
}

SENHAVT = os.getenv("SENHA_VOTACAO")
LINKPAGE = os.getenv("LINK_PAGEFLIP")
PASTABASEVT = os.getenv("PASTA_BASE_VOTACAO")

# WebCamara
WEBCAMARA_REG_NOME = os.getenv("WEBCAMARA_REG_NOME")
WEBCAMARA_ARQ_NOME = os.getenv("WEBCAMARA_ARQ_NOME")

# WCM antigo
WCM_IP = os.getenv("WCM_IP")
WCM_PORTA = os.getenv("WCM_PORTA")
WCM_REG_NOME = os.getenv("WCM_REG_NOME")
WCM_ARQ_NOME = os.getenv("WCM_ARQ_NOME")

# Novo WCM
NOVOWCM_IP = os.getenv("NOVOWCM_IP")
NOVOWCM_PORTA = os.getenv("NOVOWCM_PORTA")
NOVOWCM_REG_NOME = os.getenv("NOVOWCM_REG_NOME")
NOVOWCM_ARQ_NOME = os.getenv("NOVOWCM_ARQ_NOME")
NOVOWCM_LOGIN_CRIPTOGRAFADO = os.getenv("NOVOWCM_LOGIN_CRIPTOGRAFADO")
NOVOWCM_SENHA_CRIPTOGRAFADO = os.getenv("NOVOWCM_SENHA_CRIPTOGRAFADO")
