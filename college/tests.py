from datetime import timedelta
from io import BytesIO

from django.contrib.auth.models import Group, User
from django.core.cache import cache
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from .models import (
    Album,
    Department,
    Download,
    Enquiry,
    Event,
    Faculty,
    Notice,
    Photo,
    Program,
    validate_size,
)

PAGES = [
    "home", "about", "academics", "faculty", "notices",
    "events", "results", "downloads", "gallery", "contact",
]


def tiny_jpeg(name="photo.jpg"):
    buffer = BytesIO()
    Image.new("RGB", (12, 12), "green").save(buffer, format="JPEG")
    return SimpleUploadedFile(name, buffer.getvalue(), content_type="image/jpeg")


class SiteTests(TestCase):
    def setUp(self):
        cache.clear()

    def test_every_page_loads_when_empty(self):
        for name in PAGES:
            with self.subTest(page=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_scheduled_and_expired_notices_are_hidden(self):
        now = timezone.now()
        live = Notice.objects.create(title="Live notice")
        future = Notice.objects.create(title="Future notice", publish_at=now + timedelta(days=1))
        Notice.objects.create(title="Old notice", expires_at=now - timedelta(days=1))
        response = self.client.get(reverse("notices"))
        self.assertContains(response, live.title)
        self.assertNotContains(response, "Future notice")
        self.assertNotContains(response, "Old notice")
        self.assertEqual(self.client.get(reverse("notice_detail", args=[future.pk])).status_code, 404)
        home = self.client.get(reverse("home"))
        self.assertContains(home, live.title)

    def test_enquiry_is_saved_and_honeypot_blocks_bots(self):
        data = {"name": "Test", "contact": "test@example.com", "message": "Hello"}
        self.client.post(reverse("contact"), data)
        self.client.post(reverse("contact"), {**data, "website": "spam"})
        self.assertEqual(Enquiry.objects.count(), 1)

    def test_enquiries_are_rate_limited(self):
        data = {"name": "Test", "contact": "t@example.com", "message": "Hello"}
        for _ in range(8):
            self.client.post(reverse("contact"), data)
        self.assertEqual(Enquiry.objects.count(), 5)

    def test_content_pages_show_staff_entries(self):
        Program.objects.create(name="ICS", duration="2 years")
        Event.objects.create(title="Sports day", date=timezone.now().date())
        Download.objects.create(
            title="Admission form",
            kind=Download.Kind.ADMISSION,
            year=2027,
            file=SimpleUploadedFile("form.pdf", b"%PDF-1.4 test", content_type="application/pdf"),
        )
        Download.objects.create(
            title="Board result",
            kind=Download.Kind.RESULT,
            year=2026,
            file=SimpleUploadedFile("result.pdf", b"%PDF-1.4 result", content_type="application/pdf"),
        )
        self.assertContains(self.client.get(reverse("academics")), "ICS")
        self.assertContains(self.client.get(reverse("events")), "Sports day")
        downloads = self.client.get(reverse("downloads"))
        self.assertContains(downloads, "Admission form")
        self.assertNotContains(downloads, "Board result")
        results = self.client.get(reverse("results"))
        self.assertContains(results, "Board result")
        self.assertNotContains(results, "Admission form")

    def test_faculty_search_and_department_filter(self):
        science = Department.objects.create(name="Science")
        arts = Department.objects.create(name="Arts")
        Faculty.objects.create(name="Amina Khan", designation="Lecturer", department=science)
        Faculty.objects.create(name="Bilal Ahmed", designation="Lecturer", department=arts)
        search = self.client.get(reverse("faculty"), {"q": "Amina"})
        self.assertContains(search, "Amina Khan")
        self.assertNotContains(search, "Bilal Ahmed")
        filtered = self.client.get(reverse("faculty"), {"department": str(arts.pk)})
        self.assertContains(filtered, "Bilal Ahmed")
        self.assertNotContains(filtered, "Amina Khan")

    def test_upload_rejects_disallowed_type_and_oversize_file(self):
        bad = SimpleUploadedFile("notes.exe", b"abc", content_type="application/octet-stream")
        download = Download(title="Bad", year=2027, file=bad)
        with self.assertRaises(ValidationError):
            download.full_clean()
        huge = SimpleUploadedFile("big.pdf", b"x" * (5 * 1024 * 1024 + 1), content_type="application/pdf")
        with self.assertRaises(ValidationError):
            validate_size(huge)

    def test_editor_can_change_content_but_not_users(self):
        call_command("setup_roles")
        editor = User.objects.create_user("editor", password="password12345", is_staff=True)
        editor.groups.add(Group.objects.get(name="Editor"))
        self.client.force_login(editor)
        self.assertEqual(self.client.get("/admin/college/notice/").status_code, 200)
        self.assertEqual(self.client.get("/admin/auth/user/").status_code, 403)

    def test_discovery_files_and_home_metadata(self):
        home = self.client.get(reverse("home"))
        self.assertContains(home, "What is Govt Degree College Ghotki?")
        self.assertContains(home, 'rel="canonical"')
        self.assertContains(home, "application/ld+json")
        self.assertContains(home, "og:image")
        sitemap = self.client.get(reverse("sitemap"))
        self.assertEqual(sitemap.status_code, 200)
        self.assertContains(sitemap, "<urlset")
        robots = self.client.get(reverse("robots"))
        self.assertContains(robots, "Sitemap:")
        llms = self.client.get(reverse("llms"))
        self.assertContains(llms, "Govt Degree College Ghotki")

    def test_missing_page_uses_custom_404(self):
        response = self.client.get("/this-page-is-missing/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "Page not found", status_code=404)

    def test_gallery_album_page_loads(self):
        album = Album.objects.create(title="Campus", date=timezone.now().date())
        Photo.objects.create(album=album, image=tiny_jpeg(), caption="Gate")
        response = self.client.get(reverse("album", args=[album.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Gate")
