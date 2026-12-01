from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Emprestimo
from .serializers import EmprestimoSerializer

class EmprestimoViewSet(ModelViewSet):
    queryset = Emprestimo.objects.select_related('leitor', 'livro').all()
    serializer_class = EmprestimoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status__iexact=status)
        return queryset

    @action(detail=False, methods=['get'])
    def ativos(self, request):
        queryset = self.queryset.filter(status='EMPRESTADO')
        return Response(self.get_serializer(queryset, many=True).data)
