from rest_framework import viewsets, permissions
from rest_framework.pagination import CursorPagination
from .models import Item
from .serializers import ItemSerializer

class ItemCursorPagination(CursorPagination):
    page_size = 20
    ordering = "-created_at"

class ItemViewSet(viewsets.ModelViewSet):
    serializer_class = ItemSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = ItemCursorPagination

    def get_queryset(self):
        return Item.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
