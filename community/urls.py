from rest_framework.routers import DefaultRouter

from .views import ChiefViewSet, EventViewSet, NewsArticleViewSet, ProductViewSet

router = DefaultRouter()
router.register("chiefs", ChiefViewSet, basename="chief")
router.register("products", ProductViewSet, basename="product")
router.register("news", NewsArticleViewSet, basename="news")
router.register("events", EventViewSet, basename="event")

urlpatterns = router.urls
