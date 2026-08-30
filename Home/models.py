from django.db import models
from autoslug import AutoSlugField
from django.utils.text import slugify
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100)
    # Fixed: Changed populate_form to populate_from
    slug = AutoSlugField(populate_from="name", unique=True, null=True, default=None)

    def __str__(self) -> str:
        return self.name


class Blog(models.Model):
    # Fixed: Converted sets to tuples () and added missing comma
    STATUS = (
        ('0', "DRAFT"),
        ('1', "PUBLISH"),
    )

    SECTION = (
        ('Recent', 'Recent'),
        ('Publish', 'Publish'),
        ('Trending', 'Trending'),
    )

    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    
    # Fixed: Removed leading slash
    image = models.ImageField(upload_to="images/")
    
    content = models.TextField()
    
    # Fixed: Set related_name to 'blogs' for clear reverse lookup
    category = models.ForeignKey(Category, related_name='blogs', on_delete=models.CASCADE)
    
    # Fixed: Changed populated_from to populate_from
    blog_slug = AutoSlugField(populate_from="title", unique=True, null=True, default=None)
    
    date = models.DateField(auto_now_add=True)
    status = models.CharField(choices=STATUS, max_length=1, default='0')
    section = models.CharField(choices=SECTION, max_length=100)
    main_post = models.BooleanField(default=False)  # Fixed: Lowercase Python convention

    def __str__(self) -> str:
        # Fixed: Added curly braces for f-string expression
        return f"{self.title} ({self.category.name})"

class Comment(models.Model):
    id = models.AutoField(primary_key=True)
    post = models.ForeignKey(Blog, related_name='comments', on_delete=models.Case)
    blog_id = models.IntegerField(blank=True, null=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    website = models.URLField(blank=True, null=True)
    comment = models.TextField()
    date = models.DateField(default=timezone.now)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, 
                               related_name='replies')

    def save(self, *args, **kwargs):
        if self.post:
            self.blog_id = self.post.id
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name