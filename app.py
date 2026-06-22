from flask import Flask, render_template, request, send_file
from fpdf import FPDF
import os

app = Flask(__name__)

class ReceitaPDF(FPDF):
    def header(self):
        # Caminho da imagem do seu cabeçalho limpo do Canva
        caminho_imagem = os.path.join('static', 'imagens', 'cabecalho vetplus 2.0.png')
        
        if os.path.exists(caminho_imagem):
            self.image(caminho_imagem, x=0, y=0, w=210)
        
        # Onde o primeiro card vai começar (abaixo do cabeçalho)
        self.set_y(50) 

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/gerar-pdf', methods=['POST'])
def gerar_pdf():
    # Coletando os dados do formulário HTML
    animal_nome = request.form.get('animal_nome', '')
    animal_especie = request.form.get('animal_especie', '')
    animal_raca = request.form.get('animal_raca', '')
    animal_sexo = request.form.get('animal_sexo', '')
    animal_idade = request.form.get('animal_idade', '')
    animal_peso = request.form.get('animal_peso', '')
    tutor_nome = request.form.get('tutor_nome', '')
    tutor_cpf = request.form.get('tutor_cpf', '')
    tutor_endereco = request.form.get('tutor_endereco', '')
    conteudo_html = request.form.get('conteudo', '')

    # Limpeza básica do texto
    texto_limpo = conteudo_html.replace('<p>', '').replace('</p>', '\n').replace('<br />', '\n')

    # Inicializando o PDF
    pdf = ReceitaPDF()
    pdf.add_page()
    
    # Configuração de estilo dos Cards Geométricos
    y_cards = 50  
    altura_card = 40 
    pdf.set_draw_color(100, 150, 166)
    pdf.set_line_width(0.4)

       # --- CARD 1: ANIMAL (Esquerda) ---
    # Desenhamos o retângulo primeiro
    pdf.rect(x=10, y=y_cards, w=90, h=altura_card, style="D", round_corners=True)
    
    # Forçamos o posicionamento do título logo após o desenho
    pdf.set_xy(10, y_cards + 2)
    pdf.set_font("Helvetica", style="B", size=11)
    pdf.cell(90, 8, txt="Dados do Animal", align="C")
    
    # Forçamos o posicionamento dos dados internos
    pdf.set_xy(10, y_cards + 11)
    pdf.set_font("Helvetica", size=8.5)
    pdf.multi_cell(90, 4.5, txt=f"Nome: {animal_nome}\nEspecie: {animal_especie}\nRaca: {animal_raca}\nSexo: {animal_sexo} | Peso: {animal_peso}kg", align="C")

    # --- CARD 2: RESPONSÁVEL (Direita) ---
    # Desenhamos o retângulo primeiro
    pdf.rect(x=110, y=y_cards, w=90, h=altura_card, style="D", round_corners=True)
    
    # Forçamos o posicionamento do título
    pdf.set_xy(110, y_cards + 2)
    pdf.set_font("Helvetica", style="B", size=11)
    pdf.cell(90, 8, txt="Dados do Responsavel", align="C")
    
    # Forçamos o posicionamento dos dados internos
    pdf.set_xy(110, y_cards + 11)
    pdf.set_font("Helvetica", size=8.5)
    pdf.multi_cell(90, 4.5, txt=f"Nome: {tutor_nome}\nCPF: {tutor_cpf}\nEndereco: {tutor_endereco}", align="C")


    # --- TEXTO DA PRESCRIÇÃO ---
    y_prescricao = y_cards + altura_card + 10
    pdf.set_y(y_prescricao)
    
    pdf.set_font("Helvetica", style="B", size=12)
    pdf.cell(0, 8, txt="Instruções Gerais de Tratamento:", ln=True)
    
    pdf.set_font("Helvetica", size=10)
    pdf.multi_cell(0, 5, txt=texto_limpo)
    
    caminho_pdf = "receita_gerada.pdf"
    pdf.output(caminho_pdf)
    return send_file(caminho_pdf, as_attachment=False)

if __name__ == '__main__':
    app.run(debug=True)