# Carteirinha digital · Faculdade Sócrates (protótipo)

Protótipo de demonstração. Todos os dados são fictícios, e a carteirinha mostra de forma fixa a marca d'água "PROTÓTIPO · SEM VALIDADE".

## Estrutura

```
app.py              Streamlit: monta a tela e o painel "Dados de teste"
ui/app_ui.html      Interface: entrada, alunos, carteirinha (frente e verso), notas, frequência, QR
ui/qr.js            Gerador de QR Code (MIT, Kazuhiko Arase)
dados/alunos.json   Alunos de teste: nomes, curso, notas, frequência e foto
img/avatar_exemplo_1.png … _3.png   Fotos de exemplo
logo.png            Logo da faculdade (se não existir, aparece o símbolo)
.streamlit/config.toml   Tema
requirements.txt
```

## Login de teste

Na tela **Entrar**, digite a matrícula de um aluno de teste (por exemplo, 0000001-0) e a senha **1234**. Se preferir, toque no aluno da lista para a matrícula ser preenchida automaticamente. Para trocar a senha, altere `senha_teste` em `dados/alunos.json` ou use o campo no painel lateral.

## Como trocar os dados

- **Na hora da apresentação:** abra o painel lateral (seta no canto superior esquerdo) e use **Dados de teste**. Escolha o aluno, altere os campos e envie uma foto, se quiser. Depois clique em **Salvar e abrir carteirinha**. As alterações valem só para a sessão aberta.
- **De forma permanente:** edite `dados/alunos.json` ou troque as imagens em `img/`. Para gerar o arquivo a partir do painel, use **Baixar dados**.

O CPF fica sempre como 000.000.000-00 no protótipo.

## Rodar localmente

```
pip install -r requirements.txt
streamlit run app.py
```
