"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.db import router
from django.urls import include, path
from django.contrib.auth import views as auth_views
from rest_framework import routers
from ExpeditionApp.api_views import ExpeditionViewSet
from VehiculeApp.api_views import VehiculeViewSet
from OffreApp import views as offre_views

from OffreApp.api_views import OffreViewSet
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = routers.DefaultRouter()
router.register('expeditions', ExpeditionViewSet)
router.register('vehicules', VehiculeViewSet)
router.register('offres', OffreViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('expedition/', include('ExpeditionApp.urls')),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='offre/login.html'),
        name='login'
    ),
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='login'),
        name='logout'
    ),

    path('', include('EntrepriseApp.urls')),

    path("api/", include(router.urls)),

    path('api-auth/', include('rest_framework.urls')),
    path('api/auth/token/', obtain_auth_token),

    path('api/auth/jwt/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/jwt/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]