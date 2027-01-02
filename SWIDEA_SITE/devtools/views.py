from django.shortcuts import get_object_or_404, redirect, render
from .forms import DevToolForm
from .models import DevTool
from django.contrib.auth.decorators import login_required


def devtool_list(request):
    devtools = DevTool.objects.all()
    return render(request, "devtools/devtool_list.html", {"devtools": devtools})

@login_required
def devtool_create(request):
    if request.method == "POST":
        form = DevToolForm(request.POST)
        if form.is_valid():
            devtool = form.save()
            return redirect("devtools:detail", pk=devtool.pk)
    else:
        form = DevToolForm()
    return render(request, "devtools/devtool_form.html", {"form": form})

def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    ideas = devtool.idea_set.all()
    return render(
        request,
        "devtools/devtool_detail.html",
        {"devtool": devtool, "ideas": ideas},
    )

@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == "POST":
        form = DevToolForm(request.POST, instance=devtool)
        if form.is_valid():
            form.save()
            return redirect("devtools:detail", pk=devtool.pk)
    else:
        form = DevToolForm(instance=devtool)
    return render(request, "devtools/devtool_form.html", {"form": form})

@login_required
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == "POST":
        devtool.delete()
        return redirect("devtools:list")
    return redirect("devtools:detail", pk=pk)