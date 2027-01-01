from django.db import models
from devtools.models import DevTool
from django.conf import settings


class Idea(models.Model):
    title = models.CharField(max_length=50)
    image = models.ImageField(upload_to="ideas/")
    content = models.TextField()
    interest = models.IntegerField(default=0)
    devtool = models.ForeignKey(DevTool, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class IdeaStar(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    idea = models.ForeignKey(Idea, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "idea"], name="unique_idea_star"),
        ]