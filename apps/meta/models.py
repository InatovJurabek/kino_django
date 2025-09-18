from django.db import models
from apps.common.models import BaseModel
from apps.movies.models import Country, Language, Movie, MovieSubtitle, MovieFile


from django.db import models
from django.conf import settings 
from apps.movies.models import Movie


class WatchSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="watch_sessions")
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE, related_name="watch_sessions")
    progress = models.PositiveIntegerField(default=0)  
    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now=True)      

    def __str__(self):
        return f"{self.user} - {self.movie} ({self.progress}s)"



class Like(models.Model):
    movie = models.ForeignKey(Movie ,on_delete=models.CASCADE)
    watch_session = models.ForeignKey(WatchSession,on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.user} liked {self.movie}"
    
    
class Comment(models.Model):
    movie = models.ForeignKey(Movie ,on_delete=models.CASCADE)
    watch_session = models.ForeignKey(WatchSession,on_delete=models.CASCADE)
    tex =models.TextField()


