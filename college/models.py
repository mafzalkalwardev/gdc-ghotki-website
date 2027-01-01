from io import BytesIO
from pathlib import Path

from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.validators import FileExtensionValidator
from django.db import models
from django.db.models import Q
from django.utils import timezone
from PIL import Image, ImageOps

MAX_UPLOAD_MB = 5


def validate_size(file):
    if file.size > MAX_UPLOAD_MB * 1024 * 1024:
        raise ValidationError(f"File is larger than {MAX_UPLOAD_MB} MB.")


PDF_OR_IMAGE = [FileExtensionValidator(["pdf", "jpg", "jpeg", "png"]), validate_size]


def compress_image(field, max_side=1600):
    """Shrink a newly uploaded photo and re-save it as JPEG (also drops EXIF data)."""
    if not field or getattr(field, "_committed", True):
        return
    image = ImageOps.exif_transpose(Image.open(field)).convert("RGB")
    image.thumbnail((max_side, max_side))
    buffer = BytesIO()
    image.save(buffer, "JPEG", quality=80, optimize=True)
    field.save(f"{Path(field.name).stem}.jpg", ContentFile(buffer.getvalue()), save=False)


class CollegeProfile(models.Model):
    """One row holding the text that appears across the site."""

    motto = models.CharField(max_length=200, blank=True)
    history = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    affiliation = models.TextField(blank=True)
    principal_name = models.CharField(max_length=120, blank=True)
    principal_message = models.TextField(blank=True)
    principal_photo = models.ImageField(
        upload_to="principal/", blank=True, validators=[validate_size]
    )
    admission_banner = models.CharField(
        max_length=200, blank=True, help_text="Leave empty to hide the banner."
    )
    address = models.CharField(max_length=250, blank=True)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    timings = models.CharField(max_length=120, blank=True)
    map_url = models.URLField(blank=True)

    def __str__(self):
        return "College profile"

    def save(self, *args, **kwargs):
        self.pk = 1
        compress_image(self.principal_photo, 800)
        super().save(*args, **kwargs)


class Department(models.Model):
    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Faculty(models.Model):
    name = models.CharField(max_length=120)
    designation = models.CharField(max_length=120)
    qualification = models.CharField(max_length=200, blank=True)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="members")
    photo = models.ImageField(upload_to="faculty/", blank=True, validators=[validate_size])
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first.")

    class Meta:
        ordering = ["department__name", "order", "name"]
        verbose_name_plural = "faculty"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        compress_image(self.photo, 600)
        super().save(*args, **kwargs)


class Program(models.Model):
    class Level(models.TextChoices):
        INTERMEDIATE = "inter", "Intermediate"
        ASSOCIATE = "associate", "Associate degree"
        BS = "bs", "BS"

    name = models.CharField(max_length=120)
    level = models.CharField(max_length=10, choices=Level.choices, default=Level.INTERMEDIATE)
    duration = models.CharField(max_length=40, blank=True)
    subjects = models.TextField(blank=True)
    eligibility = models.TextField(blank=True)
    fee = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ["level", "name"]

    def __str__(self):
        return f"{self.name} ({self.get_level_display()})"


class NoticeQuerySet(models.QuerySet):
    def live(self):
        now = timezone.now()
        return self.filter(publish_at__lte=now).filter(
            Q(expires_at__isnull=True) | Q(expires_at__gt=now)
        )


class Notice(models.Model):
    class Category(models.TextChoices):
        ANNOUNCEMENT = "announcement", "Announcement"
        ADMISSION = "admission", "Admission"
        EXAM = "exam", "Examination"
        NEWS = "news", "News"

    title = models.CharField(max_length=200)
    category = models.CharField(
        max_length=20, choices=Category.choices, default=Category.ANNOUNCEMENT
    )
    body = models.TextField(blank=True)
    attachment = models.FileField(upload_to="notices/", blank=True, validators=PDF_OR_IMAGE)
    publish_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField(null=True, blank=True)

    objects = NoticeQuerySet.as_manager()

    class Meta:
        ordering = ["-publish_at"]

    def __str__(self):
        return self.title


class Event(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()
    place = models.CharField(max_length=120, blank=True)
    details = models.TextField(blank=True)

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return self.title


class Download(models.Model):
    class Kind(models.TextChoices):
        ADMISSION = "admission", "Admission form"
        CHALLAN = "challan", "Challan form"
        SYLLABUS = "syllabus", "Syllabus"
        DATESHEET = "datesheet", "Date sheet"
        TIMETABLE = "timetable", "Timetable"
        RESULT = "result", "Result"
        OTHER = "other", "Other"

    title = models.CharField(max_length=200)
    kind = models.CharField(max_length=20, choices=Kind.choices, default=Kind.OTHER)
    file = models.FileField(upload_to="downloads/", validators=PDF_OR_IMAGE)
    year = models.PositiveIntegerField()

    class Meta:
        ordering = ["-year", "kind", "title"]

    def __str__(self):
        return f"{self.title} ({self.year})"


class Album(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return self.title


class Photo(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name="photos")
    image = models.ImageField(upload_to="gallery/", validators=[validate_size])
    caption = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.caption or Path(self.image.name).name

    def save(self, *args, **kwargs):
        compress_image(self.image)
        super().save(*args, **kwargs)


class Enquiry(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField("phone or email", max_length=120)
    message = models.TextField(max_length=2000)
    received_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-received_at"]
        verbose_name_plural = "enquiries"

    def __str__(self):
        return f"{self.name} - {self.received_at:%d %b %Y}"
