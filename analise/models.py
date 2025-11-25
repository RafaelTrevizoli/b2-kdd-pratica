from django.db import models

class Paciente(models.Model):
    id_paciente = models.CharField(max_length=10)
    idade = models.IntegerField()
    sexo = models.CharField(max_length=1, choices=[('M', 'Masculino'), ('F', 'Feminino')])
    doenca = models.CharField(max_length=50)
    tipo_tratamento = models.CharField(max_length=50)
    adesao_tratamento = models.FloatField()
    nivel_glicose = models.FloatField()
    pressao_arterial = models.FloatField()
    efeitos_colaterais = models.BooleanField()
    melhoria_clinica = models.IntegerField()

    def __str__(self):
        return self.id_paciente
