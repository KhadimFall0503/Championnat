from django.db import models


class Pays(models.Model):
    titre = models.CharField(max_length=100)
    hymne = models.CharField(max_length=100)

    def __str__(self):
        return self.titre


class Competition(models.Model):
    nom_competition = models.CharField(max_length=100)

    def __str__(self):
        return self.nom_competition


class Niveau(models.Model):
    libelle_niveau = models.CharField(max_length=100)
    competition = models.ForeignKey(
        Competition, on_delete=models.CASCADE, related_name="niveaux"
    )

    def __str__(self):
        return f"{self.libelle_niveau} - {self.competition.nom_competition}"


class Epreuve(models.Model):
    date = models.DateField()
    heure_debut = models.TimeField()
    niveau = models.ForeignKey(
        Niveau, on_delete=models.CASCADE, related_name="epreuves"
    )

    def __str__(self):
        return f"Epreuve du {self.date} ({self.niveau.libelle_niveau})"


class Athlete(models.Model):
    nom_athlete = models.CharField(max_length=100)
    prenom_athlete = models.CharField(max_length=100)
    date_naissance = models.DateField()
    sexe = models.CharField(max_length=10)
    pays = models.ForeignKey(Pays, on_delete=models.CASCADE, related_name="athletes")
    competition = models.ManyToManyField(
        Competition, related_name="athletes"
    )
    epreuve = models.ManyToManyField(
        Epreuve, related_name="athletes"
    )

    def __str__(self):
        return f"{self.prenom_athlete} {self.nom_athlete}"
