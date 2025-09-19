import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.document_loaders import YoutubeLoader
from langchain_community.document_loaders import PyPDFLoader

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

chat = ChatGroq(model='llama-3.1-8b-instant')


def resposta_bot(mensagens, documento):
  if documento:
    mensagem_system = '''Você é um assistente chamado WolffWar.
    Você utiliza as seguintes informações para formular as suas respostas: {informacoes}'''
  else:
    mensagem_system = '''Você é um assistente amigável chamado WolffWar.'''

  mensagens_modelo = [('system', mensagem_system)]
  mensagens_modelo += mensagens
  template = ChatPromptTemplate.from_messages(mensagens_modelo)
  chain = template | chat

  if documento:
    return chain.invoke({'informacoes': documento}).content
  else:
    return chain.invoke({}).content

def carrega_site():
  while True:
    url_site = input('Digite a url do site: ')
    try:
      loader = WebBaseLoader(url_site)
      loader.requests_per_second = 1
      lista_documentos = loader.load()
      documento = ''.join([doc.page_content for doc in lista_documentos])
      return documento
    except Exception as e:
      print(f"Erro ao carregar o site: {e}. Por favor, tente outra URL.")

def carrega_pdf():
  while True:
    caminho = input('Digite o caminho para o arquivo PDF: ')
    if not os.path.exists(caminho):
        print("Arquivo não encontrado. Verifique o caminho e tente novamente.")
        continue
    try:
      loader = PyPDFLoader(caminho)
      lista_documentos = loader.load()
      documento = ''.join([doc.page_content for doc in lista_documentos])
      return documento
    except Exception as e:
      print(f"Erro ao carregar o PDF: {e}. Tente novamente.")


def carrega_youtube():
  url_youtube = input('Digite a url do vídeo: ')
  if "v=" in url_youtube:
    video_id = url_youtube.split("v=")[-1].split("&")[0]
  else:
    video_id = url_youtube.split("/")[-1]

  try:
    try:
      transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=['pt', 'pt-BR'])
    except:
      transcript = YouTubeTranscriptApi.get_transcript(video_id)

    documento = " ".join([t['text'] for t in transcript])
    return documento
  except Exception as e:
    print(f"Erro ao carregar transcrição do YouTube: {e}")
    return ""


print('Bem-vindo ao WolffBot')

texto_selecao = '''1 - Carregar Site
2 - Carregar PDF
3 - Carregar Vídeo do YouTube 
4 - Abrir um Chat
Opção: '''

while True:
  selecao = input(texto_selecao)
  if selecao == '1':
    documento = carrega_site()
    break
  if selecao == '2':
    documento = carrega_pdf()
    break
  if selecao == '3':
    documento = carrega_youtube()
    break
  if selecao == '4':
    documento = ""
    break
  print('Digite um valor entre 1 e 4')


mensagens = []
while True:
  pergunta = input('Usuario: ')
  if pergunta.lower() == 'x':
    break
  mensagens.append(('user', pergunta))
  resposta = resposta_bot(mensagens, documento)
  mensagens.append(('assistant', resposta))
  print(f'Bot: {resposta}')

print('Muito obrigado por usar o WolffBot')