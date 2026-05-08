from django.db import models


class NOTES(models.Model):
  title = models.CharField(max_length = 250)
  content = models.TextField()
  created_at = models.DateField(auto_now_add = True)
  
  def __str__(self):
    return f'{self.title} : {self.content}'