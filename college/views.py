from django.contrib import messages
from django.core.cache import cache
from django.core.paginator import Paginator
from django.db.models import Prefetch
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import EnquiryForm
from .models import Album, Department, Download, Event, Faculty, Notice, Program

ENQUIRIES_PER_HOUR = 5


def home(request):
    return render(request, "college/home.html", {
        "notices": Notice.objects.live()[:6],
        "programs": Program.objects.all(),
        "albums": Album.objects.prefetch_related("photos")[:3],
    })


def about(request):
    return render(request, "college/about.html")


def academics(request):
    return render(request, "college/academics.html", {
        "programs": Program.objects.all(),
        "timetables": Download.objects.filter(kind=Download.Kind.TIMETABLE),
    })


def faculty(request):
    query = request.GET.get("q", "").strip()
    department_id = request.GET.get("department", "").strip()
    members = Faculty.objects.all()
    if query:
        members = members.filter(name__icontains=query)
    departments = Department.objects.prefetch_related(Prefetch("members", queryset=members))
    if department_id.isdigit():
        departments = departments.filter(pk=int(department_id))
    if query:
        departments = departments.filter(members__name__icontains=query).distinct()
    return render(request, "college/faculty.html", {
        "departments": departments,
        "all_departments": Department.objects.all(),
        "query": query,
        "department_id": department_id,
    })


def notices(request):
    items = Notice.objects.live()
    category = request.GET.get("category", "")
    if category in Notice.Category.values:
        items = items.filter(category=category)
    page = Paginator(items, 10).get_page(request.GET.get("page"))
    return render(request, "college/notices.html", {
        "page": page, "category": category, "categories": Notice.Category.choices,
    })


def notice_detail(request, pk):
    notice = get_object_or_404(Notice.objects.live(), pk=pk)
    return render(request, "college/notice_detail.html", {"notice": notice})


def events(request):
    return render(request, "college/events.html", {"events": Event.objects.all()[:50]})


def results(request):
    files = Download.objects.filter(kind=Download.Kind.RESULT)
    return render(request, "college/results.html", {"files": files})


def downloads(request):
    files = Download.objects.exclude(kind=Download.Kind.RESULT)
    return render(request, "college/downloads.html", {"files": files})


def gallery(request):
    albums = Album.objects.prefetch_related("photos")
    return render(request, "college/gallery.html", {"albums": albums})


def album(request, pk):
    item = get_object_or_404(Album, pk=pk)
    return render(request, "college/album.html", {"album": item})


PUBLIC_PATHS = [
    "home", "about", "academics", "faculty", "notices",
    "events", "results", "downloads", "gallery", "contact",
]


def sitemap(request):
    urls = [request.build_absolute_uri(reverse(name)) for name in PUBLIC_PATHS]
    body = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url in urls:
        body.append(f"  <url><loc>{url}</loc></url>")
    body.append("</urlset>")
    return HttpResponse("\n".join(body), content_type="application/xml")


def robots(request):
    sitemap_url = request.build_absolute_uri(reverse("sitemap"))
    body = "\n".join([
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        f"Sitemap: {sitemap_url}",
        "",
    ])
    return HttpResponse(body, content_type="text/plain")


def llms(request):
    home = request.build_absolute_uri(reverse("home"))
    body = "\n".join([
        "# Govt Degree College Ghotki",
        "",
        "Govt Degree College Ghotki is the public website for the boys degree college in Ghotki, Sindh, Pakistan. Students and parents can read notices, programs, faculty, downloads, and contact details. College staff update that information in the admin.",
        "",
        f"Home: {home}",
        f"Notices: {request.build_absolute_uri(reverse('notices'))}",
        f"Academics: {request.build_absolute_uri(reverse('academics'))}",
        f"Faculty: {request.build_absolute_uri(reverse('faculty'))}",
        f"Contact: {request.build_absolute_uri(reverse('contact'))}",
        "",
    ])
    return HttpResponse(body, content_type="text/plain")


def page_not_found(request, exception):
    return render(request, "college/404.html", status=404)


def server_error(request):
    return render(request, "college/500.html", status=500)


def contact(request):
    form = EnquiryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        # Per-process limit. Behind Nginx, also set limit_req (see docs/DEPLOY.md).
        ip = request.META.get("HTTP_X_REAL_IP") or request.META.get("REMOTE_ADDR", "")
        key = f"enquiry:{ip}"
        cache.add(key, 0, 3600)
        if cache.incr(key) > ENQUIRIES_PER_HOUR:
            messages.error(request, "Too many messages. Please try again later.")
        else:
            form.save()
            messages.success(request, "Your message has been sent.")
        return redirect("contact")
    return render(request, "college/contact.html", {"form": form})
