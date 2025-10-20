
from django.contrib import admin
from django.urls import path,include
from rest_framework import routers
from server.views import PaysViewSet, CompetitionViewSet, NiveauViewSet, EpreuveViewSet, AthleteViewSet

router = routers.DefaultRouter()
router.register(r'pays', PaysViewSet)
router.register(r'competitions', CompetitionViewSet)
router.register(r'niveaux', NiveauViewSet)
router.register(r'epreuves', EpreuveViewSet)
router.register(r'athletes', AthleteViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
