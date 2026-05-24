from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, PDFDocumentViewSet

router = DefaultRouter()

router.register('categories', CategoryViewSet)
router.register('pdfs', PDFDocumentViewSet)

urlpatterns = router.urls