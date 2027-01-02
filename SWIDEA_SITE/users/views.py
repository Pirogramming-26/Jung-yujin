from django.shortcuts import redirect, render
from .forms import SignUpForm


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("users:login")
    else:
        form = SignUpForm()
    return render(request, "users/signup.html", {"form": form})