from django.contrib import admin

from . import models


@admin.register(models.CollegeProfile)
class CollegeProfileAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return super().has_add_permission(request) and not models.CollegeProfile.objects.exists()


@admin.register(models.Department)
class DepartmentAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(models.Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ["name", "designation", "department", "order"]
    list_filter = ["department"]
    search_fields = ["name"]


@admin.register(models.Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ["name", "level", "duration", "fee"]
    list_filter = ["level"]


@admin.register(models.Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "publish_at", "expires_at"]
    list_filter = ["category"]
    search_fields = ["title", "body"]


@admin.register(models.Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ["title", "date", "place"]


@admin.register(models.Download)
class DownloadAdmin(admin.ModelAdmin):
    list_display = ["title", "kind", "year"]
    list_filter = ["kind", "year"]


class PhotoInline(admin.TabularInline):
    model = models.Photo
    extra = 3


@admin.register(models.Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ["title", "date"]
    inlines = [PhotoInline]


@admin.register(models.Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ["name", "contact", "received_at", "handled"]
    list_filter = ["handled"]
    readonly_fields = ["name", "contact", "message", "received_at"]

    def has_add_permission(self, request):
        return False
