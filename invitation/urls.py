from django.urls import path

from invitation import views

urlpatterns = [
    path('invite/',views.WeddingInvitationPage.as_view(),name='invitation')
]


