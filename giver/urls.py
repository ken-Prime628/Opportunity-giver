
from django.contrib import admin
from django.urls import path
from. import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),

    path("dashboard/", views.dashboard, name="dashboard"),

    path("portfolio/create/", views.create_portfolio, name="create_portfolio"),

    path("portfolio/<int:pk>/", views.portfolio_result, name="portfolio_result"),

    path("send-to-employers/<int:pk>/", views.send_to_employers, name="send_to_employers"),


]
