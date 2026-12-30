from django.db import models

# Create your models here.
class Products(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # This controls how the object is shown in the admin
        # and in other places. We return the title.
        return self.title
