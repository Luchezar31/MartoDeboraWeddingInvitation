from django.urls import path

from invitation import views

urlpatterns = [
    path('invite/<slug:token>/',views.InvitationView.as_view(),name='invitation'),
    path('invite/',views.InvitationView.as_view(),name='invitation-denied')
]


