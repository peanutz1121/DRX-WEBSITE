from django.contrib import admin
from .models import Contact, PCRate, PilotPlan, SiteSettings, Song, Step, WhyPoint


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "platform", "username", "order", "active")
    list_editable = ("order", "active")


for _m in (PCRate, Step, WhyPoint, Song):
    admin.site.register(_m, type(f"{_m.__name__}Admin", (admin.ModelAdmin,), {
        "list_display": ("__str__", "order", "active"), "list_editable": ("order", "active")}))
admin.site.register(PilotPlan, type("PilotAdmin", (admin.ModelAdmin,), {
    "list_display": ("title", "tag", "order", "active"), "list_editable": ("order", "active")}))


@admin.register(SiteSettings)
class SiteAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()
