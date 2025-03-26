from django.contrib import admin
from django.urls import path ,include
from . import views
from django.conf.urls.static import static
from django.conf import settings

app_name="LostAndFound"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home , name="home"),
    path('reportFound/',include("apps.found.urls")),
    path("foundLostItems/",views.foundLostItems , name ="foundLostItem"),
    path('accounts/',include("apps.accounts.urls")),
    path('claimNow/',include("apps.claim.urls")),
    path('logout/',views.logout_view , name="logout"),
    path('search/',views.search,name="search")
]+static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)
