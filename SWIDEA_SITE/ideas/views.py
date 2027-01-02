from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import IdeaForm
from .models import Idea, IdeaStar
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Count, Q
from django.core.paginator import Paginator


SORT_OPTIONS = {
    "star": ["-star_count", "-pk"],
    "name": ["title", "-pk"],
    "oldest": ["created_at", "pk"],
    "latest": ["-created_at", "-pk"],
}


def idea_list(request):
    sort = request.GET.get("sort", "latest")
    if sort not in SORT_OPTIONS:
        sort = "latest"
    q = request.GET.get("q", "").strip()

    ideas = Idea.objects.annotate(star_count=Count("ideastar")).order_by(*SORT_OPTIONS[sort])
    if q:
        ideas = ideas.filter(Q(title__icontains=q) | Q(devtool__name__icontains=q))
    ideas = Paginator(ideas, 4).get_page(request.GET.get("page"))

    starred_ids = []
    if request.user.is_authenticated:
        starred_ids = list(
            IdeaStar.objects.filter(user=request.user).values_list("idea_id", flat=True)
        )
    return render(
        request,
        "ideas/idea_list.html",
        {"ideas": ideas, "starred_ids": starred_ids, "sort": sort, "q": q},
    )


@login_required
def idea_create(request):
    if request.method == "POST":
        form = IdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save()
            return redirect("ideas:detail", pk=idea.pk)
    else:
        form = IdeaForm()
    return render(request, "ideas/idea_form.html", {"form": form})


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    is_starred = False
    if request.user.is_authenticated:
        is_starred = IdeaStar.objects.filter(user=request.user, idea=idea).exists()
    return render(request, "ideas/idea_detail.html", {"idea": idea, "is_starred": is_starred})

@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == "POST":
        form = IdeaForm(request.POST, request.FILES, instance=idea)
        if form.is_valid():
            form.save()
            return redirect("ideas:detail", pk=idea.pk)
    else:
        form = IdeaForm(instance=idea)
    return render(request, "ideas/idea_form.html", {"form": form})


@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == "POST":
        idea.delete()
        return redirect("ideas:list")
    return redirect("ideas:detail", pk=pk)

@login_required
@require_POST
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.POST.get("action") == "up":
        idea.interest += 1
    elif idea.interest > 0:
        idea.interest -= 1
    idea.save()
    return JsonResponse({"interest": idea.interest})

@login_required
@require_POST
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    star, created = IdeaStar.objects.get_or_create(user=request.user, idea=idea)
    if not created:
        star.delete()
    return JsonResponse({"starred": created})