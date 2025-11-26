from django.shortcuts import render
from .models import Paciente
import pandas as pd

def home(request):
    return render(request, 'analise/home.html')


def dataset(request):
    pacientes = Paciente.objects.all()
    return render(request, 'analise/dataset.html', {"pacientes": pacientes})


def escolher_analise(request):
    return render(request, 'analise/escolher_analise.html')


def resultado_analise(request):
    tipo = request.GET.get("tipo_analise")

    filtro_sexo = request.GET.get("filtro_sexo")
    filtro_doenca = request.GET.get("filtro_doenca")
    filtro_tratamento = request.GET.get("filtro_tratamento")

    dados = Paciente.objects.all().values()
    df = pd.DataFrame(dados)

    # Aplicar filtros opcionais
    if filtro_sexo:
        df = df[df["sexo"] == filtro_sexo]

    if filtro_doenca:
        df = df[df["doenca"] == filtro_doenca]

    if filtro_tratamento:
        df = df[df["tipo_tratamento"] == filtro_tratamento]

    if df.empty:
        return render(request, "analise/grafico.html", {
            "labels": [],
            "values": [],
            "titulo": "Nenhum dado encontrado para os filtros selecionados",
            "tabela": []
        })

    labels = []
    values = []
    titulo = ""
    tabela = []

    if tipo == "tratamento":
        resultado = df.groupby("tipo_tratamento")["melhoria_clinica"].mean()

        labels = [str(x) for x in resultado.index]
        values = [float(v) for v in resultado.values]

        tabela = resultado.reset_index().rename(columns={"melhoria_clinica": "Media Melhora"}).to_dict(orient="records")

        titulo = "Melhora Clínica Média por Tipo de Tratamento"

    elif tipo == "sexo":
        resultado = df.groupby("sexo")["melhoria_clinica"].mean()

        labels = ["Masculino", "Feminino"]
        values = [float(v) for v in resultado.values]

        tabela = resultado.reset_index().rename(columns={"melhoria_clinica": "Media Melhora"}).to_dict(orient="records")

        titulo = "Melhora Clínica Média por Sexo"

    elif tipo == "adesao_glicose":
        labels = [float(x) for x in df["adesao_tratamento"]]
        values = [float(x) for x in df["nivel_glicose"]]

        tabela = df[["adesao_tratamento", "nivel_glicose"]].to_dict(orient="records")

        titulo = "Correlação entre Adesão (%) e Nível de Glicose"

    return render(request, "analise/grafico.html", {
        "labels": labels,
        "values": values,
        "titulo": titulo,
        "tabela": tabela
    })
