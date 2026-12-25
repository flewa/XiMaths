from django.contrib import admin
from django.urls import path

from accounts.admin_code import code_view
from accounts.forms import LimitedAdminLoginForm

from .api import api

# L'admin sert aux modérateurs : à leurs couleurs plutôt qu'à celles de Django.
admin.site.site_header = "XiMaths · modération"
admin.site.site_title = "XiMaths"
admin.site.index_title = "Administration"
admin.site.login_form = LimitedAdminLoginForm

urlpatterns = [
    path("admin/code/", code_view, name="admin-code"),
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]
