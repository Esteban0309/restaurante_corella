# store/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView, TokenVerifyView

from store.views.health    import health_check
from store.views.auth      import RegisterView, LogoutView
from store.views.user      import UserViewSet
from store.views.category  import CategoryViewSet
from store.views.product   import ProductViewSet
from store.views.order     import OrderViewSet
from store.serializers.auth import CustomTokenView

router = DefaultRouter()
router.register('usuarios',   UserViewSet,     basename='user')
router.register('categorias', CategoryViewSet, basename='category')
router.register('platos',      ProductViewSet,  basename='product')
router.register('pedidos',     OrderViewSet,    basename='order')

urlpatterns = [
    path('health/',             health_check),
    path('auth/register/',      RegisterView.as_view()),
    path('auth/login/',         CustomTokenView.as_view()),
    path('auth/token/refresh/', TokenRefreshView.as_view()),
    path('auth/token/verify/',  TokenVerifyView.as_view()),
    path('auth/logout/',        LogoutView.as_view()),
    path('', include(router.urls)),
]