from rest_framework import mixins, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Chief, CommunityEvent, NewsArticle, Product
from .serializers import (
    ChiefSerializer,
    EventSerializer,
    NewsArticleSerializer,
    NewsCommentWriteSerializer,
    ProductSerializer,
)


class ChiefViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Chief.objects.all()
    serializer_class = ChiefSerializer


class ProductViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    queryset = Product.objects.filter(is_published=True)
    serializer_class = ProductSerializer


class NewsArticleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = NewsArticle.objects.all()
    serializer_class = NewsArticleSerializer

    @action(detail=True, methods=["post"])
    def comments(self, request, pk=None):
        article = self.get_object()
        serializer = NewsCommentWriteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(article=article)
        return Response(
            NewsArticleSerializer(article, context=self.get_serializer_context()).data,
            status=201,
        )


class EventViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CommunityEvent.objects.all()
    serializer_class = EventSerializer
