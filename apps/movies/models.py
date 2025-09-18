from django.db import models
from apps.common.models import  BaseModel




class Language(BaseModel):
    name = models.CharField(max_length=50, unique=True)

    
    
class Genre(BaseModel):
    name = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.name
    
class Country(BaseModel):
    name = models.CharField(max_length= 50)
    
    
class Movie(BaseModel):
    genres = models.ManyToManyField("Genre",related_name="movies")
    title= models.CharField(max_length=100)
    country = models.ForeignKey(Country, on_delete=models.PROTECT)
    description = models.TextField(blank=True, null=True)
    age_restriction = models.PositiveSmallIntegerField(default=0)
    year = models.IntegerField(blank = True, null = True)
    release_year = models.IntegerField(null=True, blank=True)
    
    
    

    def __str__(self):
        return self.title
    
    
class MovieAudio(BaseModel):
    language = models.ForeignKey(Language, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    name = models.CharField(max_length = 50, blank=True, null=True)
    
    def __str__(self):
        return f"{self.movie.title} ({self.language} audio)"
    
    
    
class MovieSubtitle(BaseModel):
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.movie.title} ({self.language} subtitle)"
    
    
# class MovieGenre(models.Model):
#     genre = models.ForeignKey(Genre,on_delete=models.CASCADE)
#     movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    


class PosterImage(BaseModel):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    image = models.ImageField(upload_to='posters/')
    
    def __str__(self):
        return f"Poster for {self.movie.title} ({self.language})"
    
    
        
class MovieFile(BaseModel):
    language = models.ForeignKey(Language, on_delete=models.PROTECT)
    file = models.FileField(upload_to='movies/')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    quality = models.CharField(max_length=20, null=True, blank=True)
    
    def __str__(self):
        return f"File: {self.movie.title}({self.language})"
    
    
