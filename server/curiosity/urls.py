from django.urls import path
from . import views

urlpatterns = [
    # ——— User Endpoints ———
    path("submit/", views.CuriositySubmitView.as_view(), name="curiosity-submit"),
    path("my-applications/", views.MyCuriosityListView.as_view(), name="curiosity-my-list"),
    path("my-applications/<int:pk>/", views.MyCuriosityDetailView.as_view(), name="curiosity-my-detail"),
    path("my-applications/<int:pk>/update/", views.MyCuriosityUpdateView.as_view(), name="curiosity-my-update"),
    path("my-statistics/", views.MyCuriosityStatisticsView.as_view(), name="curiosity-my-stats"),
    path("<int:pk>/remarks/", views.append_curiosity_remark, name="curiosity-remark"),

    # ——— Admin Endpoints ———
    path("admin/applications/", views.AdminCuriosityListView.as_view(), name="curiosity-admin-list"),
    path("admin/applications/<int:pk>/", views.AdminCuriosityDetailView.as_view(), name="curiosity-admin-detail"),
    path("admin/applications/<int:pk>/update/", views.AdminCuriosityUpdateView.as_view(), name="curiosity-admin-update"),
    path("admin/statistics/", views.AdminCuriosityStatisticsView.as_view(), name="curiosity-admin-stats"),
]
