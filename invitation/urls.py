from django.urls import path

from invitation import views

urlpatterns = [
    path('invite/<uuid:token>/',views.WeddingInvitationPage.as_view(),name='invitation')
]