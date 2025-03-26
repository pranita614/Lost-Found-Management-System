from django.urls import path ,include
from . import views
from django.conf.urls.static import static
from django.conf import settings

app_name="Claim"

urlpatterns = [
    path('<int:id>/',views.claimNow , name="claimNow"),
    path('<int:id>/edit/',views.editFoundItem , name="editFoundItem"),


]+static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)
