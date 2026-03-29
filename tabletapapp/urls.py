from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login, name="login"),
    path("menu/", views.menu, name="menu"),
    path("order/", views.order, name="order"),
    path("qrcode/", views.qrcode, name="qrcode"),
    path("restaurant/<int:restaurant_id>/", views.restaurant_details,name="restaurant_details"),
    # path('submit_order', views.),
    path('menu/<int:restaurant_id>/<int:table_number>/', views.menu_view, name='menu_view'),
    path('create-order/', views.create_order, name='create_order'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)