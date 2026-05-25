from flask import Flask, request

app = Flask(__name__)

# ==========================================
# PÁGINA PRINCIPAL
# ==========================================

@app.route("/")
def inicio():

    return """

<!DOCTYPE html>

<html lang="pt-br">

<head>

<meta charset="UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Sistema Python - Nicolas Holanda</title>

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
}

body{
    font-family:Arial;
    background:linear-gradient(135deg,#0f172a,#1e293b);
    min-height:100vh;
    color:white;
    padding:30px;
}

.container{
    max-width:900px;
    margin:auto;
}

.topo{
    text-align:center;
    margin-bottom:40px;
}

.faculdade{
    color:#94a3b8;
    margin-bottom:10px;
}

h1{
    font-size:42px;
    margin-bottom:10px;
    color:#38bdf8;
}

.subtitulo{
    color:#cbd5e1;
}

.card{
    background:rgba(255,255,255,0.05);

    backdrop-filter:blur(10px);

    border:1px solid rgba(255,255,255,0.1);

    padding:30px;

    border-radius:25px;

    margin-bottom:30px;

    box-shadow:
    0 10px 25px rgba(0,0,0,0.4),
    inset 0 1px 1px rgba(255,255,255,0.08);

    transition:0.3s;
}

.card:hover{
    transform:translateY(-5px);
}

h2{
    margin-bottom:15px;
    color:#38bdf8;
}

.descricao{
    color:#cbd5e1;
    margin-bottom:20px;
}

input{

    width:100%;

    padding:15px;

    margin-top:10px;

    margin-bottom:20px;

    border:none;

    border-radius:15px;

    background:#0f172a;

    color:white;

    font-size:16px;

    outline:none;

}

button{

    width:100%;

    padding:15px;

    border:none;

    border-radius:15px;

    background:linear-gradient(135deg,#38bdf8,#0ea5e9);

    color:white;

    font-size:17px;

    font-weight:bold;

    cursor:pointer;

    transition:0.3s;

    box-shadow:
    0 5px 15px rgba(14,165,233,0.4);

}

button:hover{

    transform:scale(1.02);

    opacity:0.95;

}

footer{

    text-align:center;

    margin-top:40px;

    color:#94a3b8;

    font-size:15px;

}

.criador{

    color:#38bdf8;

    font-weight:bold;

}

</style>

</head>

<body>

<div class="container">

<div class="topo">

<p class="faculdade">
Faculdade • GESTOR DE TECNOLOGIA DA INFORMACÃO
</p>

<h1>TRABALHO DE PYTHON</h1>

<p class="subtitulo">
Sistema Web desenvolvido utilizando Flask
</p>

</div>

<!-- ===================================== -->
<!-- EXERCÍCIO 1 -->
<!-- ===================================== -->

<div class="card">

<h2>1 • Cálculo de Idade</h2>

<p class="descricao">
Calcula a idade do usuário e verifica maioridade utilizando estruturas condicionais.
</p>

<form action="/idade">

<input
type="number"
name="nascimento"
placeholder="Digite seu ano de nascimento"
required>

<input
type="number"
name="atual"
placeholder="Digite o ano atual"
required>

<button type="submit">
Calcular Idade
</button>

</form>

</div>

<!-- ===================================== -->
<!-- EXERCÍCIO 2 -->
<!-- ===================================== -->

<div class="card">

<h2>2 • Conversor de Moeda</h2>

<p class="descricao">
Converte valores monetários utilizando números decimais.
</p>

<form action="/moeda">

<input
type="number"
step="0.01"
name="valor"
placeholder="Digite o valor estrangeiro"
required>

<input
type="number"
step="0.01"
name="cotacao"
placeholder="Digite a cotação"
required>

<button type="submit">
Converter Moeda
</button>

</form>

</div>

<!-- ===================================== -->
<!-- EXERCÍCIO 3 -->
<!-- ===================================== -->

<div class="card">

<h2>3 • Cálculo de IMC</h2>

<p class="descricao">
Calcula o índice de massa corporal do usuário.
</p>

<form action="/imc">

<input
type="number"
step="0.01"
name="peso"
placeholder="Digite seu peso"
required>

<input
type="number"
step="0.01"
name="altura"
placeholder="Digite sua altura"
required>

<button type="submit">
Calcular IMC
</button>

</form>

</div>

<footer>

Desenvolvido por
<span class="criador">
Nicolas Keven Lopes de Holanda
</span>

</footer>

</div>

</body>

</html>

"""

