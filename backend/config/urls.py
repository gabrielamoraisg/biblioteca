from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import SimpleRouter
from leitores.views import LeitorViewSet
from emprestimos.views import EmprestimoViewSet
from livros.views import livro_lista, livro_detalhe

router = SimpleRouter()
router.register('leitores', LeitorViewSet)
router.register('emprestimos', EmprestimoViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/livros/', livro_lista),
    path('api/livros/<int:pk>/', livro_detalhe),
]
