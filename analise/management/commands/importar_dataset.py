from django.core.management.base import BaseCommand
import pandas as pd
from analise.models import Paciente

class Command(BaseCommand):
    help = "Importa o dataset CSV para o banco de dados"

    def handle(self, *args, **kwargs):
        df = pd.read_csv("analise/dados/dataset_pacientes.csv")

        for _, row in df.iterrows():
            Paciente.objects.create(
                id_paciente=row["ID_Paciente"],
                idade=row["Idade"],
                sexo=row["Sexo"],
                doenca=row["Doenca"],
                tipo_tratamento=row["Tipo_Tratamento"],
                adesao_tratamento=row["Adesao_Tratamento"],
                nivel_glicose=row["Nivel_Glicose"],
                pressao_arterial=row["Pressao_Arterial"],
                efeitos_colaterais=True if row["Efeitos_Colaterais"] == "Sim" else False,
                melhoria_clinica=row["Melhora_Clinica"],
            )

        self.stdout.write(self.style.SUCCESS("Dataset importado com sucesso!"))
