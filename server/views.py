from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Pays, Competition, Niveau, Epreuve, Athlete
from .serializers import (
    PaysSerializer,
    CompetitionSerializer,
    NiveauSerializer,
    EpreuveSerializer,
    AthleteSerializer,
)

# Create your views here.
class PaysViewSet(viewsets.ModelViewSet):
    queryset = Pays.objects.all()
    serializer_class = PaysSerializer
    permission_classes = [IsAuthenticated]
    
class CompetitionViewSet(viewsets.ModelViewSet):
    queryset = Competition.objects.all()
    serializer_class = CompetitionSerializer
    permission_classes = [IsAuthenticated]

class NiveauViewSet(viewsets.ModelViewSet):
    queryset = Niveau.objects.all()
    serializer_class = NiveauSerializer
    permission_classes = [IsAuthenticated]

class EpreuveViewSet(viewsets.ModelViewSet):
    queryset = Epreuve.objects.all()
    serializer_class = EpreuveSerializer
    permission_classes = [IsAuthenticated]

class AthleteViewSet(viewsets.ModelViewSet):
    queryset = Athlete.objects.all()
    serializer_class = AthleteSerializer
    permission_classes = [IsAuthenticated]