# ==========================================
# RESULTADO IDADE
# ==========================================

@app.route("/idade")
def idade():

    nascimento = int(request.args.get("nascimento"))
    atual = int(request.args.get("atual"))

    idade = atual - nascimento

    if idade >= 18:
        status = "MAIOR de idade"
    else:
        status = "MENOR de idade"

    return f"""

<body style="
background:#0f172a;
color:white;
font-family:Arial;
display:flex;
justify-content:center;
align-items:center;
height:100vh;
">

<div style="
background:#1e293b;
padding:40px;
border-radius:25px;
text-align:center;
width:400px;
box-shadow:0 10px 25px rgba(0,0,0,0.5);
">

<h1 style="color:#38bdf8;">
Resultado
</h1>

<h2>
Você possui {idade} anos
</h2>

<h2>
Status: {status}
</h2>

<br>

<a href="/" style="
color:#38bdf8;
font-size:18px;
text-decoration:none;
">
Voltar
</a>

</div>

</body>

"""

# ==========================================
# RESULTADO MOEDA
# ==========================================

@app.route("/moeda")
def moeda():

    valor = float(request.args.get("valor"))
    cotacao = float(request.args.get("cotacao"))

    convertido = valor * cotacao

    return f"""

<body style="
background:#0f172a;
color:white;
font-family:Arial;
display:flex;
justify-content:center;
align-items:center;
height:100vh;
">

<div style="
background:#1e293b;
padding:40px;
border-radius:25px;
text-align:center;
width:400px;
box-shadow:0 10px 25px rgba(0,0,0,0.5);
">

<h1 style="color:#38bdf8;">
Conversão
</h1>

<h2>
Valor convertido:
</h2>

<h1 style="color:#38bdf8;">
R$ {convertido:.2f}
</h1>

<br>

<a href="/" style="
color:#38bdf8;
font-size:18px;
text-decoration:none;
">
Voltar
</a>

</div>

</body>

"""

# ==========================================
# RESULTADO IMC
# ==========================================

@app.route("/imc")
def imc():

    peso = float(request.args.get("peso"))
    altura = float(request.args.get("altura"))

    resultado = peso / (altura ** 2)

    if resultado < 18.5:
        diagnostico = "Abaixo do peso"

    elif resultado < 25:
        diagnostico = "Peso normal"

    elif resultado < 30:
        diagnostico = "Sobrepeso"

    else:
        diagnostico = "Obesidade"

    return f"""

<body style="
background:#0f172a;
color:white;
font-family:Arial;
display:flex;
justify-content:center;
align-items:center;
height:100vh;
">

<div style="
background:#1e293b;
padding:40px;
border-radius:25px;
text-align:center;
width:400px;
box-shadow:0 10px 25px rgba(0,0,0,0.5);
">

<h1 style="color:#38bdf8;">
Resultado IMC
</h1>

<h2>
IMC: {resultado:.2f}
</h2>

<h2>
{diagnostico}
</h2>

<br>

<a href="/" style="
color:#38bdf8;
font-size:18px;
text-decoration:none;
">
Voltar
</a>

</div>

</body>

"""

# ==========================================
# INICIAR SERVIDOR
# ==========================================

if __name__== "__main__":
    app.run(host="0.0.0.0", port=5000)