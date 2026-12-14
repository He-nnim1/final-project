"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from HomeQuest import views
from finalproject import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('add-house', views.add, name='add'),
    path('delete-house/<int:id>', views.delete_house, name='delete'),
    path('edit-house/<int:id>', views.edit_house, name='edit'),
    path('details/<int:id>', views.details, name='details'),
    path('favorite/<int:house_id>/', views.toggle_favorite, name='toggle_favorite'),
    path('my-favorites/', views.my_favorites, name='my_favorites'),
    path('available-homes/', views.available_homes, name='available_homes'),
    path('enquire/<int:id>/', views.enquire_about_house, name='enquire_about_house'),
    path('landlord-request/', views.landlord_request, name='landlord_request'),
    path('my-listings/', views.my_listings, name='my_listings'),
    path('accounts/login', views.signin, name='login'),
    path('accounts/signup', views.signup, name='signup'),
    path('accounts/logout', views.signout, name='sign-out'),

    path('accounts/', include('django.contrib.auth.urls')), #django.urls

]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


