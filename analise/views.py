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

    dados = Paciente.objects.all().values()
    df = pd.DataFrame(dados)

    labels = []
    values = []
    titulo = ""

    if df.empty:
        return render(request, "analise/grafico.html", {
            "labels": [],
            "values": [],
            "titulo": "Nenhum dado encontrado"
        })

    if tipo == "tratamento":
        resultado = df.groupby("tipo_tratamento")["melhoria_clinica"].mean()

        labels = [str(x) for x in resultado.index]
        values = [float(v) for v in resultado.values]

        titulo = "Melhora Clínica Média por Tipo de Tratamento"

    elif tipo == "sexo":
        resultado = df.groupby("sexo")["melhoria_clinica"].mean()

        labels = ["Masculino", "Feminino"]
        values = [float(v) for v in resultado.values]

        titulo = "Melhora Clínica Média por Sexo"

    elif tipo == "adesao_glicose":
        labels = [float(x) for x in df["adesao_tratamento"]]
        values = [float(x) for x in df["nivel_glicose"]]

        titulo = "Correlação entre Adesão (%) e Nível de Glicose"

    return render(request, "analise/grafico.html", {
        "labels": labels,
        "values": values,
        "titulo": titulo
    })
