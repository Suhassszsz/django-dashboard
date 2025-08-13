from django.db import models

class Item(models.Model):
    """
    A model to represent a simple item with a name.
    """
    name = models.CharField(max_length=200)

    def __str__(self):
        """
        Returns a string representation of the item, which will be its name.
        This is useful for the Django Admin site.
        """
        return self.name
